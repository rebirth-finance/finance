# Bir işi başlatma ve devretme

[Çalışma alanı](../README.md) · [Başlangıç soruları](../docs/_template/) · [Ajan talimatları](../AGENTS.md)

Ürün sahibi hedefi söyler. Ajan kaynakları bulur, eksiklerini saptar, yetkisi içinde üretir, sınar ve bir sonraki oturuma bırakır.

## Nereden başlarım?

| Talep | İlk yol | Çıktı |
|---|---|---|
| Bu üründe neler var? | [Ürünler](../products/) → proje → ürün alanı | İlgili disiplinler, ortak bağımlılıklar ve eksikler |
| Hangi projelerin tanıtım malzemesi var? | [Pazarlama](../disciplines/marketing/) → ürün → kullanım koşulu | İzinli içerik ve eksik kanıtlar |
| Bir kural değişecek | [Kararlar](../disciplines/decisions/) → etkilenen alanlar → kalite | Kapsam, yürürlük, tüketiciler, doğrulama |
| Önceki ajan nerede kaldı? | [Güncel durum](STATUS.md) → ilgili proje → görev kaydı | Sürüm, son kanıt, açık iş |

## Yeni proje

Ajan depoyu yerelde açar. Python 3.10+ yeterlidir. Aşağıdaki çağrı örnektir.

```sh
python3 tools/workspace.py new sergi "Sergi rehberi"
python3 tools/workspace.py build
python3 tools/workspace.py check
```

İlk komut mevcut bir projeyi ezmez. Üretilen taslağı [başlangıç sorularıyla](../docs/_template/) doldur. Ürünü kaydetmek için kod veya ekran bekleme. Ürün kaydını, ilişkileri ve kaynakları aynı değişiklikte tut. Üretilmiş dizinlerin yeni sürümünü de ekle.

## Tek kayıt, birden çok görünüm

Her projenin products/kimlik/catalog.json dosyası bir bağlantı dizinidir. Birden fazla projeye hizmet eden varlığı kopyalamadan aynı yola bağla. Belgelerin metnini kayda taşıma.

- **name, stage, purpose** · Ad, doğrulanmış olgunluk ve amaç. Örnek projelerde example alanı true kalır. Adayları onaylı yol haritasına taşıma.
- **areas** · Kalıcı kısa kimlik → görünen ad. Ekransız yetenekleri de ekle.
- **records** · Her kayıtta title, path, areas ve disciplines vardır. Yollar depo kökünden başlar. Liste içindeki * tüm alanları kapsar. Bir belge birden fazla disiplinde görünebilir. Desteklenen disiplin kimlikleri [dizinde](../disciplines/) bulunur.
- **Görseller** · Görsel için device, asset, sources ve usage ekle. Cihaz desktop, mobile, tablet, multi-device veya none olabilir. İçerik türünü ve sürümü asıl kaynakta tut. Kaynaklar değişirse bağlı kompozisyonları yeniden denetle. İzinler ve yükleme yolları kontrol edilmeden yayımlama.
- **Arşivler** · Bir medya dizini zaten JSON üretiyorsa manifests ile bağla. path dizin dosyasını, root medya yollarının tabanını, map ise yüzeylerin alanlarla ilişkisini belirtir.
- **Boş sonuç** · “Kayıt yok” yalnızca dizinde kanıt bulunmadığını gösterir. Tasarım kararı, müşteri araştırması veya yayın yetkisi uydurma.

Örnek kayıt

```json
{
  "title": "Ziyaretçi görüşmesinin bulguları",
  "path": "products/sergi/research/ziyaretci.md",
  "areas": ["rehber"],
  "disciplines": ["research", "design"]
}
```

## Kontrol sınırı

Build ve check komutları depo içindeki dosya ilişkilerini, bağlantıları ve dizin güncelliğini kontrol eder. Dış bağlantının erişim hakkını, bir kararın hukuki yeterliliğini veya bir ekranın gerçekten güncel olup olmadığını kanıtlamaz. Ürün davranışını ilgili projenin kendi testleriyle doğrula. Örneklerin kendi doğrulama talimatlarını izle.

## Teslim

Her işte yeni bir rapor açma. Mevcut görev kaydına değişen davranışı, hangi sürümde neyin doğrulandığını, açık riski ve sıradaki somut işi yaz. Yalnız konu değiştiğinde ortak durumu güncelle. Ürün sahibi farklı bir karar verirse önceki kararı ve gerekçesini koru.

[Disiplinlere göre kayıt örnekleri](RECORDS.md) · [Gezinme testi](../tools/test_workspace.py)

