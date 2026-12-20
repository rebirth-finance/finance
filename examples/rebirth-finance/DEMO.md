# Rebirth Finance · Pilot 01

[Prototipi aç](index.html). İndirdiğin klasörde index.html dosyasını tarayıcıda açman yeterli. İşlem durumunu değiştir, sonra Cüzdan ve QR ödeme arasında geç. Sayfa yenilenince örnek sıfırlanır. Tüm veriler kurgusaldır. Sunucu, ödeme veya gerçek QR kodu yoktur.

## P04 · İşlem özeti

Yerel index.html adresinin sonuna `?p04=1` ekle. Cüzdan veya QR ödeme seç, durumu değiştir ve “İşlem özetini aç” bağlantısını izle. Bu yalnızca sentetik verili bir prototiptir. Durum URL üzerinden değiştirilebilir ve ödeme kanıtı olarak kullanılamaz.

[Birleşik sonuçlar](PILOT.md) · [Özet görselleri](visuals/summary.json) · [Deney görevi](P04.md)

Test sırası: `python tests/check.py`, `python tests/ozet.py`, `python tests/p04.py --combined`.

## Pilot kaynakları

- [Çalışma standardı](../../docs/03_calisma_ortami_mimarisi.md) ve [başlangıç hedefleri](../../docs/01_problem_nedir.md)
- [Karar, kapsam ve devir](PILOT.md)
- [Görseller](visuals/index.json) ve [doğrulama](tests/check.py)

Tarayıcı testleri için Python, Playwright ve Chromium gerekir. Komutları bu klasörden çalıştır. Varsayılan testler dosya yazmaz. Üretim ve karşılaştırma için [görsel kılavuzunu](../../workspace/GUIDE.md) izle. Önceki sürümün görsellerini güncel sayma.

## İki cihazlı iç tanıtım

[tanitim.html](tanitim.html) aynı RF-0042 işlemini masaüstü cüzdanda ve mobil QR ödemede, önce bekliyor sonra ödendi olarak gösterir. Yalnız dahili inceleme içindir.

![İki cihazda ödendi](visuals/multi-device/transfer/RF-0042/2-completed.png)

## Örnek görüntüler

| Cüzdan · Masaüstü | QR ödeme · Mobil |
|---|---|
| ![Cüzdanda bekliyor](visuals/desktop/transfer/wallet/pending.png) | ![QR ödemede bekliyor](visuals/mobile/transfer/qr/pending.png) |

Test ortamını hazırlamak için `python -m pip install playwright` ve `python -m playwright install chromium` kullanılabilir. Yerel Chromium varsa CHROMIUM_PATH ile seçilebilir.
