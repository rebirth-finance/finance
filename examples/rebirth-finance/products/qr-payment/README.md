# QR ödeme

[Ürün dizini](../) · [Ortak kural ve etki alanı](../../capabilities/transfer-status/) · [Deney sonuçları](../../PILOT.md)

**Dahili prototip** · Kullanıcı satıcı ödemesinin durumunu görür. Bu akış cüzdanla aynı örnek işlemi paylaşır. Kamera ve gerçek QR tarama kapsam dışıdır.

[Uygulama kaynağı](../../index.html) · [Test](../../tests/check.py) · [Çalıştırma](../../DEMO.md) · [Görsel kayıtları](../../visuals/index.json)

## RF-0042 · Bekleyen işlem

| [Masaüstü](../../visuals/desktop/transfer/qr/) | [Mobil](../../visuals/mobile/transfer/qr/) |
|---|---|
| ![QR ödeme masaüstü](../../visuals/desktop/transfer/qr/pending.png) | ![QR ödeme mobil](../../visuals/mobile/transfer/qr/pending.png) |

[İşlem özetine](../transaction-summary/) ve [iki cihazlı sunuma](../../visuals/multi-device/transfer/RF-0042/) bağlıdır. Gerçek para hareketi yoktur. Harici tanıtım izni verilmemiştir. Bu örnek için bağımsız Ar-Ge veya pazarlama onayı kaydedilmedi.

[Özet geçişini dene](../../DEMO.md) · Yerel uygulamayı `index.html?p04=1` ile açıp ilgili görünümü seç ve “İşlem özetini aç” bağlantısını izle. Bağlı özetler alan kartında cihazlarına göre yer alır.
