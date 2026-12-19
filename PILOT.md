# T01 · Tek işlem, iki görünüm

19 Aralık 2026 · Tasarım denemesi · Dahili kullanım

Amaç, kullanıcının aynı işlem hakkında çelişkili bilgi görmesini önlemek. Ürün mimarisi veya marka onayı verilmedi. Tek yetenek transfer durumunu görüntüleme. Cüzdan ve QR ödeme iki tüketici. Her ikisi mobil ve masaüstü web yerleşimlerini destekler. Aynı tarayıcı sayfasında ortak durum kullanılır. Cihazlar arası canlı veri aktarımı yoktur.

D01 · Pilot varsayımı. INV-001 gereği yalnız completed sonucu Ödendi görünür. pending için Bekliyor, failed için Başarısız, diğer girdiler için Durum doğrulanamadı gösterilir. Kaynak ve kabul tablosu [04 bölüm 2](docs/04_tek_promptla_x_yapma.md). Uygulama index.html içindeki render işlevinde. Testler bağımsız beklentiler kullanır.

## T01.1 · 19 Aralık 2026

Chromium 149, masaüstü 1366 × 840 ve mobil 390 × 844. İki görünümde dörder durum, toplam 16 kontrol geçti. Her cihazda QR eksikliği, boş kapsam ve bekleme sırasında yanlış başarı mesajı yakalandı. 16 PNG dahili prototip görüntüsüdür.

P01 · GitHub için kullanıcının tarayıcıda oturum açması gerekti. P04 · Birleşik ekran kuralı sınandı, paralel ajan deneyi açık. P06 · Arşiv hazır, bağımsız oturumda ikinci kullanım açık. Diğer hedefler ölçülmedi. Sonraki iş, geçmişi görmeyen bir oturumda bu kayıttan cüzdan ile QR durumlarını bulup aynı örnek işlem için iki cihazlı bir iç tanıtım hazırlamak. Görsel değişirse testleri tekrar çalıştır.
