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
