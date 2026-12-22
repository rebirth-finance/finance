"""Local fixture pages only. No provider accounts or outbound requests."""
from pathlib import Path
import sys, os, tempfile, json
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
EXT = ROOT/'extension'
ORIGINS = ['https://gemini.google.com/app','https://claude.ai/new','https://chatgpt.com/']


def fixture(i):
    editor = ['<rich-textarea><div class="ql-editor" contenteditable="true"></div></rich-textarea>',
              '<div class="ProseMirror" contenteditable="true"></div>', '<textarea id="prompt-textarea"></textarea>'][i]
    button = ['class="send-button"','data-testid="send-button"','data-testid="send-button"'][i]
    answer = ['<model-response></model-response>', '<div class="font-claude-response"></div>',
              '<div data-message-author-role="assistant"></div>'][i]
    return f"""<!doctype html><meta charset=utf-8><title>Oda {i}</title>{editor}<button {button}>Gönder</button>
    <div id="feed">{answer}</div><script>
    const sent=[], input=document.querySelector('textarea,[contenteditable]');
    feed.firstChild.innerText='Eski mesaj ORK-eski';
    function reply(){{
      const a=feed.firstChild.cloneNode(false),token=sent.at(-1).match(/ORK-[a-z0-9-]+/)[0];
      a.innerText='Görüş {i} tur '+sent.length+'\\n'+token;feed.append(a)
    }}
    document.querySelector('button').onclick=()=>{{
      sent.push(input.value||input.innerText);input.value='';input.innerText='';
      if({i}!==2||sent.length>1) setTimeout(reply,100);
    }}
    </script>"""


def bridge_checks(browser):
    bridge=(EXT/'bridge.js').read_text()
    for i in (0,2):
        page=browser.new_page()
        origin=ORIGINS[i]
        page.route('**/*',lambda route:route.fulfill(content_type='text/html',body=fixture(i)))
        page.goto(origin)
        def call(op):
            return page.evaluate('async args=>{'+bridge+';return await interact(...args)}',
                [i,page.evaluate('location.origin'),origin,op,'Yeni mesaj ORK-abc','ORK-abc'])
        page.evaluate("""() => {
            document.body.insertAdjacentHTML('afterbegin','<button aria-label="Stop reading aloud">Ses</button>');
            input.hidden=true;
        }""")
        assert call('probe')['waiting']
        page.evaluate("""() => {
            input.hidden=false;
            input.id='';input.className='';
            if(input instanceof HTMLTextAreaElement)input.placeholder='Ask anything';
            else input.setAttribute('contenteditable','plaintext-only');
        }""")
        assert call('probe')['ready']
        assert page.evaluate('sent.length')==0
        page.evaluate("""() => document.body.insertAdjacentHTML('beforeend','<button data-testid="stop-button">Stop</button>')""")
        assert call('prepare')['waiting']
        page.evaluate("""() => document.querySelector('[data-testid="stop-button"]').remove()""")
        page.locator('textarea,[contenteditable]').fill('Taslağım')
        assert 'Taslak' in call('prepare')['error']
        assert page.evaluate('sent.length')==0
        page.locator('textarea,[contenteditable]').fill('')
        assert call('prepare')['prepared']
        assert call('submit')['clicked']
        assert page.evaluate('sent.length')==1
        page.close()
    print('Gemini and ChatGPT · alternate editors, audio buttons, busy state and drafts passed')


