<!-- workspace.py generated -->
# System Invariants · Sistem değişmezleri

[Başlangıç](../../README.md) · [Ürünler](../../products/README.md) · [Disiplinler](../README.md) · [Durum](../../workspace/STATUS.md) · [Kılavuz](../../workspace/GUIDE.md)

Hangi koşul tüm ilgili görünümlerde korunmalı? Ortak sınırları ve testleri bul.

[Kayıt ve kabul ölçütleri](../../workspace/RECORDS.md)

[İş kuralları](../business-rules/README.md) · [Kalite ve denetim](../quality/README.md)

Test bağlantıları kayıtlı kontrolleri gösterir. Son çalışma sonucunu ilgili deney kaydından doğrula.

## Projeler

| Proje ve alan | Kaynak | Bağlı otomatik testler |
| --- | --- | --- |
| [Orkestratör](../../products/orkestrator/README.md) / [Tartışma odası](../../products/orkestrator/areas/room.md) | [INV-ORK-001 · Eksik tur ilerlemez](../../products/orkestrator/invariants/INV-ORK-001.md) | [test_orkestrator.py](../../apps/orkestrator/tests/test_orkestrator.py) |

## Örnekler

| Proje ve alan | Kaynak | Bağlı otomatik testler |
| --- | --- | --- |
| [Rebirth Finance](../../products/rebirth-finance/README.md) / [Cüzdan](../../products/rebirth-finance/areas/wallet.md) · [QR ödeme](../../products/rebirth-finance/areas/qr.md) · [İşlem özeti](../../products/rebirth-finance/areas/summary.md) | [INV-001 · Tamamlanmayan işlem ödenmiş gösterilemez](../../products/rebirth-finance/invariants/INV-001.md) | [check.py](../../examples/rebirth-finance/tests/check.py) · [ozet.py](../../examples/rebirth-finance/tests/ozet.py) · [p04.py](../../examples/rebirth-finance/tests/p04.py) |
| [Biçimler · Sergi rehberi](../../products/sergi/README.md) / [Eser rehberi](../../products/sergi/areas/guide.md) · [Seçki sınırı · Ekransız](../../products/sergi/areas/capacity.md) | [INV-SEC-001 · Ziyaretçi kapsamı korunur](../../products/sergi/invariants/INV-SEC-001.md) | [test_guide.py](../../examples/sergi/tests/test_guide.py) |

Görünüm sürümü · e253a98f9ee2
