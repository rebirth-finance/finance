# Günlük çalışma · v1.5

[Çalışma alanı](../README.md) · [Başlangıç soruları](../docs/_template/) · [Ajan talimatları](../AGENTS.md)

Ürün sahibi hedefi söyler. Ajan kaynakları bulur, eksiklerini saptar, yetkisi içinde üretir, sınar ve bir sonraki oturuma bırakır.

## Risk ve teslim

Ajan talebi alır, bitiş koşulunu ve riski gerçek etkiden çıkarır. Birden fazla durum varsa en ciddi etkiyi esas al. Yalnız ilgili bölümleri oku. Kapsam dışında kalan önerileri teslimden ayır.

| Etki | Yeterli kanıt |
|---|---|
| Yerel, geri alınabilir metin veya düzen | İlgili örneği çalıştır. Metni, okunabilirliği ve taşmayı etkilenen cihazlarda doğrula. İlgisiz deneyleri çalıştırma. |
| Ortak bileşen, sözleşme veya davranış | Katalogdaki etkiyi kod, çağrılar ve gerçek rotalarla karşılaştır. İlgili ürünlerde birleşik sürümü, kullanıcı sonucunu ve hatalı örneğin testi bozduğunu doğrula. |
| Para, kimlik, yetki, veri bütünlüğü veya kritik yayın | Ortak kontrolleri uygula. Uygulayanın varsayımlarından bağımsız bir inceleyici ürün kararından kabul örnekleri çıkarsın. Eksikse kritik kabulü ve yayını beklet, kalan işi sürdür. Yazmada eşzamanlılık, kesinti, tekrar, eski veri, bildirim ve kalıcı sonucu birlikte sına. |

Normal görevde sürümü güncel dal, Git veya PR üzerinden bul. Yarım işte önceki kanıtı aç, ilgili son kontrolü tekrarla. Görev gövdesine başlangıç satırı yazmak, zaman tutmak, kör paket hazırlamak gerekmez. [Kontrollü ölçüm](../docs/experiments.md) yalnız özel deneylerde uygulanır. P09 için ilk gerçek teslimden itibaren mevcut talep, ilk doğrulanmış sonuç, kabul ve hata olaylarını kullan. PR açılışını ilk sonuç sayma. Eksik süreyi bilinmiyor olarak bırak.

Ürün sahibine çalışan sonucu veya inceleme bağlantısını, önemli sınırı ve varsa gereken kararı göster. Teknik kanıtı aynı görevde tut. Örnek teslimde “Telefon ve masaüstünde aynı kayıt açılıyor. İki cihazda denendi. Canlı yayın yapılmadı.” yeterli olabilir.

## Nereden başlarım?

| Talep | İlk yol | Çıktı |
|---|---|---|
| Bu üründe neler var? | [Ürünler](../products/) → proje → ürün alanı | İlgili disiplinler, ortak bağımlılıklar ve eksikler |
| Hangi projelerin tanıtım malzemesi var? | [Pazarlama](../disciplines/marketing/) → ürün → kullanım koşulu | İzinli içerik ve eksik kanıtlar |
| Bir kural değişecek | [Kararlar](../disciplines/decisions/) → etkilenen alanlar → kalite | Kapsam, yürürlük, tüketiciler, doğrulama |
| Önceki ajan nerede kaldı? | [Güncel durum](STATUS.md) → ilgili proje → görev kaydı | Sürüm, son kanıt, açık iş |

Projeler gerçek ürünler içindir. Örnek arşivi ve disiplinlerdeki Örnekler eğitim ve deney kayıtlarıdır. Birinin boş olması diğerindeki kayıtları geçersiz kılmaz. Ürün kataloğu örneği `products/<kimlik>/catalog.json`, iç sunum örneği `examples/rebirth-finance/CATALOG.md`. Eksik erişimi [kanıt ilkesi](../docs/02_cozum_nedir.md) uyarınca bildir.

## Otomatik doğrulama

Gerçek ürün deposunda ana dalı koru ve güncel verify sonucunu zorunlu kıl. Ayarı ve yetkiyi depoda doğrula. Yayında hedef ortamı, etkin sürümü, erişimi, gözlem ve geri alma yolunu kontrol et. Kalıcı veri değişiyorsa kurtarmayı sına. Sırları ve müşteri verilerini kanıta koyma.

CI kapsamını birleşim sürümünün ilk ebeveyni ile hedef sürümü karşılaştırarak seçer. Yerelde kapsamı açıkça seçebilirsin.

