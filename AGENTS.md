# Çalışma ilkeleri

1. README.md üzerinden ürünü veya disiplini bul. Geçerli hedef workspace/STATUS.md içinde. Örnek arşivindeki önerileri görev kabul etme. Ürün sahibinin açık talebi olmadan örnek uygulamayı geliştirme.
2. İlgili products/<kimlik>/catalog.json kaydını ve bağlantı verdiği asılları incele. Kapsamı, geçerli kararları, etkilenen tüketicileri ve görev sürümünü kontrol et. Öneriyi onay, testi yayın, prototipi gerçek hizmet gibi gösterme.
3. Mevcut kaynaktan çözülebilen teknik işleri tamamla. Yeni bir tercih veya ek yetki gerekirse yalnız o kararı sor. Paylaşılan davranış değiştiğinde kullanıcıya görünen sonucu tüketicilerle birlikte doğrula.
4. Değişen kaynağı ve gerekiyorsa dizin kaydını aynı teslimde güncelle. Görsel değiştiyse mobil, masaüstü ve bağlı sunumların güncellik ve kullanım izinlerini kontrol et. İzin belirsizse harici kullanım yok.
5. Kökten `python3 tools/workspace.py build` ve `python3 tools/workspace.py check` çalıştır. Üretilen sayfaları elle düzenleme. Paralel değişiklikte kayıtları birleştir, dizinleri yeniden üret. Giriş, kaynak, test ve açık işi erişilebilir bırak.

Kılavuz workspace/GUIDE.md. Anlamlı karar değişikliğini gerekçesiyle kaydet. Kullanıcıya depo bakımı veya oturumlar arası bilgi taşıma görevi bırakma.
