# 03 · Çalışma ortamı mimarisi

**Çalışma sürümü v1.5 · Referans v1.0 · 22 Aralık 2026**

## Ortak standart ve ürün sınırı

Yeni ürün başlangıcında kullanılan standart sürümünü ana kayda bağla. Ürün kararları kendi kapsamında kalır. Ortak sözleşmenin sahibi, sürümü ve ürünler arası tüketicileri kaynaktan izlenir. Kullanım yerlerini koddan ve sözleşmeden bul, görünmeyen bağımlılıkları ayrıca kaydet. Mevcut biçim, tip ve mimari sınır kontrollerini kullan. Ortak değişikliği diğer ürünlere doğrulamadan yayma.

Koordinatör ajan mevcut görevi paylaşır, dal ve sorumlulukları ayırır, birleşik kanıtı toplar. GitHub yorumu başka bir ajanı kendiliğinden başlatmaz. Tetikleme veya erişim eksikse devir durumunu açık bırak. Ürün sahibinden mesaj taşımasını isteme.

## Ortak davranışın sınırı

[Örtük gereksinimleri](02_cozum_nedir.md) görevdeki gerçek tüketicilere uygula. Değişmez aynı kaynağa yazan bütün istemcileri kapsar. Kararın verildiği katmanda eşzamanlılık ve tekrarlı isteği, ekranda ise kullanıcının gördüğü sonucu sına. Kalıcı kaydın değişip değişmediğini bağımsız oku. Yetkili kayıt, istemcideki eski kopya ve ekrandaki bildirim farklı olabilir. [Kod, kanıt ve kurulum yolları](../workspace/GUIDE.md) çalışma alanında tanımlıdır.

Yeni bir oturumun ilk sorusu “Bu işin doğru kaynağı nerede?” olmalı. Başlangıç belgesi bu soruyu cevaplar. Ajanın bütün geçmişi yüklemesi gerekmez.

## İşlem geçmişi ve güncel kayıt

| Soru | Yetkili kanıt | Çelişkiyi yakalayan kontrol |
|---|---|---|
| İlk işlemde ne oldu? | O işlemle ilişkilendirilmiş kalıcı sonuç veya doğrulanabilir geçmiş | Sonraki değişiklikten sonra sorgu ve aynı isteğin tekrarı ilk sonucu korur. İkinci kez yazılmaz. |
| Şimdi ne geçerli? | Güncel kaydın yetkili okuması | Geçmişi göstermek güncel listeyi geriye almaz. Okuma başarısızsa son bilinen durum işaretlenir. |
| Ekran hangi olayı gösteriyor? | Beklenen örnek işlem, görünür bildirim ve ilgili satır ya da ayrıntı | Önceki başarı bildirimi yeni olay için kanıt olamaz. |

Kural değişince aynı kapsam ve sürümde kuralı, sözleşmeyi, uygulamayı, testin gerçekten karşılaştırdığı alanları, test çıktısını ve kullanıcıya dönük anlatımı karşılaştır. Örneğin bir ret işlem günlüğüne yazılabilir. Bu durumda korunan iş kaydını ve sayacı ayrı doğrula, izin verilen günlük ekini ayrıca sına. Tüm dosyanın değişmediğini ancak bunu ölçtüğün koşulda söyle. Fark sürüyorsa etkilenen kanıtı ve tüketicilerini açık bırak.

## Başlangıç noktası

Mevcut projenin ana belgesine ürün amacı, yeteneklerin adresi, görev kaynağı, çalıştırma ve doğrulama yolları ile yetki sınırlarını bağla. Projeye özgü ajan talimatları aynı kaynağa yönelsin. Örnek yollar aşağıdadır. Eşdeğer bir kayıt varsa onu kullan. Boş klasörler açma.

| Kaynak | Asıl bilgi | Güncelleme anı |
|---|---|---|
| README.md | Başlangıç yolları ve komutlar | Yol veya komut değişince |
| PRODUCT.md | Amaç, kullanıcı, kapsam ve vaatler | Onaylanmış ürün tercihi değişince |
| decisions/ | Kararın gerekçesi, kapsamı, yürürlüğü ve istisnaları | Kalıcı tercih yapıldığında |
| capabilities/ | Yeteneğin kimliği, niyeti, ilişkileri ve kaynak bağlantıları | Yetenek planlanınca veya ilişkileri değişince |
| Modülün kendi sözleşmesi | Tüketicilere sunulan arayüz | Arayüz değişince |
| tests/ ve ortak davranış testleri | Kuralın hangi durumda nasıl sınandığı | Davranış, tüketici veya hata örneği değişince |
| Tasarım, araştırma ve medya kaynakları | Düzenlenebilir asıl çalışma, kanıt ve kullanım koşulu | Yeniden kullanılabilir çıktı oluşunca |
| Görev, dal ve PR | Devam eden iş, sonuç, doğrulama ve devir | İlerleme, kesinti veya teslim anında |
| Dağıtım ve gözlem kayıtları | Ortam, etkin sürüm ve görülen davranış | Yayın, açma, kapama veya geri almada |

