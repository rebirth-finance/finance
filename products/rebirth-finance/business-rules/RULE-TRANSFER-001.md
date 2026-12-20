# RULE-TRANSFER-001 · İşlem durumunun gösterimi

**Dahili örnek · D01** · [Cüzdan](../areas/wallet.md), [QR ödeme](../areas/qr.md) ve [işlem özeti](../areas/summary.md)

Kullanıcı işlem durumunu açtığında aynı örnek işlem için her görünümde aynı metin gösterilir. Aşağıdaki bağlantılar beklenen sonucu iki cihazda gösterir.

| Girdi | Görünen metin | Masaüstü | Mobil |
|---|---|---|---|
| pending | Bekliyor | [Cüzdan](../../../examples/rebirth-finance/visuals/desktop/transfer/wallet/pending.png) | [QR](../../../examples/rebirth-finance/visuals/mobile/transfer/qr/pending.png) |
| completed | Ödendi | [Cüzdan](../../../examples/rebirth-finance/visuals/desktop/transfer/wallet/completed.png) | [QR](../../../examples/rebirth-finance/visuals/mobile/transfer/qr/completed.png) |
| failed | Başarısız | [Cüzdan](../../../examples/rebirth-finance/visuals/desktop/transfer/wallet/failed.png) | [QR](../../../examples/rebirth-finance/visuals/mobile/transfer/qr/failed.png) |
| Diğer | Durum doğrulanamadı | [Cüzdan](../../../examples/rebirth-finance/visuals/desktop/transfer/wallet/other.png) | [QR](../../../examples/rebirth-finance/visuals/mobile/transfer/qr/other.png) |

[Karar geçmişi](../../../examples/rebirth-finance/PILOT.md) · [Kabul tablosu](../../../docs/04_tek_promptla_x_yapma.md) · [Özet bağlantısı](RULE-SUMMARY-001.md) · [INV-001](../invariants/INV-001.md)
