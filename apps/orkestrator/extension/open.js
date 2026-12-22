chrome.action.onClicked.addListener(async () => {
  const url = chrome.runtime.getURL('index.html');
  const tabs = await chrome.tabs.query({currentWindow:true});
  const found = tabs.find(t => t.url === url);
  if (found) await chrome.tabs.update(found.id, {active:true});
  else await chrome.tabs.create({url});
});
