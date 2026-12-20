# RULE-LIST-001 · Liste bu tarayıcıda kalıcıdır

20 Aralık 2026 · Sentetik örnek · [Kapsam ve kararlar](../../../examples/alisveris-listesi/README.md)

| Koşul | Beklenen sonuç |
|---|---|
| Ürün eklenir, adedi değişir, işaretlenir veya silinir | Değişiklik önce tarayıcının yerel kaydına yazılır, ekran o kayıttan çizilir. |
| Sayfa kapatılıp yeniden açılır | Aynı ürünler aynı sırada ve aynı miktar ve işaretlerle gelir. |
| Miktar | Varsayılan 1 adet. 1–999 arası tam sayı kabul edilir. Boş, kesirli veya sınır dışı giriş listeyi değiştirmez. |
| Satırda + veya − | Yalnız ilgili ürünün miktarı bir adım değişir. 1’de azaltma, 999’da artırma kapalıdır. Silme ayrı kalır. Özet ürün satırlarını sayar. |
| Eski kayıt | Miktarsız satır 1 adet gösterilir. Salt okuma veriyi değiştirmez. |
| Ad boş veya yalnız boşluk | Ürün eklenmez, kayıt değişmez. Ad 80 karakterle sınırlıdır, fazla boşluk sadeleşir. |
| Yazma reddedilir veya depolama kapalı | Önceki kayıt korunur, ekran son kaydı gösterir ve kullanıcı “kaydedilemedi” bildirimini görür. Girilen ad ve miktar korunur. |

Kapsam dışı: hesap, sunucu, cihazlar arası aktarım. Liste yalnız aynı tarayıcı profilinde görünür. [Kayıt kodu](../../../examples/alisveris-listesi/list.js) · [Sınır](../invariants/INV-LIST-001.md)
