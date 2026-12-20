# 05 · Vibe coding hızını koruyan üç kural

**Çalışma sürümü v1.4 · Referans v1.0 · 21 Aralık 2026 · Sonuç formu boş**

## Düzeltme sayımının ortak tanımı

İlk doğrulanmış kullanılabilir çıktıdan önceki her başarısız denetimden sonra yapılan düzeltme turunu da gerçekleştiği anda fix olarak kaydet. Aynı sebeple aynı turda değişen çok sayıda dosya tek düzeltmedir. Kodu, testi veya ortamı düzelttiğini notta belirt. Kodu değiştirmeden aynı deneyi yeniden çalıştırmak yeni düzeltme sayılmaz.

first, görevde istenen çekirdek sonucun kabul örneğiyle ilk doğrulandığı andır. PR'ın açılışı ve nihai kabul ayrı olaylardır. Araç first öncesini ve sonrasını ayrı sayar. Eksik veya geriye dönük kaydı karşılaştırmadan çıkar. Yeni istekler düzeltme değildir. Kabulden sonra bulunan hatayı escaped ile ayrıca kaydet. [Araç ve deney koşulları](../workspace/GUIDE.md).

## 1. Ürün sahibine koordinasyon işi bırakma

Hedefi al, kaynakları bul, yetkin içindeki işi bitir. Model değişiminde bağlamı kayıtlar taşısın. Gerçek bir tercih veya yetki gerektiğinde etkisini açıklayarak sor. Teknik engeli araştırmadan kullanıcıya aktarma. Gereksiz soruları azaltırken gerekli sorulara kota koyma.

**Uyarı işareti.** Ürün sahibi bir ajanın çıktısını diğerine aktarıyor, aynı kararı yeniden anlatıyor ya da eksik bir ürün sahnesini ilk fark eden kişi oluyor.

## 2. Bir sonraki kullanım için iz bırak

Kalıcı kararın gerekçesini, yeniden kullanılacak kaynağı ve son doğrulamayı bulunabilir tut. Görsel değiştiğinde ona bağlı katalog ve web kullanımını düşün. Güncel durumu asıl kayıtlardan çıkar. Her özellik için aynı belge paketini açma.

**Uyarı işareti.** İkinci ajan doğru ekranı tekrar üretmek için sıfırdan araştırma yapıyor veya eski prototipi güncel ürün sanıyor.

## 3. Risk kadar doğrula, kanıtla teslim et

Basit fikir üretiminde hızlı ilerle. Ortak davranış değiştiğinde tüketicileri, kapsamı ve görünen sonucu sına. Hatalı örneğin kontrolü gerçekten bozduğunu göster. Yeni bir süreç eklemeden önce hangi somut hatayı veya beklemeyi azaltacağını belirt.

**Uyarı işareti.** Testler yeşil ama kullanıcı yanlış sonuç görüyor. Ya da küçük bir iş, gereksiz ara onaylar yüzünden bekliyor.

---

## Teslimden önce ajanın beş sorusu

1. Kullanıcı açısından ne değişti, istenen sonuç elde edildi mi?
2. Geçerli bir karar alındı mı, gerekçesi ve kapsamı kaydedildi mi?
3. Ortak davranış, sözleşme veya tüketici etkilendi mi? Kural, testin ölçtüğü alan ve açıklama aynı şeyi mi söylüyor?
4. Sonuç hangi sürümde, hangi kanıtla doğrulandı? Doğrudan ölçüm, aktarılan sonuç ve erişim sınırı ayrıldı mı? Önceki veride ilk sonuç ve güncel durum ayrılıyor mu? Eksik kalan ne?
5. Başka bir oturum işi sürdürebilir, ilgili görseli veya örnek durumu yeniden kullanabilir mi? Görüntü doğru işlemi ve beklenen son hâli gösteriyor mu?

Mevcut görev kaydında tek satır yeterlidir. **Örnek** — P06 · Mobil sahne yenilendi · Kaynak ve kullanım izni bağlantısı · Eski görüntü arşivlendi · Masaüstü henüz doğrulanmadı.

Sadece “kontrol edildi” yazılması geçme kanıtı sayılmaz. İlk değerlendirmede bir teslimi başka bir oturumdan açıp kaydı doğrula. Tekrarlayan eksiklik görülürse önce kaynağı düzelt, ardından gerekiyorsa küçük bir otomatik kontrol ekle.

## İş sonunda başlangıçla karşılaştırma