**Özetler** ilgili kaynaklardan istek üzerine veya otomatik çıkarılır. CAPABILITIES.yaml yetenekleri, CURRENT_STATE.md aktif işleri, API haritası sözleşmeleri gösterebilir. Her görünüm kapsadığı sürümü veya tarihi belirtir. Özet elle tutulan ikinci bir kayıt haline gelmez. Harita yoksa kaynaklar doğrudan aranır.

## Karar ve çelişki örneği

Bir kararın kimliği, kapsamı, onay durumu, gerekçesi, yürürlük aralığı ve varsa değiştirdiği karar kaydedilir. Örneğin D003 yalnızca kurumsal hesaplarda D002'yi değiştiriyorsa bireysel hesaplarda D002 geçerliliğini koruyabilir. Satır numaraları yerine kalıcı kimlik kullan.

Fark bulunursa önce aynı kapsam, sürüm ve ortamın karşılaştırıldığını doğrula. Henüz yürürlüğe girmeyen hedefi mevcut hatadan ayır. Tekrarlanabilir örneği, etkisini ve sonucunu görevde kaydet. AI yorumunu kanıt bulunana kadar şüphe olarak tut. Kritik, doğrulanmamış bir davranış için olumlu kabul verme.

### Ne zaman bildirilecek?

| Gözlem | Eylem |
|---|---|
| Farkı açıklayan geçerli bir istisna, tarih veya farklı kullanıcı kapsamı var | Gerekçeyi bağla ve devam et. |
| Ortamlar veya sürümler farklı | Aradaki farkın beklenip beklenmediğini dağıtım hedefinden kontrol et. Yanlış sürüm yayına çıkmış olabilir. |
| Ciddi zarar ihtimali veya yanlış dış yayın söz konusu | Etkilenen işlemi beklet, riski ve kanıt düzeyini hemen bildir. Bağımsız işleri sürdür. |
| Doğrulanmış, yerel ve geri alınabilir teknik hata | Yetki içinde düzelt, tekrar sına ve teslimde özetle. |
| Belirsizlik yalnız ürün tercihiyle giderilebilir | Seçenekleri sonuçlarıyla sor. Çözümsüz iddiayı yayımlama. |

## Birleştirme ve arşiv

Gerçek değişiklikte hedef dal ve kapsamı baştan belirle. İlgili kontrollerin güncel birleşim sonucunu, açık riskleri ve yetkiyi doğrula. Bağımlı PR’larda önce tabanı değerlendir, ardından üst dalı güncel hedefe karşı tekrar sına. Otomatik kontrol ürün kabulü veya birleştirme yetkisi vermez.

Deney tamamlanınca sonuçları, kalıcı commit bağlantılarını ve açık sınırları kaydet. Pilot PR’larını bağımlı olandan başlayarak birleştirmeden kapat. Dalları sakla ve uzak uçları doğrula. Daha sonra kullanılacak parçayı ayrı bir görevde güncel ana dal üzerinde incele. [Pilot kayıtları](../workspace/STATUS.md)

## Paralel çalışma ve kesinti

- Her görev için dalı, etkilenen davranışı ve ortak tüketicileri belirt. Koordinasyonu üstlenen ajan aynı yetenekteki diğer işleri görünür kılar. Ayrı çalışma alanlarındaki bir Markdown satırı eşzamanlı kilit sağlamaz.
- Ortak bir değişiklikte üretici ile tüketicinin aynı örneğe verdiği sonucu kontrol et. Güncel birleşik sürümde testi yeniden çalıştır. Beklenen ekranları hem haritadan hem gerçek rota ve kullanım yerlerinden denetle.
- Oturum kapanırken değişiklikleri devam edecek kişinin erişebildiği yerde sakla. Görev kaydına şu kısa biçim yeterlidir.

> Amaç — QR ve cüzdanda aynı durum.  
> Sürüm — Dal ve değişiklik bağlantısı.  
> Son kanıt — Cüzdan kontrolü geçti. QR henüz sınanmadı.  
> Sıradaki adım — Örnek işlemi QR ekranında aç ve görünen metni doğrula.  
> Açık karar — Yok.

## Görsel ve deneyim hafızası

