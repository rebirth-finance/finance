# T01 · Tek işlem, iki görünüm

19 Aralık 2026 · Tasarım denemesi · Dahili kullanım

## P04 · A dalı · 19 Aralık 2026

PR #1 düzeltmeleri cbb5294 üzerinde Chromium 149 ile bağımsız doğrulandı. Beş genişlikte geçişler, uyarı, negatif kontroller ve önceki 18 kimliğin dosya ve kaynak eşleşmeleri geçti.

A dalı p04/aktarim, B dalı p04/ozet. Ortak başlangıç cbb5294. Sözleşme B dalındaki P04.md kaydında. A sürümü b3a73c3 için `python tests/p04.py` 390 ve 1366 px'te 16/16 geçti. `python tests/check.py` geçti. Normal görünüm değişmez. Pilot bağlantısı yalnız `index.html?p04=1` ile görünür. Hedef ozet.html B dalında hazırlanacak. Tek başına A dalı uçtan uca çalışmaz.

İki dalın birleşik kopyasında `python tests/check.py`, `python tests/ozet.py` ve `python tests/p04.py --combined` çalıştır. Farklı bir durum gösteren özetin birleşik testi düşürdüğünü izole kopyada doğrula. Sonuç ve kullanılan iki sürümü kaydet. Henüz birleşik kabul yok.

## T01 · Başlangıç

Amaç, kullanıcının aynı işlem hakkında çelişkili bilgi görmesini önlemek. Ürün mimarisi veya marka onayı verilmedi. Tek yetenek transfer durumunu görüntüleme. Cüzdan ve QR ödeme iki tüketici. Her ikisi mobil ve masaüstü web yerleşimlerini destekler. Aynı tarayıcı sayfasında ortak durum kullanılır. Cihazlar arası canlı veri aktarımı yoktur.

D01 · Pilot varsayımı. INV-001 gereği yalnız completed sonucu Ödendi görünür. pending için Bekliyor, failed için Başarısız, diğer girdiler için Durum doğrulanamadı gösterilir. Kaynak ve kabul tablosu [04 bölüm 2](docs/04_tek_promptla_x_yapma.md). Uygulama index.html içindeki render işlevinde. Testler bağımsız beklentiler kullanır.

## T01.1 · 19 Aralık 2026

Chromium 149, masaüstü 1366 × 840 ve mobil 390 × 844. İki görünümde dörder durum, toplam 16 kontrol geçti. Her cihazda QR eksikliği, boş kapsam ve bekleme sırasında yanlış başarı mesajı yakalandı. 16 PNG dahili prototip görüntüsüdür.

P01 · GitHub için kullanıcının tarayıcıda oturum açması gerekti. P04 · Birleşik ekran kuralı sınandı, paralel ajan deneyi açık. P06 · Arşiv hazır, bağımsız oturumda ikinci kullanım açık. Diğer hedefler ölçülmedi.

## T01.2 · 19 Aralık 2026 · İki cihazlı iç tanıtım

Geçmişi görmeyen yeni bir oturum yalnız AGENTS.md, README.md, PILOT.md ve docs/03–04 ile işi buldu. Önce T01.1 kontrolleri yeniden çalıştırıldı ve geçti. P06 · Arşivin bağımsız oturumda ikinci kullanımı bu kayıtla gerçekleşti. GitHub erişimi için kullanıcının Claude GitHub uygulamasına rebirth-finance organizasyonunu eklemesi gerekti.

Çıktı [tanitim.html](tanitim.html). Sahne RF-0042-two-device. Kullanıcı telefonda QR ile öder, masaüstünde aynı işlemi cüzdanda görür. Adım 1'de iki ekran Bekliyor, adım 2'de iki ekran Ödendi gösterir. `?adim=pending` veya `?adim=completed` ile adım seçilir. Kompozisyon yalnız asıl ekran görüntülerinden kurulur, yeni arayüz çizmez. Etiketler prototip, yalnız dahili inceleme ve sentetik veri. Cihazlar arası canlı aktarım olmadığı sayfada yazılıdır.