Bu bölümü sonuç kaydına kopyala. [İlk problem tanımlarını](01_problem_nedir.md) ve v1.0 paketini değiştirmeden sakla. İlk gerçek teslimde ara değerlendirme, iş tamamlandığında son değerlendirme yap. İş bir haftayı aşarsa ilk hafta sonunda tek sayfalık ara sonuç çıkar.

**Proje / görev** — …  
**Başlangıç ve sonuç sürümleri** — …  
**Tarih aralığı, model ve kullanılan ortam** — …  
**İstenen çıktı ve kapsam dışı işler** — …

| Hedef | Aranacak kanıt | Gözlenen sonuç ve bağlantı | Hüküm |
|---|---|---|---|
| P01 · Özerklik | Gereksiz yönlendirme ve elle devir sayısı | — | Ölçülmedi |
| P02 · Devamlılık | Yeni oturumun ilk doğrulanmış katkısı | — | Ölçülmedi |
| P03 · Karar doğruluğu | Kapsam, yürürlük ve değişiklik etkisi | — | Ölçülmedi |
| P04 · Paralellik | Birleşik sürüm ve hatalı örnek sonuçları | — | Ölçülmedi |
| P05 · Keşif | Genel harita ve tek yetenek incelemesi | — | Ölçülmedi |
| P06 · Görsel deneyim | Ürün sahnesi ve ikinci kullanım örneği | — | Ölçülmedi |
| P07 · Güncellik | Eski kaynağın ve eksik kanıtın tespiti | — | Ölçülmedi |
| P08 · Taşınabilirlik | Farklı model ve farklı sektör denemeleri | — | Ölçülmedi |
| P09 · Hız ve kalite | Benzer işlerin süre ve hata kayıtları | — | Ölçülmedi |

**Hükümler.** Karşılandı / Kısmen karşılandı / Sapma var / Ölçülmedi / Kapsam dışı. Son ikisini başarıya katma. Kapsam dışı kararının gerekçesini yaz. Kritik yanlış davranış varsa ortalama puanla gizleme.

### v1.1 ek kontrolleri ve sonraki adım

- **P06.** Aynı ürün için yalnız masaüstü, yalnız mobil ve eşleşen sahneler sorgularını ayrı çalıştır. Desteklenmeyen cihazı eksik sayma. Yalnızca iç kullanım izni olan dosyanın harici yayın seçimine girmediğini doğrula.
- **P07.** Mobil kaynağı eski olarak işaretle. İlgili kompozisyon yeniden incelemeye düşmeli. Bağımsız masaüstü aslı güncelliğini korumalı.
- **P08.** [Bağımsız başlangıç şablonunu](_template/README.md) yeni bir çalışma alanında sına. Model değişimi ile sektör değişiminin sonuçlarını ayrı yaz.

Kanıt eksikse ölçümü tamamla. Kaynak bulunamıyorsa bağlantıları düzelt. Birleşik davranış hatalıysa ortak testi güçlendir. Aynı hata farklı görevlerde sürüyorsa temel kararı yeniden değerlendir. Hedeflerin toplamından tek başına neden çıkarma.

### Hızı nasıl karşılaştıracağız?

Talep zamanından ilk kullanılabilir çıktıya kadar geçen süreyi ölç. Onay veya erişim beklemesini ayrıca göster. İlk teslimden kabule kadar düzeltme turlarını, kabulden sonra bulunan hataları ve varsa maliyeti aynı kapsamda kaydet. Yeni bir isteği önceki teslimin hatası sayma. Benzer iş yoksa ilk ölçümü referans olarak sakla.

### Bir sayfalık kapanış

- Ne hedefledik, hangi kanıt bu hedefe ulaştığımızı gösteriyor?
- Nerede saptık? İlk hedef bilinçli mi değişti, yoksa uygulama mı eksik kaldı?
- Sorun eksik kaynak, erişim, model kapasitesi, çalışma kuralı veya doğrulama kapsamından hangisiyle açıklanıyor? Kanıt yetersizse nedeni açık bırak.
- Ürün sahibinin hatırlatmak zorunda kaldığı ne oldu? Bir sonraki işte hangi kaynak veya kontrol bunu önleyecek?
- Neyi koruyacağız, neyi kaldıracağız ve düzeltmeyi hangi örnekle yeniden sınayacağız?

Her değişiklik için tarih, ilgili P kimliği, eski beklenti, yeni karar ve gerekçeyi kaydet. Sonraki sürümde hedef değişse bile ilk sonuç tarihsel kayıtta kalır.
