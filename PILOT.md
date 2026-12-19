# T01 · Tek işlem, iki görünüm

19 Aralık 2026 · Tasarım denemesi · Dahili kullanım

Amaç, kullanıcının aynı işlem hakkında çelişkili bilgi görmesini önlemek. Ürün mimarisi veya marka onayı verilmedi. Tek yetenek transfer durumunu görüntüleme. Cüzdan ve QR ödeme iki tüketici. Her ikisi mobil ve masaüstü web yerleşimlerini destekler. Aynı tarayıcı sayfasında ortak durum kullanılır. Cihazlar arası canlı veri aktarımı yoktur.

D01 · Pilot varsayımı. INV-001 gereği yalnız completed sonucu Ödendi görünür. pending için Bekliyor, failed için Başarısız, diğer girdiler için Durum doğrulanamadı gösterilir. Kaynak ve kabul tablosu [04 bölüm 2](docs/04_tek_promptla_x_yapma.md). Uygulama index.html içindeki render işlevinde. Testler bağımsız beklentiler kullanır.

## T01.1 · 19 Aralık 2026

Chromium 149, masaüstü 1366 × 840 ve mobil 390 × 844. İki görünümde dörder durum, toplam 16 kontrol geçti. Her cihazda QR eksikliği, boş kapsam ve bekleme sırasında yanlış başarı mesajı yakalandı. 16 PNG dahili prototip görüntüsüdür.

P01 · GitHub için kullanıcının tarayıcıda oturum açması gerekti. P04 · Birleşik ekran kuralı sınandı, paralel ajan deneyi açık. P06 · Arşiv hazır, bağımsız oturumda ikinci kullanım açık. Diğer hedefler ölçülmedi.

## T01.2 · 19 Aralık 2026 · İki cihazlı iç tanıtım

Geçmişi görmeyen yeni bir oturum yalnız AGENTS.md, README.md, PILOT.md ve docs/03–04 ile işi buldu. Önce T01.1 kontrolleri yeniden çalıştırıldı ve geçti. P06 · Arşivin bağımsız oturumda ikinci kullanımı bu kayıtla gerçekleşti. GitHub erişimi için kullanıcının Claude GitHub uygulamasına rebirth-finance organizasyonunu eklemesi gerekti.

Çıktı [tanitim.html](tanitim.html). Sahne RF-0042-two-device. Kullanıcı telefonda QR ile öder, masaüstünde aynı işlemi cüzdanda görür. Adım 1'de iki ekran Bekliyor, adım 2'de iki ekran Ödendi gösterir. `?adim=pending` veya `?adim=completed` ile adım seçilir. Kompozisyon yalnız asıl ekran görüntülerinden kurulur, yeni arayüz çizmez. Etiketler prototip, yalnız dahili inceleme ve sentetik veri. Cihazlar arası canlı aktarım olmadığı sayfada yazılıdır.

Görseller artık kalıcı kimlik taşır. VIS-001–016 asıllar, VIS-017 ve VIS-018 iki cihazlı kompozisyonlardır. Kompozisyon kayıtları `sources` alanında asılların kimliğini tutar. Dosyalar visuals/multi-device/transfer/RF-0042 altında.

Doğrulama Chrome for Testing 158, tanıtım görünümü 1400 × 900. 16 durum ve 6 negatif kontrole ek olarak tanıtımda 2 adım ve 4 negatif kontrol geçti. Her adımda kaynağın cihazı, yüzeyi, durumu ve örnek kaydı, görselin yüklenmesi, etiketler ve yerleşim çakışması denetlenir. Yanlış durumdaki görsel, yanlış kimlik, eksik prototip etiketi ve eksik canlı aktarım notu hata üretir. İlk görüntüde mobil açıklama adım kartlarına biniyordu. Bu düzeltildi ve çakışma kontrolü eklendi. Tarayıcı sürümü değiştiği için 16 asıl görüntü de yenilendi.

Açık işler. P04 · Paralel ajan deneyi hâlâ açık. Tanıtım dahili kullanım içindir, harici yayın için marka ve kullanım izni gerekir. Tablet yerleşimi doğrulanmadı, bu yüzden tablet görseli üretilmedi. Sonraki iş için ürün sahibinin bir hedef seçmesi gerekir. Seçenekler paralel ajan deneyi (P04) veya docs/_template ile taşınabilirlik deneyi. Görsel değişirse testleri tekrar çalıştır.
