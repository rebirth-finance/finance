// Chrome serializes this function into the selected tab's isolated world.
async function interact(kind, origin, url, op, prompt, token) {
  const visible = el => el && el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden'
    && !el.closest('[inert],[aria-hidden="true"]');
  const find = (selector,root=document) => [...root.querySelectorAll(selector)].filter(visible);
  const match = selectors => {
    for(const selector of selectors){
      const first=find(selector)[0];
      if(first)return first;
    }
  };
  const editors = [
    ['rich-textarea [contenteditable]', '.ql-editor[contenteditable]', 'rich-textarea textarea',
     'input-area [contenteditable][role="textbox"]','[contenteditable][aria-label*="Gemini" i]',
     'textarea[placeholder*="Gemini" i]'],
    ['[data-testid="chat-input"][contenteditable]', '.ProseMirror[contenteditable]', 'div[contenteditable][role=textbox]'],
    ['#prompt-textarea','textarea[data-id="root"]','[data-testid="composer-text-input"]',
     'form .ProseMirror[contenteditable]','[id*="composer"] [contenteditable][role="textbox"]',
     'textarea[placeholder*="Ask anything" i]','textarea[placeholder*="Herhangi bir şey" i]']
  ];
  const buttons = [
    ['button.send-button','button[data-test-id="send-button"]','button[aria-label*="Send message" i]','button[aria-label="Gönder" i]'],
    ['button[data-testid="send-button"]','button[aria-label*="Send" i]','button[aria-label="Gönder" i]'],
    ['button[data-testid="send-button"]','button#composer-submit-button[aria-label*="Send" i]','button#composer-submit-button[aria-label="Gönder" i]','button[aria-label="Send prompt" i]','button[aria-label="İstemi gönder" i]']
  ];
  function sendButton(field){
    const form=field.closest('form');
    const container=field.closest('input-area,chat-input,#composer-background,[data-testid="composer"],.input-area-container');
    const scope=form || container || document;
    const named = el => [el.getAttribute('aria-label'),el.title,el.getAttribute('data-tooltip'),el.innerText]
      .some(v=>v && /^(send( message| prompt)?|((istemi?|mesajı?|soruyu|komutu) )?gönder)(\s*\(.*\))?$/u.test(v.trim().toLocaleLowerCase('tr-TR')));
    const allowed = el => {
      const label=[el.getAttribute('aria-label'),el.title,el.dataset.testid,el.innerText].join(' ');
      return !/voice|microphone|record|ses modu|sesli|mikrofon|dictat|dikte|durdur|stop|cancel|iptal|feedback|geri bildirim|upload|attach|yükle|paylaş|share/i.test(label);
    };
    const exact = buttons[kind].slice(0,kind===0?2:1).concat(kind===2?['button#composer-submit-button','button[data-testid="composer-submit-button"]']:[]);
    const candidates=find('button,[role="button"]',scope).filter(allowed);
    for(const test of [b=>exact.some(selector=>b.matches(selector)),named,
                       b=>form && b.matches('button[type="submit"]') && b.form===form && !b.hasAttribute('formaction') && !b.getAttribute('aria-label') && !b.innerText.trim()]){
      const hits=candidates.filter(test);
      if(hits.length)return hits.length===1?hits[0]:null;
    }
    return null;
  }
  const enabled = e => !e.matches(':disabled,[readonly],[aria-disabled="true"],[aria-readonly="true"]');
  const editable = e => (e.isContentEditable || e instanceof HTMLTextAreaElement)
    && !e.closest('[role="search"],[role="searchbox"],[role="dialog"],[data-message-author-role],model-response');
  function composer(){
    for(const selector of editors[kind]){
      const options=find(selector).filter(editable);
      if(options.length)return options.length===1?options[0]:null;
    }
    // A differently named editor must belong to the same form as its send control.
    const form=match(buttons[kind])?.closest('form,rich-textarea,input-area,[data-testid="composer"],#composer-background');
    const options=form?find('textarea,[contenteditable]',form).filter(editable):[];
    return options.length===1?options[0]:null;
  }
  const busy = () => match(['button[data-testid="stop-button"]','button.stop-button',
    'button[data-test-id="stop-button"]']) || find('button[aria-label]').some(b=>
      /^(stop( generating| response| generation)?|durdur|(?:yanıtı|yanıt oluşturmayı|oluşturmayı|üretimi|yanıt üretmeyi) durdur)$/iu.test(b.getAttribute('aria-label').trim()));
  const valid = () => location.origin === origin && location.origin+location.pathname === url;
  if(location.origin !== origin) return {error:'Sekmenin adresi değişti.'};
  if(op==='read'){
    // Match this request's terminal line, never an arbitrary "last message".
    const groups=[
      'model-response,model-response-text,response-container,message-content,.model-response-text,.markdown-main-panel,[data-test-id="model-response"]',
      '.font-claude-response,[data-testid="assistant-message"]',
      '[data-message-author-role="assistant"],[data-turn="assistant"],[data-testid="assistant-message"],article[data-testid^="conversation-turn-"]'
    ];
    const exclude='user-query,[data-turn="user"],[data-message-author-role="user"],[data-testid="user-message"],[contenteditable="true"],textarea,nav,aside,button,[role=button],[hidden],[inert],[aria-hidden=true],script,style,template';
    const normalize=s=>s.normalize('NFC').replace(/[\u00ad\u200b-\u200f\u202a-\u202e\u2060\ufeff]/g,'').replace(/[\u2010-\u2015\u2212]/g,'-');
    const key=normalize(token).toLowerCase();
    function rendered(el){
      if(el.closest(exclude))return false;
      if(visible(el))return true;
      return getComputedStyle(el).display==='contents' && [...el.querySelectorAll('*')].some(visible);
    }
    // Read only visible text nodes, preserving paragraph boundaries even when
    // a framework gives the message container no layout box of its own.
    function lines(root,framed=false){
      let out='';
      const newline=()=>{if(out && !out.endsWith('\n'))out+='\n'};
      function walk(node){
        if(node.nodeType===3){out+=node.data;return}
        if(node.nodeType!==1)return;
        if(framed && node.matches('[data-turn=user],[data-message-author-role=user],[data-testid=user-message],[data-is-streaming=true],[aria-busy=true],.result-streaming,textarea,[contenteditable=true],[contenteditable=plaintext-only],nav,aside,header,footer,form,[role=navigation],[role=dialog]')){
          out+='\n\u0000\n';
          return;
        }
        if(node.matches(exclude))return;
        const style=getComputedStyle(node);
        if(style.display==='none'||style.visibility==='hidden')return;
        const block=/^(block|list-item|flex|grid|table-row)$/.test(style.display);
        if(block||node.tagName==='BR')newline();
        const children=framed && node.shadowRoot ? node.shadowRoot.childNodes : node.childNodes;
        if(framed && node.tagName==='SLOT' && node.assignedNodes().length){
          for(const child of node.assignedNodes())walk(child);
        }else for(const child of children)walk(child);
        if(block)newline();
      }
      walk(root);
      return normalize(out).trim();
    }
    function extract(raw){
      const rows=raw.split(/\r?\n/);
      for(let j=rows.length-1;j>0;j--){
        const end=rows[j].replace(/[\s*`_]/g,'').toLowerCase();
        if(end!==key)continue;
        const body=rows.slice(0,j).join('\n').trim();
        if(!body || body.toLowerCase().includes(key) || body.includes('Son satıra tek başına'))return '';
        if(rows.slice(j+1).some(x=>x.trim()))return '';
        return body;
      }
      return '';
    }
    const found=[...document.querySelectorAll(groups[kind])].slice(-32).filter(rendered);
    const candidates=found.filter(el=>!found.some(parent=>parent!==el&&parent.contains(el)));
    const result=text=>({text,url:location.origin+location.pathname});
    const streaming=el=>el.closest('[data-is-streaming="true"],[aria-busy="true"]') ||
      el.querySelector('[data-is-streaming="true"],[aria-busy="true"],.result-streaming');
    if(busy())return {reason:'Yanıt üretimi sürüyor.'};
    // ChatGPT can render the answer as siblings without a turn container.
    // Only the bounded payload leaves this tab. Inline instructions never match.
    const opening='bas-'+key.slice(4);
    if(kind===2 && prompt.toLowerCase().includes(opening)){
      const rows=lines(document.body,true).split(/\r?\n/);
      const marks=rows.map(row=>row.replace(/[\s*\x60_]/g,'').toLowerCase());
      const start=marks.indexOf(opening), end=marks.indexOf(key);
      if(start<0)return {reason:'ChatGPT başlangıç satırı bulunamadı. Yanıt bittiyse elle doğrula.'};
      if(end<0)return {reason:'ChatGPT başlangıcı bulundu, bitiş satırı bekleniyor.'};
      const body=rows.slice(start+1,end).join('\n').trim();
      if(end<=start || start!==marks.lastIndexOf(opening) || end!==marks.lastIndexOf(key)
         || !body || body.includes('\u0000') || body.toLowerCase().includes(opening)
         || body.toLowerCase().includes(key) || body.includes('Son satıra tek başına')){
        return {reason:'ChatGPT yanıt sınırları belirsiz. Yanıtı elle doğrula.'};
      }
      return result(body);
    }
    for(const el of candidates.reverse().slice(0,6)){
      if(streaming(el))continue;
      const raw=lines(el);
      const full=extract(raw);
      if(full)return result(full);
      const parts=[...el.querySelectorAll('.markdown,.markdown-main-panel,.prose,message-content,.model-response-text,[data-message-author-role="assistant"]')].filter(rendered);
      const text=extract(parts.filter(b=>!parts.some(a=>a!==b&&a.contains(b))).map(lines).join('\n'));
      if(text)return result(text);
    }
    // Alternative message wrappers may omit provider-specific attributes.
    const main=document.querySelector('main,[role=main]') || document.body;
    const turns=[...main.querySelectorAll('article,section,[data-turn-id],.markdown,.markdown-main-panel,.prose,[role=article]')];
    for(const turn of turns.reverse().slice(0,10)){
      if(candidates.some(parent=>parent.contains(turn))||!rendered(turn)||streaming(turn)||turn.querySelector('user-query,[data-message-author-role="user"],[data-turn="user"]'))continue;
      const text=extract(lines(turn));
      if(text)return result(text);
    }
    // No stable classes: accept only an exact echo of our request followed by
    // the matching standalone closing line, inside the conversation pane.
    const pane=document.querySelector('main,[role=main],chat-window,infinite-scroller');
    if(pane && !streaming(pane) && !found.some(el=>el.textContent.toLowerCase().includes(key))){
      const transcript=normalize(pane.innerText || '');
      const flat=x=>x.replace(/\s+/g,' ').trim();
      const request=flat(normalize(prompt));
      const rows=transcript.split(/\r?\n/);
      let end=-1;
      for(let i=rows.length-1;i>=0;i--){
        if(rows[i].replace(/[\s*`_]/g,'').toLowerCase()===key){end=i;break}
      }
      if(end>0 && request.includes(token)){
        const head=rows.slice(0,end).join('\n');
        const boundary=head.lastIndexOf(token+' yaz.');
        if(boundary>=0){
          const start=boundary+token.length+5;
          const reply=head.slice(start);
          if(flat(head.slice(0,start)).endsWith(request) && /^\s*\n/.test(reply)
             && !/ORK-[a-f0-9]{8}-[a-f0-9]{3}/i.test(reply)){
            const text=extract(reply.trim()+'\n'+token);
            if(text)return result(text);
          }
        }
      }
    }
    return {reason:found.length?'Yanıtta bu tura ait bitiş satırı bekleniyor.':'Yanıt bölümü henüz bulunamadı.'};
  }
  if(!valid()) return {error:'Sohbet değişti. Gönderim yapılmadı.'};
  const editor=composer();
  if(!editor || !enabled(editor) || busy()){
    const reason=busy()?'Mevcut yanıtın bitmesi bekleniyor.':editor?'Yazı kutusu devre dışı.':'Sohbet yazı kutusu bulunamadı.';
    return {waiting:true,error:reason};
  }
  const read=()=>('value' in editor ? editor.value : editor.innerText).replace(/\u200b/g,'').trim();
  const attached=()=>match(['[data-testid="file-thumbnail"]','[data-testid="attachment-preview"]','.attachment-chip']);
  const norm=s=>s.normalize('NFC').replace(/[\u200b\ufeff]/g,'').replace(/\s+/g,' ').trim();
  if(op==='submit'){
    // Re-resolve the editor on each check. Frameworks can replace it after input.
    if(attached())return {error:'Ek algılandı. Gönderim durdu.'};
    if(norm(read())!==norm(prompt))return {waiting:true,error:'Kutudaki metin henüz istekle eşleşmiyor.'};
    const btn=sendButton(editor);
    if(!btn)return {waiting:true,error:'Gönder düğmesi ayırt edilemedi.'};
    if(!enabled(btn))return {waiting:true,error:'Gönder düğmesi etkinleşmedi.'};
    btn.click();
    return {clicked:true};
  }
  if(read() || attached())return {error:'Taslak veya ek var. Önce sekmeyi kontrol et.'};
  if(op==='probe')return {ready:true};
  if(op!=='prepare')return {error:'Geçersiz işlem.'};

  editor.focus();
  if('value' in editor){
    Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(editor,prompt);
    editor.dispatchEvent(new Event('input',{bubbles:true}));
  } else {
    const sel=window.getSelection();
    sel.selectAllChildren(editor);
    sel.collapseToEnd();
    document.execCommand('insertText',false,prompt);
  }
  return {prepared:true};
}
