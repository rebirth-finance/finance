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
    ['button.send-button','button[data-test-id="send-button"]','button[aria-label*="Send message" i]','button[aria-label*="Gönder" i]'],
    ['button[data-testid="send-button"]','button[aria-label*="Send" i]','button[aria-label*="Gönder" i]'],
    ['button[data-testid="send-button"]','button#composer-submit-button[aria-label*="Send" i]','button#composer-submit-button[aria-label*="Gönder" i]','button[aria-label="Send prompt" i]','button[aria-label="İstemi gönder" i]']
  ];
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
  if(read() || match(['[data-testid="file-thumbnail"]','[data-testid="attachment-preview"]','.attachment-chip']))
    return {error:'Taslak veya ek var. Önce sekmeyi kontrol et.'};
  if(op==='probe')return {ready:true};
  if(op!=='send')return {error:'Geçersiz işlem.'};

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
  const norm=s=>s.replace(/\s+/g,' ').trim();
  for(let i=0;i<25;i++){
    await new Promise(resolve=>setTimeout(resolve,100));
    const btn=match(buttons[kind]);
    if(!valid() || busy() || !editor.isConnected || norm(read())!==norm(prompt)) break;
    if(btn && !btn.disabled && btn.getAttribute('aria-disabled')!=='true'){
      btn.click();
      return {sent:true};
    }
  }
  return {error:'Gönderim doğrulanamadı. Kutuyu kontrol et. Otomatik tekrar yok.'};
}
