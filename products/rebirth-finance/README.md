<!-- workspace.py generated -->
# Rebirth Finance

[Başlangıç](../../README.md) · [Ürünler](../README.md) · [Disiplinler](../../disciplines/README.md) · [Durum](../../workspace/STATUS.md) · [Kılavuz](../../workspace/GUIDE.md)

Dahili prototip · Ortak bir işlem durumunun iki görünümde ve özette nasıl gösterildiğini sınayan sentetik örnek. Harici kullanıma açık değildir.

[Rebirth Finance](README.md) / [Cüzdan](areas/wallet.md) · [QR ödeme](areas/qr.md) · [İşlem özeti](areas/summary.md)

| Disiplin | İlgili kaynaklar |
| --- | --- |
| [Ürünler ve kapsam](../../disciplines/product/README.md) | [Cüzdan · Kapsam ve sahneler](../../examples/rebirth-finance/products/wallet/README.md) · [QR ödeme · Kapsam ve sahneler](../../examples/rebirth-finance/products/qr-payment/README.md) · [İşlem özeti · Kapsam ve sahneler](../../examples/rebirth-finance/products/transaction-summary/README.md) · [Ürün fikirleri · Onaylanmış plan yok](../../examples/rebirth-finance/products/candidates.md) · [Durum kuralı ve bağımlılıklar](../../examples/rebirth-finance/capabilities/transfer-status/README.md) |
| [Ar-Ge](../../disciplines/research/README.md) | [P05 · Ürün keşfi deneyi, dış pazar araştırması yok](../../examples/rebirth-finance/P05.md) · [Pilot kararları, deneme sonuçları ve sınırlar](../../examples/rebirth-finance/PILOT.md) |
| [Tasarım](../../disciplines/design/README.md) | [Cüzdan · Kapsam ve sahneler](../../examples/rebirth-finance/products/wallet/README.md) · [QR ödeme · Kapsam ve sahneler](../../examples/rebirth-finance/products/qr-payment/README.md) · [İşlem özeti · Kapsam ve sahneler](../../examples/rebirth-finance/products/transaction-summary/README.md) · [Ortak işlem ekranı](../../examples/rebirth-finance/index.html) · [Özet ekranı](../../examples/rebirth-finance/ozet.html) · [Dahili sunum · Harici kullanım izni yok](../../examples/rebirth-finance/tanitim.html) |
| [Mühendislik](../../disciplines/engineering/README.md) | [Durum kuralı ve bağımlılıklar](../../examples/rebirth-finance/capabilities/transfer-status/README.md) · [Özet bağlantısının sözleşmesi](../../examples/rebirth-finance/P04.md) · [Prototip ve test komutları](../../examples/rebirth-finance/DEMO.md) · [Ortak işlem ekranı](../../examples/rebirth-finance/index.html) · [Özet ekranı](../../examples/rebirth-finance/ozet.html) |
| [Görsel kütüphane](../../disciplines/visuals/README.md) | [İki cihazlı sunum sahneleri](../../examples/rebirth-finance/visuals/multi-device/transfer/RF-0042) · [Görsel kimlikleri](../../examples/rebirth-finance/visuals/ids.json) · [Ekranlar ve sunum · VIS dizini](../../examples/rebirth-finance/visuals/index.json) · [Özetler · SUM dizini](../../examples/rebirth-finance/visuals/summary.json) · [Masaüstü (17)](../../disciplines/visuals/desktop.md) · [Mobil (17)](../../disciplines/visuals/mobile.md) · [Çoklu cihaz (2)](../../disciplines/visuals/multi-device.md) |
| [Pazarlama](../../disciplines/marketing/README.md) | [Dahili sunum · Harici kullanım izni yok](../../examples/rebirth-finance/tanitim.html) · [İki cihazlı sunum sahneleri](../../examples/rebirth-finance/visuals/multi-device/transfer/RF-0042) · [Ekranlar ve sunum · VIS dizini](../../examples/rebirth-finance/visuals/index.json) · [İç katalog · RF-0042](../../examples/rebirth-finance/CATALOG.md) |
| [Kararlar](../../disciplines/decisions/README.md) | [Pilot kararları, deneme sonuçları ve sınırlar](../../examples/rebirth-finance/PILOT.md) · [Durum kuralı ve bağımlılıklar](../../examples/rebirth-finance/capabilities/transfer-status/README.md) · [Özet bağlantısının sözleşmesi](../../examples/rebirth-finance/P04.md) |
| [İş kuralları](../../disciplines/business-rules/README.md) | [RULE-TRANSFER-001 · İşlem durumunun gösterimi](business-rules/RULE-TRANSFER-001.md) · [RULE-SUMMARY-001 · Özet bağlantısının yorumlanması](business-rules/RULE-SUMMARY-001.md) |
| [System Invariants · Sistem değişmezleri](../../disciplines/invariants/README.md) | [INV-001 · Tamamlanmayan işlem ödenmiş gösterilemez](invariants/INV-001.md) |
| [Yol haritası](../../disciplines/roadmap/README.md) | [Ürün fikirleri · Onaylanmış plan yok](../../examples/rebirth-finance/products/candidates.md) |
| [Güncel durum](../../disciplines/status/README.md) | [Pilot kararları, deneme sonuçları ve sınırlar](../../examples/rebirth-finance/PILOT.md) · [Prototip ve test komutları](../../examples/rebirth-finance/DEMO.md) |
| [Kalite ve denetim](../../disciplines/quality/README.md) | [Pilot kararları, deneme sonuçları ve sınırlar](../../examples/rebirth-finance/PILOT.md) · [Prototip ve test komutları](../../examples/rebirth-finance/DEMO.md) · [Yerleşim ve durum testleri](../../examples/rebirth-finance/tests/check.py) · [Özet giriş testleri](../../examples/rebirth-finance/tests/ozet.py) · [Uçtan uca kontrol](../../examples/rebirth-finance/tests/p04.py) · [RULE-TRANSFER-001 · İşlem durumunun gösterimi](business-rules/RULE-TRANSFER-001.md) · [RULE-SUMMARY-001 · Özet bağlantısının yorumlanması](business-rules/RULE-SUMMARY-001.md) · [INV-001 · Tamamlanmayan işlem ödenmiş gösterilemez](invariants/INV-001.md) |

