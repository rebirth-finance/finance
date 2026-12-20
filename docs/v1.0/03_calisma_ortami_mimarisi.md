# 03 · Çalışma ortamı mimarisi

**Başlangıç kaydı v1.0 · 19 Aralık 2026**

Yeni bir oturumun ilk sorusu “Bu işin doğru kaynağı nerede?” olmalı. Başlangıç belgesi bu soruyu cevaplar. Ajanın bütün geçmişi yüklemesi gerekmez.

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

**Yeniden üretilebilir kıl.** Kaynağı, kullanım iznini ve sahneye dönüş yolunu ilişkilendir. Aşağıdaki örnek bir alan tarifidir. Gerçek bir varlık kaydı değildir.

```yaml
id: VIS-TRANSFER-001
capability: transfer
scene: "Aynı işlem telefonda bekliyor, masaüstünde tamamlanıyor"
maturity: prototype
presentation: screen_sequence
locale: tr-TR
surfaces: [wallet, qr-payment]
source_revision: "<sürüm>"
assets: ["<mobil kaynak>", "<masaüstü kaynak>"]
reproduce: "<örnek veri ve çalıştırma adımları>"
data: synthetic
allowed_use: [internal_review]
alt: "İki cihaz aynı işlemin ardışık durumlarını gösteriyor."
review_on: [status_change, layout_change, permission_change]
```

**Güncelliğini koru.** Ekran, metin, davranış veya izin değiştiğinde bağlı varlıkları kontrol et. Eski görseli tarihsel kayıt olarak tutabilirsin. Güncel tanıtım için seçme. İzin belirsizse harici kullanıma çıkarma. Büyük dosyalar ayrı depoda tutulabilir. Sonraki oturumun bağlantıyı açabildiğini doğrula.

[04 · Tek talepten teslimata](04_tek_promptla_x_yapma.md)
