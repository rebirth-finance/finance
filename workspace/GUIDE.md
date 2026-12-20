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

Projeler gerçek ürünler içindir. Örnek arşivi ve disiplinlerdeki Örnekler eğitim ve deney kayıtlarıdır. Birinin boş olması diğerindeki kayıtları geçersiz kılmaz. Ürün kataloğu örneği `products/<kimlik>/catalog.json`, iç sunum örneği `examples/rebirth-finance/CATALOG.md`. Eksik erişimi [kanıt ilkesi](../docs/02_cozum_nedir.md) uyarınca bildir.

## Otomatik doğrulama

GitHub Actions (`.github/workflows/verify.yml`) PR açıldığında, yeniden açıldığında, güncellendiğinde, incelemeye hazır olduğunda ve main dalına yazıldığında tetiklenir. Elle de başlatılabilir. PR birleşim sürümünü ve [koşu kaydını](https://github.com/rebirth-finance/finance/actions/workflows/verify.yml) kontrol et. Bekleyen izin, birleşme çakışması veya başlamayan koşu başarı sayılmaz. İş akışı dal koruması ayarlamaz ve birleştirme yapmaz.

[tools/ci.py](../tools/ci.py) önce mevcut dizinleri kontrol eder. Üretilen sayfaları ve görselleri otomatik onaylamaz. Ortak testleri ve tüm ürün kataloglarında kurallara bağlanan testleri çalıştırır. Böylece ortak kaynakların etkilediği ürünler de kapsanır. Python betiği, Node test dosyası veya Bash betiği kullan. Başka bir dil için uygun çalıştırıcı ekle. Katalogla ilişkilendirilmeyen ürün testleri kendiliğinden keşfedilmez. Finance birleşik aktarımı ayrıca çalışır. Görseli bulunan ürünlerin her biri geçici dizinde yeniden üretilir. Fark varsa yerel görsel komutuyla incele. Başarısızlıkta sonraki adımlar çalışmamış olabilir.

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

Ortak başlangıç için AGENTS.md, .gitignore, docs, workspace ve tools dizinlerini veya dosyalarını al. GitHub üzerinde otomatik kontrol için .github/workflows/verify.yml dosyasını da taşı ve Actions durumunu doğrula. Eski görev ve tarihçeyi yeni iş olarak kullanma. Kökten `python3 tools/workspace.py build` çalıştır ve yeni projeyi oluştur. Örnek klasörleri gerekmiyor. Durum kaydında yeni görev adresini belirt.

## Ölçüm ve devir

Yürüyen iş için tek bir GitHub görevi veya PR kullan. Yeni hedef geldiğinde saati ve commit'i başta kaydet. İlk kullanılabilir sonuç zamanını son kabulden ayır. Bekleme ve düzeltmeleri olay anında yaz. Karşılaştırma için aynı kapsam, risk ve kabul eşiğini kullan.

| Görev / commit / model | Alındı | İlk kullanılabilir | Bekleme | Teknik yönlendirme / elle aktarım | Düzeltme | Kabul sonrası hata / gözlem süresi | Son kanıt ve açık iş |
|---|---|---|---|---|---|---|---|
| … | … | … | … | … | … | … | … |

Aynı görevde iki ajan çalışırsa ortak kaynağı birleştir, üretilen dizinleri yeniden oluştur ve Git’te yalnız çözülen yolları işaretle. Birleşik sürümde testleri tekrarla. Özet veya sohbete taşıma görevini ürün sahibine verme.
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
4. Doğrulanan asılları ve gerekli kayıtları seçerek taşı. review işlemi ayrı kalır. Tekrar üretimde aynı görünümü ve değişmemiş kimlikleri doğrula. Geçmişi göremeyen oturuma ölçüm öncesi sonuçları verme.

## Görev sürümü ve bağımsız inceleme

GitHub issue veya PR gövdesinde tek bir `Başlangıç commit'i: <40 küçük onaltılık karakter>` satırı bulunur. Bu satır başlangıcı belirler. Ajan görev açarken güncel SHA’yı GitHub’dan alır. Eksikse önce kaydı tamamlar. Çelişkili satır varsa sürüm netleşene kadar ölçüme başlamaz. Sığ klonda eksik sürüm için `git fetch origin TAM_SHA`, başka bir dal için `git fetch origin refs/heads/DAL:refs/remotes/origin/DAL` kullan.

Koordinatör yalnız tarafsız görev gövdesini /tmp/gorev.txt dosyasına aktarır. Önceki cevap, ipucu, yorum veya denetim bağlantısı eklemez. Git klonunda `python3 tools/task.py packet /tmp/inceleme /tmp/gorev.txt` çalıştırır. Paket sabit sürümden çıkar, çalışma ağacındaki ek dosyaları ve Git geçmişini almaz. Önceki değerlendirme ve durum sayfaları nötr yer tutucu olur. Ürün kararları, testler ve birincil kanıtlar korunur. Yeni model yalnız paketi, yeni oturumu ve aynı tarafsız talebi alır. GitHub veya önceki sohbete erişimi olan oturumu kör deney olarak kaydetme. Paket bir erişim denetimi sağlamaz. Sonuçları birbirine göstermeden iki ayrı kayda al, ardından karşılaştırıp göreve yaz.

Her model ve her alt görev için ayrı günlük kullan. Paket içinde ilk komutta TASK.md, gerçek klonda temiz ve sabit HEAD ile birlikte /tmp/gorev.txt kullan.

```sh
python3 tools/task.py start /tmp/oturum.json TASK.md MODEL
python3 tools/task.py first /tmp/oturum.json "İlk kullanılabilir sonuç ve test kanıtı"
python3 tools/task.py report /tmp/oturum.json
```

Olay gerçekleştiğinde first yerine wait, resume, fix, guide (teknik yönlendirme), relay (elle mesaj taşıma), accept veya escaped (kabul sonrası hata) kullan. Açıklama zorunludur. Araç UTC saati, ilk sonuca kadar geçen süreyi, kapanmış beklemeleri ve olay sayılarını hesaplar. İlk saat ajanın işe başladığı andır. Talebin gönderim saati farklıysa ayrıca kaydet. Sonucu aynı GitHub görevine geçir. Gözlem yoksa hata sayısı bilinmiyor olarak kalır. İki modelin farklı test kapsamlarını hız kıyasına dönüştürme.


## Bağımsız inceleme ortamı

[Ölçüm tanımı](../docs/05_vibe_coding_3_kural.md) uyarınca ilk sonuçtan önceki fix kayıtlarını da tut. iterations_before_first ve corrections_after_first ayrı raporlanır.

Yerel Docker bulunan bir koordinatör makinede paket dizinini incele. Yalnız görev malzemesi olmalı. Bağımlılıkları önceden kurulmuş, kaynak veya kimlik bilgisi taşımayan güvenilir bir yerel imajın tam kimliğini kullan. `python3 tools/isolated_review.py /tmp/inceleme sha256:TAM_IMAJ_KIMLIGI` ile çalıştır. Betik imaj çekmez. Yalnız paketi salt okunur bağlar, geçici bir kopyada çalışır ve dış ağı kapatır. Git geçmişi, erişim anahtarı ve Docker soketi bağlama. Çıkmadan önce sonucu ve ölçümü standart çıktıya al.

Ayrı oturumun çalıştırabildiği tek araç bu ortam olmalı. Modelin ana makineye, GitHub bağlayıcısına veya önceki yanıtlara ayrıca erişimi varsa kör deney sayma. Docker çalışmıyorsa komut durur. Başka bir makinede çevrimdışı ve yalnız paketin bulunduğu bir ortam da kullanılabilir. Model ve erişim koşullarını görevde raporla.
