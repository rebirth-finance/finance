# RULE-APT-003 · Yazma sonucu ve liste yenilemesi ayrı bildirilir

20 Aralık 2026 · v1.2 · [Kararlar](../../../examples/randevu/README.md) · [PR #5 incelemeleri](https://github.com/rebirth-finance/finance/pull/5) (ilk inceleme ve bağımsız tekrarda geciken yazma)

Her yazma isteği istemcinin ürettiği tekil bir istek kimliği taşır. **Her kimlik tam bir kez sonuçlanır.** Sunucu isteği uyguladığında da, kesin reddettiğinde de sonucu bu kimlikle kaydeder. Aynı kimlik yeniden gelirse ikinci kez yazmaz, ilk sonucu döndürür. Reddedilmiş bir isteğin geç gelen kopyası da aynı reddi alır; engel sonradan kalksa bile uygulanmaz. Aynı kimlik farklı içerikle gelirse reddeder.

Salt okunur doğrulama (`GET /api/requests/<kimlik>`) üç sonuç verir: uygulandı, reddedildi ya da `404`. **`404` yalnız sorgu anında sonuçlanmış bir istek olmadığını gösterir.** İstek yolda veya sunucuda bekliyor olabilir; kesin ret değildir.

| Durum | Kullanıcının gördüğü | Kalıcı kayıt |
|---|---|---|
| Sunucu yazdı, yanıt geldi | Başarı ve sunucunun döndürdüğü kayıt | Bir yeni kayıt |
| Yazma başarılı, sonraki liste yenilemesi başarısız | Başarı korunur. Liste yenilenemediği ayrıca bildirilir ve "Listeyi yenile" sunulur. | Bir yeni kayıt |
| Sunucu kesin reddetti (çakışma, geçersiz girdi) | Ret nedeni. Liste yenilenemese de ret mesajı değişmez. | Randevular değişmez; ret istek kimliğiyle kaydedilir |
| Yanıt kayboldu | Kesin ret gösterilmez. İstek kimliğiyle salt okunur doğrulama yapılır (`GET /api/requests/<kimlik>`). Uygulandıysa başarı, "kayıt sunucudan doğrulandı" notuyla. | Doğrulama yazmaz |
| Yanıt kayboldu, doğrulama da yapılamadı | "Sonuç doğrulanamadı" ve "Durumu kontrol et". Aynı bilgilerle yeniden gönderim aynı kimliği kullanır. | İkinci kayıt oluşmaz |
| Doğrulama `404` (sorgu anında sonuç yok) | **Belirsiz kalır.** "Henüz doğrulanamadı; kaydedilmediğini varsayma". Seçenekler: "Durumu kontrol et" (salt okunur) ve "Aynı isteği yeniden gönder" (aynı kimlik). | Geciken yazma sonradan uygulanabilir. Kontrol yazma yapmaz, yeniden gönderim en çok bir kayıt üretir. |
| Doğrulama, isteğin reddedildiğini bildirir | Kesin ret ve nedeni | Değişmez |

[Uygulama](../../../examples/randevu/index.html) · [Sunucu](../../../examples/randevu/server.py) · [Sınır](../invariants/INV-APT-001.md)
