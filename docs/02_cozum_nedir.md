# 02 · Çözüm ve sınırları

**Çalışma sürümü v1.5 · Referans v1.0 · 22 Aralık 2026**

## İşin sınırı

Talebin türünü, kullanıcı sonucunu ve kabul örneğini belirle. Fikir için karar vermeye yetecek bulgu, taslak için incelenebilir örnek, prototip için çalışan sınırlı akış, yayın için ilgili operasyon kanıtı gerekir. Güvenliği veya istenen sonucu bozan eksiği gider. Kapsam dışı iyileştirmeyi sonraki işe bırak. Teknik ayrıntıları ürün sahibine taşıma.

## Ajanın keşfetmesi gereken koşullar

Ürün sahibi sonucu tarif ettiğinde ajan, bu sonucu bozabilecek koşulları kendisi araştırır. Aynı veriye kimler hangi cihazlardan erişiyor? İki kullanıcı aynı anda yazarsa hangi kaynak karar veriyor? Eski bir ekrandan gönderilen değişiklik, tekrar deneme ya da kesilen bağlantı kullanıcıya ve kalıcı kayda ne yapıyor?

İlgili olanları mevcut ürün kararlarına bağla. Uygulanabilir teknik çözümü seç ve gerekçesini kaydet. Örneğin aynı personelin iki kez ayrılmasını engellemek için bütün cihazların aynı yetkili kayıt üzerinden çakışma denetimi yapması gerekir. Bunun için ürün sahibinden altyapı seçmesini isteme. Ticari sonuç değişiyorsa veya yetkin yetmiyorsa o kararı açık bırak.

**Bir işlemin sonucunun doğrulanamaması, işlemin başarısız olduğu anlamına gelmez.** Yazma yanıtını sonraki liste yenilemesinden ayrı değerlendir. Kesin başarıyı koru, kesin reddin gerekçesini göster. Yanıt kaybolduğunda belirsizliği açıkla, kayıt durumunu doğrula ve aynı işlemi körlemesine tekrarlama.

**İşlemin o anki sonucu ve kaydın bugünkü durumu ayrı olgulardır.** Sonraki bir değişiklik ilk işlemin sonucunu değiştirmez. Sonucun bilinen kısmını göster. Örneğin işlemin uygulandığı kanıtlıysa bunu belirt, geçmiş ayrıntı eksikse açıkça söyle. Güncel değeri geçmişe taşıma.

**Önceki sürümün verisi de kapsam içindedir.** Kalıcı biçim veya okuma davranışı değişiyorsa önceki desteklenen sürümün ürettiği örneği yeni sürümde aç. Desteklenmeyen geçişi açıkça bildir, veriyi sessizce silme. İlk sürümde veya kalıcı verisi olmayan işte bu deney gerekmez.

**Görsel, anlattığı olayı kanıtlamalıdır.** Ajan doğru işlem, içerik ve ekran durumunun birlikte görüldüğünü doğrular. Doğrulanamayan kareyi aday olarak tutar ve bağlı sunumlara güncel kaynak diye taşımaz.

Her ürün, yeni bir ajanın çalışmaya başlayabileceği kadar açık kaynaklar ve yaptığı işi sınayabileceği örnekler taşır. Projenin içine giren ajan, önceki sohbetleri aramadan kullanıcıya ne sunulduğunu, hangi kararların geçerli olduğunu ve sıradaki işi bulur.

## Erişim ve kanıt

Bir kaynak için **mevcut**, **mevcut değil** veya **doğrulanamadı** de. Hedef sürümü, doğru yolu ve erişebildiğin kapsamı belirt. Doğrudan dosyayı ve o sürümdeki dizin ağacını kontrol et. Ad değişikliği, başka dal, büyük harf farkı ve eksik liste olasılığını araştır. Yokluk ancak yeterli kapsamda doğrulanır. Yetki hatası, eksik sayfa veya zaman aşımında hükmü açık bırak. Bu gerekçeyle kaynağı yeniden oluşturma veya bağlantıyı kaldırma.

Bir testi kendin çalıştırdıysan sürümü, komutu, ortamı ve sonucu yaz. Başkasının çalışmasını kullanıyorsan eşleşen sürümün doğrulanabilir çıktısına bağlantı ver ve kaynağını ayır. Yalnız PR açıklamasını gördüysen bunu yazarın beyanı olarak aktar. Çalışmayan, atlanan, bekleyen veya başka sürümde geçen test için bu sürümde başarı bildirme.

## Aldığımız kararlar

