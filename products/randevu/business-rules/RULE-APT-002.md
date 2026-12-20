# RULE-APT-002 · Randevu değiştirme

20 Aralık 2026 · Sentetik örnek işletme · [Kararlar ve kapsam](../../../examples/randevu/README.md)

Mevcut bir randevunun yalnız tarihi ve saati değişebilir. Personel, hizmet ve müşteri aynı kalır. Kimlik korunur.

| Durum | Sonuç |
|---|---|
| Yeni aralık başka bir randevuyla [RULE-APT-001](RULE-APT-001.md) anlamında kesişiyor | Reddedilir. Randevu eski tarih ve saatinde kalır. Mesaj dolu randevuyu gösterir. |
| Yeni aralık yalnız randevunun kendi eski aralığıyla kesişiyor (10.00 → 10.15) | Kabul edilir. |
| İstemcinin gördüğü tarih ve saat kayıttakinden farklı (başka bir cihazda değişti) | Reddedilir (`stale`). Güncel değer gösterilir, kullanıcı yeniden dener. |
| Tarih ve saat aynı | Reddedilir (`unchanged`), kayıt dokunulmaz. |
| Randevu yok | Reddedilir (`not_found`). |
| Çalışma saati, çeyrek saat, tarih kuralları ihlal ediliyor ya da personel veya hizmet değiştirilmek isteniyor | Reddedilir, kayıt dokunulmaz. |

Her ret durumunda randevular ve sayaç değişmez. İstek kimliği taşımayan retlerde veri dosyası bayt düzeyinde aynı kalır. Kimlikli ilk rette yalnız `requests` alanına o kimliğin ret kaydı eklenir ([RULE-APT-003](RULE-APT-003.md)). [Hesaplama](../../../examples/randevu/schedule.py) · [Sınır](../invariants/INV-APT-001.md)
