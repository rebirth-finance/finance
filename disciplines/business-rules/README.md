<!-- workspace.py generated -->
# İş kuralları

[Başlangıç](../../README.md) · [Ürünler](../../products/README.md) · [Disiplinler](../README.md) · [Durum](../../workspace/STATUS.md) · [Kılavuz](../../workspace/GUIDE.md)

Hangi koşulda hangi davranış beklenir? Kapsamı ve istisnaları incele.

[Kayıt ve kabul ölçütleri](../../workspace/RECORDS.md)

[System Invariants · Sistem değişmezleri](../invariants/README.md) · [Kalite ve denetim](../quality/README.md)

Test bağlantıları kayıtlı kontrolleri gösterir. Son çalışma sonucunu ilgili deney kaydından doğrula.

## Projeler

Henüz kayıt yok.

## Örnekler

| Proje ve alan | Kaynak | Bağlı otomatik testler |
| --- | --- | --- |
| [Alışveriş listesi](../../products/alisveris-listesi/README.md) / [Liste](../../products/alisveris-listesi/areas/list.md) | [RULE-LIST-001 · Liste bu tarayıcıda kalıcıdır](../../products/alisveris-listesi/business-rules/RULE-LIST-001.md) | [test_list.mjs](../../examples/alisveris-listesi/tests/test_list.mjs) · [test_alisveris_listesi.py](../../examples/alisveris-listesi/tests/test_alisveris_listesi.py) |
| [Rebirth Finance](../../products/rebirth-finance/README.md) / [Cüzdan](../../products/rebirth-finance/areas/wallet.md) · [QR ödeme](../../products/rebirth-finance/areas/qr.md) · [İşlem özeti](../../products/rebirth-finance/areas/summary.md) | [RULE-TRANSFER-001 · İşlem durumunun gösterimi](../../products/rebirth-finance/business-rules/RULE-TRANSFER-001.md) | [check.py](../../examples/rebirth-finance/tests/check.py) · [ozet.py](../../examples/rebirth-finance/tests/ozet.py) · [p04.py](../../examples/rebirth-finance/tests/p04.py) |
| [Rebirth Finance](../../products/rebirth-finance/README.md) / [İşlem özeti](../../products/rebirth-finance/areas/summary.md) | [RULE-SUMMARY-001 · Özet bağlantısının yorumlanması](../../products/rebirth-finance/business-rules/RULE-SUMMARY-001.md) | [ozet.py](../../examples/rebirth-finance/tests/ozet.py) |
| [Biçimler · Sergi rehberi](../../products/sergi/README.md) / [Eser rehberi](../../products/sergi/areas/guide.md) · [Seçki sınırı · Ekransız](../../products/sergi/areas/capacity.md) | [RULE-SEC-001 · Seçki sayacının üst sınırı](../../products/sergi/business-rules/RULE-SEC-001.md) | [test_guide.py](../../examples/sergi/tests/test_guide.py) |

Görünüm sürümü · 9e818c3c36a8
