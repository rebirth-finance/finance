# Transfer durumunu gösterme

[Ürün dizini](../../products/) · [Pilot kararları ve sonuçlar](../../PILOT.md)

**D01 / INV-001** · RF-0042 örneğinde yalnız completed başarı gösterir. [Durum tablosu](../../../../docs/04_tek_promptla_x_yapma.md) · [Özet sözleşmesi](../../P04.md)

| Değişiklikten etkilenebilecek yer | Kaynak | Doğrulama |
|---|---|---|
| [Cüzdan](../../products/wallet/) ve [QR ödeme](../../products/qr-payment/) | [Ortak ekran](../../index.html) | [Ekranlar ve cihazlar](../../tests/check.py) |
| [İşlem özeti](../../products/transaction-summary/) | [Özet](../../ozet.html) | [Bağlantı girdileri](../../tests/ozet.py) · [Birleşik akış](../../tests/p04.py) |
| Dahili sunum | [Sunum](../../tanitim.html) | [Görsel kimlikleri](../../visuals/ids.json) ve [sunum testi](../../tests/check.py) |

Yeni bir durum eklenirse önce gerçek tüketicileri kodda ara. Bu tabloyu tek başına eksiksizlik kanıtı sayma. Kullanıcı metni, başarı işareti, geçersiz giriş ve görsel güncelliğini birlikte kontrol et. Komutlar [çalıştırma kaydında](../../DEMO.md).

Bu pilot gerçek işlem durumu sorgulamaz. Bağlantıdaki değer değiştirilebilir. Özet ödeme kanıtı olamaz.
