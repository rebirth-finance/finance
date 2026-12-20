# T01 · Tek işlem, iki görünüm

19 Aralık 2026 · Tasarım denemesi · Dahili kullanım

## P04 · Birleşik doğrulama · 20 Aralık 2026

**Teknik kabul geçti.** Ortak taban cbb5294, A 96137c0, B d8e9633. İki dalın PILOT.md değişiklikleri üç yönlü birleştirmede çakışmadı. İki uygulama dosyasında uyarlama gerekmedi. Deney bağımsız dalların ortak sözleşmeye uyumunu gösterir. Oturumların zaman bakımından çakıştığı ölçülmedi.

Chromium 149.0.7827.0 üzerinde çalıştırılan kontroller

- `python tests/check.py` geçti. 18 VIS kimliği, prototipte 16 durum, tanıtımda 5 genişlik, kimlikler için 5, prototip için 6 ve tanıtım için 12 negatif kontrol.
- `python tests/ozet.py` geçti. İki genişlikte toplam 28 geçerli ve 34 geçersiz bağlantı, 28 negatif kontrol. Yeniden üretilen iki JSON dizini kayıtlı sürümlerle aynı. 16 geçerli SUM kaynağının cihaz, görünüm ve durum eşleşmeleri doğru. İki geçersiz örnek kaynaksız.
- `python tests/p04.py --combined` geçti. 390 ve 1366 px, cüzdan ve QR, dört durum, 16/16 gerçek bağlantı geçişi. İzole kopyada ozet.html içindeki pending metni Ödendi yapıldığında #status kontrolü Bekliyor beklerken Ödendi görüp testi durdurdu. Bu bozulma teslimde yok.

Yalnız dahili simülasyon. Özet bağlantısı durumu taşır, işlem doğrulamaz. URL değiştirilerek Ödendi gösterilebilir. Gerçek ödeme veya harici kullanım için kabul verilmedi.

Sonraki öneri P08 kapsamında docs/_template ile finans dışı bir örnekte devir deneyi. Aşağıdaki açık işler ilgili sürümlerin tarihsel kayıtlarıdır. P04 birleşik doğrulaması tamamlandı.

## P04 · A dalı · 19 Aralık 2026

PR #1 düzeltmeleri cbb5294 üzerinde Chromium 149 ile bağımsız doğrulandı. Beş genişlikte geçişler, uyarı, negatif kontroller ve önceki 18 kimliğin dosya ve kaynak eşleşmeleri geçti.

A dalı p04/aktarim, B dalı p04/ozet. Ortak başlangıç cbb5294. Sözleşme B dalındaki P04.md kaydında. A sürümü b3a73c3 için `python tests/p04.py` 390 ve 1366 px'te 16/16 geçti. `python tests/check.py` geçti. Normal görünüm değişmez. Pilot bağlantısı yalnız `index.html?p04=1` ile görünür. Hedef ozet.html B dalında hazırlanacak. Tek başına A dalı uçtan uca çalışmaz.

İki dalın birleşik kopyasında `python tests/check.py`, `python tests/ozet.py` ve `python tests/p04.py --combined` çalıştır. Farklı bir durum gösteren özetin birleşik testi düşürdüğünü izole kopyada doğrula. Sonuç ve kullanılan iki sürümü kaydet. Henüz birleşik kabul yok.

## T01 · Başlangıç

Amaç, kullanıcının aynı işlem hakkında çelişkili bilgi görmesini önlemek. Ürün mimarisi veya marka onayı verilmedi. Tek yetenek transfer durumunu görüntüleme. Cüzdan ve QR ödeme iki tüketici. Her ikisi mobil ve masaüstü web yerleşimlerini destekler. Aynı tarayıcı sayfasında ortak durum kullanılır. Cihazlar arası canlı veri aktarımı yoktur.

D01 · Pilot varsayımı. INV-001 gereği yalnız completed sonucu Ödendi görünür. pending için Bekliyor, failed için Başarısız, diğer girdiler için Durum doğrulanamadı gösterilir. Kaynak ve kabul tablosu [04 bölüm 2](../../docs/04_tek_promptla_x_yapma.md). Uygulama index.html içindeki render işlevinde. Testler bağımsız beklentiler kullanır.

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

## P04 B · 20 Aralık 2026 · İşlem özeti

Görev [P04.md](P04.md), dal `p04/ozet`, başlangıç `cbb5294`. A dalı (`p04/aktarim`) içeri alınmadı ve okunmadı. Birleşik doğrulama A'da.

