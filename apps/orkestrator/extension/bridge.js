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
  const responses = ['model-response','[data-is-streaming] .font-claude-response, .font-claude-response, [data-testid="assistant-message"]','[data-message-author-role="assistant"]'];
  const busy = () => match(['button[data-testid="stop-button"]','button.stop-button',
    'button[data-test-id="stop-button"]']) || find('button[aria-label]').some(b=>
      /^(stop( generating| response| generation)?|durdur|(?:yanıtı|yanıt oluşturmayı|oluşturmayı|üretimi|yanıt üretmeyi) durdur)$/iu.test(b.getAttribute('aria-label').trim()));
  const valid = () => location.origin === origin && location.origin+location.pathname === url;
  if(location.origin !== origin) return {error:'Sekmenin adresi değişti.'};
  if(op==='read'){
    const answer = [...document.querySelectorAll(responses[kind])].filter(visible).at(-1);
    if(!answer || busy()) return {};
    const blocks = [...answer.querySelectorAll('.markdown, .markdown-main-panel')].filter(b=>!b.parentElement.closest('.markdown, .markdown-main-panel'));
    const raw = blocks.length ? blocks.map(b=>b.innerText).join('\n') : answer.innerText;
    const index = raw.lastIndexOf(token);
    if(index<1) return {};
    const text=raw.slice(0,index).trim();
    if(text && !text.includes('Son satıra tek başına')) return {text,url:location.origin+location.pathname};
    return {};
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
