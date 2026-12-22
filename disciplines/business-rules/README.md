<!-- workspace.py generated -->
# İş kuralları

[Başlangıç](../../README.md) · [Ürünler](../../products/README.md) · [Disiplinler](../README.md) · [Durum](../../workspace/STATUS.md) · [Kılavuz](../../workspace/GUIDE.md)

Hangi koşulda hangi davranış beklenir? Kapsamı ve istisnaları incele.

[Kayıt ve kabul ölçütleri](../../workspace/RECORDS.md)

[System Invariants · Sistem değişmezleri](../invariants/README.md) · [Kalite ve denetim](../quality/README.md)

Test bağlantıları kayıtlı kontrolleri gösterir. Son çalışma sonucunu ilgili deney kaydından doğrula.

## Projeler

| Proje ve alan | Kaynak | Bağlı otomatik testler |
| --- | --- | --- |
| [Orkestratör](../../products/orkestrator/README.md) / [Tartışma odası](../../products/orkestrator/areas/room.md) | [RULE-ORK-001 · Sırayla çağır ve diğer iki görüşü aktar](../../products/orkestrator/business-rules/RULE-ORK-001.md) | [test_orkestrator.py](../../apps/orkestrator/tests/test_orkestrator.py) |

## Örnekler

| Proje ve alan | Kaynak | Bağlı otomatik testler |
| --- | --- | --- |
| [Rebirth Finance](../../products/rebirth-finance/README.md) / [Cüzdan](../../products/rebirth-finance/areas/wallet.md) · [QR ödeme](../../products/rebirth-finance/areas/qr.md) · [İşlem özeti](../../products/rebirth-finance/areas/summary.md) | [RULE-TRANSFER-001 · İşlem durumunun gösterimi](../../products/rebirth-finance/business-rules/RULE-TRANSFER-001.md) | [check.py](../../examples/rebirth-finance/tests/check.py) · [ozet.py](../../examples/rebirth-finance/tests/ozet.py) · [p04.py](../../examples/rebirth-finance/tests/p04.py) |
| [Rebirth Finance](../../products/rebirth-finance/README.md) / [İşlem özeti](../../products/rebirth-finance/areas/summary.md) | [RULE-SUMMARY-001 · Özet bağlantısının yorumlanması](../../products/rebirth-finance/business-rules/RULE-SUMMARY-001.md) | [ozet.py](../../examples/rebirth-finance/tests/ozet.py) |
| [Biçimler · Sergi rehberi](../../products/sergi/README.md) / [Eser rehberi](../../products/sergi/areas/guide.md) · [Seçki sınırı · Ekransız](../../products/sergi/areas/capacity.md) | [RULE-SEC-001 · Seçki sayacının üst sınırı](../../products/sergi/business-rules/RULE-SEC-001.md) | [test_guide.py](../../examples/sergi/tests/test_guide.py) |

Görünüm sürümü · 0e6c2d428124
