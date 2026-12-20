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