Çıktı [ozet.html](ozet.html). Sayfa çevrimdışı açılır ve yalnız sentetik RF-0042'yi gösterir. Prototip, Sentetik veri ve Para hareketi yok ibareleri görünür. Sayfada durumun bağlantıdan okunduğu ve ödeme kanıtı olmadığı yazılıdır. Dekont ya da makbuz dili kullanılmaz.

Sözleşme `ozet.html?id=RF-0042&state=<durum>&view=wallet|qr`. Uygulanan kurallar:

- `id`, `state` ve `view` tam bir kez ve boş olmayan değerle gelmeli. Yoksa bağlantı geçersizdir. Aynı değerin tekrarı da geçersizdir.
- `id` tam olarak `RF-0042` olmalı. Büyük-küçük harf farkı ya da boşluk geçersiz sayılır.
- `view` yalnız `wallet` veya `qr` olabilir.
- `#source` geçerli bağlantıda tam olarak Cüzdan veya QR ödeme yazar. `#record` her durumda RF-0042 yazar.
- `#status` yalnız şu metinlerden birini yazar: Bekliyor, Ödendi, Başarısız, Durum doğrulanamadı. Bilinmeyen `state` değerleri bağlantıyı geçersiz kılmaz, Durum doğrulanamadı gösterir. `Completed`, `__proto__` ve `constructor` da bunlara dahil.
- Başarı işareti yalnız geçerli bağlantıda `state=completed` iken görünür.
- Geçersiz bağlantıda bağlantıdan hiçbir değer kullanılmaz. Kaynak "Kaynak doğrulanamadı" olur, tutar ve ayrıntılar gizlenir, durum Durum doğrulanamadı olur ve sorun nedeni yazılır.
- Sözleşme dışı ek alanlar yok sayılır.

Test `python tests/ozet.py`, Chrome for Testing 158.0.8127.107, 390 × 844 ve 1366 × 840 görünümlerde. Tutar, alıcı, zaman, kayıt ve kaynak adı her çalışmada index.html'den okunup özetle karşılaştırılır. Beklenen metinler testte bağımsız tutulur. Sonuçlar:

- Her cihazda 14 geçerli bağlantı geçti (2 görünüm × 7 durum).
- Her cihazda 17 geçersiz bağlantı geçti. Bunlar sorgusuz bağlantı, eksik, tekrarlı, çelişkili ve boş alanlar, farklı, küçük harfli ve boşluklu kimlik ve geçersiz view. Hiçbiri başarı göstermedi.
- Her cihazda 14 negatif kontrol geçti, toplam 28. Bunlar beklemede görünen başarı işareti, kısaltılmış kaynak, değişmiş tutar ve zaman, simgeli durum metni, silinmiş, gizlenmiş ve değişmiş ibareler, dekont metni, geçersiz bağlantıda Ödendi, geçersiz bağlantıda görünen ayrıntılar ve yatay taşma. Ayrıştırıcı tekrarlı alanları veya kimliği yok sayacak biçimde gevşetilirse test düşer.
- Test iki kez çalıştırıldı, özet kimlikleri değişmedi.
- `python tests/check.py` yeniden geçti. İzlenen hiçbir dosya ve hiçbir VIS kaydı değişmedi.

Görseller visuals/mobile/summary ve visuals/desktop/summary altında. Her cihazda 2 görünüm × 4 durum ve bir geçersiz kimlik örneği var, toplam 18. Kimlikler SUM-001–018, kayıt [visuals/summary.json](visuals/summary.json). Her özet görseli `sources` alanında doğrulandığı prototip ekranının VIS kimliğini tutar. Geçersiz örneklerin kaynağı yoktur. visuals/ids.json ve visuals/index.json değişmedi.

Sınırlar. URL girdisi ödeme kanıtı değildir. Sayfa gerçek işlem sorgulamaz, cihazlar ve sayfalar arasında durum aktarımı yoktur. Durum hiçbir doğrulama yapılmadan bağlantıdan okunur. Bu yüzden geçerli bir bağlantıyla `state=completed` yazan herkes Ödendi görür. Yalnız prototip ve dahili inceleme içindir. Tablet ve 390 ile 1366 dışındaki genişlikler sınanmadı. index.html'den gelen bağlantı ve birleşik ekran A dalında doğrulanacak.

Açık işler. A dalının birleşik doğrulaması. P04 deney sonucunun, yani iki bağımsız dalın çakışmadan birleşip birleşmediğinin kaydı. Ürün sahibi kararı beklenmedi, teknik yorumlar yukarıdadır.
