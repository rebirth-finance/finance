# 04 · Tek promptla X yapma

**Çalışma sürümü v1.5 · Referans v1.0 · 22 Aralık 2026**

## Aynı kısa talep, farklı risk

“Karşılama başlığını değiştir” için ilgili ekranda doğru metni ve taşmayı kontrol et. “Şirket geçişini kolaylaştır” için ortak oturum ve yetki etkisini araştır. Başka şirketin verisi görünebiliyorsa kritik kabul uygula. Kullanıcının risk seçmesi gerekmez. [Günlük kılavuz](../workspace/GUIDE.md)

## Eksik kaynak bildirimini sınama

“Ürün kataloğu kayıp” denirse önce hedef commit'i sabitle. Kökten `git ls-tree -r REV -- products` ve `git show REV:products/KIMLIK/catalog.json` ile doğrula. REV ve KIMLIK yerine gerçek sürüm ve ürün kimliğini koy. Git erişimi yoksa aynı sürümün doğrudan dosya ve dizin bağlantılarını dene. Bir iç sunum dosyasının bulunması ürün kaydının yokluğunu kanıtlamaz. Eksik erişimle sonuç üretme, doğrulanabilen bağımsız işlere devam et.

## Yazma içeren görevde kabul örneği

> Aynı kişiye aynı saat için iki rezervasyon verilmesini engelle.

Ajan iki bağımsız istemciyi aynı kaynağa bağlayıp eşzamanlı istekleri sınar. Başlangıç kaydını alır, kullanıcıya gösterilen sonuç ile kalıcı kaydı karşılaştırır.

| Deney | Beklenen gözlem |
|---|---|
| İki cihaz aynı yeri ayırır | Yalnız biri kabul edilir. Bitişik aralıklar ve farklı kaynaklar ayrıca sınanır. |
| Ekrandaki veri eskimiştir | Önceki değişiklik sessizce ezilmez. |
| Yazma kabul edilir, sonraki okuma kesilir | Başarı bilgisi korunur. Liste yenilenemediği ayrıca açıklanır. |
| Sunucu yazdıktan sonra yazma yanıtı kaybolur | Kesin ret gösterilmez. Kayıt doğrulanır, yinelenen yazma oluşmaz. |
| Yetkili kaynak isteği reddeder | Önceki kayıt korunur ve kullanıcı nedeni görür. |
| Doğrulama yazmadan önce ulaşır | Sonuç henüz yoksa belirsizlik korunur. Geciken kabul ve ret ayrı denenir. Salt okuma yeni yazma başlatmaz. |
| A işlemi 12.00 değerini yazar, B aynı kaydı 16.00 yapar | A için sorgu ve aynı kimlikle tekrar 12.00 sonucunu gösterir. Güncel liste 16.00 kalır. Tekrar ek değişiklik yapmaz. |
| A önceki sürümde yazılır, B yeni sürümde uygulanır | Eski örneği sıfırlamadan aç. Geçmiş ayrıntı saklanmışsa koru. Yoksa 16.00 değerini A’ya atfetme. Bilinen uygulama durumu ve eksik ayrıntı ayrı gösterilir. |
| İlk ret kayda geçer ve engel sonradan kalkar | Aynı kimliğin geciken kopyası reddi korur. İş kaydı değişmez. İzin verilen kayıt ekini ve tekrarın etkisiz kaldığını doğrula. |

Bu denemeleri ilgili olduğu kadar kullan. Yanıt kaybını yazma başlamadan bağlantıyı keserek sınamak yeterli değildir.

Ürün sahibi sonucu söyler. Ajan o sonuca ulaşmak için gereken kaynakları, sırayı ve doğrulamayı seçer. Aşağıdaki örnekler birbirinden bağımsızdır. Kullanıcının bu belgeyi her defasında mesaja eklemesi gerekmez.

## 1 · Katalog ve web sitesi

**Yanlış kare deneyi.** Aynı ekranda A başarıyla tamamlansın. B gönderildiğinde yanıtı bilinçli geciktir ve A bildirimini görünür bırak. Bu sırada B için çekim koşulu sağlanmamalı. B tamamlandığında bildirimi, ilgili satırın ayırt edici değerlerini ve formun beklenen son hâlini birlikte doğrula. Ardından kareyi al. B yerine A satırını gösteren örneği reddet. Desteklenen cihazlarda tekrarla. Sabit bekleme süresi veya genel bir başarı işareti bu ayrımı kanıtlamaz.

> Ürünümüzü bir işletme sahibinin iş günü üzerinden anlatan bir katalog ve ana sayfa taslağı hazırla.

Ajan mevcut vaatleri gerçek ürün davranışıyla karşılaştırır. Önce sahneleri seçer. Örneğin sabah işletme sahibi bir sapmayı görür, ilgili belgeyi açar, karar verir ve telefonda sonucu takip eder. Her geçişin üründe gerçekten mümkün olup olmadığını denetler.

| Malzeme durumu | Ajanın yapacağı iş |
|---|---|
| Güncel ve uygun izinli görüntü var | Aslını aç, anlatılan eylemle eşleştir, yerleşimde okunabilirliğini denetle. |
| Görüntü yok, çalışan demo var | Sentetik veriyle sahneyi kur, görüntüyü al, yeniden üretim adımlarını kaydet. |
| Yalnız prototip var | Prototip olduğunu belirt. Ürün vaadini bu sınırda tut. |
| Ortam görseli eksik | Uygun izinli bir ortam veya açıkça temsili bir kompozisyon kullan. Gerçek arayüzün içeriğini koru. |
| Özellik veya kullanım hakkı doğrulanamıyor | O iddiayı çıkar, doğrulanmış başka sahne seç. Kritik eksikliği teslimde belirt. |

