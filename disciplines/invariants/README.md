<!-- workspace.py generated -->
# System Invariants · Sistem değişmezleri

[Başlangıç](../../README.md) · [Ürünler](../../products/README.md) · [Disiplinler](../README.md) · [Durum](../../workspace/STATUS.md) · [Kılavuz](../../workspace/GUIDE.md)

Hangi koşul tüm ilgili görünümlerde korunmalı? Ortak sınırları ve testleri bul.

[Kayıt ve kabul ölçütleri](../../workspace/RECORDS.md)

[İş kuralları](../business-rules/README.md) · [Kalite ve denetim](../quality/README.md)

Test bağlantıları kayıtlı kontrolleri gösterir. Son çalışma sonucunu ilgili deney kaydından doğrula.

## Projeler

Henüz kayıt yok.

## Örnekler

| Proje ve alan | Kaynak | Bağlı otomatik testler |
| --- | --- | --- |
| [Alışveriş listesi](../../products/alisveris-listesi/README.md) / [Liste](../../products/alisveris-listesi/areas/list.md) | [INV-LIST-001 · Kaydedilmiş ürün sessizce kaybolmaz](../../products/alisveris-listesi/invariants/INV-LIST-001.md) | [test_list.mjs](../../examples/alisveris-listesi/tests/test_list.mjs) · [test_alisveris_listesi.py](../../examples/alisveris-listesi/tests/test_alisveris_listesi.py) |
| [Rebirth Finance](../../products/rebirth-finance/README.md) / [Cüzdan](../../products/rebirth-finance/areas/wallet.md) · [QR ödeme](../../products/rebirth-finance/areas/qr.md) · [İşlem özeti](../../products/rebirth-finance/areas/summary.md) | [INV-001 · Tamamlanmayan işlem ödenmiş gösterilemez](../../products/rebirth-finance/invariants/INV-001.md) | [check.py](../../examples/rebirth-finance/tests/check.py) · [ozet.py](../../examples/rebirth-finance/tests/ozet.py) · [p04.py](../../examples/rebirth-finance/tests/p04.py) |
| [Biçimler · Sergi rehberi](../../products/sergi/README.md) / [Eser rehberi](../../products/sergi/areas/guide.md) · [Seçki sınırı · Ekransız](../../products/sergi/areas/capacity.md) | [INV-SEC-001 · Ziyaretçi kapsamı korunur](../../products/sergi/invariants/INV-SEC-001.md) | [test_guide.py](../../examples/sergi/tests/test_guide.py) |

Görünüm sürümü · de0b34cdf434
