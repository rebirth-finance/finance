# Son denetim · v1.5

22 Aralık 2026 · [Önceki sürüm](https://github.com/rebirth-finance/finance/commit/28bbeab0777b95d25ea87ba0b8fb31fc4b3caa72) · [İncelenen değişiklik](https://github.com/rebirth-finance/finance/commit/d1b1f6415611f0cbb8718eb32bb9c0884f5d12d9) · [PR #13](https://github.com/rebirth-finance/finance/pull/13) · [Tam doğrulama](https://github.com/rebirth-finance/finance/actions/runs/50932671449)

**Karar** · Standardı v1.5'te dondur. Gerçek ürün çalışmalarına başla. Pilot sınırında yedi hedef karşılandı, iki hedef kısmi. Yeni bir kör deney veya ürün yayını yapılmadı. [Günlük çalışma](../AGENTS.md) · [Sıradaki iş](STATUS.md)

## Başlangıçtaki beş belge

| Asıl | Beklenti, bulgu ve karar |
|---|---|
| [01 · Problem](../docs/v1.0/01_problem_nedir.md) | P01, P02. Ürün sahibi teknik aracı olmayacak. Günlük talimat 13 maddeden 5'e indi. Ajan önceki kanıtı kullanır. Pilot devri çalıştı. Sürekli otomatik ajan tetikleme sınanmadı. |
| [02 · Çözüm](../docs/v1.0/02_cozum_nedir.md) | P03, P07. Karar, uygulama ve canlı davranış ayrı. Kritik kabul bağımsız örnek gerektiriyor. Dizin kontrolünden yanlış açıklama geçebiliyor. |
| [03 · Mimari](../docs/v1.0/03_calisma_ortami_mimarisi.md) | P04, P05. İki giriş, 12 disiplin, ayrı iş kuralları ve değişmezler korundu. Aynı yüzey eşlemeleri tekilleştirildi. Ortak değerleri geri açınca Finance kataloğunun önceki JSON içeriği birebir elde edildi. |
| [04 · Tek talep](../docs/v1.0/04_tek_promptla_x_yapma.md) | P06, P08. Mobil ve masaüstü kaynakları ile türevlerin izleri korunuyor. Sektör değişimi ve model devri önceki deneylerde ayrı gözlendi. Başka modelle sıfırdan bağımsız tekrar bu turda yapılmadı. |
| [05 · Üç kural](../docs/v1.0/05_vibe_coding_3_kural.md) | P09. Günlük zaman günlüğü ve kör paket zorunluluğu kalktı. Kontrol maliyetini düşürmek için kapsam ayrıldı. Karşılaştırmalı hız kazanımı henüz bilinmiyor. |

## Yeniden doğrulama ve sınırlar

- GitHub'daki 18 değişen dosya ile beş v1.0 aslı yerel içerikle karşılaştırıldı. Beş asıl v1.4 ile aynı kaldı. Örnek uygulama kodlarına ve inceleme kayıtlarına dokunulmadı.
- Yerelde workspace.py build ve check geçti. Üretim ikinci kez çalıştığında değişiklik bırakmadı. test_workspace.py, test_evidence.py ve test_delivery.py geçti. Geçici Git geçmişinde belge, kod, katalog ve belirsiz taban sırasıyla docs, behavior, reference ve reference seçti.
- Yerel Chromium başlatıcısının hedefi eksikti. PR #13 tam GitHub Actions koşusunda 25 sayfa ve 1.330 yerel bağlantı ile görsel kontrol edildi. Finance için iki cihazda sekizer durum, beş tanıtım genişliği, birleşik aktarım ve özet kontrolleri geçti. Sergi için iki cihazda toplam 38 ekran ve 58 doğrudan kontrol geçti. Referans ortamında 36 Finance ve 2 Sergi görüntüsü doğrulandı.
- P05 ve P06 için VIS-002 sorgusu SUM-005 ile VIS-017'yi buldu. Örneksiz yeni ürün oluşturma, eksik kaynak, yinelenen kimlik ve eskimiş bağlı görsel denemeleri geçti.
- P07 kısmi. Geçici Sergi kopyasında README'ye okul grubunun her zaman 99 eser seçebileceği yazıldı. check başarılı döndü. Yanlış cümle depoya alınmadı. İlk gerçek teslimde değişen vaatleri karar, görünen sonuç ve bağlı sahneyle karşılaştır.
- P09 kısmi. İlk gerçek talepte zaman ve bekleme izlerini mevcut kayıtlardan al. Benzer kapsam ve riskteki sonraki teslimde aynı kabul ve gözlem süresini kullan. Bilinmeyen hata sayısını sıfır sayma. Aktif sayaç yalnız kontrollü deneyde kullanılır.
- Başka depolarda ana dal koruması, yetkiler, bağımsız kritik kabul ve geri alma hazırlığı ürünün kendi ortamında doğrulanacak. İş akışının varlığı bu ayarların kanıtı değildir.

Aşağıdaki v1.4 ve önceki kayıtlar tarihseldir. P01–P09 için önceki deney bağlantıları korunur.

---

# Arşiv · Son pilot denetimi · Çalışma standardı v1.4

21 Aralık 2026 · ChatGPT · [Görev #11](https://github.com/rebirth-finance/finance/issues/11) · [Başlangıç](https://github.com/rebirth-finance/finance/commit/da881986c196b38d40ea0dded1c984235426a4c2) · [Denetlenen sürüm](https://github.com/rebirth-finance/finance/commit/afaae58d621dfa4a9fb854582c71fe0fee5a2228) · [PR kontrolü](https://github.com/rebirth-finance/finance/actions/runs/50682133583)

**Karar** · Pilot dönemi kapandı. Gerçek projelerde v1.4 ile çalışmaya başla. Yedi hedef sınanan kapsamda karşılandı. Metinlerin anlamı ve karşılaştırılabilir teslim ölçümleri için iki hedef kısmi kaldı. Bu değerlendirme ürünlerin canlı kullanım onayını içermez.

## İlk beş belgeyle karşılaştırma

| Özgün kaynak | Gözlem ve kabul sınırı |
|---|---|
| [01 · Problem](../docs/v1.0/01_problem_nedir.md) | 19 Aralık arşivinin beş aslı bayt düzeyinde aynı. Dokuz hedef satırı korundu. Son pilotta ürün sahibi başka ajanın raporunu taşımadan özelliği istedi. |
| [02 · Çözüm](../docs/v1.0/02_cozum_nedir.md) | Dosya yolu ve sürüm doğrulanıyor. Kısmi erişim yokluk kanıtı sayılmıyor. Ajanın çalıştırdığı test, bağlı koşu ve yazar beyanı ayrılıyor. Bu kuralların uygulanması hâlâ ajanın sorumluluğunda. |
| [03 · Mimari](../docs/v1.0/03_calisma_ortami_mimarisi.md) | Ana dalda iki örnek, 25 sayfa ve 1.310 yerel başvuru. Hem ürün hem disiplin bağlantıları sınandı. Örneksiz başlangıç testi kılavuzdaki örneğe bağımlı bağlantıyı yakaladı. Düzeltmeden sonra örnekler çıkarılarak yeni taslak eklendi. 17 sayfa ve 298 başvuru geçti. Ürün testi olmayan taslak açıkça bildirildi. [Beş PR ve sürümleri](STATUS.md) korundu. |
| [04 · Tek talep](../docs/v1.0/04_tek_promptla_x_yapma.md) | [#9](https://github.com/rebirth-finance/finance/pull/9) üzerinde yerel liste, [#10](https://github.com/rebirth-finance/finance/pull/10) üzerinde adet özelliği var. Ayrı kopyalarda 8/8 ve 10/10 birim testi ile iki genişlikte tarayıcı testleri tekrar geçti. |
| [05 · Üç kural](../docs/v1.0/05_vibe_coding_3_kural.md) | Model devri çalıştı. Kontrol kapsamı görünür. Sonuçları farklı görevlerin sürelerini kıyaslayarak hız iddiasına dönüştürmedik. |

## P01–P09 karşılaştırması

| Hedef | Hüküm | Dayanak |
|---|---|---|
| P01 · Özerklik | Karşılandı | Son liste devrinde teknik yönlendirme ve elle rapor aktarımı 0. Kullanıcı iki görevi başlattı. Önceki kuaför turlarındaki elle aktarım tarihsel sapma olarak kalır. |
| P02 · Devamlılık | Karşılandı | [Finance T01.2](https://github.com/rebirth-finance/finance/blob/afaae58d621dfa4a9fb854582c71fe0fee5a2228/examples/rebirth-finance/PILOT.md) geçmişsiz oturumun ilk doğrulanmış katkısını kaydediyor. Bu denetim o deneyi tekrarlamadı. |
| P03 · Karar doğruluğu | Karşılandı | Sergide iki cihazda 38 ekran ve 58 doğrudan kontrol geçti. Okul grubu değişikliğini bir gün öne çekince 31 Aralık sayacı 0 / 3 yerine 0 / 5 oldu. Ürün testi reddetti. |
| P04 · Paralellik | Karşılandı | Önceki iki dalın birleşik Finance akışı 390 ve 1366 px’te 16/16 geçti. Eksik QR ve yanlış başarı gösterimi reddedildi. Ardışık liste PR’ları paralellik kanıtı sayılmadı. |
| P05 · Keşif | Karşılandı | VIS-002’den SUM-005, VIS-017 ve iç kataloğa, RULE-SEC-001’den ekransız kapasite alanına ve iki görsele ulaşıldı. |
| P06 · Görsel deneyim | Karşılandı | Finance sahneleri ayrı oturumda [tanıtımda](https://github.com/rebirth-finance/finance/blob/afaae58d621dfa4a9fb854582c71fe0fee5a2228/examples/rebirth-finance/tanitim.html) kullanıldı. Finance 36 ve Sergi 2 asıl ya da türevi doğrulandı. #9’da mobil ve masaüstünde piksel farkı vardı. #10’da iki güncel kare bayt düzeyinde aynı. Bunlar iç kullanım örnekleri. |
| P07 · Güncellik | Kısmen karşılandı | Tarih değişikliği ART-01, ART-02 ve katalog için inceleme gerektirdi. Eksik kanıt reddedildi. Geçici kopyada yanlış README açıklaması dizin kontrolünü geçti. Kritik iddiaları kapsam, sürüm ve kullanıcı sonucuyla ayrıca karşılaştır. |
| P08 · Taşınabilirlik | Karşılandı | Sektör deneyi Sergi ve listeyle, model devri Claude’dan ChatGPT’ye #9 → #10 ile gözlendi. Tam yalıtılmış karşılaştırma yapılmadı. |
| P09 · Hız ve kalite | Kısmen karşılandı | #9 için yazar 252 sn ve 6.682 sn kurulum beklemesi bildirdi. #10 günlüğünde hazırlık sonrası ilk çalışan deneme 45,775 sn. Başlangıçlar ve kapsam farklı. Kabul sonrası hata gözlemi yok. İlk gerçek projelerde benzer risk ve kapsamı aynı başlangıç, kabul ve gözlem aralığıyla karşılaştır. |

## Kapanış kararı ve kalan risk

Ürün sahibinin hatırlatması gereken teknik adımları azaltmak için mevcut iki giriş ve tek görev kaydı korunuyor. Pilot dalları aktif iş listesinden çıktı. El ile rapor aktarma önceki turlarda yaşandı, son devirde tekrarlanmadı. Ajanlar kendiliğinden birbirini başlatmıyor. CI birleştirme yetkisi vermez. Gerçek üründe ilk davranış değişikliğinde eski veriyi ve bağlı anlatımı tekrar sına. Yalnız karşılaştırılabilir görevlerle hız hükmü ver.

## Tekrar koşulları

[Çalıştırma kılavuzu](GUIDE.md) · Linux x86_64, Chromium 149.0.7827.0, Playwright 1.62.0. [PR #12](https://github.com/rebirth-finance/finance/pull/12) ve [ilk ana dal koşusu](https://github.com/rebirth-finance/finance/actions/runs/50682334709) başarılıydı. Günlük incelemesinde ayrı dizin dosyalarından gelen Finance karelerinin yeniden üretime alınmadığı görüldü. Bu iki koşu o kareleri kanıtlamaz. Denetlenen sürümde ortak katalog okuyucusu kullanıldı ve eksik kareyi reddeden test eklendi. [Genişletilmiş ana dal koşusu](https://github.com/rebirth-finance/finance/actions/runs/50682475875) ve yerel tools/ci.py ile kontrol edildi. Özel hata denemeleri ayrı kopyalarda yapıldı. Dallar kapanış sonrasında uzak commit kimlikleriyle karşılaştırıldı. Kuaförün son düzeltmelerine yeni bir kabul verilmedi. Bu denetim kaydı incelenen teslimden sonra eklendi.

---

# Beşinci denetim · Çalışma standardı v1.3

20 Aralık 2026 · [Görev #8](https://github.com/rebirth-finance/finance/issues/8) · [Başlangıç](https://github.com/rebirth-finance/finance/commit/65f2144e2c4be76055331f8d388c8ee9a54813c2) · [Denetlenen teslim](https://github.com/rebirth-finance/finance/commit/867a941e5641095062c714938ce874cf60e3c9bd) · ChatGPT · Linux x86_64, Playwright 1.62, Chromium 149.0.7827.0

**Karar** · Çalışma ortamını kullanmaya devam et. Ürün sahibinin ajanlar arasında sonuç taşıması ilk hedeften sapma. Yeni modelin bağımsız devralması ve benzer işlerde hız kazanımı henüz gösterilmedi. Ürün kabulü bu denetimin dışında.

## İlk beş belgeye göre sonuç

| Kaynak | Yayın sonrası doğrulama |
|---|---|
| [01 · Problem](../docs/v1.0/01_problem_nedir.md) | Arşivin beş dosyası 19 Aralık asıllarıyla bayt düzeyinde eşleşti. P01–P09 satırları değişmedi. |
| [02 · Çözüm](../docs/v1.0/02_cozum_nedir.md) | Ajan ilk sonuç ile güncel kaydı ayırır, eski veriyle geçişi ve sahneyi doğrular. Kurallar [ajan girişinde](../AGENTS.md) ve [taşınabilir şablonda](../docs/_template/README.md). Yeni onay adımı yok. |
| [03 · Mimari](../docs/v1.0/03_calisma_ortami_mimarisi.md) | 2 örnek, 25 görünüm, 1.294 yerel başvuru geçti. Ürün ve disiplin aynı kaynaklara ulaşıyor. İki yönlü gezinme, ekransız alan, örneksiz başlangıç ve yeni proje denendi. |
| [04 · Tek görev](../docs/v1.0/04_tek_promptla_x_yapma.md) | Finance 16 ekran durumu, beş genişlikte tanıtım, 28 geçerli ve 34 geçersiz özet bağlantısı, 16/16 birleşik geçiş. Sergi 38 ekran ve 58 doğrudan kontrol. [Yeni kabul deneyleri](../docs/04_tek_promptla_x_yapma.md) önceki iki incelemeden türetildi. |
| [05 · Üç kural](../docs/v1.0/05_vibe_coding_3_kural.md) | Beş soru korundu. Aşağıdaki sonuçlar örneklerdeki gözlemlerle sınırlı. Geçmiş oturumları bilen bu inceleme kör deney sayılmaz. |

## P01–P09 · Hedefler değişmedi

| Hedef | Hüküm | Kanıt ve kalan iş |
|---|---|---|
| P01 · Özerklik | Sapma var | Bu görevde teknik yönlendirme veya elle devir istenmedi. Ancak önceki incelemelerde PR yorumlarına rağmen kullanıcı Claude yanıtlarını tekrar tekrar taşıdı. Düzeltme durumunu doğrudan ilgili PR’dan oku. |
| P02 · Devamlılık | Karşılandı | Önceki [devir deneyinde](https://github.com/rebirth-finance/finance/pull/1) yeni oturum arşivden tanıtımı tamamladı. Bu turda yeniden sınanmadı. |
| P03 · Karar doğruluğu | Karşılandı | Geçici kopyada okul grubu kuralını bir gün erken başlattım. 31 Aralık için 0 / 3 yerine 0 / 5 görüldü ve test düştü. RULE-SEC-001 ile policy.js sorguları iki alanı ve ART-01/02’yi buldu. |
| P04 · Paralellik | Karşılandı | Önceden birleştirilen Finance akışı iki genişlikte geçti. QR ekranının kaldırılması ve yanlış başarı gösterimi yakalandı. #5 ve #6 birbirine bağlı dallar, ayrı bir paralellik kanıtı sayılmadı. |
| P05 · Keşif | Karşılandı | VIS-002 üzerinden VIS-017, SUM-005 ve iç kataloğa ulaşıldı. S01 karar etiketi tek başına impact girdisi olarak tanınmıyor. Kararlar ürün kaydı ve kaynak yoluyla bulunuyor. |
| P06 · Görsel deneyim | Kısmen karşılandı | Ana dalda Finance 36/36, Sergi 2/2 PNG bayt düzeyinde aynı. İç tanıtım tekrar kullanımı doğrulandı. [Randevuda önceki bildirim](https://github.com/rebirth-finance/finance/pull/5#issuecomment-7891393103) yanlış kareyi geçirebildi. Aday dalların yeni sonuçları bu sayılara dahil değil. |
| P07 · Güncellik | Kısmen karşılandı | Eski kaynak, eksik kanıt ve bağlı görsel kontrolleri geçti. Geçici kopyada Sergi README’sine her ziyaretçinin beş eser seçebileceğini yazdım. Dizin kontrolü geçti. Kaynak kodun tarihini değiştirdiğimde kontrol inceleme istedi. Serbest metnin anlamı için ajan karşılaştırması gerekli. [Eski verideki hata](https://github.com/rebirth-finance/finance/pull/6#issuecomment-7891394277) ayrıca sınanmalı. |
| P08 · Taşınabilirlik | Kısmen karşılandı | Sektör değişimi ve örneksiz yeni proje deneyi geçti. [Farklı model deneyi](https://github.com/rebirth-finance/finance/issues/4#issuecomment-7888052826) eşdeğer kapsam ve erişim yalıtımı sağlamadı. Bu turda Docker yoktu. |
| P09 · Hız ve kalite | Ölçülmedi | Ölçüm aracı çalıştı. #4 süreleri referans olarak kalır. İlk turdaki eksik ve mükerrer düzeltmeler, farklı kapsam ve kabul sonrası gözlem eksikliği nedeniyle hız ve kalite farkı hesaplanamadı. |

## Yeniden doğrulama ve devir

Yayın sonrası GitHub’dan dokuz değişen dosya ve beş arşiv dosyası tekrar okundu. Yerel dosya kimlikleri eşleşti. Testler yayımlanan 2ad3cb8b433ba4c087070cd9e84e0a279ffb5d6b ağacının temiz kopyasında çalıştı. Bu rapor daha sonra eklendi. Hatalı denemeler ayrı kopyada kaldı.

- [Kılavuzdaki](GUIDE.md) referans ortamında workspace.py check, test_workspace.py, test_evidence.py, test_delivery.py ile iki örneğin dört ürün testini çalıştır. visuals.py ile iki ayrı boş dizine üret. Sayıların kapsamı yalnız bu sürüm.
- Sonraki incelemede [#5](https://github.com/rebirth-finance/finance/pull/5) ve [#6](https://github.com/rebirth-finance/finance/pull/6) uçlarını GitHub’dan oku. İkinci yanıt geciktiğinde eski başarı mesajıyla yeni kare alınamadığını ve eski biçimli kaydın eksik geçmişini güncel değerden doldurmadığını doğrula. Dallar ana dala alınmadı.
- P08 ve P09 için aynı başlangıç ve görevle yalıtılmış iki çalışma yap. Eşit kapsam, kabul testleri ve gözlem süresi kullan. İlk sonuç öncesi düzeltmeleri olay anında kaydet. #8 için ilk sonuç süresi ve kabul sonrası hata gözlemi yok. Bu rapor hız karşılaştırmasına katılmaz.

---

# Dördüncü denetim · Çalışma standardı v1.2

20 Aralık 2026 · [Görev ve başlangıç](https://github.com/rebirth-finance/finance/issues/7) · [Denetlenen teslim](https://github.com/rebirth-finance/finance/commit/45b9b3508c2021bd29aa33a080222327359baf2a) · [Randevu deney kaydı](https://github.com/rebirth-finance/finance/issues/4#issuecomment-7888052826)

**Karar** · Ortak çalışma düzenini kullanmaya devam et. [Oluşturma](https://github.com/rebirth-finance/finance/pull/5#issuecomment-7888895551) ve [değiştirme](https://github.com/rebirth-finance/finance/pull/6#issuecomment-7888896756) için teknik kabul bekliyor. Yazma gerçekleştiği halde liste yenileme hatası kullanıcıya işlemin kesinlikle başarısız olduğu şeklinde bildiriliyor. Sorun, doğrulama sonuçlarına ortalama puan verilerek kapatılamaz.

## İlk beş belgeyle karşılaştırma

19 Aralık v1.0 paketinin beş dosyasıyla depo arşivi birebir eşleşti. Yayımlanan ağaç 666bb59da4d2ee23d5b707b4555ab1a09b4f0009. Temiz kopya, Python, Playwright 1.62.0 ve Chromium 149.0.7827.0 kullanıldı. Bu rapor sonradan eklenmiştir.

| Kaynak | Gözlem |
|---|---|
| [01 · Problem](../docs/v1.0/01_problem_nedir.md) | İlk dokuz kabul koşulu aynı. Ajanlar arası düzeltme talebi iki PR'a doğrudan bırakıldı. |
| [02 · Çözüm](../docs/v1.0/02_cozum_nedir.md) | [Güncel ilke](../docs/02_cozum_nedir.md) aynı yetkili kaynağı, eski kaydı, yanıt kaybını ve tekrarları ürün sahibine hatırlatmadan araştırmayı ajana veriyor. |
| [03 · Mimari](../docs/v1.0/03_calisma_ortami_mimarisi.md) | apps ve examples ayrıldı. Kapsam testi proje geneli ve sınırlı kuralları ayırdı. Kayıtlı içerik değişmedikçe sayfalar yeniden yazılmadı. Gerekli dizin değişiklikleri Git'te kalır. |
| [04 · Tek görev](../docs/v1.0/04_tek_promptla_x_yapma.md) | [Kabul örneği](../docs/04_tek_promptla_x_yapma.md) başarısı bilinen yazmayı, kesin reddi ve yanıtı kaybolmuş işlemi ayrı sınar. PR uygulaması ve tekrar testi açık. |
| [05 · Sonuç](../docs/v1.0/05_vibe_coding_3_kural.md) | İlk sonuç öncesi 2, sonrası 1 düzeltmeli ölçüm deneyi geçti. Önceki model kayıtları geriye dönük eşitlenmedi. |

## P01–P09

| Hedef | Hüküm | Kanıt ve sınır |
|---|---|---|
| P01 · Özerklik | Bu görevde karşılandı | Teknik tarif ve elle mesaj taşıma istenmedi. D01 prototip kararı için ek onay gerekmedi. Claude'un yorumları uygulaması bekleniyor. |
| P02 · Devamlılık | Pilotta karşılandı | Geçmiş devir kaydı ve sabit sürüm yöntemi korundu. Bu denetim geçmişi gören bir oturumda yürütüldü. |
| P03 · Karar doğruluğu | Denenen kapsamda karşılandı | Sergi kuralı iki cihazda toplam 38 ekran senaryosu ve 58 doğrudan doğrulamadan geçti. Kapsamı ve tarihi değişen kararı üretimde sınamadık. |
| P04 · Paralellik | Birleşik pilotta karşılandı | Finance 16/16 geçiş. Randevu kopyalarında 12 eşzamanlı istekte tek kabul ve T02'de taşıma ile oluşturma birlikte sınandı. Bağlantı kesintisinde yanlış bildirim ayrıca açık. |
| P05 · Keşif | Örneklerde karşılandı | Ürün, disiplin, ekransız kaynak, genel kural, alan filtresi ve ters sorgu geçti. Randevu PR'ları ana dalda ürün olarak sunulmuyor. |
| P06 · Görsel hafıza | Kısmen karşılandı | Önceki iç katalog bulundu. Yeni ürün üretimi çalıştı. Randevunun farklı profilden gelen adayları inceleme bekliyor. Önceki Sonnet tesliminde görüntü yoktu. |
| P07 · Güncellik | Denenen kapsamda karşılandı | Yanlış görsel, eski kaynak, eksik kural ve eksik kanıt denemeleri geçti. Görsel farkı otomatik onaylanmadı. Serbest metin anlamını ajan değerlendirmeli. |
| P08 · Taşınabilirlik | Kısmen karşılandı | Sektör değişimi ve temiz paket çalıştı. Çevrimdışı komutun seçenekleri ve uygun olmayan paketin reddi sınandı. Docker bulunmadığı için araç durdu. Yalıtılmış ikinci model deneyi yapılmadı. |
| P09 · Hız ve kalite | Kısmen karşılandı | İlk sonuç öncesi ve sonrası ayrı hesaplanıyor. #4'te farklı kapsam ve gecikmeli kayıt var. Bu tur için de tam ilk sonuç ölçümü yok. Eşdeğer iki teslim ve kabul sonrası gözlem olmadan hız kazanımı bilinmiyor. |

## Tekrar denetimin kanıtı

- Ana dalda 25 görünüm ve 1.281 yerel başvuru denetlendi. 128 dosyanın ad, boyut ve değişiklik zamanı varsayılan testler sonunda aynı kaldı. [Çalıştırma rehberi](GUIDE.md) ve [kaynak kayıtları](RECORDS.md) geçerli.
- Kurulum betiği bu Linux ortamında var olan Python paketleriyle yeni bir Chromium kurulumu oluşturdu. Profil eşleşti. Finance için 36 ve sergi için 2 görsel karşılaştırması geçti.
- İki geçici kopyaya yalnız ilgili randevu kaynakları ve katalogları eklendi. 8e5a29d ile 28 görünüm ve 1.485 başvuru, bab11a7 ile 29 görünüm ve 1.579 başvuru doğrulandı. İki kopyanın da çalışma ortamı testleri ve mevcut randevu testleri geçti. Randevu kodu ve dalları değiştirilmedi.
- Randevu çekimi önceki Chrome 158 kayıtlarına karşı dört ve yedi aday üretti. Masaüstünde piksel, mobilde boyut farkları görüldü. Adaylar otomatik kabul edilmedi. Önceki dosyaların yanlış veya eski olduğu yalnız piksel farkıyla kanıtlanamaz.
- Sonraki kabulde başarılı yazma sonrası okuma hatasını ve yazma yanıtının kaybını ayrı göster. Kalıcı veriyi kullanıcı mesajıyla birlikte incele. Her iki PR'da tekrar yazma olmadığını doğrula. P08 için izole yeni oturum, P09 için aynı kabul koşullarına sahip ölçümler gerekli.

---

# Çalışma ortamı · Üçüncü denetim

20 Aralık 2026 · [Görev ve başlangıç](https://github.com/rebirth-finance/finance/issues/3) · [Denetlenen teslim](https://github.com/rebirth-finance/finance/commit/5af187fbdc8a81c1b8dd6b44758c1825901b0062) · [Önceki model deneyi](https://github.com/rebirth-finance/finance/issues/2#issuecomment-7885889367)

**Karar.** Sekiz düzeltmenin teknik kontrolleri geçti. Mevcut düzenle gerçek projeye başlanabilir. Yeni bir modelin yalıtılmış paketten görevi tamamlaması ve benzer iki gerçek teslimin süreleri açık kanıt olarak kalıyor. Tüm projeler için hız kazanımı sonucu çıkarılmadı.

## Başlangıçtaki beş belge

İlk beş dosya v1.0 arşiviyle birebir aynı. GitHub ana dalına yazıldıktan sonra ac21e57d1f0ebd52cf50de7472b63ba5b7846c81 ağacının temiz kopyasında denetim tekrarlandı. Rapor sonraki belge değişikliğidir.

| Başlangıç ölçütü | Bu turda gördüğüm karşılık |
|---|---|
| [01 · Problem](../docs/v1.0/01_problem_nedir.md) | Ürün sahibinden teknik açıklama, kurulum veya mesaj taşıma istenmedi. Daha önceki elle aktarımlar tarihsel kayıtta kaldı. |
| [02 · Çözüm](../docs/v1.0/02_cozum_nedir.md) | Alan kartları ve sorgu aynı katalog ve kaynak ilişkilerini kullanıyor. Testler örnekleri kaldırarak yeni bir proje oluşturdu. |
| [03 · Mimari](../docs/v1.0/03_calisma_ortami_mimarisi.md) | İki giriş, ters sorgu, görev sürümü, görsel inceleme ve tüketici kontrolleri sınandı. Salt okunur koşuda 125 dosyanın listesi, boyutu ve değişiklik zamanları korundu. |
| [04 · Tek taleple iş](../docs/v1.0/04_tek_promptla_x_yapma.md) | İki örnek, 16 birleşik geçiş, geçerlilik sınırı ve katalog sınandı. Kullanıcı araştırması ve dış yayın bu görevin kapsamı dışında. |
| [05 · Sonuç ölçümü](../docs/v1.0/05_vibe_coding_3_kural.md) | Otomatik zaman damgası ve olay ölçümü çalıştı. Araç denemeleri gerçek proje teslimi olarak sayılmadı. |

## Hedefler

| Hedef | Hüküm | Kanıt ve kalan sınır |
|---|---|---|
| P01 · Özerklik | Bu işte karşılandı | Görev sırasında gereksiz teknik yönlendirme ve elle aktarım 0. Ürün sahibinin başta ilettiği önceki rapor bu ölçümün dışında. |
| P02 · Devir | Pilotta karşılandı | İlk devir ve #2 kayıtları korunuyor. Eksik veya çift sürüm satırı reddedildi. Yeni paket ayrı oturum için hazır. |
| P03 · Karar doğruluğu | Örnekte karşılandı | Okul ve bireysel kapsamı tarih sınırında ayrıldı. 2 cihazda toplam 38 ekran senaryosu ve 58 doğrudan kontrol geçti. Geçersiz gün artık hesaplama katmanında da reddediliyor. |
| P04 · Paralellik | Pilotta karşılandı | Önceki iki dal deneyi üzerine birleşik akış 16/16 geçti. Geçici kopyada pending işlemi Ödendi gösterince test durdu. Eksik görünüm kontrolleri geçti. Yeni eşzamanlı insan süresi ölçülmedi. |
| P05 · Keşif | Denenen kapsamda karşılandı | Mobil QR aslı, özeti, kompozisyonu, sayfası ve kataloğu tek sorguda. Masaüstü QR kendi özetine gidiyor. İlgisiz özet ve diğer durumlar dışarıda kaldı. Planlanan işler ve ekransız hesaplama erişilebilir. Beyan edilmemiş tüketiciler için kod taraması hâlâ gerekli. |
| P06 · Görsel hafıza | Örnekte karşılandı | Önceki ikinci kullanım korunuyor. İki cihaz ve sunum asılları erişilebilir. Yalnız iç kullanım. |
| P07 · Güncellik | Denenen kapsamda karşılandı | Yanlış PNG, kimlik, eksik kural, eski kaynak, döngü ve izin ihlali reddedildi. Kodlama farkı ile gerçek piksel farkı ayrıldı. Serbest metnin anlam kontrolü ajana ait. |
| P08 · Taşınabilirlik | Kısmen karşılandı | Finans dışı örnek ve örneksiz başlangıç geçti. #2 model tekrarı yönlendirme içeriyordu. Yeni paketin yapısı yerel Git denemesinde sınandı. Başka bir model bu teslim üzerinde çalıştırılmadı. |
| P09 · Hız ve kalite | Kısmen karşılandı | #2 ilk kullanılabilir birleşik sonucu 170 saniyede raporladı. Bu tur araç, bekleme ve düzeltme olaylarını denedi. Tam kapsamlı karşılaştırma ve kabul sonrası hata gözlemi yok. |

## Sekiz düzeltmeyi tekrar sınamak

1. [Etki sorgusu](../tools/impact.py) için `python3 tools/workspace.py impact rebirth-finance VIS-002`. VIS-017, SUM-005, tanıtım ve katalog bulunur. VIS-018 etkilenmiş sayılmaz. Arama ipuçları testlerin yanı sıra düğme ve durum metninin yerini gösterir.
2. [Alan deneyi](../tools/test_delivery.py) bağlı özetleri kaynağa göre ayırır. Kayıtlar tekrarlanmaz.
3. Örnek testlerini parametresiz, birleşik testi --combined ile çalıştır. Dosya yenileme yalnız açık --capture ile istenir.
4. Sergi testinde geçersiz gün, artık yıl, grup, varsayılan tarih ve kararın yürürlük sınırı kapsanır.
5. GitHub görev gövdesi tek başlangıç kaynağıdır. #2'ye sonradan eklenen açıklama ilk oturumun koşullarını değiştirmez.
6. [Görsel aracı](../tools/visuals.py) ve [profil](../tools/render-profile.json) ile üret. İlk geçişte eski Finance görüntülerinin 36'sında piksel farkı görüldü. İncelemeden sonra bunlar yeni profilde yenilendi. Serginin iki görseli korundu. Teslimden sonra 36 + 2 dosyanın tamamı yeniden üretildi ve bayt düzeyinde eşleşti. Başka tarayıcı ve yazı tipi profili otomatik kabul edilmez.
7. [Paket oluşturma](../tools/task.py) sabit sürümden Git geçmişi ve önceki raporlar olmadan kopya çıkarır. GitHub yorumlarını içeri almaz. Model erişiminin yalnız paketle sınırlı tutulması ayrıca gerekir.
8. [Görev kılavuzu](GUIDE.md) ile start, first, wait, resume, fix, guide, relay, accept ve escaped kayıtlarını tut. Ölçümler olay girildiğinde alınır. Bildirilmemiş bir olayı araç kendi başına keşfedemez.

**Tekrar denetimi.** 25 görünüm, 1.265 yerel başvuru (tekrarlar dahil) ve iki proje. Finance testleri 16 ekran durumu, 5 tanıtım genişliği, 28 geçerli ve 34 geçersiz bağlantı, 51 olumsuz kontrol ve 16 birleşik geçişi kapsadı. Kökten tools/workspace.py check, tools/test_workspace.py, tools/test_evidence.py ve tools/test_delivery.py çalıştırıldı. Bir sonraki açık ölçüm iki eşdeğer görevin aynı model, erişim ve kabul şartlarıyla kaydedilmesidir.

---

# Başlangıca göre ikinci denetim

20 Aralık 2026 · [Özgün ölçütler](../docs/v1.0/01_problem_nedir.md) · [İlk denetim sürümü](https://github.com/rebirth-finance/finance/tree/79d3ad525c0bdd1c021646d42f9071755bbced9b) · [Bağımsız doğrulama](https://github.com/rebirth-finance/finance/issues/2)

Bu kayıt, ilk sonuçları değiştirmeden yeniden sınanan koşulları gösterir. Ayrı oturum ve hız değerlendirmesi açık kaldığı sürece genel başarı yüzdesi kullanılmaz. Denetim yöntemi Python, Chromium 149 ve geçici kopyalarda kasıtlı hata denemeleridir. Bu dosyanın bulunduğu commit ilk teslimi, sonraki doğrulama kaydı denetlenen GitHub sürümünü gösterir.

| Hedef | İlk hüküm | Yeniden değerlendirme | Kanıt ve sınır |
|---|---|---|---|
| P01 | Sapma | Kısmen | [Devir](STATUS.md) ve GitHub görevi hazır. Bu turda teknik mesaj taşınmadı. Birden fazla oturumun bağımsız tamamlaması bekleniyor. |
| P02 | Karşılandı | Pilotta karşılandı | T01.2 devri korunuyor. Yeni bağımsız tekrar #2 içinde. |
| P03 | Ölçülmedi | Deneyde karşılandı | S01 ve S02, grup, gün, önceki ve sonraki davranış, ekransız hesaplama ve iki cihazda kullanıcı sonucu sınandı. Gerçek yayın yok. |
| P04 | Karşılandı | Pilotta karşılandı | Birleşik akış iki genişlikte 16 geçiş. Eşzamanlı ajan çalışma süresi için sonuç çıkarılmadı. |
| P05 | Kısmen | Kısmen | Çift yönlü bağlantı, ilgisiz alan ve kayıtsız kural testleri var. Ekransız hesaplama dizinde. Geçmişsiz keşif henüz tekrarlanmadı. |
| P06 | Kısmen | Örnek kapsamda karşılandı | Önceki oturumun VIS-017 ve VIS-018 sahneleri iç katalogda yeniden kullanıldı. Diğer örnekte iki ekran ve çevrimdışı katalog var. Harici yayın izni verilmedi. |
| P07 | Kısmen | Denenen hatalar yakalandı | Yanlış dosya, değişen kimlik, eski mobil kaynak, ilişkili özet, katalog, izin ve kaynak kodu değişimi sınandı. Katalog dışındaki serbest anlatımı ajan ayrıca arar. |
| P08 | Kısmen | İki deneyde ilerleme | T01.2 model devri ayrı kanıt. Sergi örneği ve örneksiz başlangıç sektör deneyi. Aynı görevi iki modelle kontrollü tekrar açık. |
| P09 | Ölçülmedi | Üretim hızı ölçülmedi | [Ölçüm satırı](GUIDE.md) kullanıma hazır. Karşılaştırılabilir iki tam teslim ve kabul sonrası gözlem yok. |

## Tekrarlama

1. [Gezinme testi](../tools/test_workspace.py) iki girişin aynı asla ulaştığını, hatalı dizinleri, örneklerin kaldırılmasını ve yeni proje eklemeyi sınar.
2. [Kanıt testi](../tools/test_evidence.py) ayrı kopyada yanlış PNG, değiştirilmiş kimlik, eksik kayıt, kapsam, eski kaynak ve bağlı çıktıları sınar. Kontrol yalnız dosya varlığına dayanmaz. Bir test dosyasının bağlantısı başarılı çalışma anlamına gelmez.
3. [Ürün dizininden](../products/README.md) örneklerin kendi testlerine git. Tarayıcı testlerinde görsel üreten adımları ayrı kopyada çalıştır. Her görüntü farkını ürün hatası sayma.
4. [Sonuç formunu](../docs/v1.0/05_vibe_coding_3_kural.md) aynı işte doldur. Hedefin tamamlandığını söylemeden önce bağımsız oturumun kaydını kontrol et.

[Önceki devir ve deneyler](https://github.com/rebirth-finance/finance/blob/79d3ad525c0bdd1c021646d42f9071755bbced9b/examples/rebirth-finance/PILOT.md)

## GitHub’a yazıldıktan sonra yapılan doğrulama

20 Aralık 2026 · ChatGPT · [a1fadf2](https://github.com/rebirth-finance/finance/commit/a1fadf292c23d006df3fab42a39ed8079caf6fe9) · Chromium 149.0.7827.0

GitHub ana dalı bu commit'e ulaştı. GitHub ile yerel ağacın kimliği aynıydı (dbd726721002ee3ffe70f2875a43da56dd9aee53). Bu ağacın temiz kopyasında denetim tekrarlandı. Ana daldan ayrıca okunan 12 dosya aynı çıktı. Özgün beş belge 19 Aralık v1.0 arşiviyle bayt düzeyinde eşleşti.

| Belge | Tekrar denetimin sonucu |
|---|---|
| [01 · Problem](../docs/v1.0/01_problem_nedir.md) | Dokuz koşul korundu. Bu görevde kullanıcıdan teknik yönlendirme veya başka bir ajanın raporunu taşıması istenmedi. İlk turdaki sapma geçmişte kalır. |
| [02 · Çözüm](../docs/v1.0/02_cozum_nedir.md) | İki örnek ve ürün klasörleri geçici kopyadan çıkarıldı. Ortak katman yeniden üretildi, Kent arşivi eklenip doğrulandı. Yeni projede örnek içeriği gerekmedi. |
| [03 · Mimari](../docs/v1.0/03_calisma_ortami_mimarisi.md) | 25 görünüm, tekrarlar dahil 1.223 yerel başvuru geçti. Profil alanına örnek kuralları taşınmadı. Kayıtsız INV-099, README test yolu, değişmiş dosya, yanlış kimlik, döngü ve kaynak izni ihlali reddedildi. VIS-002 eskimesi VIS-017, SUM-005 ve katalogda inceleme gerektirdi. VIS-009 ve VIS-010 etkilenmedi. |
| [04 · Tek görev](../docs/v1.0/04_tek_promptla_x_yapma.md) | Sergide 2 cihaz × 2 grup × 3 tarih, geçersiz tarih ve iç katalog geçti. Yürürlük bir gün erkene alındığında okul grubu için 31 Aralık 2026 sayacı beklenen 0 / 3 yerine 0 / 5 oldu. Hatalı örnek yayımlanmadı. Diğer pilotta 16 ekran durumu, beş genişlikte tanıtım, 28 geçerli ve 34 geçersiz bağlantı, birleşik 16/16 geçiş geçti. Toplam 51 negatif kontrol geçti. |
| [05 · Sonuç](../docs/v1.0/05_vibe_coding_3_kural.md) | İki ayrı daldan arşiv ve bahçe eklendiğinde iki dizin çakıştı. Kaynaklar korundu ve yeniden üretimden sonra 4 proje, 29 görünüm, 1.303 başvuru doğrulandı. Aynı makinede new ve check toplamları sırasıyla 0,201 ve 0,214 saniyeydi. Bu yalnız araç süresidir. Kullanıcı talebinden ilk teslime geçen süre veya hız kazancı çıkarılamaz. |

**Görsel farkı.** Tarayıcı testlerinin ürettiği üç JSON kayıtlı sürümle aynı çıktı. Bu ortamda tekrar oluşturulan 36 PNG'nin baytları farklıydı. Kontrol beklenildiği gibi 36 kaydı incelemeye aldı. GitHub’daki asıllar değiştirilmedi. Görüntülerin aynı pikselleri ürettiğini varsayma.

**Tarihsel düzeltme · 20 Aralık 2026.** #2'nin ilk sürümünde bu sayfa ayrı bir başlangıç öneriyordu. İki model görevi aldıkları sıradaki ana dalı kullandı. Tek dosya farkı bu rapordu. Gerçek başlangıç sonradan [görev gövdesine](https://github.com/rebirth-finance/finance/issues/2) işlendi. İlk deneydeki yönlendirme ve zamanlama sınırlamaları geçerlidir.