### Masaüstü

| Görsel | Kullanım | Kaynaklar |
| --- | --- | --- |
| [VIS-009 · Cüzdan hareketi · ◷ Bekliyor](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/pending.png) | internal_review | — |
| [VIS-010 · QR ödeme sonucu · ◷ Bekliyor](../../examples/rebirth-finance/visuals/desktop/transfer/qr/pending.png) | internal_review | — |
| [VIS-011 · Cüzdan hareketi · ✓ Ödendi](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/completed.png) | internal_review | — |
| [VIS-012 · QR ödeme sonucu · ✓ Ödendi](../../examples/rebirth-finance/visuals/desktop/transfer/qr/completed.png) | internal_review | — |
| [VIS-013 · Cüzdan hareketi · × Başarısız](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/failed.png) | internal_review | — |
| [VIS-014 · QR ödeme sonucu · × Başarısız](../../examples/rebirth-finance/visuals/desktop/transfer/qr/failed.png) | internal_review | — |
| [VIS-015 · Cüzdan hareketi · ? Durum doğrulanamadı](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/other.png) | internal_review | — |
| [VIS-016 · QR ödeme sonucu · ? Durum doğrulanamadı](../../examples/rebirth-finance/visuals/desktop/transfer/qr/other.png) | internal_review | — |
| [SUM-010 · İşlem özeti · Cüzdan · Bekliyor](../../examples/rebirth-finance/visuals/desktop/summary/wallet/pending.png) | internal_review | [VIS-009](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/pending.png) |
| [SUM-011 · İşlem özeti · Cüzdan · Ödendi](../../examples/rebirth-finance/visuals/desktop/summary/wallet/completed.png) | internal_review | [VIS-011](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/completed.png) |
| [SUM-012 · İşlem özeti · Cüzdan · Başarısız](../../examples/rebirth-finance/visuals/desktop/summary/wallet/failed.png) | internal_review | [VIS-013](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/failed.png) |
| [SUM-013 · İşlem özeti · Cüzdan · Durum doğrulanamadı](../../examples/rebirth-finance/visuals/desktop/summary/wallet/other.png) | internal_review | [VIS-015](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/other.png) |
| [SUM-014 · İşlem özeti · QR ödeme · Bekliyor](../../examples/rebirth-finance/visuals/desktop/summary/qr/pending.png) | internal_review | [VIS-010](../../examples/rebirth-finance/visuals/desktop/transfer/qr/pending.png) |
| [SUM-015 · İşlem özeti · QR ödeme · Ödendi](../../examples/rebirth-finance/visuals/desktop/summary/qr/completed.png) | internal_review | [VIS-012](../../examples/rebirth-finance/visuals/desktop/transfer/qr/completed.png) |
| [SUM-016 · İşlem özeti · QR ödeme · Başarısız](../../examples/rebirth-finance/visuals/desktop/summary/qr/failed.png) | internal_review | [VIS-014](../../examples/rebirth-finance/visuals/desktop/transfer/qr/failed.png) |
| [SUM-017 · İşlem özeti · QR ödeme · Durum doğrulanamadı](../../examples/rebirth-finance/visuals/desktop/summary/qr/other.png) | internal_review | [VIS-016](../../examples/rebirth-finance/visuals/desktop/transfer/qr/other.png) |
| [SUM-018 · İşlem özeti · Bağlantı doğrulanamadı · Durum doğrulanamadı](../../examples/rebirth-finance/visuals/desktop/summary/invalid/other-id.png) | internal_review | — |

### Mobil

