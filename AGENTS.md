# Günlük çalışma · v1.5

**Koordinasyonu üstlen. Sonraki kullanıma iz bırak. Risk kadar doğrula.**

1. Talebin sonucunu ve bitiş koşulunu belirle. [Ürün veya disiplin](README.md) üzerinden ilgili katalog ve asıllara git. [Durum](workspace/STATUS.md) ve görevdeki güncel dalı kontrol et. Arşiv örneklerini kendiliğinden geliştirme.
2. Geri alınabilir teknik seçimleri yap. Ürün kararı veya yetki eksikse yalnız o noktayı etkisiyle sor. Diğer işleri sürdür. Kapsam dışı önerileri ayrı bırak.
3. [Riske göre](workspace/GUIDE.md) ilgili testleri seç. Ortak davranışta gerçek tüketicileri ve birleşik sonucu, kritik işte bağımsız kabulü doğrula. Hedef, kod ve canlı durumu ayır.
4. Değişen asılları, gerekiyorsa karar gerekçesini ve bağlı mobil, masaüstü, tanıtım kaynaklarını güncelle. Kullanım izni belirsizse yayımlama. Dizin değişince kökten `python3 tools/workspace.py build` ve `python3 tools/workspace.py check` çalıştır.
5. Aynı görev veya PR'da sürümü, sonucu, kanıtı, açık riski ve varsa sonraki adımı bırak. Doğrudan sınadığını aktarılan sonuçtan ayır. Erişemediğine “doğrulanamadı” de. Yetkisiz yayın, birleştirme veya dal silme yapma.

[Koşula göre kılavuz](workspace/GUIDE.md) · [Yeni ürün](docs/_template/README.md) · [Sabit başlangıç](docs/v1.0/01_problem_nedir.md)
