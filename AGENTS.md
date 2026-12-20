# Çalışma ilkeleri

1. README.md üzerinden ürünü veya disiplini bul. Geçerli hedef workspace/STATUS.md içinde. Örnek arşivindeki önerileri görev kabul etme. Ürün sahibinin açık talebi olmadan örnek uygulamayı geliştirme.
2. İlgili products/<kimlik>/catalog.json kaydını ve bağlantı verdiği asılları incele. Kapsamı, geçerli kararları, etkilenen tüketicileri ve görev sürümünü kontrol et. Öneriyi onay, testi yayın, prototipi gerçek hizmet gibi gösterme.
3. Mevcut kaynaktan çözülebilen teknik işleri tamamla. Yeni bir tercih veya ek yetki gerekirse yalnız o kararı sor. Paylaşılan davranış değiştiğinde kullanıcıya görünen sonucu tüketicilerle birlikte doğrula.
4. Değişen kaynağı ve gerekiyorsa dizin kaydını aynı teslimde güncelle. Görsel değiştiyse mobil, masaüstü ve bağlı sunumların güncellik ve kullanım izinlerini kontrol et. İzin belirsizse harici kullanım yok.
5. Kökten `python3 tools/workspace.py build` ve `python3 tools/workspace.py check` çalıştır. Üretilen sayfaları elle düzenleme. Paralel değişiklikte kayıtları birleştir, dizinleri yeniden üret. Giriş, kaynak, test ve açık işi erişilebilir bırak.

Kılavuz workspace/GUIDE.md. Anlamlı karar değişikliğini gerekçesiyle kaydet. Kullanıcıya depo bakımı veya oturumlar arası bilgi taşıma görevi bırakma.

6. İşe başlarken GitHub görevi veya PR'da kapsam, başlangıç commit'i ve zamanı sabitle. İlk kullanılabilir çıktı ve beklemeleri GUIDE içindeki ölçüm satırına göre aynı görevde tut. GitHub bağlantısıyla devret. Sonraki oturum önce son kanıtı tekrarlar. Gerekmedikçe ikinci bir kayıt açma.
7. Yeni kuralı ve gerçek tüketicilerini birlikte ara. Görsel testlerden önce kayıtlı dosyaları kontrol et. Görüntü üreten testleri geçici kopyada çalıştır. İncelenen kimlikleri ayrı ayrı kaydet. Teslimden önce tools/test_workspace.py ve tools/test_evidence.py çalıştır. İlk beş belgenin docs/v1.0 kopyasını değiştirme.
