# RULE-APT-003 · Yazma sonucu ve liste yenilemesi ayrı bildirilir

20 Aralık 2026 · v1.2 · [Kararlar](../../../examples/randevu/README.md) · İncelemeler: [PR #5](https://github.com/rebirth-finance/finance/pull/5) (oluşturma) ve [PR #6](https://github.com/rebirth-finance/finance/pull/6) (değiştirme), ilk inceleme ve bağımsız tekrarda geciken yazma

Kural oluşturma ve değiştirme için aynıdır.

Her yazma isteği istemcinin ürettiği tekil bir istek kimliği taşır. **Her kimlik tam bir kez sonuçlanır.** Sunucu isteği uyguladığında da, kesin reddettiğinde de sonucu bu kimlikle kaydeder. Aynı kimlik yeniden gelirse ikinci kez yazmaz, ilk sonucu döndürür. **İlk sonuç, isteğin uygulandığı andaki kayıttır** ve kimlikle birlikte saklanır. Randevu sonradan başka bir istekle değiştiyse tekrar ve doğrulama, ilk sonucun yanında randevunun güncel hâlini de ayrıca döndürür. Kullanıcı ilk işlemin sonucunu ve güncel programı ayrı görür. Program güncel kayıtla çizilir, ilk sonuca geri sarılmaz. **Önceki sürümün yazdığı kayıtlarda ilk sonucun anlık görüntüsü yoktur; ilk sonuç uydurulmaz.** Doğrulama ve tekrar `appointment: null`, `result_known: false` ve güncel kaydı döndürür. Kullanıcı işlemin uygulandığını, ilk ayrıntının saklanmadığını ve güncel programı görür. Veri taşınmaz veya sıfırlanmaz, tekrar yazma yapmaz. Değiştirmede bu, tekrar isteğin `from` değeri artık bayat görünse de geçerlidir; uygulanmış bir taşıma "bayat" veya "değişmedi" diye reddedilmez. Reddedilmiş bir isteğin geç gelen kopyası da aynı reddi alır; engel sonradan kalksa bile uygulanmaz. Aynı kimlik farklı içerikle veya başka bir randevu için gelirse reddedilir.

Salt okunur doğrulama (`GET /api/requests/<kimlik>`) üç sonuç verir: uygulandı, reddedildi ya da `404`. **`404` yalnız sorgu anında sonuçlanmış bir istek olmadığını gösterir.** İstek yolda veya sunucuda bekliyor olabilir; kesin ret değildir.

| Durum | Kullanıcının gördüğü | Kalıcı kayıt |
|---|---|---|
| Sunucu yazdı, yanıt geldi | Başarı ve sunucunun döndürdüğü kayıt (taşımada yeni saat) | Bir yeni kayıt veya taşıma |
| Doğrulama veya tekrar, uygulanmış isteği bulur ama randevu sonradan başka bir istekle değişmiş | İlk işlemin sonucu (ör. "taşındı … 12.00–13.30") ve ayrıca "Güncel programda: … 16.00–17.30 (sonradan başka bir değişiklik uygulandı)". Program güncel saati gösterir. | Değişmez; tekrar geçmiş sonucu yeniden uygulamaz |
| Yazma başarılı, sonraki liste yenilemesi başarısız | Başarı korunur. Liste yenilenemediği ayrıca bildirilir ve "Listeyi yenile" sunulur. | Bir yeni kayıt veya taşıma |
| Sunucu kesin reddetti (çakışma, bayat ekran, geçersiz girdi) | Ret nedeni; taşımada "Randevu eski saatinde kaldı". Liste yenilenemese de ret mesajı değişmez. | Randevular ve sayaç değişmez. Kimlikli ilk rette yalnız `requests` alanına ret kaydı eklenir; kimliksiz ret ve aynı reddin tekrarı dosyayı bayt düzeyinde değiştirmez. |
| Yanıt kayboldu | Kesin ret gösterilmez; taşımada "eski saatte kaldı" denmez. İstek kimliğiyle salt okunur doğrulama yapılır. Uygulandıysa başarı, "kayıt sunucudan doğrulandı" notuyla. | Doğrulama yazmaz |
| Yanıt kayboldu, doğrulama da yapılamadı | "Sonuç doğrulanamadı" ve "Durumu kontrol et". Taşıma panelinin özeti "Son bilinen" olur. Aynı bilgilerle yeniden gönderim aynı kimliği kullanır. | İkinci kayıt oluşmaz |
| Doğrulama `404` (sorgu anında sonuç yok) | **Belirsiz kalır.** "Henüz doğrulanamadı; kaydedilmediğini varsayma". Seçenekler: "Durumu kontrol et" (salt okunur) ve "Aynı isteği yeniden gönder" (aynı kimlik). Taşımada özet "Son bilinen" olur. | Geciken yazma sonradan uygulanabilir. Kontrol yazma yapmaz, yeniden gönderim en çok bir kez uygulanır. |
| Uygulanmış istek önceki sürümün kaydında (ilk sonuç saklanmamış) | "…uygulanmış/kaydedilmiş. İlk işlemin ayrıntısı bu kayıtta saklanmamış. Güncel programda: …" | Değişmez; kontrol ve tekrar yazmaz |
| Doğrulama, isteğin reddedildiğini bildirir | Kesin ret ve nedeni | Değişmez |

[Uygulama](../../../examples/randevu/index.html) · [Sunucu](../../../examples/randevu/server.py) · [Sınır](../invariants/INV-APT-001.md)
