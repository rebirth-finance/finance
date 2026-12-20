# RULE-APT-003 · Yazma sonucu ve liste yenilemesi ayrı bildirilir

20 Aralık 2026 · v1.2 · [Kararlar](../../../examples/randevu/README.md) · [PR #5 incelemesi](https://github.com/rebirth-finance/finance/pull/5)

Her yazma isteği istemcinin ürettiği tekil bir istek kimliği taşır. Sunucu uyguladığı isteği bu kimlikle kaydeder. Aynı kimlik yeniden gelirse ikinci kez yazmaz, ilk sonucu döndürür. Aynı kimlik farklı içerikle gelirse reddeder.

| Durum | Kullanıcının gördüğü | Kalıcı kayıt |
|---|---|---|
| Sunucu yazdı, yanıt geldi | Başarı ve sunucunun döndürdüğü kayıt | Bir yeni kayıt |
| Yazma başarılı, sonraki liste yenilemesi başarısız | Başarı korunur. Liste yenilenemediği ayrıca bildirilir ve "Listeyi yenile" sunulur. | Bir yeni kayıt |
| Sunucu kesin reddetti (çakışma, geçersiz girdi) | Ret nedeni. Liste yenilenemese de ret mesajı değişmez. | Değişmez |
| Yanıt kayboldu | Kesin ret gösterilmez. İstek kimliğiyle salt okunur doğrulama yapılır (`GET /api/requests/<kimlik>`). Uygulandıysa başarı, "kayıt sunucudan doğrulandı" notuyla. | Doğrulama yazmaz |
| Yanıt kayboldu, doğrulama da yapılamadı | "Sonuç doğrulanamadı" ve "Durumu kontrol et". Aynı bilgilerle yeniden gönderim aynı kimliği kullanır. | İkinci kayıt oluşmaz |
| Sunucuda isteğe ait kayıt yok | "Kaydedilmedi" ve "Aynı isteği yeniden gönder" (aynı kimlikle) | Yeniden gönderim en çok bir kayıt üretir |

[Uygulama](../../../examples/randevu/index.html) · [Sunucu](../../../examples/randevu/server.py) · [Sınır](../invariants/INV-APT-001.md)