def send_checks(browser):
    bridge=(EXT/'bridge.js').read_text()
    for i in (0,2):
        page=browser.new_page()
        origin=ORIGINS[i]
        page.route('**/*',lambda route:route.fulfill(content_type='text/html',body=fixture(i)))
        page.goto(origin)
        def call(op):
            return page.evaluate('async args=>{'+bridge+';return await interact(...args)}',
                [i,page.evaluate('location.origin'),origin,op,'Konu · selam · ORK-abc','ORK-abc'])
        page.evaluate("""() => {
            const btn=document.querySelector('button');
            btn.className='';btn.removeAttribute('data-testid');btn.innerText='';
            const form=document.createElement('form');
            form.onsubmit=e=>e.preventDefault();document.body.append(form);
            form.append(input.closest('rich-textarea')||input,btn);
            document.body.insertAdjacentHTML('afterbegin','<button aria-label="Gönder" onclick="sent.push(123)">Başka form</button>');
            btn.id='composer-submit-button';btn.setAttribute('aria-label','Ses modunu başlat');
        }""")
        assert call('prepare')['prepared']
        assert call('submit')['waiting']
        assert page.evaluate('sent.length')==0
        page.evaluate("""() => {
            const btn=document.querySelector('form button');
            btn.setAttribute('aria-label','Mesaj gönder');
            if(input.tagName==='TEXTAREA')btn.removeAttribute('aria-label');
            else btn.removeAttribute('id');
            btn.disabled=true;
        }""")
        assert call('submit')['waiting']
        page.evaluate("document.querySelector('form button').disabled=false")
        if i==2:
            page.evaluate("input.value='Yanlış içerik'")
            assert call('submit')['waiting']
            page.evaluate("input.value='Konu · selam · ORK-abc'")
        assert call('submit')['clicked']
        assert page.evaluate('sent')==['Konu · selam · ORK-abc']
        page.close()
    print('Turkish and icon-only send, voice mode, disabled control, unrelated form and changed draft passed')


def read_checks(browser, source=None):
    bridge=(source or EXT/'bridge.js').read_text()
    key='ORK-abcdef00-123'
    prompt='Tartışma konusu · Test · Son satıra tek başına '+key+' yaz.'
    for i in (0,2):
        page=browser.new_page()
        origin=ORIGINS[i]
        page.route('**/*',lambda route:route.fulfill(content_type='text/html',body=fixture(i)))
        page.goto(origin)
        def read(html):
            page.evaluate('(s)=>document.body.innerHTML=s', '<main>'+html+'</main>')
            return page.evaluate('async args=>{'+bridge+';return await interact(...args)}',
                [i,page.evaluate('location.origin'),origin,'read',prompt,key]).get('text')
        tag='model-response' if i==0 else 'article'
        attr='' if i==0 else ' data-message-author-role="assistant"'
        def msg(body,attrs=''):
            return f'<{tag}{attr} {attrs}>{body}</{tag}>'
        request='<div data-message-author-role="user">'+prompt+'</div>'
        case=request+msg('<p class="markdown">İlk görüş</p><p>Öneri</p><p>'+key+'</p>')+msg('')
        answer=read(case)
        if source:
            assert answer is None
            continue
        assert answer=='İlk görüş\nÖneri',answer
        split='<span>ORK</span><span>‑abcdef00-</span><wbr>123'
        assert read(request+msg('<p>Cevap</p><p>'+split+'</p>','style="display:contents"'))=='Cevap'
        assert read(request+msg('Cevap<br>'+key))=='Cevap'
        assert read(request+'<div>Görüş</div><div>'+key+'</div>')=='Görüş'
        assert read(request+msg('<p>Cevap</p><p>'+key+'</p>','aria-busy="true"')) is None
        for invalid in [request,request+msg('Cevap'),msg('Eski<br>ORK-eski'),
                        msg('Kısmi<br>'+key+'<br>Devam'),msg('Daha yazıyor<br>'+key+' yaz.'),
                        msg('Gizli<br>'+key,'hidden'),msg('Yalnızca<br>'+key,'style="display:none"'),
                        '<article data-message-author-role="user">Soru<br>'+key+'</article>',
                        '<div>Farklı istek</div><div>Görüş</div><div>'+key+'</div>']:
            assert read(invalid) is None,invalid
        page.close()
    print('Old reader missed split markers' if source else 'Read · split marker, empty tail, unknown layout, hidden, busy, stale, echo and incomplete replies passed')