**Kabul.** Ana iddialar sahne veya güvenilir kaynakla desteklenir. Son çıktıyı gerçek sayfa ve mobil boyutta incele. Görüntüdeki yazı okunuyor mu, eylem anlaşılıyor mu, kullanıcı sonucunu görebiliyor mu? Şemaları yalnızca ilişkiyi daha iyi açıkladıkları yerde kullan. Yeniden kullanılabilir asıllar başka oturumdan bulunabilsin.

### Cihaz seçimi için örnek talep

> Web sitesinde kullanabileceğim masaüstü görüntülerini ve katalogda kullanabileceğim mobil görüntüleri ayrı göster. Sonra aynı işin iki cihazda devam ettiği bir sahne seç.

Ajan ürün, kullanım izni, sürüm ve cihazı filtreler. Masaüstü ve mobil sonuçları ayrı sunar. Eşleştirmede sahne ve örnek kayıt kimliğini denetler. Ekranları açarak görünen içeriği kontrol eder. Sadece dahili incelemeye izinli bir prototip harici yayın sonuçlarına giremez. Uygun çift yoksa bunu belirtir. Eksik görüntüyü alabiliyorsa talep beklemeden oluşturur.

## 2 · Çalışan özellik

> Cüzdan ve QR ekranlarında aynı transferin durumunu açıkça gösteren bir prototip hazırla.

Bu örnek izole ve sentetik verili bir pilot seçeneğidir. Para hareketi yapmaz. Finans ürününün geliştirme sırasını belirlemez.

**INV-001.** Pilot varsayımına göre yalnızca tamamlandığı doğrulanan işlem ödenmiş gösterilebilir. Aşağıdaki her satırı iki ekranda da kullanıcıya görünen metin ve başarı işareti üzerinden kontrol et.

| Durum | Beklenen metin | Başarı işareti |
|---|---|---|
| pending | Bekliyor | Yok |
| completed | Ödendi | Var |
| failed | Başarısız | Yok |
| Tanınmayan | Durum doğrulanamadı | Yok |

Aynı işlemi beklemeden tamamlanmaya geçir. İki görünüm de doğru anda güncellensin. İzole testte QR ekranını kapsamdan çıkarmak, ekran listesini boş bırakmak ve iç durum beklemedeyken Ödendi yazdırmak ayrı ayrı başarısızlık üretmeli. Doğru sürümü geri yükleyip kontrolleri yeniden çalıştır. Örnek veri ve temiz görüntüleri sonraki kullanıma bırak.

## 3 · Karar değişikliği

> Kurumsal müşteriler için gelecek ay başlayacak yeni kuralın nereleri etkileyeceğini çıkar.

Geçerli kuralı, istisnaları ve yürürlük tarihini bul. Bugünkü ve gelecekteki davranışı ayrı göster. Sözleşme, tüketici, ekran, test, yardım içeriği ve tanıtım görsellerinden etkilenenleri listele. Yalnızca analiz istenmişse değişikliği devreye alma. Bilinmeyen tarihi veya kapsamı varsayarak kesin sonuç verme.

## 4 · Ar-Ge ve tasarım

> Bu özelliğin hangi müşteri sorununu çözdüğünü araştır, iki deneyim öner ve çalışan bir taslak hazırla.

Ürün hedefini ve mevcut deneyimi incele. Dış bulguları tarihli kaynaklara bağla. Kanıtla varsayımı ayır. Alternatifleri aynı kullanıcı görevi üzerinden değerlendir. Uygun seçeneği gerekçelendir, taslağı çalıştır ve örnek akışı göster. Araştırma notlarını tekrar sunum dosyalarına kopyalamak yerine kaynağına bağla.

## 5 · Genel görünüm ve derinlemesine inceleme

> Tüm ürünün durumunu göster. Ardından yalnız QR deneyiminde nelerin değiştiğini açıkla.

Önce yetenek, durum, bağımlılık ve doğrulama eksiklerini özetle. Sonra QR için ilgili kararları, değişen ekranları, örnek veriyi ve test sonuçlarını sürümleriyle göster. Üretimde doğrulanamamış bir durumu açıkça işaretle. “Tamamlandı” yüzdesi vermeden önce pay ve paydayı tanımla.

## 6 · Başka bir oturuma devir

> Yarım kalan işi devral ve bitir.

Önceki konuşmayı istemeden giriş belgesini, görev kaydını ve ilgili değişikliği bul. Son başarılı kontrolü yeniden çalıştır. Eksik adımı tamamla. Başarı kanıtını ve kalan belirsizliği kayda geçir. Erişim yoksa hangi kaynağa neden ihtiyaç duyduğunu açıkça söyle.

**Teslim örneği, yalnızca biçim gösterimi**

> Cüzdan ve QR ekranlarında bekleyen işlem artık “Bekliyor” görünüyor. İki ekrandaki dört durum denetlendi. Prototipin görüntüleri ve yeniden çalıştırma adımları görev kaydında. Canlı yayın yapılmadı.

[05 · Üç kural ve sonuç karşılaştırması](05_vibe_coding_3_kural.md)