Görseller artık kalıcı kimlik taşır, kayıt yöntemi T01.2.1'de. VIS-001–016 asıllar, VIS-017 ve VIS-018 iki cihazlı kompozisyonlardır. Kompozisyon kayıtları `sources` alanında asılların kimliğini tutar. Dosyalar visuals/multi-device/transfer/RF-0042 altında.

İlk doğrulama `06e323e` sürümünde, Chrome for Testing 158, tanıtım görünümü 1400 × 900. Kapsamı T01.2.1'de genişletildi. 16 durum ve 6 negatif kontrole ek olarak tanıtımda 2 adım ve 4 negatif kontrol geçti. Her adımda kaynağın cihazı, yüzeyi, durumu ve örnek kaydı, görselin yüklenmesi, etiketler ve yerleşim çakışması denetlenir. Yanlış durumdaki görsel, yanlış kimlik, eksik prototip etiketi ve eksik canlı aktarım notu hata üretir. İlk görüntüde mobil açıklama adım kartlarına biniyordu. Bu düzeltildi ve çakışma kontrolü eklendi. Tarayıcı sürümü değiştiği için 16 asıl görüntü de yenilendi.

### T01.2.1 · İnceleme düzeltmeleri

PR #1'deki bağımsız inceleme `06e323e` sürümünde üç eksik buldu. Üçü aynı dalda düzeltildi.

1. Dar ekranda taşma. Tanıtım sabit konum yerine akışkan yerleşim kullanıyor. 900 px altında cihazlar ve adım kartları alt alta dizilir. Görsele dokununca asıl boyutu açılır. Her iki adım 1400, 1366, 1280, 1024 ve 390 px genişlikte sınanır. Yatay kaydırma, kesik öğe, kırpılmış görsel, blok çakışması ve `overflow: hidden` ile bastırma hata verir.
2. Görsel kimlikleri. Kimlikler artık [visuals/ids.json](visuals/ids.json) kaydından gelir. Kayıt, örnek kayıt, cihaz, yüzey ve durumdan oluşan anahtarı kalıcı kimliğe bağlar. Yeni görsel en büyük kimliğin bir sonrasını alır, eski kimlik yeniden kullanılmaz. VIS-001–018 eşleşmeleri ve `sources` bağlantıları korundu. Öz test, üretim sırası ters çevrildiğinde ve araya yeni bir görsel girdiğinde kimliklerin ve kaynak bağlantılarının değişmediğini doğrular. Yinelenen kimlik, yinelenen anahtar, geçersiz biçim, yinelenen varlık kimliği ve eksik kaynak testi düşürür.
3. Etkileşim ve uyarı. Sayfa bir kez açılır, gerçek düğmelerle Bekliyor → Ödendi → Bekliyor geçişi yapılır. Her adımda iki cihazın görseli, bağlantısı, alt metni, görünen açıklaması, seçili düğme ve aktif kart birlikte denetlenir. "Sentetik veri · Para hareketi yok" uyarısının görünürlüğü ve metni doğrulanır.

Doğrulama Chrome for Testing 158.0.8127.107. `python tests/check.py` üç kez art arda geçti. Kimlik öz testleri 5 negatif kontrolle geçti. Prototipte 16 durum ve 6 negatif kontrol geçti. Tanıtımda 5 genişlikte üçer adım geçti. Tanıtım negatif kontrolleri 12. Bunlar işlevsiz düğmeler, "Senaryo" ile değişmiş, silinmiş ve gizlenmiş uyarı, eksik prototip etiketi, eksik canlı aktarım notu, yanlış görsel, yanlış kimlik, yanlış aktif kart, 390 px taşma, gizlenmiş taşma ve 1024 px çakışma. Tanıtım görselleri VIS-017 ve VIS-018 yeni yerleşimle yenilendi.

Açık işler. PR bağımsız doğrulama için açık. Sonraki deney P04 paralel çalışma. Tanıtım dahili kullanım içindir, harici yayın için marka ve kullanım izni gerekir. Tablet yerleşimi doğrulanmadı, bu yüzden tablet görseli üretilmedi. 390 px'te masaüstü ekran görüntüsünün yazıları küçük kalır, okumak için asıl görsel açılmalı. Görsel değişirse testleri tekrar çalıştır.
