"""Run in a disposable checkout. --capture writes only the two example scenes."""
from pathlib import Path
import os, sys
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
                if '--capture' in sys.argv and day=='2027-01-01' and group=='school':
                    page.screenshot(path=root/(name+'.png'),full_page=True)
                page.get_by_text('Seçkiden çıkar',exact=True).click()
                expect(out).to_have_text(f'Seçkim · 0 / {cap}')
        page.goto((root/'index.html').as_uri()+'?group=school&date=2027-02-30')
        expect(page.locator('button')).to_be_disabled()
        expect(page.locator('output')).to_have_text('Tarih doğrulanamadı')
        if '--capture' in sys.argv and name=='mobile':
            page.close()
            continue
        page.goto((root/'catalog.html').as_uri())
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth && [...document.images].length===2 && [...document.images].every(i=>i.naturalWidth>0)')
        assert page.locator('img').evaluate_all('a=>a.map(i=>i.getAttribute("src"))')==['mobile.png','desktop.png']
        print(name, '6 cases, invalid day and catalogue passed')
        page.close()
    browser.close()
