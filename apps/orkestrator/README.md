# Orkestratör 0.1.4 · Kurulum

1. İndirdiğin ZIP'i bir klasöre çıkar. Kurulumdan sonra bu klasörü sakla.
2. Masaüstü Chrome'da chrome://extensions veya Edge'de edge://extensions sayfasını aç. Geliştirici modunu aç, “Paketlenmemiş öğe yükle” ile manifest.json içeren extension klasörünü seç.
3. Aynı pencerede gemini.google.com/app, claude.ai/new ve chatgpt.com üzerinde yeni sohbetler aç. Giriş yap. Önce taslakları, araçları ve ekleri kaldır.
4. Eklentiler menüsünden Orkestratör'e bas. Dördüncü sekme açılır. Birden fazla sohbet varsa doğru sekmeleri seç. “Demoyu dene” yalnız örnek metin gösterir.
5. Konuyu gir, 1–3 tur seç ve paylaşım iznini işaretle. “Tartışmayı başlat” ile istekler sırayla otomatik gönderilir. İki tur toplam altı istek oluşturur. Tarayıcı açık kalsın. Sekmeler öne gelir. Bu sırada yazma, sohbet değiştirme veya sayfaları yenileme.
6. Yanıtların sonunda görülen ORK kodu, her isteğin ayrı bitiş işaretidir. Üç dakika sonra eksik cevap varsa kontrol et. Gönderilmiş bir isteği tekrarlama. Gerekirse isteği kopyala, ilgili sohbeti aç ve cevabı elle kaydet. Konuşmayı kapatmadan önce TXT olarak indir.

## Sınırlar

Bu erken sürümde giriş yapılmış gerçek sohbetlerle uyum henüz doğrulanmadı. Yalnız otomasyona izin verilen hesaplarda kullan. Önceki sohbetten gelen hassas içeriği yanıtlar aracılığıyla paylaşma riski var. Yalnız paylaşabileceğin verileri kullan. Otomatik araç kullanımı açık sohbetlerden kaçın. Bir sağlayıcının sayfa düzeni değişirse gönderim veya okuma durabilir. Duraklatma işlemi başlamış bir isteği geri almaz. Oturum yalnız oda açıkken korunur.

## Geliştirici

Kaynak depoda tests/test_orkestrator.py için Playwright ve CHROMIUM_PATH kullan. --extension kipinde EXTENSION_CHROME tam Chromium çalıştırıcısına işaret etmeli. Test sayfaları ağ üzerinden sağlayıcılara gitmeden yerel olarak yanıtlanır. Ekran kaydı için --capture ile yeni bir dış dizin ver.

## Opera ve 0.1 sürümünden güncelleme

Önce mevcut görüşmeyi indir. Eski extension klasörünün içeriğini yeni dosyalarla değiştir. opera://extensions sayfasında Orkestratör için yeniden yüklemeyi seç. Aynı anda iki sürümü etkin tutma. Eski oda sekmesini kapat. Üç sohbeti yenileyip yeni bir oda aç.

Eklenti seçili kutuyu 15 saniyeye kadar bekler. Mesaj henüz yazılmamışsa ilgili kartta “Kutuyu yeniden dene” seçeneği çıkar. Önce sohbeti aç ve giriş kutusunun kullanılabilir olduğunu doğrula. İsteği elle gönderdiysen tekrar deneme, yanıtı elle kaydet. Gönderim belirsizse ikinci kez otomatik gönderim yapılmaz.

Eklenti metni bir kez yerleştirir. ChatGPT ve Gemini için bölüm ayıracı kullanır. Gönder düğmesinin hazır olmasını ayrıca bekler. Otomatik gönderim gerçekleşmezse ilgili sekmeyi kontrol et. Mesaj hâlâ kutuda ve sohbete düşmemişse mavi oka bir kez bas. Oda, tur kodunu taşıyan yanıtı izlemeye devam eder. Eski sürümden kalan taslağı yeni tartışmaya taşıma.

## Yanıt bekliyorsa · 0.1.4

Sekme başlığında sürümü kontrol et. Bekleyen kartta “Yanıtı yeniden oku” yalnız okuma süresini yeniler. Otomatik gönderim yapmaz. Bitmiş cevapta ORK satırı eksikse “Yanıtı elle doğrula” ile doğru yanıtı kaydet. Son yanıt doğrulandığında sıradaki tur otomatik başlar. Eklenti güncellemesinde eski oda aktarılmaz. Güncellemeden önce eski odadaki yanıtları indir.

ChatGPT için her istekte ayrı BAS ve ORK kodları oluşturulur. İlk ve son satırda tek başına bulunan bu kodların arasındaki metin alınır. Kodlar eksikse veya birden fazla eşleşme varsa karttaki açıklamayı kontrol et. Elle kaydederken yalnız yanıt gövdesini yapıştır. Diğer sohbetlere bu kodları taşıma.
