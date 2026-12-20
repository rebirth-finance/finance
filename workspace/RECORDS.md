# Kaynak yazma rehberi

[Başlangıç](../README.md) · [Dizin yöntemi](GUIDE.md)

Ajan işe yarayan satırı mevcut kayıtta kullanır. Her ürün için ayrı dosyalar açmak gerekmez. Aynı kaydı birden fazla disiplinde göstermek için catalog.json içinde ilgili anahtarları birlikte belirt.

| Disiplin | Özgün kayıt ne içermeli? | Kabul örneği |
|---|---|---|
| Ürün | Kullanıcı, ihtiyaç, kapsam ve kapsam dışı davranış, olgunluk | Kullanıcı görevi ve sonuç açıkça tarif edilebiliyor. |
| Ar-Ge | Soru, kaynak bağlantısı ve tarihi, kanıt, alternatif, belirsizlik | Sonuçtan kaynağa dönülebiliyor. Varsayım görülebiliyor. |
| Tasarım | Düzenlenebilir asıl, ilgili bileşenler, cihazlar, boş ve hata halleri | Bir sonraki tasarımcı aynı durumu açabiliyor. |
| Mühendislik | Sözleşme, veri sahibi, tüketiciler, sürüm, çalıştırma yolu | Bir değişikliğin etkisi üretici ve tüketicide sınanabiliyor. |
| Görsel | Sabit kimlik, cihaz, sahne, asıl, kapsam, hak, sürüm, alternatif metin | Eski sürüm veya iç kullanım kaydı dış yayına seçilmiyor. |
| Pazarlama | Kitle, kanal, vaat, kanıt, görsel kimliği, onay kapsamı | Her iddia erişilebilir bir kanıta bağlı. |
| Kararlar | Karar kimliği, tarih, geçerlilik, kapsam, gerekçe, değiştirdiği karar | Farklı kapsamda hâlâ geçerli bir karar kaybolmuyor. |
| [İş kuralları](../disciplines/business-rules/README.md) | RULE kimliği, kapsam, koşul, beklenen davranış ve istisnalar | Bir girdi için hangi sonucun beklenmesi gerektiği belli. |
| [System Invariants](../disciplines/invariants/README.md) | INV kimliği, korunacak koşul, tüm tüketiciler ve test bağlantıları | Kuralı bozan bir sonuç ilgili kontrolde reddediliyor. |
| Yol haritası | Hedef, öncelik gerekçesi, bağımlılık, çıkış koşulu | Bir sonraki işi seçmek için ürün sahibinden teknik sıra istenmiyor. |
| Güncel durum | Görev, sürüm, son doğrulama, açık sorun, sıradaki adım | Yeni oturum çalışmayı aynı noktadan sürdürebiliyor. |
| Kalite | Kural, test girdisi, beklenen ve gözlenen sonuç, sürüm, sınır | Bilinen kötü örneğin reddedildiği gösterilebiliyor. |

## Karar örneği

**K-01 · Öneri · Yalnız sergi rehberinin çevrimdışı görünümü**

Kayıtlı eserin görseli yüklenemediğinde eser adı ve son eşitleme zamanı gösterilsin. Ziyaretçi bağlantı kesildiğinde seçkisinin kaybolduğunu düşünmesin. Yürürlük tarihi henüz yok. Canlı kullanıma dair kanıt yok.

## Devir örneği

**Görev** · Çevrimdışı seçki  
**Son sürüm** · İlgili dal ve commit bağlantısı  
**Doğrulama** · İki kayıt göründü. Üçüncü kaydın görseli eksik.  
**Sonraki adım** · K-01 geçerliyse eksik görsel davranışını sına ve mobil sahneyi güncelle.
