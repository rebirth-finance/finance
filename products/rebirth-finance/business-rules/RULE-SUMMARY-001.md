# RULE-SUMMARY-001 · Özet bağlantısının yorumlanması

**Dahili örnek · P04** · [İşlem özeti](../areas/summary.md)

Bağlantıdan id, view ve state okunur. Her biri bir kez bulunmalı ve boş olmamalı. Yalnız RF-0042 ile wallet veya qr kabul edilir. Başka alanlar yok sayılır.

- Geçerli bağlantıda görünüm adı ve örnek ayrıntılar gösterilir. Tanınmayan, boş olmayan durumda ayrıntılar kalır, durum doğrulanamaz.
- Eksik, boş veya tekrarlı alan, farklı işlem ya da tanınmayan görünüm varsa tutar ve ayrıntılar gizlenir. Ekranda sabit örnek kimliği kalır, bağlantı hatası açıklanır.

Bu davranış sentetik örnek içindir. Bağlantıyı düzenleyen kişi gösterilen durumu değiştirebilir.

[Görev sözleşmesi](../../../examples/rebirth-finance/P04.md) · [Uygulama](../../../examples/rebirth-finance/ozet.html) · [Durum metinleri](RULE-TRANSFER-001.md) · [INV-001](../invariants/INV-001.md)
