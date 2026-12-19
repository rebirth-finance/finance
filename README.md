# Rebirth Finance · Pilot 01

[Prototipi aç](index.html). İndirdiğin klasörde index.html dosyasını tarayıcıda açman yeterli. İşlem durumunu değiştir, sonra Cüzdan ve QR ödeme arasında geç. Sayfa yenilenince örnek sıfırlanır. Tüm veriler kurgusaldır. Sunucu, ödeme veya gerçek QR kodu yoktur.

## Yeni oturum

- [Çalışma standardı](docs/03_calisma_ortami_mimarisi.md) ve [başlangıç hedefleri](docs/01_problem_nedir.md)
- [Karar, kapsam ve devir](PILOT.md)
- [Görseller](visuals/index.json) ve [doğrulama](tests/check.py)

Tarayıcı testleri için Python, Playwright ve Chromium gerekir. Kök dizinde `python tests/check.py` çalıştır. Test ekran görüntülerini ve dizini yeniler. Önceki sürümün görsellerini güncel sayma.

## Örnek görüntüler

| Cüzdan · Masaüstü | QR ödeme · Mobil |
|---|---|
| ![Cüzdanda bekliyor](visuals/desktop/transfer/wallet/pending.png) | ![QR ödemede bekliyor](visuals/mobile/transfer/qr/pending.png) |

Test ortamını hazırlamak için `python -m pip install playwright` ve `python -m playwright install chromium` kullanılabilir. Yerel Chromium varsa CHROMIUM_PATH ile seçilebilir.