- `python3 tools/ci.py --mode docs` yalnız AGENTS.md, kök README veya çalışma belgelerindeki düzenlemelerde dizinleri, bağlantıları ve kanıt ilişkilerini kontrol eder.
- `python3 tools/ci.py --mode behavior` yalnız uygulama ve örneklerdeki desteklenen kod uzantılarında katalogdaki davranış testlerini de çalıştırır. Ortak tüketicileri kaçırmamak için ürünler arası kapsam korunur. Yeniden çekim ve sabit yazı tipi şartı yoktur.
- `python3 tools/ci.py` varsayılan tam kontroldür. Ortak araçlar, kataloglar, HTML, görsel dosyaları, başlangıç arşivi, karışık veya bilinmeyen kapsam, eksik karşılaştırma ve elle tetikleme bu yolu kullanır.

Kod değişikliği sahneyi etkiliyorsa otomatik kapsamdan bağımsız olarak aşağıdaki görsel incelemesini yap. Referans üretimini gerektiğinde elle de tetikle.

GitHub Actions (`.github/workflows/verify.yml`) PR açıldığında, yeniden açıldığında, güncellendiğinde, incelemeye hazır olduğunda ve main dalına yazıldığında tetiklenir. Elle de başlatılabilir. PR birleşim sürümünü ve [koşu kaydını](https://github.com/rebirth-finance/finance/actions/workflows/verify.yml) kontrol et. Bekleyen izin, birleşme çakışması veya başlamayan koşu başarı sayılmaz. İş akışı dal koruması ayarlamaz ve birleştirme yapmaz.

Tam koşuda [tools/ci.py](../tools/ci.py) önce mevcut dizinleri kontrol eder. Üretilen sayfaları ve görselleri otomatik onaylamaz. Ortak testleri ve tüm ürün kataloglarında kurallara bağlanan testleri çalıştırır. Böylece ortak kaynakların etkilediği ürünler de kapsanır. Python betiği, Node test dosyası veya Bash betiği kullan. Başka bir dil için uygun çalıştırıcı ekle. Katalogla ilişkilendirilmeyen ürün testleri kendiliğinden keşfedilmez. Finance birleşik aktarımı ayrıca çalışır. Görseli bulunan ürünlerin her biri geçici dizinde yeniden üretilir. Fark varsa yerel görsel komutuyla incele. Başarısızlıkta sonraki adımlar çalışmamış olabilir.

Yerel tekrar için Linux x86_64 üzerinde depodan şu komutları çalıştır. CI, Node 24 ve Debian trixie ile fontconfig, Liberation, Noto Core ve DejaVu Core kullanır. Aşağıdaki dizin örnektir. Betikleri çalıştırmadan önce kodu incele.

```bash
export LANG=C.UTF-8 LC_ALL=C.UTF-8
export FONTCONFIG_FILE="$PWD/tools/ci-fonts.conf"
bash tools/setup_render.sh /tmp/reference
source /tmp/reference/env.sh
python3 tools/ci.py
git diff --exit-code HEAD
git ls-files --others --exclude-standard
```

Son komut temiz kopyada boş dönmeli. Başarılı bir koşu yazılı iddiaların anlamını garanti etmez. Ürün sahibi kararı, ekran ve kalıcı kayıtla karşılaştırma ajana aittir.

## Yeni proje

Ajan depoyu yerelde açar. Python 3.10+ yeterlidir. Aşağıdaki çağrı örnektir.

```sh
python3 tools/workspace.py new kent-arsivi "Kent arşivi"
python3 tools/workspace.py build
python3 tools/workspace.py check
```

İlk komut mevcut bir projeyi ezmez. Üretilen taslağı [başlangıç sorularıyla](../docs/_template/) doldur. Ürünü kaydetmek için kod veya ekran bekleme. Ürün kaydını, ilişkileri ve kaynakları aynı değişiklikte tut. Üretilmiş dizinlerin yeni sürümünü de ekle.

### Kökler ve teslim kanıtı

- Yeni gerçek ürün için kod ve testler `apps/<kimlik>/`, örnek için `examples/<kimlik>/` altındadır. Örnek oluştururken new komutuna --example ekle. Ortak bilgi ve bağlantılar `products/<kimlik>/` altında kalır. Mevcut ürünün farklı bir kökü varsa katalogda code_root ile depo içindeki dizini belirt. Bağımsız pakete yalnız paylaşılan klasörler ve apps ile examples dahil edilir.
- new, üretilmiş ürün kartı ile tek bir START.md oluşturur. Buradaki kural ve test taslağını gerçek kayıtlara dönüştür. Taslağı bitmiş iş veya çalışan test sayma. Katalogdaki başlangıç bağlantısını güncelle. Kod ve çekim betiği gerektiğinde eklenir.
- Taslak, Fikir, Plan, Konsept, Draft ve Idea aşamalarında eksik davranış kanıtı kabul edilir. Diğer aşamalarda en az bir kural veya değişmez ve her biri için test kaynağı gerekir. Testin geçtiğini görevde komut ve sonuçla kanıtla.
- Ekranlı üründe desteklenen alan ve cihazları `"devices":{"booking":["desktop","mobile"]}` biçiminde kaydet. Her çift için asıl, incelenmiş görüntü gerekir. Eski kataloglarda tasarıma bağlı HTML, JSX, TSX, Vue ve Svelte dosyalarının her alanında en az bir asıl aranır. Tamamen ekransız ürün için headless_reason ile gerekçe yaz.
- Kural dahil her kayıt için `["*"]` bugünkü ve sonraki tüm alanları kapsar. Yalnız bu gerçekten isteniyorsa kullan. Dar kapsamlı kayıtta alanları say. Değişmemiş sayfalar yeniden yazılmaz. Birden fazla disiplinde değişen başlıklar yine ilgili sayfalara yansır. Üretilen dosyaları GitHub farkında daraltmak için .gitattributes kullanılır.

## Tek kayıt, birden çok görünüm

Her projenin products/kimlik/catalog.json dosyası bir bağlantı dizinidir. Birden fazla projeye hizmet eden varlığı kopyalamadan aynı yola bağla. Belgelerin metnini kayda taşıma.

- **name, stage, purpose** · Ad, doğrulanmış olgunluk ve amaç. Örnek projelerde example alanı true kalır. Adayları onaylı yol haritasına taşıma.
- **areas** · Kalıcı kısa kimlik → görünen ad. Ekransız yetenekleri de ekle.
- **records** · Her kayıtta title, path, areas ve disciplines vardır. Yollar depo kökünden başlar. Liste içindeki * tüm alanları kapsar. Bir belge birden fazla disiplinde görünebilir. Desteklenen disiplin kimlikleri [dizinde](../disciplines/) bulunur.
- **Görseller** · Görsel için device, asset, sources ve usage ekle. Cihaz desktop, mobile, tablet, multi-device veya none olabilir. İçerik türünü ve sürümü asıl kaynakta tut. Kaynaklar değişirse bağlı kompozisyonları yeniden denetle. İzinler ve yükleme yolları kontrol edilmeden yayımlama.
- **Arşivler** · Bir medya dizini zaten JSON üretiyorsa manifests ile bağla. path dizin dosyasını, root medya yollarının tabanını, map ise yüzeylerin alanlarla ilişkisini belirtir. Ortak root, map ve inputs değerleri manifest_defaults altında bir kez yazılabilir. Bir manifestteki açık alan o alanın tamamını geçersiz kılar. Eski bağımsız kayıtlar da geçerlidir.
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
- Dizin ve kanıt değişiminde `python3 tools/workspace.py check` çalıştır. Etkilenen ürünleri sına. Ortak araç veya şema değiştiğinde tools/test_workspace.py, tools/test_evidence.py ve tools/test_delivery.py çalıştır. Eksik kanıt ve inceleme bekleyen içerikle teslimi kabul etme.

## Yeni depoya taşıma

Ortak başlangıç için AGENTS.md, .gitignore, docs, workspace ve tools dizinlerini veya dosyalarını al. GitHub üzerinde otomatik kontrol için .github/workflows/verify.yml dosyasını da taşı ve Actions durumunu doğrula. Eski görev ve tarihçeyi yeni iş olarak kullanma. Kökten `python3 tools/workspace.py build` çalıştır ve yeni projeyi oluştur. Örnek klasörleri gerekmiyor. Durum kaydında yeni görev adresini belirt.

## Bir değişikliğin etkisini bul

Kökten `python3 tools/workspace.py impact PROJE KİMLİK` çalıştır. Son parametre görsel kimliği, iş kuralı, değişmez veya katalogdaki tam dosya yolu olabilir. Örneğin bir görsel kimliğinden başlayan sorgu önce ona bağlı özet ve kompozisyonları, ardından bunları kullanan sayfaları izler. Alan kartında sources ilişkisi üzerinden gelen kayıtlar da görünür.

JSON sonucunda edges kayıtlı ilişkileri, inputs kaynakları, consumers kullanan dosyaları, related_rules ilgili alanın kurallarını ve tests bağlı testleri gösterir. assets içindeki usage ve review değerlerini kontrol et. search_hints kodda aranan metin ve kimliklerin satırlarıdır. Arama eşleşmesi yalnız ipucudur. Ortak dosyayı değiştireceksen dosya yolu ile de sorgula. Bir görüntünün değişmesi aynı sayfada kullanılan her görüntüyü otomatik olarak eskitmez.

## Davranış değiştiğinde

[İlgili deneyi](../docs/04_tek_promptla_x_yapma.md) seç. Önceki sürümden gelen sentetik kaydı sakla, yeni sürümde aynı kayıt üzerinde ikinci bir değişiklik yap. İlk işlemin sorgusunu, tekrarını ve güncel görünümü karşılaştır. Eksik geçmişi de dene. Kural ve belgelerin söylediğiyle testin karşılaştırdığı alanların eşleştiğini denetle. Görevde sürüm çiftini, beklenen ve gözlenen sonucu, hatalı örneği ve açık sınırı belirt. Ayrı form gerekmez.

## Görsel üretimi ve farklar

Çekim koşulunu ürünün kendi testinde tanımla. Bildirim, sahneye özgü değerler ve ilgili ekran bölümü aynı olayı göstermeli. Ardışık işlemlerde ikinci yanıtı geciktirerek eski bildirimin çekimi başlatamadığını sına. Adayı gözle incele. Profil veya piksel eşleşmesi tek başına içerik doğruluğunu göstermez. Uyuşmazlıkta bağlı katalog ve web kullanımlarını incelemeye al.

Referans makinede Python 3.10+, venv, npm ve Node 22.17+ veya 24+ ile `bash tools/setup_render.sh` çalıştır. Betiğin verdiği source komutunu aynı kabukta uygula. Paket kurulumunda ağ gerekir. `python3 tools/visuals.py --profile` tarayıcı ve yazı tipi uyuşmasını doğrular. Profil uyuşmazsa referans görseli yenileme.

Yeni ürünlerde varsayılan betik `tests/test_<kimlik>.py` olur. Kimlikteki tireler alt çizgiye çevrilir. Ürün kökünden `--capture DIŞ_DİZİN` ile çalışınca bu yeni dizine cihaz ve dosya adından oluşan PNG yazmalıdır. Örneğin mobile/created.png için mobile-created.png. Her asla özel capture_name de tanımlanabilir. İlk kayıttan önce üretilen adayları çıktıdaki candidate/visuals altında bulursun. Betik, depo dışında oluşturulan kopyada çalışır. Yalnız incelediğin ürünün testini çalıştır.

Özel yol için katalogda `"capture":{"scripts":["tests/ekran.py"],"mode":"directory"}` kullan. Eski bir betik yalnız --capture ile kopyanın içine yazıyorsa inplace seç. Bu kipte kopyanın PNG dosyaları önceden kaldırılır. Yalnız tüm PNG'leri yeniden üreten örneklere uygula.

Örneklerde varsayılan testler kaynağı, PNG veya JSON dosyalarını yenilemez. `--capture` yalnız aday üretimi içindir. Tarayıcı testi için Python 3.10+, Playwright 1.62.0 ve Chromium kullan. Görsel karşılaştırması ve araç deneyleri için Pillow 13.0.0 da gerekir. Üretim profili [render-profile.json](../tools/render-profile.json) içinde sabittir. Referans ortam Linux x86_64, @sparticuz/chromium 149.0.0 paketinin 149.0.7827.0 tarayıcısı, cihaz ölçeği 1. CHROMIUM_PATH tarayıcı yürütülebilir dosyasına işaret eder. Profilin font_probe değeri Türkçe karakterlerin ve simgelerin normal ve kalın yazıdaki çizimini ölçer. Sürüm eşleşse bile yazı tipi farklıysa inceleme gerekir.

1. Kökten `python3 tools/visuals.py PROJE /tmp/yeni-aday` çalıştır. Ürün kataloğu ve ürünün kendi yakalama testi kullanılır. Çıktı dizini yeni ve depo dışında olmalı. Her ürün için ayrı dizin kullan.
2. Profil uyuşmazsa normal üretim durur. `--diagnose` ile karşılaştırma yapılabilir, fakat çıkış hatalı kalır. Farkı gizlemek için profili değiştirme. Onaylı profil değişikliğinde her iki örneği yeni profilde yeniden üret ve test et.
3. report.json içindeki identical bayt eşitliğini, encoding_only eşit pikselleri gösterir. Eksik, boyutu değişmiş, pikseli farklı veya kayıt verisi farklı çıktılar inceleme gerektirir. diff altında beyaz pikseller farkları gösterir. candidate kopyasında sonucu görsel olarak incele.
4. Doğrulanan asılları ve gerekli kayıtları seçerek taşı. review işlemi ayrı kalır. Tekrar üretimde aynı görünümü ve değişmemiş kimlikleri doğrula. Kör deney dışında önceki kanıtı devral.
