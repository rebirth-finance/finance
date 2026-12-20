# Çalışma ilkeleri

1. README.md üzerinden ürünü veya disiplini bul. Geçerli hedef workspace/STATUS.md içinde. Örnek arşivindeki önerileri görev kabul etme. Ürün sahibinin açık talebi olmadan örnek uygulamayı geliştirme.
2. İlgili products/<kimlik>/catalog.json kaydını ve bağlantı verdiği asılları incele. Kapsamı, geçerli kararları, etkilenen tüketicileri ve görev sürümünü kontrol et. Öneriyi onay, testi yayın, prototipi gerçek hizmet gibi gösterme.
3. Mevcut kaynaktan çözülebilen teknik işleri tamamla. Yeni bir tercih veya ek yetki gerekirse yalnız o kararı sor. Paylaşılan davranış değiştiğinde kullanıcıya görünen sonucu tüketicilerle birlikte doğrula.
4. Değişen kaynağı ve gerekiyorsa dizin kaydını aynı teslimde güncelle. Görsel değiştiyse mobil, masaüstü ve bağlı sunumların güncellik ve kullanım izinlerini kontrol et. İzin belirsizse harici kullanım yok.
5. Kökten `python3 tools/workspace.py build` ve `python3 tools/workspace.py check` çalıştır. Üretilen sayfaları elle düzenleme. Paralel değişiklikte kayıtları birleştir, dizinleri yeniden üret. Giriş, kaynak, test ve açık işi erişilebilir bırak.

Kılavuz workspace/GUIDE.md. Anlamlı karar değişikliğini gerekçesiyle kaydet. Kullanıcıya depo bakımı veya oturumlar arası bilgi taşıma görevi bırakma.

6. Başlangıç için yalnız GitHub görev veya PR gövdesindeki tam commit satırını kullan. Bağımsız pakette bunun kopyası TASK.md içindedir. tools/task.py ile zamanı ve olayları kaydet. İlk kullanılabilir çıktı ve beklemeleri GUIDE içindeki ölçüm satırına göre aynı görevde tut. GitHub bağlantısıyla devret. Sonraki oturum önce son kanıtı tekrarlar. Gerekmedikçe ikinci bir kayıt açma.
7. Yeni kuralı ve gerçek tüketicilerini birlikte ara. Görsel testlerden önce kayıtlı dosyaları kontrol et. Görüntü üreten testleri geçici kopyada çalıştır. İncelenen kimlikleri ayrı ayrı kaydet. Teslimden önce tools/test_workspace.py ve tools/test_evidence.py çalıştır. İlk beş belgenin docs/v1.0 kopyasını değiştirme.

8. Alan ve tüketiciler için tools/workspace.py impact sorgusunu kullan. Metin, kimlik ve gerçek kod kullanımını da tara. Yeni testleri tools/test_delivery.py ile sına. Örneklerin normal testleri salt okunur. Görsel üretimi için tools/visuals.py kullan. Bağımsız görevde önceki cevapları açma.

9. Değişiklikten önce açıkça yazılmamış ortak veri, eşzamanlı yazma, eski ekran, tekrar ve bağlantı kesintisi koşullarını değerlendir. Yazma sonucunu liste yenilemesinden ayır. Belirsiz sonucu kesin ret gibi gösterme. İlgili olumsuz durumda kullanıcı bildirimini ve kalıcı kaydı birlikte doğrula. Teknik çözüm yetkin içindeyse uygula. Ayrıntılar docs/02 ve docs/04 içinde.
10. İlk doğrulamadan önceki düzeltme turlarını da fix olarak kaydet. Yeni proje için workspace/GUIDE.md içindeki kod kökü, cihaz ve teslim kurallarını kullan.

11. İlgili görevlerde [v1.3 deneylerini](docs/04_tek_promptla_x_yapma.md) uygula. İşlem sonucunu güncel durumdan ayır. Sürüm geçişinde eski veriyi aç, eksik geçmişi uydurma. Önceki bildirim yeni görseli doğrulamasın. Kuralı, testin ölçtüğü alanları ve açıklamaları birlikte denetle. Kanıtı aynı görevde bırak.

12. Dosyayı yok saymadan önce sürümü, yolu ve tam kapsamı doğrula. Eksik erişimde “doğrulanamadı” yaz. Kendi koşunu, aynı sürüme ait bağlantılı kanıtı ve yazar beyanını ayrı tut. [Kanıt ilkesi](docs/02_cozum_nedir.md) ve [çalıştırma kılavuzu](workspace/GUIDE.md) geçerlidir.
13. PR hedefini ve güncel kontrolleri doğrula. Pilotları arşivlerken sonucu, dalı ve commit'i kaydet. Yetki olmadan dal silme veya birleştirme yapma. [Birleştirme ve arşiv](docs/03_calisma_ortami_mimarisi.md)
