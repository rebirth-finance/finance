# Orkestratör · İlk ürün teslimi

22 Aralık 2026 · Standart v1.5 · Masaüstü tarayıcı eklentisi, erken sürüm.

Ürün sahibi konuyu dördüncü sekmede açar. Gemini, Claude ve ChatGPT aynı penceredeki seçili sohbetlerde sırayla tetiklenir. Üç yanıt gelince her katılımcıya diğer iki görüş ve geri çağrı gönderilir. Aracı sunucu, API anahtarı veya sohbet arşivi kurulmaz. Model sağlayıcıları kendi sohbetlerini saklayabilir.

## O01 · İlk kapsam

Tarayıcı sekmelerine erişim için Manifest V3 seçildi. İki tur varsayılandır. Kullanıcı 1–3 tur seçebilir. Sınır, denetimsiz tekrar ve kota tüketimini önler. İlk tur bağımsızdır. Turlar salt metindir, ekler desteklenmez. Kullanıcı mevcut konuşmalardan etkilenmemek için yeni sohbet açmalıdır.

## Kurulum ve devir

[Kurulum ve sınırlar](../../apps/orkestrator/README.md) · [Yerel demo görüntüsü](../../apps/orkestrator/visuals/desktop/room.png) · [Tarayıcı deneyi](../../apps/orkestrator/tests/test_orkestrator.py)

İlk kabul, temsili sayfalarda iki tur, altı gönderim ve doğru alıcılardır. Canlı sağlayıcıların giriş yapmış hesaplarıyla doğrulama bekliyor. Seçiciler değişebilir. Canlı denemede hassas olmayan tek konuyla önce bir tur dene. Mesaj tanınmıyorsa aynı isteği otomatik tekrarlama. Görsel, gerçek sağlayıcı yanıtı veya yayın izni kanıtı değildir.

## T01 · Doğrulama

[PR #14](https://github.com/rebirth-finance/finance/pull/14) · [Dört sekme](https://github.com/rebirth-finance/finance/actions/runs/50938278690) · [Çalışma alanı](https://github.com/rebirth-finance/finance/actions/runs/50938278694)

cd95989 sürümünde gerçek tarayıcıya kurulan eklenti üç temsili sayfaya iki turda altı istek gönderdi. Geciken üçüncü yanıt, duraklatma, önceki mesaj, dolu taslak, yanlış alıcı ve durdurma koşulları sınandı. Sağlayıcılara veri iletilmedi. Demo görseli referans ortamında yeniden doğrulandı. Sonraki çalıştırmada test tarayıcısını doğrudan Playwright seçer. En son koşuyu PR üzerinden doğrula.

## T01.1 · 0.1.1 · Opera geri bildirimi

Claude yanıtlandı. Gemini ve ChatGPT ilk kutu denetiminde durdu. Ekran görüntüsü hangi koşulun gerçekleştiğini ayırmıyor. Eski kod aynı uyarıyı hem geç gelen kutuda hem ilgisiz ses durdurma düğmesinde verdi. Yeni sürüm yazmadan önce 15 saniyeye kadar hazır olma durumunu yoklar. Girdi, meşguliyet ve taslak ayrıdır. Yalnız yazılmadığı bilinen kutu yeniden denenebilir. Etkin turdaki diğer yanıtlar korunur. Gerçek Opera sekmelerindeki sonuç henüz doğrulanmadı.

## T01.2 · 0.1.2 · Yazma ve gönderme

Opera görüntüsünde Gemini paragraf sınırlarını düşürdü. ChatGPT metni gösterdi, düğmenin teknik kimliği görüntüden belirlenemiyor. Eski kodda satırları birleştiren editör ve etiketsiz composer-submit-button ayrı ayrı sıfır gönderimle sonuçlandı. Yeni akış metni bir kez yazar. Aynı sekme ve metin kontrolüyle etkin düğmeyi bekler. Tıklamadan sonra yeniden göndermez. Doğrulanmamış durumda kullanıcı eliyle gönderilen aynı kodlu mesajın yanıtını da izler. Yerel temsili kontroller kullanıcı hesabında canlı doğrulama yerine geçmez.

## T01.3 · 0.1.3 · Gönderilmiş mesajın yanıtını bulma

Opera bildiriminde üç mesaj gitmiş, yalnız Claude yanıtı alınmıştı. ChatGPT sonunda istekle eşleşen kod göründü. Gemini görüntüsünde son satır görünmedi. Eski okuyucu, kod ayrı paragraftayken ve son öğe boşken temsili sayfalarda cevabı kaçırdı. Ekran görüntüsü canlı sayfa yapısını kesinleştirmiyor.

Okuyucu son yanıt adaylarında isteğe özgü bitiş satırını arar. İki ardışık okumada metin ve sohbet adresi eşleşmelidir. Okumayı yenilemek aynı isteği tekrar göndermez. Yarım, gizli, üretimi süren veya yalnız eski koda sahip örnekler teslim sayılmaz. Eksik kodu kullanıcı doğrulayabilir. Gerçek Opera oturumunda üç tur henüz doğrulanmadı.

## T01.4 · 0.1.4 · ChatGPT yanıt sınırları

Opera denemesinde Gemini ve Claude tamamlandı, ChatGPT son kodu yazdığı halde oda 2/3 kaldı. Canlı DOM bilinmiyor. 0.1.3 okuyucusu tanınan kapsayıcısı olmayan temsili sayfada yanıtı bulamadı. ChatGPT artık isteğe özgü BAS ve ORK satırlarıyla sınırlanıyor. Kodlar tekil olmalı ve gövde iki okumada aynı adreste doğrulanmalı. Belirsizlikte otomatik aktarım yapılmaz.

Yerel Chromium denemesinde etiketsiz bloklar, açık Shadow DOM, bölünmüş kod ve sekiz olumsuz örnek geçti. Demo görüntüsü değişmedi. Gerçek Opera oturumunda otomatik tur geçişi doğrulanmadı.
