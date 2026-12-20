# RULE-APT-001 · Aynı personelde çakışan randevu yok

20 Aralık 2026 · Sentetik örnek işletme · [Kararlar ve kapsam](../../../examples/randevu/README.md)

Bir randevu, personel, gün, başlangıç saati ve hizmet süresiyle tanımlanır. Aralık yarı açıktır: `[başlangıç, başlangıç + süre)`.

| Durum | Sonuç |
|---|---|
| Aynı personel, aynı gün, aralıklar kesişiyor | Reddedilir. Mesaj dolu randevunun personelini, gününü ve saatini gösterir. Mevcut randevu değişmez. |
| Aynı personel, bir randevunun bitişi diğerinin başlangıcı | Kabul edilir (10.00–10.30 ile 10.30–11.00). |
| Farklı personel, aynı saat | Kabul edilir. |
| Aynı personel, farklı gün | Kabul edilir. |
| Çeyrek saat dışı başlangıç, 09.00 öncesi başlangıç, 18.00 sonrası bitiş, geçersiz tarih veya eksik alan | Reddedilir, kayıt oluşmaz. |

Hizmet süreleri: saç kesimi 30 dk, sakal düzeltme 15 dk, saç boyama 90 dk. [Hesaplama](../../../examples/randevu/schedule.py) · [Sınır](../invariants/INV-APT-001.md)
