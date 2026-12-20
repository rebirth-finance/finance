"""Run in a disposable checkout. --capture writes only the two example scenes."""
from pathlib import Path
import os, argparse
parser=argparse.ArgumentParser()
parser.add_argument('--capture',action='store_true')
capture=parser.parse_args().capture
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    for name,width,height in [('mobile',390,844),('desktop',1366,900)]:
        page=browser.new_page(viewport={'width':width,'height':height})
        for group in ('visitor','school'):
            for day in ('2026-12-31','2027-01-01','2027-02-01'):
                page.goto((root/'index.html').as_uri()+f'?group={group}&date={day}')
                cap=5 if group=='school' and day!='2026-12-31' else 3
                out=page.locator('output')
                expect(out).to_have_text(f'Seçkim · 0 / {cap}')
                page.get_by_text('Seçkime ekle',exact=True).click()
                expect(out).to_have_text(f'Seçkim · 1 / {cap}')
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                if capture and day=='2027-01-01' and group=='school':
                    page.screenshot(path=root/(name+'.png'),full_page=True)
                page.get_by_text('Seçkiden çıkar',exact=True).click()
                expect(out).to_have_text(f'Seçkim · 0 / {cap}')
        invalid=['2027-02-30','2027-1-5','20270101','9999','2027-01-01T00:00',
                 '2027-13-01','0000-01-01','2027-02-29','']
        for bad in invalid:
            page.goto((root/'index.html').as_uri()+'?group=school&date='+bad)
            expect(page.locator('button')).to_be_disabled()
            expect(page.locator('output')).to_have_text('Tarih doğrulanamadı')
        for bad in invalid+[None,20270101,False,{}]:
            for group in ['school','visitor']:
                assert page.evaluate('([g,d])=>limit(g,d)', [group,bad]) is None
        for query,cap in [('group=school',3),('date=2027-01-01',3),
                          ('group=School&date=2027-01-01',3),
                          ('group=school&date=2028-02-29',5)]:
            page.goto((root/'index.html').as_uri()+'?'+query)
            expect(page.locator('output')).to_have_text(f'Seçkim · 0 / {cap}')
        assert page.evaluate('limit("school","2026-12-31")')==3
        assert page.evaluate('limit("school","2027-01-01")')==5
        assert page.evaluate('limit("visitor","2027-01-01")')==3
        if capture and name=='mobile':
            page.close()
            continue
        page.goto((root/'catalog.html').as_uri())
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth && [...document.images].length===2 && [...document.images].every(i=>i.naturalWidth>0)')
        assert page.locator('img').evaluate_all('a=>a.map(i=>i.getAttribute("src"))')==['mobile.png','desktop.png']
        print(name, '19 UI cases, 29 direct assertions and catalogue passed')
        page.close()
    browser.close()