| [Sorun](01_problem_nedir.md) | Uygulanacak çözüm | Özellikle kaçınacağımız yaklaşım |
|---|---|---|
| P01, P09 | Ajan araştırmayı, teknik uygulamayı, doğrulamayı ve kaydı üstlenir. Geri alınabilir seçimleri gerekçesiyle yapar. | Her ara çıktıyı ürün sahibine onaylatmak |
| P02, P08 | Açık metin, taşınabilir dosyalar, sürüm ve görev bağlantıları kullanılır. | Sohbet belleğine veya tek sağlayıcının özel aracına bağımlılık |
| P03, P07 | Her temel olgunun yetkili kaynağı belirlenir. Hedef ve gözlenen davranış arasındaki fark görünür tutulur. | Son değişen dosyayı her durumda doğru saymak |
| P04 | Birden çok yerde geçerli davranış, tüketiciler ve kullanıcının gördüğü sonuç birlikte sınanır. | İki ajanın onayını veya yeşil birim testlerini yeterli saymak |
| P05 | Ürün haritası yetenekleri ve ilişkileri gösterir. Ayrıntılar gerektiğinde kaynağından okunur. | Menüden bütün ürünü çıkarmaya çalışmak |
| P06, P07 | Ürün değiştiğinde yeniden kullanılacak deneyim örnekleri de değerlendirilir. | Katalog hazırlanacağı gün bütün ekranları tekrar aramak |

## Ürün sahibi ne yapar, ajan ne yapar?

Ürün sahibi amacı, önceliği, ticari tercihleri ve yetki sınırlarını belirler. Ajan açıkça verilen kararı kayda geçirir. Kararın belgesini yazma veya başka bir modele taşıma işini ürün sahibine geri vermez.

Ajan bir eksik gördüğünde önce ilgili kaynakları arar. Mevcut kararla çözülebilen ve yetkisi içinde kalan işi tamamlar. Örneğin katalogda eksik kalan bir ekranı çalışan demodan alabilir. Henüz sunulmayan bir özelliği tanıtıma ekleyemez. Yeni ürün tercihi, sonucu değiştiren çözümsüz belirsizlik veya eksik yetki varsa seçenekleri ve etkilerini tek soruda toplar. Bağımsız işleri sürdürür.

### Bir tercih ne zaman onaylanır?

Ürün sahibi görevde veya yanıtında açık bir seçim yaptıysa ajan kapsamını, kaynağını ve varsa yürürlük tarihini kaydeder, yeniden onay istemez. “Mobilde tutarı gizle” bir karardır. “Mobilde gizlesek mi?” değerlendirme talebidir. “İki seçeneği prototipte dene” yalnızca deneme yetkisi verir. Ajanın önerisi ürün sahibinin kararı gibi kaydedilmez. Tasarım onayı kendiliğinden yayın izni vermez.

## Unutulması kolay olan ne?

Ajan teslimden önce **bir sonraki kullanım anını** düşünür. Üretilen şey yarın başka bir işte nasıl kullanılacak? Aşağıdaki örneklerden işe yarayanı seçer. Her görevde hepsini üretmek gerekmez.

| Bugünkü iş | Yarın zaman kazandıracak çıktı |
|---|---|
| Ar-Ge | Kaynak, erişim tarihi, belirsizlik, elenen seçenek ve gerekçesi |
| Tasarım | Düzenlenebilir asıl dosya, bileşen bağlantısı, boş, hata ve bekleme halleri |
| Çalışan özellik | Yeniden kurulabilen örnek durum, sentetik veri, başlatma komutu ve beklenen sonuç |
| Görsel deneyim | Temiz ekran kaydı, etkileşim sırası, alternatif metin ve izin verilen kullanım |
| Pazarlama | İddianın dayanağı, hedef kitle, kullanılabilecek sahne ve güncellik koşulu |
| Hata düzeltmesi | Hatayı tekrar gösteren en kısa örnek ve düzeltmeyi koruyan test |
| Yarım iş | Erişilebilir son sürüm, son doğrulama ve ilk yapılacak adım |

## Otomasyon ne zaman gelir?

İlk gerçek iş için özel bir yönlendirme motoru, merkezi kilit servisi veya gösterge paneli beklenmez. Var olan araç kullanılabiliyorsa ondan yararlanılır. Tekrarlanan bir eksik ya da ciddi bir hata ihtimali ortaya çıktığında en küçük etkili kontrol eklenir. Hangi sorunu çözdüğü ve işe yarayıp yaramadığı bir sonraki teslimde sınanır.

Bu standart ürün mimarisini belirlemez. Veritabanı, çalışma zamanı AI servisleri, menü, lisans modeli ve canlıya çıkış kararları kendi ürünlerinin gerekçeleriyle ele alınır.

[03 · Kaynaklar ve çalışma ortamı](03_calisma_ortami_mimarisi.md)
