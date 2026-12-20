# Çalışma ortamı · Üçüncü denetim

20 Aralık 2026 · [Görev ve başlangıç](https://github.com/rebirth-finance/finance/issues/3) · [Denetlenen teslim](https://github.com/rebirth-finance/finance/commit/5af187fbdc8a81c1b8dd6b44758c1825901b0062) · [Önceki model deneyi](https://github.com/rebirth-finance/finance/issues/2#issuecomment-7885889367)

**Karar.** Sekiz düzeltmenin teknik kontrolleri geçti. Mevcut düzenle gerçek projeye başlanabilir. Yeni bir modelin yalıtılmış paketten görevi tamamlaması ve benzer iki gerçek teslimin süreleri açık kanıt olarak kalıyor. Tüm projeler için hız kazanımı sonucu çıkarılmadı.

## Başlangıçtaki beş belge

İlk beş dosya v1.0 arşiviyle birebir aynı. GitHub ana dalına yazıldıktan sonra ac21e57d1f0ebd52cf50de7472b63ba5b7846c81 ağacının temiz kopyasında denetim tekrarlandı. Rapor sonraki belge değişikliğidir.

| Başlangıç ölçütü | Bu turda gördüğüm karşılık |
|---|---|
| [01 · Problem](../docs/v1.0/01_problem_nedir.md) | Ürün sahibinden teknik açıklama, kurulum veya mesaj taşıma istenmedi. Daha önceki elle aktarımlar tarihsel kayıtta kaldı. |
| [02 · Çözüm](../docs/v1.0/02_cozum_nedir.md) | Alan kartları ve sorgu aynı katalog ve kaynak ilişkilerini kullanıyor. Testler örnekleri kaldırarak yeni bir proje oluşturdu. |
| [03 · Mimari](../docs/v1.0/03_calisma_ortami_mimarisi.md) | İki giriş, ters sorgu, görev sürümü, görsel inceleme ve tüketici kontrolleri sınandı. Salt okunur koşuda 125 dosyanın listesi, boyutu ve değişiklik zamanları korundu. |
| [04 · Tek taleple iş](../docs/v1.0/04_tek_promptla_x_yapma.md) | İki örnek, 16 birleşik geçiş, geçerlilik sınırı ve katalog sınandı. Kullanıcı araştırması ve dış yayın bu görevin kapsamı dışında. |
| [05 · Sonuç ölçümü](../docs/v1.0/05_vibe_coding_3_kural.md) | Otomatik zaman damgası ve olay ölçümü çalıştı. Araç denemeleri gerçek proje teslimi olarak sayılmadı. |

## Hedefler

| Hedef | Hüküm | Kanıt ve kalan sınır |
|---|---|---|
| P01 · Özerklik | Bu işte karşılandı | Görev sırasında gereksiz teknik yönlendirme ve elle aktarım 0. Ürün sahibinin başta ilettiği önceki rapor bu ölçümün dışında. |
| P02 · Devir | Pilotta karşılandı | İlk devir ve #2 kayıtları korunuyor. Eksik veya çift sürüm satırı reddedildi. Yeni paket ayrı oturum için hazır. |
| P03 · Karar doğruluğu | Örnekte karşılandı | Okul ve bireysel kapsamı tarih sınırında ayrıldı. 2 cihazda toplam 38 ekran senaryosu ve 58 doğrudan kontrol geçti. Geçersiz gün artık hesaplama katmanında da reddediliyor. |
| P04 · Paralellik | Pilotta karşılandı | Önceki iki dal deneyi üzerine birleşik akış 16/16 geçti. Geçici kopyada pending işlemi Ödendi gösterince test durdu. Eksik görünüm kontrolleri geçti. Yeni eşzamanlı insan süresi ölçülmedi. |
| P05 · Keşif | Denenen kapsamda karşılandı | Mobil QR aslı, özeti, kompozisyonu, sayfası ve kataloğu tek sorguda. Masaüstü QR kendi özetine gidiyor. İlgisiz özet ve diğer durumlar dışarıda kaldı. Planlanan işler ve ekransız hesaplama erişilebilir. Beyan edilmemiş tüketiciler için kod taraması hâlâ gerekli. |
| P06 · Görsel hafıza | Örnekte karşılandı | Önceki ikinci kullanım korunuyor. İki cihaz ve sunum asılları erişilebilir. Yalnız iç kullanım. |
| P07 · Güncellik | Denenen kapsamda karşılandı | Yanlış PNG, kimlik, eksik kural, eski kaynak, döngü ve izin ihlali reddedildi. Kodlama farkı ile gerçek piksel farkı ayrıldı. Serbest metnin anlam kontrolü ajana ait. |
| P08 · Taşınabilirlik | Kısmen karşılandı | Finans dışı örnek ve örneksiz başlangıç geçti. #2 model tekrarı yönlendirme içeriyordu. Yeni paketin yapısı yerel Git denemesinde sınandı. Başka bir model bu teslim üzerinde çalıştırılmadı. |
| P09 · Hız ve kalite | Kısmen karşılandı | #2 ilk kullanılabilir birleşik sonucu 170 saniyede raporladı. Bu tur araç, bekleme ve düzeltme olaylarını denedi. Tam kapsamlı karşılaştırma ve kabul sonrası hata gözlemi yok. |

## Sekiz düzeltmeyi tekrar sınamak

1. [Etki sorgusu](../tools/impact.py) için `python3 tools/workspace.py impact rebirth-finance VIS-002`. VIS-017, SUM-005, tanıtım ve katalog bulunur. VIS-018 etkilenmiş sayılmaz. Arama ipuçları testlerin yanı sıra düğme ve durum metninin yerini gösterir.
2. [Alan deneyi](../tools/test_delivery.py) bağlı özetleri kaynağa göre ayırır. Kayıtlar tekrarlanmaz.
3. Örnek testlerini parametresiz, birleşik testi --combined ile çalıştır. Dosya yenileme yalnız açık --capture ile istenir.
4. Sergi testinde geçersiz gün, artık yıl, grup, varsayılan tarih ve kararın yürürlük sınırı kapsanır.
5. GitHub görev gövdesi tek başlangıç kaynağıdır. #2'ye sonradan eklenen açıklama ilk oturumun koşullarını değiştirmez.
6. [Görsel aracı](../tools/visuals.py) ve [profil](../tools/render-profile.json) ile üret. İlk geçişte eski Finance görüntülerinin 36'sında piksel farkı görüldü. İncelemeden sonra bunlar yeni profilde yenilendi. Serginin iki görseli korundu. Teslimden sonra 36 + 2 dosyanın tamamı yeniden üretildi ve bayt düzeyinde eşleşti. Başka tarayıcı ve yazı tipi profili otomatik kabul edilmez.
7. [Paket oluşturma](../tools/task.py) sabit sürümden Git geçmişi ve önceki raporlar olmadan kopya çıkarır. GitHub yorumlarını içeri almaz. Model erişiminin yalnız paketle sınırlı tutulması ayrıca gerekir.
8. [Görev kılavuzu](GUIDE.md) ile start, first, wait, resume, fix, guide, relay, accept ve escaped kayıtlarını tut. Ölçümler olay girildiğinde alınır. Bildirilmemiş bir olayı araç kendi başına keşfedemez.

**Tekrar denetimi.** 25 görünüm, 1.265 yerel başvuru (tekrarlar dahil) ve iki proje. Finance testleri 16 ekran durumu, 5 tanıtım genişliği, 28 geçerli ve 34 geçersiz bağlantı, 51 olumsuz kontrol ve 16 birleşik geçişi kapsadı. Kökten tools/workspace.py check, tools/test_workspace.py, tools/test_evidence.py ve tools/test_delivery.py çalıştırıldı. Bir sonraki açık ölçüm iki eşdeğer görevin aynı model, erişim ve kabul şartlarıyla kaydedilmesidir.

---

# Başlangıca göre ikinci denetim

20 Aralık 2026 · [Özgün ölçütler](../docs/v1.0/01_problem_nedir.md) · [İlk denetim sürümü](https://github.com/rebirth-finance/finance/tree/79d3ad525c0bdd1c021646d42f9071755bbced9b) · [Bağımsız doğrulama](https://github.com/rebirth-finance/finance/issues/2)

Bu kayıt, ilk sonuçları değiştirmeden yeniden sınanan koşulları gösterir. Ayrı oturum ve hız değerlendirmesi açık kaldığı sürece genel başarı yüzdesi kullanılmaz. Denetim yöntemi Python, Chromium 149 ve geçici kopyalarda kasıtlı hata denemeleridir. Bu dosyanın bulunduğu commit ilk teslimi, sonraki doğrulama kaydı denetlenen GitHub sürümünü gösterir.

| Hedef | İlk hüküm | Yeniden değerlendirme | Kanıt ve sınır |
|---|---|---|---|
| P01 | Sapma | Kısmen | [Devir](STATUS.md) ve GitHub görevi hazır. Bu turda teknik mesaj taşınmadı. Birden fazla oturumun bağımsız tamamlaması bekleniyor. |
| P02 | Karşılandı | Pilotta karşılandı | T01.2 devri korunuyor. Yeni bağımsız tekrar #2 içinde. |
| P03 | Ölçülmedi | Deneyde karşılandı | S01 ve S02, grup, gün, önceki ve sonraki davranış, ekransız hesaplama ve iki cihazda kullanıcı sonucu sınandı. Gerçek yayın yok. |
| P04 | Karşılandı | Pilotta karşılandı | Birleşik akış iki genişlikte 16 geçiş. Eşzamanlı ajan çalışma süresi için sonuç çıkarılmadı. |
| P05 | Kısmen | Kısmen | Çift yönlü bağlantı, ilgisiz alan ve kayıtsız kural testleri var. Ekransız hesaplama dizinde. Geçmişsiz keşif henüz tekrarlanmadı. |
| P06 | Kısmen | Örnek kapsamda karşılandı | Önceki oturumun VIS-017 ve VIS-018 sahneleri iç katalogda yeniden kullanıldı. Diğer örnekte iki ekran ve çevrimdışı katalog var. Harici yayın izni verilmedi. |
| P07 | Kısmen | Denenen hatalar yakalandı | Yanlış dosya, değişen kimlik, eski mobil kaynak, ilişkili özet, katalog, izin ve kaynak kodu değişimi sınandı. Katalog dışındaki serbest anlatımı ajan ayrıca arar. |
| P08 | Kısmen | İki deneyde ilerleme | T01.2 model devri ayrı kanıt. Sergi örneği ve örneksiz başlangıç sektör deneyi. Aynı görevi iki modelle kontrollü tekrar açık. |
| P09 | Ölçülmedi | Üretim hızı ölçülmedi | [Ölçüm satırı](GUIDE.md) kullanıma hazır. Karşılaştırılabilir iki tam teslim ve kabul sonrası gözlem yok. |

## Tekrarlama

1. [Gezinme testi](../tools/test_workspace.py) iki girişin aynı asla ulaştığını, hatalı dizinleri, örneklerin kaldırılmasını ve yeni proje eklemeyi sınar.
2. [Kanıt testi](../tools/test_evidence.py) ayrı kopyada yanlış PNG, değiştirilmiş kimlik, eksik kayıt, kapsam, eski kaynak ve bağlı çıktıları sınar. Kontrol yalnız dosya varlığına dayanmaz. Bir test dosyasının bağlantısı başarılı çalışma anlamına gelmez.
3. [Ürün dizininden](../products/README.md) örneklerin kendi testlerine git. Tarayıcı testlerinde görsel üreten adımları ayrı kopyada çalıştır. Her görüntü farkını ürün hatası sayma.
4. [Sonuç formunu](../docs/v1.0/05_vibe_coding_3_kural.md) aynı işte doldur. Hedefin tamamlandığını söylemeden önce bağımsız oturumun kaydını kontrol et.

[Önceki devir ve deneyler](https://github.com/rebirth-finance/finance/blob/79d3ad525c0bdd1c021646d42f9071755bbced9b/examples/rebirth-finance/PILOT.md)

## GitHub’a yazıldıktan sonra yapılan doğrulama

20 Aralık 2026 · ChatGPT · [a1fadf2](https://github.com/rebirth-finance/finance/commit/a1fadf292c23d006df3fab42a39ed8079caf6fe9) · Chromium 149.0.7827.0

GitHub ana dalı bu commit'e ulaştı. GitHub ile yerel ağacın kimliği aynıydı (dbd726721002ee3ffe70f2875a43da56dd9aee53). Bu ağacın temiz kopyasında denetim tekrarlandı. Ana daldan ayrıca okunan 12 dosya aynı çıktı. Özgün beş belge 19 Aralık v1.0 arşiviyle bayt düzeyinde eşleşti.

| Belge | Tekrar denetimin sonucu |
|---|---|
| [01 · Problem](../docs/v1.0/01_problem_nedir.md) | Dokuz koşul korundu. Bu görevde kullanıcıdan teknik yönlendirme veya başka bir ajanın raporunu taşıması istenmedi. İlk turdaki sapma geçmişte kalır. |
| [02 · Çözüm](../docs/v1.0/02_cozum_nedir.md) | İki örnek ve ürün klasörleri geçici kopyadan çıkarıldı. Ortak katman yeniden üretildi, Kent arşivi eklenip doğrulandı. Yeni projede örnek içeriği gerekmedi. |
| [03 · Mimari](../docs/v1.0/03_calisma_ortami_mimarisi.md) | 25 görünüm, tekrarlar dahil 1.223 yerel başvuru geçti. Profil alanına örnek kuralları taşınmadı. Kayıtsız INV-099, README test yolu, değişmiş dosya, yanlış kimlik, döngü ve kaynak izni ihlali reddedildi. VIS-002 eskimesi VIS-017, SUM-005 ve katalogda inceleme gerektirdi. VIS-009 ve VIS-010 etkilenmedi. |
| [04 · Tek görev](../docs/v1.0/04_tek_promptla_x_yapma.md) | Sergide 2 cihaz × 2 grup × 3 tarih, geçersiz tarih ve iç katalog geçti. Yürürlük bir gün erkene alındığında okul grubu için 31 Aralık 2026 sayacı beklenen 0 / 3 yerine 0 / 5 oldu. Hatalı örnek yayımlanmadı. Diğer pilotta 16 ekran durumu, beş genişlikte tanıtım, 28 geçerli ve 34 geçersiz bağlantı, birleşik 16/16 geçiş geçti. Toplam 51 negatif kontrol geçti. |
| [05 · Sonuç](../docs/v1.0/05_vibe_coding_3_kural.md) | İki ayrı daldan arşiv ve bahçe eklendiğinde iki dizin çakıştı. Kaynaklar korundu ve yeniden üretimden sonra 4 proje, 29 görünüm, 1.303 başvuru doğrulandı. Aynı makinede new ve check toplamları sırasıyla 0,201 ve 0,214 saniyeydi. Bu yalnız araç süresidir. Kullanıcı talebinden ilk teslime geçen süre veya hız kazancı çıkarılamaz. |

**Görsel farkı.** Tarayıcı testlerinin ürettiği üç JSON kayıtlı sürümle aynı çıktı. Bu ortamda tekrar oluşturulan 36 PNG'nin baytları farklıydı. Kontrol beklenildiği gibi 36 kaydı incelemeye aldı. GitHub’daki asıllar değiştirilmedi. Görüntülerin aynı pikselleri ürettiğini varsayma.

**Tarihsel düzeltme · 20 Aralık 2026.** #2'nin ilk sürümünde bu sayfa ayrı bir başlangıç öneriyordu. İki model görevi aldıkları sıradaki ana dalı kullandı. Tek dosya farkı bu rapordu. Gerçek başlangıç sonradan [görev gövdesine](https://github.com/rebirth-finance/finance/issues/2) işlendi. İlk deneydeki yönlendirme ve zamanlama sınırlamaları geçerlidir.
