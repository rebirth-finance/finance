# RULE-LIST-001 · Liste bu tarayıcıda kalıcıdır

20 Aralık 2026 · Sentetik örnek · [Kapsam ve kararlar](../../../examples/alisveris-listesi/README.md)

| Koşul | Beklenen sonuç |
|---|---|
| Ürün eklenir, işaretlenir veya silinir | Değişiklik önce tarayıcının yerel kaydına yazılır, ekran o kayıttan çizilir. |
| Sayfa kapatılıp yeniden açılır | Aynı ürünler aynı sırada ve aynı işaretlerle gelir. |
| Ad boş veya yalnız boşluk | Ürün eklenmez, kayıt değişmez. Ad 80 karakterle sınırlıdır, fazla boşluk sadeleşir. |
| Yazma reddedilir veya depolama kapalı | Önceki kayıt korunur, ekran son kaydı gösterir ve kullanıcı “kaydedilemedi” bildirimini görür. Yazılan ad kutuda kalır. |

Kapsam dışı: hesap, sunucu, cihazlar arası aktarım. Liste yalnız aynı tarayıcı profilinde görünür. [Kayıt kodu](../../../examples/alisveris-listesi/list.js) · [Sınır](../invariants/INV-LIST-001.md)