def chatgpt_checks(browser, source=EXT/'bridge.js'):
    page=browser.new_page()
    page.route('**/*',lambda r:r.fulfill(content_type='text/html',body=fixture(2)))
    page.goto(ORIGINS[2])
    key='ORK-abcdef00-123'
    start='BAS-'+key[4:]
    prompt=f'Test · İlk satıra tek başına {start} yaz. Ardından görüşünü yaz. Son satıra tek başına {key} yaz.'
    def read(html,shadow=False):
        page.evaluate("""([html,shadow])=>{
            document.body.innerHTML='<aside aria-busy="true">Menü</aside><div id="thread"></div><button>Kopyala</button>';
            const el=document.querySelector('#thread');
            (shadow?el.attachShadow({mode:'open'}):el).innerHTML=html;
        }""",[html,shadow])
        return page.evaluate('async args=>{'+source.read_text()+';return await interact(...args)}',
            [2,ORIGINS[2][:-1],ORIGINS[2],'read',prompt,key]).get('text')
    echo='<div>'+prompt+'</div>'
    reply=f'<div>{start}</div><div>İlk görüş</div><div>Öneri</div><div>{key}</div>'
    for shadow in (False,True):
        assert read(echo+reply+'<div>Alt bilgi</div>',shadow)=='İlk görüş\nÖneri'
    assert read(reply.replace(key,'<span>ORK‑</span>abcdef00-123'))=='İlk görüş\nÖneri'
    for bad in ['',reply+reply,reply.replace(key,'ORK-eski'),reply.replace(start,'BAS-eski'),
                '<div hidden>'+reply+'</div>','<div aria-busy="true">'+reply+'</div>',
                '<div data-message-author-role="user">'+reply+'</div>',
                reply.replace('Öneri','<textarea>Taslak</textarea>')]:
        assert read(echo+bad) is None,bad
    page.close()
    print('ChatGPT · unlabelled turns, shadow DOM, split markers and 8 rejection cases passed')


def smoke(browser, capture):
    chatgpt_checks(browser)
    read_checks(browser)
    send_checks(browser)
    bridge_checks(browser)
    page = browser.new_page(viewport={'width':1440,'height':910})
    page.goto((EXT/'index.html').as_uri())
    page.locator('#start').click()
    expect(page.locator('#phase')).to_contain_text('Tamamlandı',timeout=18000)
    assert page.locator('.badge.done').count()==3
    assert page.locator('#cards').inner_text().count('Yanıt geldi')==3
    assert page.locator('#history button').count()==2
    for width in [1440,1024,760,390]:
        page.set_viewport_size({'width':width,'height':910})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        if width==1440 and capture:
            capture.mkdir(exist_ok=False)
            page.screenshot(path=capture/'desktop-room.png',full_page=True)
    page.locator('#history button').first.click()
    expect(page.locator('#heading')).to_contain_text('İlk görüşler')
    with page.expect_download() as dl:
        page.locator('#save').click()
    assert dl.value.path().read_text().count('Tur ')==2
    print('Demo · two rounds, four widths and export passed')


