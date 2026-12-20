# Alışveriş listesi

20 Aralık 2026 · Çalışma ortamını sınamak için sentetik örnek · Gerçek kullanıcı araştırması veya yayına açılmış hizmet yok.

**Amaç.** Kişi alacaklarını adetleriyle yazar, aldıklarını işaretler, gereksizleri siler ve sayfayı kapatıp açtığında kaldığı yerden devam eder. [Uygulama](index.html) dosya olarak tarayıcıda açılır. Kurulum ve sunucu gerekmez.

## Kapsam ve kararlar

- L01 · 20 Aralık 2026 · Ürün sahibinin talebi. Ekle, işaretle, sil ve kalıcı liste. Hesap, sunucu, cihazlar arası senkronizasyon ve ek özellik yok.
- L02 · 20 Aralık 2026 · Ajan tercihi. Kayıt `localStorage` içinde `alisveris-listesi` anahtarında, sürüm 1 biçiminde tutulur. Gerekçe: tek tarayıcı için en basit kalıcı kayıt, bağımlılık yok.
- L03 · 20 Aralık 2026 · Ajan tercihi. Silme anında uygulanır, geri alma yok. Ürünler eklenme sırasında kalır, alınanlar üstü çizili görünür. Gerekçe: talep dışında özellik eklememek.
- L04 · 20 Aralık 2026 · Ajan tercihi. Aynı tarayıcıda iki sekme veya yazma hatası için [iş kuralı](../../products/alisveris-listesi/business-rules/RULE-LIST-001.md) ve [değişmez](../../products/alisveris-listesi/invariants/INV-LIST-001.md) uygulanır. Bu cihazlar arası senkronizasyon değildir, yalnız aynı kaydın ezilmesini önler.

- L05 · 20 Aralık 2026 · Miktar eklendi. Ajan tercihi olarak birim adet, başlangıç değeri 1 ve aralık 1–999. Üç basamaklı giriş mobilde kısa kalır. Sürüm 1 satırına isteğe bağlı `quantity` eklendi. Önceki sürümde miktarı olmayan ürünler 1 görünür. Eski kodla tekrar yazmak miktarları kaldırabilir. Açık eski sekmeleri yenile.

## Yapı

- [index.html](index.html) · Ekran, stil ve olaylar. Ekran her zaman kalıcı kayıttan çizilir.
- [list.js](list.js) · Okuma, ekleme, miktar değiştirme, işaretleme ve silme. Tarayıcıda `window.ShoppingList`, Node testinde modül olarak yüklenir.

## Doğrulama

- Birim testi, kurulum gerektirmez: kökten `node --test examples/alisveris-listesi/tests/test_list.mjs`.
- Tarayıcı testi: `bash tools/setup_render.sh` ile kurulan ortamda kökten `python3 examples/alisveris-listesi/tests/test_alisveris_listesi.py`. 390 ve 1366 px genişlikte miktar sınırları, artırma, azaltma, ekleme, işaretleme, silme, yeniden açma, iki sekme, yazma hatası ve okunamayan kayıt sınanır.
- Görseller: LST-01 mobil ve LST-02 masaüstü, yeniden açılan liste sahnesi, yalnız iç değerlendirme. `python3 tools/visuals.py alisveris-listesi /tmp/yeni-aday` ile üretildi. Miktar değişikliğinde iki görsel de referans profilde yenilendi. Çekimden önce yeniden açılan listede ürün adları, adetler (2, 1, 4), işaretler ve form kontrol edilir.

## Durum

Sonuç ve açık iş PR kaydında. Sonraki değişiklikte iki testi, iki cihaz görselini ve bu karar listesini birlikte güncelle.
