"""python tests/p04.py [--combined]"""
import argparse
import os
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl
from playwright.sync_api import sync_playwright, expect

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--combined', action='store_true')
combined = parser.parse_args().combined
if combined and not (root / 'ozet.html').is_file():
    raise SystemExit('B dalındaki ozet.html gerekli. Birleşik kontrol çalışmadı.')

def verify(url, view, state):
    parts = urlsplit(url)
    assert parts.path.endswith('/ozet.html') and not parts.fragment
    assert sorted(parse_qsl(parts.query, keep_blank_values=True)) == [
        ('id', 'RF-0042'), ('state', state), ('view', view)]

states = [('pending','Bekliyor'), ('completed','Ödendi'),
          ('failed','Başarısız'), ('other','Durum doğrulanamadı')]
with sync_playwright() as engine:
    browser = engine.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    for width in (390, 1366):
        page = browser.new_page(viewport={'width': width, 'height': 844})
        uri = (root / 'index.html').as_uri()
        page.goto(uri)
        link = page.locator('#summary')
        expect(link).to_be_hidden()
        page.goto(uri + '?p04=1')
        expect(link).to_be_visible()
        verify(link.evaluate('a=>a.href'), 'wallet', 'pending')
        for key, text in states:
            for view, source in [('wallet','Cüzdan'), ('qr','QR ödeme')]:
                if combined:
                    page.goto(uri + '?p04=1')
                page.locator(f'[data-code="{key}"]').click()
                page.locator(f'[data-view="{view}"]').click()
                expect(page.locator('output')).to_contain_text(text)
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                state = 'unknown' if key == 'other' else key
                url = link.evaluate('a=>a.href')
                assert url.split('?')[0] == (root/'ozet.html').as_uri()
                verify(url, view, state)
                if combined:
                    link.click()
                    expect(page).to_have_url(url)
                    for selector, value in [('#source',source),('#record','RF-0042'),('#status',text)]:
                        node = page.locator(selector)
                        expect(node).to_be_visible()
                        expect(node).to_have_text(value)
                    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.close()
        print(width, '8/8', 'birleşik' if combined else 'aktarım')
    browser.close()