| Görsel | Kullanım | Kaynaklar |
| --- | --- | --- |
| [VIS-001 · Cüzdan hareketi · ◷ Bekliyor](../../examples/rebirth-finance/visuals/mobile/transfer/wallet/pending.png) | internal_review | — |
| [VIS-002 · QR ödeme sonucu · ◷ Bekliyor](../../examples/rebirth-finance/visuals/mobile/transfer/qr/pending.png) | internal_review | — |
| [VIS-003 · Cüzdan hareketi · ✓ Ödendi](../../examples/rebirth-finance/visuals/mobile/transfer/wallet/completed.png) | internal_review | — |
| [VIS-004 · QR ödeme sonucu · ✓ Ödendi](../../examples/rebirth-finance/visuals/mobile/transfer/qr/completed.png) | internal_review | — |
| [VIS-005 · Cüzdan hareketi · × Başarısız](../../examples/rebirth-finance/visuals/mobile/transfer/wallet/failed.png) | internal_review | — |
| [VIS-006 · QR ödeme sonucu · × Başarısız](../../examples/rebirth-finance/visuals/mobile/transfer/qr/failed.png) | internal_review | — |
| [VIS-007 · Cüzdan hareketi · ? Durum doğrulanamadı](../../examples/rebirth-finance/visuals/mobile/transfer/wallet/other.png) | internal_review | — |
| [VIS-008 · QR ödeme sonucu · ? Durum doğrulanamadı](../../examples/rebirth-finance/visuals/mobile/transfer/qr/other.png) | internal_review | — |
| [SUM-001 · İşlem özeti · Cüzdan · Bekliyor](../../examples/rebirth-finance/visuals/mobile/summary/wallet/pending.png) | internal_review | [VIS-001](../../examples/rebirth-finance/visuals/mobile/transfer/wallet/pending.png) |
| [SUM-002 · İşlem özeti · Cüzdan · Ödendi](../../examples/rebirth-finance/visuals/mobile/summary/wallet/completed.png) | internal_review | [VIS-003](../../examples/rebirth-finance/visuals/mobile/transfer/wallet/completed.png) |
| [SUM-003 · İşlem özeti · Cüzdan · Başarısız](../../examples/rebirth-finance/visuals/mobile/summary/wallet/failed.png) | internal_review | [VIS-005](../../examples/rebirth-finance/visuals/mobile/transfer/wallet/failed.png) |
| [SUM-004 · İşlem özeti · Cüzdan · Durum doğrulanamadı](../../examples/rebirth-finance/visuals/mobile/summary/wallet/other.png) | internal_review | [VIS-007](../../examples/rebirth-finance/visuals/mobile/transfer/wallet/other.png) |
| [SUM-005 · İşlem özeti · QR ödeme · Bekliyor](../../examples/rebirth-finance/visuals/mobile/summary/qr/pending.png) | internal_review | [VIS-002](../../examples/rebirth-finance/visuals/mobile/transfer/qr/pending.png) |
| [SUM-006 · İşlem özeti · QR ödeme · Ödendi](../../examples/rebirth-finance/visuals/mobile/summary/qr/completed.png) | internal_review | [VIS-004](../../examples/rebirth-finance/visuals/mobile/transfer/qr/completed.png) |
| [SUM-007 · İşlem özeti · QR ödeme · Başarısız](../../examples/rebirth-finance/visuals/mobile/summary/qr/failed.png) | internal_review | [VIS-006](../../examples/rebirth-finance/visuals/mobile/transfer/qr/failed.png) |
| [SUM-008 · İşlem özeti · QR ödeme · Durum doğrulanamadı](../../examples/rebirth-finance/visuals/mobile/summary/qr/other.png) | internal_review | [VIS-008](../../examples/rebirth-finance/visuals/mobile/transfer/qr/other.png) |
| [SUM-009 · İşlem özeti · Bağlantı doğrulanamadı · Durum doğrulanamadı](../../examples/rebirth-finance/visuals/mobile/summary/invalid/other-id.png) | internal_review | — |

### Çoklu cihaz

| Görsel | Kullanım | Kaynaklar |
| --- | --- | --- |
| [VIS-017 · Adım 1 · Masaüstü cüzdan ve mobil QR · ◷ Bekliyor](../../examples/rebirth-finance/visuals/multi-device/transfer/RF-0042/1-pending.png) | internal_review | [VIS-009](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/pending.png) · [VIS-002](../../examples/rebirth-finance/visuals/mobile/transfer/qr/pending.png) |
| [VIS-018 · Adım 2 · Masaüstü cüzdan ve mobil QR · ✓ Ödendi](../../examples/rebirth-finance/visuals/multi-device/transfer/RF-0042/2-completed.png) | internal_review | [VIS-011](../../examples/rebirth-finance/visuals/desktop/transfer/wallet/completed.png) · [VIS-004](../../examples/rebirth-finance/visuals/mobile/transfer/qr/completed.png) |

Görünüm sürümü · 89d3f5570f20
