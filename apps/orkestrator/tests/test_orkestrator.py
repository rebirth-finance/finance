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


def smoke(browser, capture):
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
            expect(room.locator('#progress')).to_have_text('3 / 3 hazır')
            room.locator('#topic').fill('Test konusu')
            assert room.locator('#start').is_disabled()
            room.locator('#agree').check()
            room.locator('#start').click()
            expect(room.locator('#progress')).to_have_text('2 / 3 yanıt', timeout=13000)
            assert counts()==[1,1,1]
            room.locator('#pause').click()
            tabs[-1].evaluate('reply()')
            room.wait_for_timeout(2400)
            assert counts()==[1,1,1]
            room.locator('#pause').click()
            expect(room.locator('#phase')).to_have_text('Tamamlandı',timeout=16000)
            assert counts()==[2,2,2]
            for i,t in enumerate(tabs):
                second=t.evaluate('sent[1]')
                assert 'Sohbete dönün, cevabınızı bekliyoruz.' in second
                assert all((f'Görüş {j} tur 1' in second)==(i!=j) for j in range(3))
                assert 'Eski mesaj' not in second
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
