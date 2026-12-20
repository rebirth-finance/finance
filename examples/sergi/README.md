# Biçimler · Sergi rehberi

20 Aralık 2026 · P03 ve P08 için sentetik örnek · Gerçek müşteri araştırması veya yayına açılmış hizmet yok.

**Amaç.** Okul ziyaretçisi tek bir eseri seçtiğinde değişen sayacı görebilsin. [Uygulama](index.html) yerel tarayıcıda açılır. Seçim sayfa yenilenince silinir. Çok eserli kayıt ve cihazlar arası aktarım kapsam dışında.

## Kapsam ve yürürlük

- S01 · 20 Aralık 2026 · Deney varsayımı. Kısa rota için tüm gruplarda ortak üst sınır. [İş kuralı](../../products/sergi/business-rules/RULE-SEC-001.md) geçerli değerleri tutar.
- S02 · 20 Aralık 2026 · Deney varsayımı. Daha uzun okul rotası için 1 Ocak 2027 dahil yalnız okul grubunda S01 yerine geçer. Diğer ziyaretçilerde ve önceki günlerde S01 yürürlükte kalır. Bu iki seçim gerçek ürün taahhüdü oluşturmaz.

[Ekransız hesaplama](policy.js) ISO gününü ve grubu alır. Takvimde olmayan, boş veya biçimi hatalı gün için null döner. Eksik tarih parametresinde ekran örnek günü kullanır. Yalnız school okul grubudur. [Ekran](index.html) tarihi doğrular ve sonucu seçim sayacında kullanır. 20 Aralık varsayılanı değişmez. Gelecek durumunu görmek için adresin sonuna `?group=school&date=2027-01-01` ekle. Seçkime ekle düğmesine bas. [Değişmez](../../products/sergi/invariants/INV-SEC-001.md) ve [test](tests/test_guide.py) iki kapsamı birlikte korur. Sonraki değişiklikte yardım metnini, iki cihazın görselini ve [iç kataloğu](catalog.html) yeniden incele.

## Tasarım ve kanıt

Aynı görev için iki seçenek vardı. Seçkiyi ayrı ekranda açmak ek geçiş gerektiriyor. Tek eserli örnekte sayacı düğmenin altında tutmak eylem ve sonucu aynı anda görünür kılıyor. Bu seçim tasarım varsayımıdır. Kullanıcı araştırmasıyla sınanmadı.

Kökten Python, Playwright ve Chromium ile `python examples/sergi/tests/test_guide.py` çalıştır. Gerekirse CHROMIUM_PATH ver. Görselleri yenilemek için ayrı kopyada önce --capture ile çalıştır, sonra parametresiz tekrarla. Yalnız dahili değerlendirme. Katalogdaki gelecek tarihli okul örneğini bugünkü genel kural gibi kullanma.
