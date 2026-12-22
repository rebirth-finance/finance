# Orkestratör · İlk ürün teslimi

22 Aralık 2026 · Standart v1.5 · Masaüstü tarayıcı eklentisi, erken sürüm.

Ürün sahibi konuyu dördüncü sekmede açar. Gemini, Claude ve ChatGPT aynı penceredeki seçili sohbetlerde sırayla tetiklenir. Üç yanıt gelince her katılımcıya diğer iki görüş ve geri çağrı gönderilir. Aracı sunucu, API anahtarı veya sohbet arşivi kurulmaz. Model sağlayıcıları kendi sohbetlerini saklayabilir.

## O01 · İlk kapsam

Tarayıcı sekmelerine erişim için Manifest V3 seçildi. İki tur varsayılandır. Kullanıcı 1–3 tur seçebilir. Sınır, denetimsiz tekrar ve kota tüketimini önler. İlk tur bağımsızdır. Turlar salt metindir, ekler desteklenmez. Kullanıcı mevcut konuşmalardan etkilenmemek için yeni sohbet açmalıdır.

## Kurulum ve devir

[Kurulum ve sınırlar](../../apps/orkestrator/README.md) · [Yerel demo görüntüsü](../../apps/orkestrator/visuals/desktop/room.png) · [Tarayıcı deneyi](../../apps/orkestrator/tests/test_orkestrator.py)

İlk kabul, temsili sayfalarda iki tur, altı gönderim ve doğru alıcılardır. Canlı sağlayıcıların giriş yapmış hesaplarıyla doğrulama bekliyor. Seçiciler değişebilir. Canlı denemede hassas olmayan tek konuyla önce bir tur dene. Mesaj tanınmıyorsa aynı isteği otomatik tekrarlama. Görsel, gerçek sağlayıcı yanıtı veya yayın izni kanıtı değildir.
