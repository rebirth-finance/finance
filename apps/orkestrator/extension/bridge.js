// Chrome serializes this function into the selected tab's isolated world.
async function interact(kind, origin, url, op, prompt, token) {
  const visible = el => el && el.getClientRects().length && getComputedStyle(el).visibility !== 'hidden';
  const match = list => list.map(s => [...document.querySelectorAll(s)].find(visible)).find(Boolean);
  const editors = [
    ['rich-textarea [contenteditable=true]', '.ql-editor[contenteditable=true]'],
    ['[data-testid="chat-input"][contenteditable=true]', '.ProseMirror[contenteditable=true]', 'div[contenteditable=true][role=textbox]'],
    ['#prompt-textarea','textarea[data-id="root"]']
  ];
  const buttons = [
    ['button.send-button','button[aria-label*="Send message" i]','button[aria-label*="Gönder" i]'],
    ['button[data-testid="send-button"]','button[aria-label*="Send" i]','button[aria-label*="Gönder" i]'],
    ['button[data-testid="send-button"]','button#composer-submit-button[aria-label*="Send" i]','button#composer-submit-button[aria-label*="Gönder" i]']
  ];
  const responses = ['model-response','[data-is-streaming] .font-claude-response, .font-claude-response, [data-testid="assistant-message"]','[data-message-author-role="assistant"]'];
  const busy = () => match(['button[data-testid="stop-button"]','button[aria-label*="Stop" i]','button[aria-label*="Durdur" i]','button.stop-button']);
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
  const editor=match(editors[kind]);
  if(!editor || busy()) return {error:'Giriş kutusu hazır değil. Oturumu kontrol et.'};
  const read=()=>('value' in editor ? editor.value : editor.innerText).replace(/\u200b/g,'').trim();
  if(read() || match(['[data-testid="file-thumbnail"]','[data-testid="attachment-preview"]','.attachment-chip']))
    return {error:'Taslak veya ek var. Önce sekmeyi kontrol et.'};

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
    if(!valid() || busy() || norm(read())!==norm(prompt)) break;
    if(btn && !btn.disabled && btn.getAttribute('aria-disabled')!=='true'){
      btn.click();
      return {sent:true};
    }
  }
  return {error:'Gönderim doğrulanamadı. Kutuyu kontrol et. Otomatik tekrar yok.'};
}
