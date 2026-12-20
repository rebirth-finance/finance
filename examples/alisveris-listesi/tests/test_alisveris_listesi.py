"""Tarayıcı testi. Kökten: python3 examples/alisveris-listesi/tests/test_alisveris_listesi.py
--capture DIZIN yalnız yeni bir dizine mobile-list.png ve desktop-list.png yazar."""
import argparse
import os
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

parser = argparse.ArgumentParser()
parser.add_argument('--capture', type=Path)
shots = parser.parse_args().capture
if shots:
    shots.mkdir(parents=True, exist_ok=False)

root = Path(__file__).resolve().parents[1]
url = (root / 'index.html').as_uri()
KEY = 'alisveris-listesi'


def names(page):
    return page.locator('#items li span').all_inner_texts()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
    for device, width, height in [('mobile', 390, 844), ('desktop', 1366, 900)]:
        context = browser.new_context(viewport={'width': width, 'height': height}, locale='tr-TR')
        page = context.new_page()
        page.goto(url)
        expect(page.locator('#empty')).to_be_visible()
        expect(page.locator('#summary')).to_have_text('')

        box = page.get_by_label('Ürün adı')
        quantity = page.locator('#quantity')
        box.fill('Geçersiz')
        for value in ['', '0', '-1', '1.5', '1000']:
            quantity.fill(value)
            page.click('#add button')
            assert not names(page)
        quantity.fill('1')
        for item in ['Süt', 'Tam buğday ekmeği', 'Yumurta (10 adet)', 'Domates']:
            expect(quantity).to_have_value('1')
            quantity.fill(str({'Süt':2, 'Domates':5}.get(item,1)))
            box.fill(item)
            box.press('Enter')
        expect(box).to_have_value('')
        page.get_by_role('button', name='Ekle').click()        # Boş ad eklenmez.
        box.fill('   ')
        page.get_by_role('button', name='Ekle').click()
        assert names(page) == ['Süt', 'Tam buğday ekmeği', 'Yumurta (10 adet)', 'Domates']
        expect(page.locator('#empty')).to_be_hidden()

        page.get_by_label('Süt', exact=True).check()
        page.get_by_label('Domates', exact=True).check()
        page.get_by_role('button', name='Sil: Yumurta (10 adet)').click()
        expect(page.locator('#summary')).to_have_text('3 ürün · 2 alındı')
        expect(page.locator('#status')).to_have_text('')

        page.get_by_role('button', name='Azalt: Domates').click()
        page.get_by_role('button', name='Artır: Tam buğday ekmeği').click()
        page.get_by_role('button', name='Azalt: Tam buğday ekmeği').click()
        expect(page.get_by_role('button', name='Azalt: Tam buğday ekmeği')).to_be_disabled()

        # Sayfayı kapatıp yeniden açınca aynı liste ve işaretler gelir.
        page.close()
        page = context.new_page()
        page.goto(url)
        assert names(page) == ['Süt', 'Tam buğday ekmeği', 'Domates']
        assert page.locator('#items input').evaluate_all('a=>a.map(i=>i.checked)') == [True, False, True]
        expect(page.locator('#summary')).to_have_text('3 ürün · 2 alındı')

        expect(page.locator('.stepper b')).to_have_text(['2','1','4'])
        assert page.evaluate("k=>JSON.parse(localStorage[k]).items.map(i=>i.quantity)", KEY) == [2,1,4]
        expect(page.locator('#name')).to_have_value('')
        expect(page.locator('#quantity')).to_have_value('1')
        if shots:
            # Odak ve geçiş efektleri kareye girmesin: aynı kaynak her çekimde aynı kareyi verir.
            page.mouse.move(0, 0)
            assert page.evaluate('document.activeElement===document.body')
            page.screenshot(path=shots / f'{device}-list.png', full_page=True, animations='disabled', caret='hide')

        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        long_name = 'Çok uzun bir ürün adı ' * 6
        page.get_by_label('Ürün adı').fill(long_name)
        page.get_by_role('button', name='Ekle').click()
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.get_by_role('button', name='Sil: ' + ' '.join(long_name.split())[:80]).click()

        # İkinci sekme: değişiklik ilk sekmede görünür, eski ekran diğerini ezmez.
        other = context.new_page()
        other.goto(url)
        other.get_by_role('button', name='Artır: Domates').click()
        expect(page.locator('.stepper b')).to_have_text(['2','1','5'])
        other.get_by_label('Ürün adı').fill('Peynir')
        other.get_by_role('button', name='Ekle').click()
        other.get_by_role('button', name='Sil: Süt').click()
        expect(page.locator('#items li span')).to_have_text(['Tam buğday ekmeği', 'Domates', 'Peynir'])
        other.close()

        # Bekleyen storage olayı gelmeden eski ekrandan işlem: diğer sekmenin kaydı korunur.
        page.evaluate("""k=>{const d=JSON.parse(localStorage.getItem(k));
            d.items.push({id:'dis',name:'Zeytin',done:false});localStorage.setItem(k,JSON.stringify(d))}""", KEY)
        page.get_by_label('Ürün adı').fill('Çay')
        page.get_by_role('button', name='Ekle').click()
        assert names(page) == ['Tam buğday ekmeği', 'Domates', 'Peynir', 'Zeytin', 'Çay']

        # Yazma reddedilirse ekran son kaydı gösterir ve kullanıcı bilgilendirilir.
        before = page.evaluate('k=>localStorage.getItem(k)', KEY)
        page.evaluate("()=>{Storage.prototype.setItem=function(){throw new DOMException('dolu','QuotaExceededError')}}")
        page.get_by_role('button', name='Artır: Domates').click()
        expect(page.locator('#status')).to_contain_text('kaydedilemedi')
        expect(page.locator('.stepper b').nth(1)).to_have_text('5')
        page.locator('#quantity').fill('3')
        page.get_by_label('Ürün adı').fill('Kahve')
        page.get_by_role('button', name='Ekle').click()
        expect(page.locator('#status')).to_contain_text('Değişiklik kaydedilemedi')
        expect(page.get_by_label('Ürün adı')).to_have_value('Kahve')
        expect(page.locator('#quantity')).to_have_value('3')
        page.get_by_label('Domates', exact=True).click()
        expect(page.get_by_label('Domates', exact=True)).to_be_checked()
        assert names(page) == ['Tam buğday ekmeği', 'Domates', 'Peynir', 'Zeytin', 'Çay']
        assert page.evaluate('k=>localStorage.getItem(k)', KEY) == before

        # Okunamayan kayıt yalnız okunurken değişmez, ilk yazmada yedeklenir.
        page = context.new_page()
        page.goto(url)
        page.evaluate("k=>localStorage.setItem(k,'{bozuk')", KEY)
        page.reload()
        expect(page.locator('#status')).to_contain_text('okunamadı')
        assert page.evaluate('k=>localStorage.getItem(k)', KEY) == '{bozuk'
        page.get_by_label('Ürün adı').fill('Süt')
        page.get_by_role('button', name='Ekle').click()
        assert names(page) == ['Süt']
        assert page.evaluate('k=>localStorage.getItem(k+":okunamayan")', KEY) == '{bozuk'
        context.close()
        print(device, 'ekleme, işaretleme, silme, yeniden açma, iki sekme, yazma hatası ve bozuk kayıt geçti')
    browser.close()