Kökten `python3 tools/test_workspace.py` komutu çalışma alanını geçici bir yere kopyalar. Örnek bir sergi projesinde tek kaydın hem tasarım hem Ar-Ge sayfasından erişilmesini ve hatalı kayıtların yakalanmasını sınar. Gerçek proje dizinini değiştirmez.

## İş kuralları ve sistem değişmezleri

[İş kuralları](../disciplines/business-rules/README.md) belirli koşullarda beklenen sonucu, [System Invariants](../disciplines/invariants/README.md) ilgili tüm kullanım yerlerinde korunacak sınırı belirtir. Her kaydı kendi asıl belgesine bağla. Karar veya test sayfasında metni çoğaltma.

catalog.json içindeki records listesinde bir kayıt için bu iki anahtardan birini seç. Proje içinde benzersiz rule_id değerini iş kuralında RULE-, değişmezde INV- ile başlat. Ek olarak quality gibi diğer disiplinlere bağlayabilirsin. areas için yalnız geçerli alanları seç. Tüm proje için geçerliyse ["*"] kullan. tests listesi depo kökünden test dosyalarına gider. Boş bırakılan liste dizinde “Test kaydı yok” olarak görünür. Dosyanın bulunması testin geçtiğini kanıtlamaz.

## Kanıtın yenilenmesi

- İlk beş belge [v1.0](../docs/v1.0/01_problem_nedir.md) altında sabit kalır. Görünüm sürümü sayfa gövdesinin içerik kimliğidir. Sonuç kaydında ayrıca Git commit’ini belirt.
- Proje içindeki business-rules ve invariants dizinlerindeki her Markdown kaynağını ilgili disipline kaydet. README dizinleri hariçtir. Test için gerçek ve dolu test kaynağı ver. Desteklenen uzantılar tools/evidence.py içindedir. Komutu, sürümü ve sonucu ayrıca doğrula.
- Görselin inputs listesine kaynak dosyalarını ekle. Medya dizinlerinde inputs yüzey adına göre eşlenir. sources diğer görsel kimlikleridir. Katalog ve benzeri tüketicinin uses alanına kullandığı kimlikleri koy. İzinleri doğrula. public açık yayın yetkisi gerektirir.
- Bir görsel eskidiğinde catalog.json kökündeki stale listesine kimliğini yaz. Üretim komutları bu listeyi silmez. build sorunlu görüntüleri ve ilgili katalogları işaretler, hata koduyla çıkar. check dosyaları yenilemeden durur. Bağımsız kaynaklar korunur.
- Görüntü testlerini önce geçici kopyada çalıştır. Doğru sürüm, cihaz, metin, durum, hak ve görüntüleri karşılaştır. Yeni asılları ve bağlı çıktıları gerçekten yeniledikten sonra ilgili stale işaretini kaldır. İlk kayıt veya değişiklik için örneğin `python3 tools/workspace.py review proje GOR-01 GOR-02` çalıştır. İlgili kaynak ve türevleri birlikte belirt. Yalnız bu komut proje içindeki reviews.json kaydını yeniler. Her değişikliği körlemesine kabul etme. Dosya parmak izi içeriğin doğruluğunu tek başına kanıtlamaz.
- Son olarak `python3 tools/workspace.py check`, `python3 tools/test_workspace.py`, `python3 tools/test_evidence.py` ve etkilenen ürün testlerini çalıştır. Eksik kanıt ve inceleme bekleyen içerikle teslimi kabul etme.

## Yeni depoya taşıma

Ortak başlangıç için AGENTS.md, .gitignore, docs, workspace ve tools dizinlerini veya dosyalarını al. Eski görev ve tarihçeyi yeni iş olarak kullanma. Kökten `python3 tools/workspace.py build` çalıştır ve yeni projeyi oluştur. Örnek klasörleri gerekmiyor. Durum kaydında yeni görev adresini belirt.

## Ölçüm ve devir

Yürüyen iş için tek bir GitHub görevi veya PR kullan. Yeni hedef geldiğinde saati ve commit'i başta kaydet. İlk kullanılabilir sonuç zamanını son kabulden ayır. Bekleme ve düzeltmeleri olay anında yaz. Karşılaştırma için aynı kapsam, risk ve kabul eşiğini kullan.

| Görev / commit / model | Alındı | İlk kullanılabilir | Bekleme | Teknik yönlendirme / elle aktarım | Düzeltme | Kabul sonrası hata / gözlem süresi | Son kanıt ve açık iş |
|---|---|---|---|---|---|---|---|
| … | … | … | … | … | … | … | … |

Aynı görevde iki ajan çalışırsa ortak kaynağı birleştir, üretilen dizinleri yeniden oluştur ve Git’te yalnız çözülen yolları işaretle. Birleşik sürümde testleri tekrarla. Özet veya sohbete taşıma görevini ürün sahibine verme.