**Sahneyi tarif et.** Kullanıcı kim, ne yapmak istiyor, hangi veriyi görüyor, ne yapıyor ve sonuç ne? Sadece ekranın adı, bir katalog yazarının doğru anı seçmesi için yetersizdir.

**Kaynağı seç.** Çalışan üründe örnek durumu aç. Gerçek kişisel veya ticari veri yerine sentetik veri kullan. Temiz ekran görüntüsünü sakla. Hareket anlam taşıyorsa önce ve sonra görüntüleri ya da kısa kayıt ekle. Cihazlar arasında aynı örnek kayıt ve tutarlı zaman çizgisi kullan.

**Doğru etiketle.** Gerçek ürün, prototip ve konsept farklı olgunluk düzeyleridir. Yaşam sahnesi veya cihaz kompozisyonu sunum biçimidir. Bir prototipi cihaz çerçevesine koymak onun olgunluğunu değiştirmez. Üretilmiş ortamı gerçek müşteri kullanımı gibi anlatma.

### Cihaza göre arşivleme

Her ürünün orijinal görüntülerini cihaz bazında ayır. Önerilen yol `visuals/<ürün>/<cihaz>/<yetenek>/<sahne>/<dosya>`. Fiziksel depoda taşımak gerekmiyorsa aynı ayrımı dizinde filtrelerle sağla. Bir görselin tek aslı olsun.

| Cihaz | Anlamı |
|---|---|
| desktop | Masaüstü veya dizüstü arayüzü |
| mobile | Telefon arayüzü |
| tablet | Doğrulanmış tablet yerleşimi, ürün destekliyorsa |
| multi-device | Birden fazla cihazın birlikte göründüğü nihai kompozisyon |
| none | Belirli bir cihaz göstermeyen marka veya ortam görseli |

Cihaz, işletim sistemi ve uygulama yüzeyi ayrı alanlardır. Örneğin mobil tarayıcıdaki cüzdan için `mobile / web / wallet` kullan. Görüntü oranından cihaz çıkarma. Dikey bir afişte masaüstü ekranı bulunabilir. Masaüstü kırpması mobil deneyimin kanıtı sayılmaz.

Aynı sahnenin farklı cihazlardaki özgün dosyalarına ayrı kimlik ver. Ortak sahne kimliğiyle eşleştir. Aynı anı gösteren alternatiflerde durum aynı kalır. Cihazlar arasında devam eden işte örnek kayıt kimliği ve adım sırası korunur. Birleşik kompozisyonun kaydı asılların kimliklerini içerir. Bir asıl değiştiğinde ilişkili kompozisyonu tekrar incele.

**Örnek dizin kaydı.** Aşağıdaki yollar ve değerler örnektir. Gerçek ürün varlığı veya kullanım izni göstermez. Ortak alanlar alt dosyalar için geçerlidir.

```yaml
product: demo
capability: transfer
scene_id: SC-001
sample_record: demo-042
maturity: prototype
locale: tr-TR
allowed_use: [internal_review]
reproduce: "Demo 042 kaydını aç ve iki adımı sırayla göster"
assets:
  - id: VIS-001
    device: mobile
    platform: ios
    surface: wallet
    step: 1
    state: pending
    source_revision: demo-ios-01
    file: visuals/demo/mobile/transfer/SC-001/pending.png
    alt: "Telefonda işlem bekliyor."
  - id: VIS-002
    device: desktop
    platform: web
    surface: wallet
    step: 2
    state: completed
    source_revision: demo-web-02
    file: visuals/demo/desktop/transfer/SC-001/completed.png
    alt: "Aynı işlem masaüstünde tamamlandı."
  - id: VIS-003
    device: multi-device
    sources: [VIS-001, VIS-002]
    file: visuals/demo/multi-device/transfer/SC-001/sequence.png
    alt: "Telefon ve masaüstünde işlemin ardışık iki anı."
```

Desteklenen cihazları ürün kaynağından bul. Her önemli sahne için cihaz başına güncel, eksik, eski veya uygulanamaz ayrımını çıkar. Eksik olanı izinli demodan üret. Ürünün desteklemediği cihaz için uydurma görsel üretme. Gerekiyorsa tema, çözünürlük, yön ve dil ile filtrele. Temiz görüntü, cihaz çerçeveli sunum ve video farklı biçimlerdir.

**Güncelliğini koru.** Ekran, metin, davranış veya izin değiştiğinde bağlı varlıkları kontrol et. Eski görseli tarihsel kayıt olarak tutabilirsin. Güncel tanıtım için seçme. İzin belirsizse harici kullanıma çıkarma. Büyük dosyalar ayrı depoda tutulabilir. Sonraki oturumun bağlantıyı açabildiğini doğrula.

[04 · Tek talepten teslimata](04_tek_promptla_x_yapma.md)