def extension_test(pw, exe):
    with tempfile.TemporaryDirectory() as d:
        ctx=pw.chromium.launch_persistent_context(d,executable_path=exe,channel=None if exe else "chromium",headless=True,
            args=[f'--disable-extensions-except={EXT}',f'--load-extension={EXT}','--no-sandbox'])
        try:
            worker=ctx.service_workers[0] if ctx.service_workers else ctx.wait_for_event('serviceworker',timeout=10000)
            url=worker.url.replace('open.js','index.html')
            tabs=[]
            for i,origin in enumerate(ORIGINS):
                p=ctx.new_page()
                p.route('**/*',lambda route,request,j=i:route.fulfill(content_type='text/html',body=fixture(j)))
                p.goto(origin)
                tabs.append(p)
            def counts():return [p.evaluate('sent.length') for p in tabs]
            room=ctx.new_page();room.goto(url)
            room.on('pageerror',lambda error: print('Room error',error))
            room.set_default_timeout(9000)
            expect(room.locator('#progress')).to_have_text('3 / 3 seçili')
            for i in (0,2):
                tabs[i].evaluate('''() => {
                  input.hidden=true;
                  setTimeout(()=>{input.hidden=false},4000);document.addEventListener('visibilitychange',()=>{
                    if(!document.hidden)setTimeout(()=>{input.hidden=false},1200);
                  });
                  document.body.insertAdjacentHTML('beforeend','<button aria-label="Stop reading aloud">Ses</button>');
                }''')
            tabs[0].evaluate(r"""() => {
                input.addEventListener('input',()=>{input.innerText=input.innerText.replace(/[\r\n]/g,'')});
                const btn=document.querySelector('button');
                btn.className='';btn.innerText='';btn.setAttribute('aria-label','Mesaj gönder');
            }""")
            tabs[2].evaluate("""() => {
                const btn=document.querySelector('button');
                btn.removeAttribute('data-testid');btn.id='composer-submit-button';btn.innerText='';
                input.addEventListener('input',()=>{
                    btn.disabled=true;setTimeout(()=>btn.disabled=false,450);
                });
            }""")
            for i in (0,2):
                tabs[i].evaluate("""() => {
                    const first=feed.firstChild;
                    reply=()=>{
                        const node=first.cloneNode(false),code=sent.at(-1).match(/ORK-[a-z0-9-]+/)[0];
                        node.innerHTML='<p class="markdown">Görüş '+(first.tagName==='MODEL-RESPONSE'?0:2)+' tur '+sent.length+'</p><p>Öneri</p><p>'+code+'</p>';
                        if(first.tagName==='DIV'){
                            const opening='BAS-'+code.slice(4);
                            if(!sent.at(-1).includes(opening))throw Error('Missing start marker');
                            node.removeAttribute('data-message-author-role');
                            node.firstChild.removeAttribute('class');
                            node.insertAdjacentHTML('afterbegin','<p>'+opening+'</p>');
                        }
                        feed.append(node,first.cloneNode(false));
                    };
                }""")
            room.locator('#topic').fill('Test konusu')
            assert room.locator('#start').is_disabled()
            room.locator('#agree').check()
            room.locator('#start').click()
            expect(room.locator('#progress')).to_have_text('2 / 3 yanıt', timeout=23000)
            assert counts()==[1,1,1]
            room.get_by_role('button',name='Yanıtı yeniden oku').click()
            assert counts()==[1,1,1]
            room.locator('#pause').click()
            tabs[-1].evaluate('reply()')
            room.wait_for_timeout(2400)
            assert counts()==[1,1,1]
            room.locator('#pause').click()
            expect(room.locator('#phase')).to_have_text('Tamamlandı',timeout=16000)
            assert counts()==[2,2,2]
            for i,t in enumerate(tabs):
                if i!=1:assert 'Tartışma konusu · Test konusu · ' in t.evaluate('sent[0]')
                second=t.evaluate('sent[1]')
                assert 'Sohbete dönün, cevabınızı bekliyoruz.' in second
                assert all((f'Görüş {j} tur 1' in second)==(i!=j) for j in range(3))
                assert second.count('BAS-')==int(i==2)
                assert 'Eski mesaj' not in second
                assert 'Öneri' in second
            print('Extension · real tab queue, consent, pause, late reply, echo prevention and 6 sends passed')
            room.on('dialog',lambda d:d.accept())
            room.locator('#fresh').click()
            tabs[1].locator('.ProseMirror').fill('Özel taslak')
            room.locator('#topic').fill('Test 2')
            room.locator('#agree').check()
            room.locator('#start').click()
            expect(room.locator('.err')).to_have_count(1)
            expect(room.locator('#progress')).to_have_text('2 / 3 yanıt',timeout=12000)
            assert counts()==[3,2,3]
            assert tabs[1].locator('.ProseMirror').inner_text()=='Özel taslak'
            room.locator('#stop').click()
            room.wait_for_timeout(1500)
            assert counts()==[3,2,3]
            print('Extension · draft protection, missing response and stop passed')
            room.locator('#fresh').click()
            tabs[1].locator('.ProseMirror').fill('')
            tabs[0].evaluate('input.setAttribute("aria-disabled","true")')
            room.locator('#options button').first.click()
            room.locator('#topic').fill('Test 3')
            room.locator('#agree').check()
            room.locator('#start').click()
            retry=room.get_by_role('button',name='Kutuyu yeniden dene')
            expect(retry).to_be_visible(timeout=25000)
            assert counts()[0]==3
            tabs[0].evaluate('input.removeAttribute("aria-disabled")')
            retry.click()
            expect(room.locator('#phase')).to_have_text('Tamamlandı',timeout=20000)
            assert counts()==[4,3,4]
            print('Extension · timeout and retry only the unsent provider passed')
        finally:ctx.close()


if __name__=='__main__':
    m=json.loads((EXT/'manifest.json').read_text())
    assert m['permissions']==['scripting'] and len(m['host_permissions'])==3
    with sync_playwright() as pw:
        if '--extension' in sys.argv:
            extension_test(pw, os.getenv('EXTENSION_CHROME'))
        else:
            b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
            try:smoke(b,Path(sys.argv[2]) if '--capture' in sys.argv else None)
            finally:b.close()
