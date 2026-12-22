# Kontrollü deneyler · v1.5

[Günlük çalışma](../workspace/GUIDE.md) · [Sonuç şablonu](05_vibe_coding_3_kural.md)

Bu protokol yalnız açıkça istenen karşılaştırmalar içindir. Günlük işte kronometre, elle yazılmış başlangıç satırı, kör paket veya Docker gerekmez. Olağan devirde önceki kanıtı kullan. Kör deneyde tarafsız görev dışındaki önceki yanıtları açma. İlk çıktı öncesi ve sonrası düzeltmeleri ayır.

## Düzeltme sayımının ortak tanımı

İlk doğrulanmış kullanılabilir çıktıdan önceki her başarısız denetimden sonra yapılan düzeltme turunu da gerçekleştiği anda fix olarak kaydet. Aynı sebeple aynı turda değişen çok sayıda dosya tek düzeltmedir. Kodu, testi veya ortamı düzelttiğini notta belirt. Kodu değiştirmeden aynı deneyi yeniden çalıştırmak yeni düzeltme sayılmaz.

first, görevde istenen çekirdek sonucun kabul örneğiyle ilk doğrulandığı andır. PR'ın açılışı ve nihai kabul ayrı olaylardır. Araç first öncesini ve sonrasını ayrı sayar. Eksik veya geriye dönük kaydı karşılaştırmadan çıkar. Yeni istekler düzeltme değildir. Kabulden sonra bulunan hatayı escaped ile ayrıca kaydet. [Araç ve deney koşulları](../workspace/GUIDE.md).

## Ölçüm ve devir

Yürüyen iş için tek bir GitHub görevi veya PR kullan. Yeni hedef geldiğinde saati ve commit'i başta kaydet. İlk kullanılabilir sonuç zamanını son kabulden ayır. Bekleme ve düzeltmeleri olay anında yaz. Karşılaştırma için aynı kapsam, risk ve kabul eşiğini kullan.

| Görev / commit / model | Alındı | İlk kullanılabilir | Bekleme | Teknik yönlendirme / elle aktarım | Düzeltme | Kabul sonrası hata / gözlem süresi | Son kanıt ve açık iş |
|---|---|---|---|---|---|---|---|
| … | … | … | … | … | … | … | … |

Aynı görevde iki ajan çalışırsa ortak kaynağı birleştir, üretilen dizinleri yeniden oluştur ve Git’te yalnız çözülen yolları işaretle. Birleşik sürümde testleri tekrarla. Özet veya sohbete taşıma görevini ürün sahibine verme.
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
