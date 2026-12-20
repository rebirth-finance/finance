# Güncel durum ve devir

[Başlangıç](../README.md) · [İlk beş belge](../docs/v1.0/01_problem_nedir.md) · [Denetim](AUDIT.md) · [Ölçüm formu](../docs/05_vibe_coding_3_kural.md)

**21 Aralık 2026 · Çalışma standardı v1.4**

Amaç, aynı asıllara ürün ve disiplin üzerinden ulaşmak ve teknik koordinasyonu ajanlara bırakmak. Örnekleri geliştirme talimatı yok. Ürün sahibinin yeni açık görevi önceliklidir.

## Pilot kapanışı

[Görev #11](https://github.com/rebirth-finance/finance/issues/11) kapsamında pilot dönemi kapandı. Aşağıdaki beş PR birleştirilmeden kapatıldı. Dal uçları kapatmadan sonra kontrol edildi. Bunlar geçmiş deneylerdir. Yeni bir işi aktif görevden başlat.

| PR | Korunan dal ve sonuç sürümü | Kanıt ve sınır |
|---|---|---|
| [#1](https://github.com/rebirth-finance/finance/pull/1) | [t01.2-iki-cihazli-tanitim · cbb5294](https://github.com/rebirth-finance/finance/tree/cbb5294077887f910af46fa5bc8432c7e94fec70) | İki cihazlı iç tanıtım. Ana dalda sonraki yerleşim geçerli. |
| [#5](https://github.com/rebirth-finance/finance/pull/5) | [randevu/t01 · 0e9131c](https://github.com/rebirth-finance/finance/tree/0e9131c28b18a17d1de7fd0529ee5b8314380ada) | Oluşturma ve geciken yanıt. Son düzeltme için yazar raporu var. |
| [#6](https://github.com/rebirth-finance/finance/pull/6) | [randevu/t02 · 40d0e99](https://github.com/rebirth-finance/finance/tree/40d0e9939ce849716328b0b76ba53a1c631493ef) | Taşıma ve eski kayıt. #5 tabanlı. Son iki teslimin bağımsız ürün kabulü yok. |
| [#9](https://github.com/rebirth-finance/finance/pull/9) | [alisveris-listesi · 83e5c93](https://github.com/rebirth-finance/finance/tree/83e5c93d26648baa3bc52a39c51758f5117b10ac) | Yerel liste. İlk iki görüntü referans ortamında farklı çıktı. |
| [#10](https://github.com/rebirth-finance/finance/pull/10) | [alisveris-listesi-miktar · be2f95f](https://github.com/rebirth-finance/finance/tree/be2f95feeb259ed122e048e835f255dfef32e7d1) | Adet ve eski veri uyumu. #9 tabanlı. İki güncel görüntü referansta eşleşti. |

Önceki “açık” notları yalnız yazıldıkları sürüm için geçerlidir. Kuaför ve alışveriş listesi dalları ana dalın ürün dizinine eklenmedi. [Son denetim](AUDIT.md)

## Görev ve başlangıç

Tek başlangıç kaynağı aktif GitHub görevinin gövdesindeki tam commit satırıdır. Durum ve denetim belgelerinde verilen önceki sürümler tarihsel kanıttır. [Sürüm sabitleme ve ölçüm](GUIDE.md) · [#2 sonuçları](https://github.com/rebirth-finance/finance/issues/2) · [#3 düzeltme ve kabul](https://github.com/rebirth-finance/finance/issues/3)

Önceki deneyi tekrarlarken koordinatör tarafsız görev metniyle ayrı paket hazırlar. İnceleyene geçmiş yorumları aktarma. Yeni depoya geçerken önceki deneyleri aktif görev kabul etme.

- İlk kullanılabilir çıktıyı, test komutunu ve sonucu bağla. Bekleme, teknik yönlendirme, düzeltme ve kabul sonrası hataları ayrı izle. Ölçülmeyeni sıfır yazma.
- Kesintide erişilebilir dal, son kanıt, ilk açık adım ve yetki gerektiren kararı bırak. Başka ajan gerekiyorsa aynı görevi kullansın. Bağımsız inceleme yoksa açıkça belirt.

## Geçmiş ve kararlar

W01 · 20 Aralık 2026 · P05. İlk pilotta ürün ağacı kayboldu. Ürün ve disiplin dizinleri bu yüzden aynı asıllardan üretilir. [İlk durum](https://github.com/rebirth-finance/finance/blob/79d3ad525c0bdd1c021646d42f9071755bbced9b/workspace/STATUS.md) · [Taşıma öncesi](https://github.com/rebirth-finance/finance/tree/1517fc2dbf3592d9979970694f02d0138334ca8e)

W02 · 20 Aralık 2026 · P03, P05, P07, P08. Önceki denetimde yanlış görsel, ilgisiz alan ve eksik kayıt kaçtı. Kaynak incelemesi ve örneksiz başlangıç deneyi eklendi. İlk kabul ölçütleri korunuyor.

[PR #1](https://github.com/rebirth-finance/finance/pull/1) eski kök yerleşimine ait. cbb5294 ile 79d3ad5 karşılaştırmasında 24 dosyanın 22’si taşındığı yerde birebir aynı. README artık DEMO olarak yer alıyor ve PILOT sonraki deneyleri içeriyor. Eski dalı güncel iş kuyruğu olarak kullanma. PR o sırada açıktı. W04 sonrasında arşivlendi.

W03 · 20 Aralık 2026 · P01, P04–P09. [Randevu deneyi](https://github.com/rebirth-finance/finance/issues/4) ayrı dallarda. [Oluşturma](https://github.com/rebirth-finance/finance/pull/5#issuecomment-7888895551) ve [değiştirme](https://github.com/rebirth-finance/finance/pull/6#issuecomment-7888896756) incelemeleri yazma sonucunun yanlış bildirilmesini gösterdi. Ürün teslimleri için düzeltme ve yeni doğrulama bekleniyor. [Ortak araçların v1.2 görevi](https://github.com/rebirth-finance/finance/issues/7) bu iki PR'ı birleştirmez.

W04 · 20 Aralık 2026 · P03, P04, P06, P07. [v1.3 görevi](https://github.com/rebirth-finance/finance/issues/8) geçmiş sonuç, sürüm geçişi ve doğru işlem görüntüsünü kapsar. [#5 görsel deneyi](https://github.com/rebirth-finance/finance/pull/5#issuecomment-7891393103) ve [#6 sürüm geçişi](https://github.com/rebirth-finance/finance/pull/6#issuecomment-7891394277) ayrı dallardaki kanıtlardır. Sonraki incelemede dal uçlarını yeniden doğrula. [Denetim](AUDIT.md) ana dalı ve deneyleri ayrı değerlendirir.
