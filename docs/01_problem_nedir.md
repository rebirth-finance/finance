# 01 · Hangi problemi çözüyoruz?

**Çalışma sürümü v1.5 · Referans v1.0 · 22 Aralık 2026**

**22 Aralık 2026 · v1.5 · P01–P09.** Günlük işlerde deney günlüğü yükü ve tekrarlar görüldü. Doğrulama riske göre seçilir. Hedefler korunur. [Son denetim ve değişiklikler](../workspace/AUDIT.md)

**21 Aralık 2026 · [v1.4](https://github.com/rebirth-finance/finance/issues/11)** · P02, P05, P07. Eksik dizin görünümü yüzünden mevcut kaynaklar yok sanıldı. Artık erişim sınırı, kanıtın kaynağı ve sürümü belirtilir. PR ve ana dal kontrolleri tekrar edilir. Pilotlar kararları ve kanıtlarıyla arşivlenir. İlk dokuz hedef korunur.

**20 Aralık 2026 · [v1.3 değişiklik kaydı](https://github.com/rebirth-finance/finance/issues/8).** P03, P04 ve P07 kapsamında güncel kaydın önceki işlemin sonucu sayılabildiğini, eski veriyle hatanın geri döndüğünü gördük. P06 ve P07 kapsamında bir önceki başarı mesajı yanlış kareyi doğrulayabildi. [Kabul deneyleri](04_tek_promptla_x_yapma.md) bu üç riski kapsar. İlk dokuz hedef değişmedi.

**20 Aralık 2026 · v1.2 değişiklik kaydı.** P01 ve P04 için aynı kaynağa yazan cihazları, eski veriyi ve sonucu belirsiz yazmayı görevden çıkarma sorumluluğu eklendi. P05–P07 için taslak ile çalışan teslimin kanıtları ayrıldı. P08 ve P09 için inceleme ortamı ve ölçüm tanımı netleştirildi. İlk dokuz kabul koşulu ve [v1.0](v1.0/01_problem_nedir.md) korunur.

Bir ürün sahibi bir cümleyle iş istediğinde, yetkili bir ajan mevcut çalışmayı bulabilmeli, eksikleri kendisi fark edebilmeli, işi tamamlayabilmeli ve sonraki ajana kullanılabilir bir sonuç bırakabilmeli. Ürün sahibi aynı kararı tekrar anlatıyor, modeller arasında mesaj taşıyor veya eksik ekran görüntülerini tek tek hatırlatıyorsa hedefe ulaşamadık.

Bu kayıt Rebirth Finance ve sonraki projeler için geçerlidir. Rebirth Business örnekleri sorunu tarif ediyor. Yeni ürünlerin menüsünü, teknolojisini veya geliştirme sırasını belirlemiyor.

**19 Aralık 2026 · v1.1 değişiklik kaydı.** P01 ve P03 için karar ve bildirim sınırları, P06 ve P07 için cihaz bazında bulunabilirlik, P08 için [sektörden bağımsız deneme](_template/README.md) eklendi. İlk dokuz hedef korunuyor. Ek kontroller ayrı raporlanır. Pilot sonuçları henüz ölçülmedi.

## Neyi gözlemledik?

- Bağımsız bir işi tek taleple hızla bitirebilen ajanlar, ortak bir ürün içinde yeniden bağlam toplamak, çıktı taşımak ve ara onay beklemek için zaman harcayabiliyor. Gerçek bağımlılıklarla çalışma düzenimizin yarattığı beklemeleri ayırmak istiyoruz.
- Katalog ve web üretiminde ajan ürünün ne yaptığını okuyabiliyor. Ürünün kullanıldığı anı gösteren güncel malzeme bulamayınca tasarım başlıklara, metne ve şemalara yaslanıyor. Eksik görseli ilk fark eden kişi ürün sahibi oluyor.
- Kontrollü Git örneklerinde iki ayrı çalışma alanı aynı dosyayı sahiplendi. Başka bir örnekte iki dal ve mevcut testler başarılıyken QR ekranı bekleyen işlemi ödenmiş gösterdi. Bunlar yöntemle ilgili deneylerdir. Canlı üründe yaşanmış olaylar olarak sayılmayacak.

## İş bittiğinde neyi sınayacağız?

Aşağıdaki kimlikler v1.0 boyunca sabittir. Her satırın başlangıç durumu **ölçülmedi**. Hedefler, pilotta sınanacak kabul önerileridir. Geçmiş performansa ait sayısal veri yoktur.

| Kimlik | Sorun | Geçme koşulu ve kanıt |
|---|---|---|
| P01 | Teknik koordinasyon ürün sahibine kalıyor | Yetki içindeki örnek işte gereksiz yönlendirme ve elle mesaj taşıma sayısı sıfır. Görev geçmişini incele. |
| P02 | Oturum kapanınca iş kayboluyor | Geçmişi görmeyen ajan doğru sürümü bulur, sıradaki adımı tamamlar ve sonucu doğrular. Yeniden anlatım gerekmez. |
| P03 | Hedef, kod ve canlı durum karışıyor | Kapsamı veya yürürlük tarihi değişen bir kararda ajan geçerli kuralı, uygulama farkını ve etkilenen yerleri kanıtlarıyla gösterir. |
| P04 | Paralel işler birlikte yanlış sonuç veriyor | İki dalın birleşiminde ortak kural sınanır. Bilerek eklenen yanlış görünüm ve eksik ekran yakalanır. |
| P05 | Ürünün bütünü ya da tek özelliğin ayrıntısı bulunamıyor | Ajan hem genel haritayı hem bir yeteneğin karar, tüketici ve doğrulama geçmişini kaynaklarına bağlar. Planlanan ve ekransız işler kaybolmaz. |
| P06 | Ürün anlatılıyor ama gösterilemiyor | Ajan hatırlatma beklemeden güncel ürün sahnesini bulur veya üretir. Başka bir oturum bunu katalog ya da web taslağında doğru açıklamayla kullanır. |
| P07 | Belgeler ve görseller eskiyor | Bir davranış değişikliğinden sonra eski anlatım ve görsel güncel diye sunulmaz. Kasıtlı olarak eksik bırakılmış kanıt bulunur. |
| P08 | Düzen tek modele veya ürüne bağımlı | Başka model aynı kayıtlarla görevi devralır. Finans dışı bir örnekte çalışma ilkeleri sektör terimleri eklenmeden uygulanır. İki deneyi ayrı kaydet. |
| P09 | Süreç üretim hızını tüketiyor | Benzer kapsam ve riskteki işlerde ilk kullanılabilir sonuca kadar süre, bekleme, düzeltme ve kaçan hata karşılaştırılır. Karşılaştırma yoksa hız kazanımı iddia edilmez. |

## Görsel eksikliğin sınama örnekleri

| Kullanıcı neyi görmeli? | Sahnenin göstermesi gereken ilişki |
|---|---|
| Tezgâh çalışma ortamı | Aktif iş, operatörün yaptığı eylem ve sonucu aynı bağlamda |
| ERP'de eşzamanlı ticari işler | Birden fazla açık işlem ve kullanıcının aralarında geçişi |
| AI Mail karar kartları | İleti, öneri ve kullanıcının verebildiği karar |
| AI Contacts mobil deneyimi | Telefonda kişiyi bulma ve ilgili eyleme geçiş |
| AI Identity güvenlik deneyimi | İstek, kullanıcının seçimi ve sonuç, kişisel veriler görünmeden |
| AI Drive ilişkili belgeleri | Bir belgeden bağlı kayda ulaşma |
| Meridian analizi | İşletme sahibinin bir bulgudan karara ilerlemesi |
| Cihazlar arası devamlılık | Aynı örnek işin masaüstü ve mobilde korunan durumu |

Bu sahneler birer araştırma sorusudur. Ürünün bunları bugün sunduğu varsayılmaz. Gerçek kaynak yoksa eksikliği görünür tut.

## Başlangıcı koruma

Beş dosyanın birlikte saklanan v1.0 kopyasını değiştirme. Sonradan öğrenilenleri tarih, gerekçe ve etkilenen P kimliğiyle yeni sürüme ekle. Bir hedef değişirse ilk hedefe göre sonucu da koru. İlk karşılaştırma ölçümünü ilk gerçek görevde al.

[02 · Çözüm](02_cozum_nedir.md) · [03 · Uygulama düzeni](03_calisma_ortami_mimarisi.md) · [04 · Görev örnekleri](04_tek_promptla_x_yapma.md) · [05 · Sonuç karşılaştırması](05_vibe_coding_3_kural.md)
