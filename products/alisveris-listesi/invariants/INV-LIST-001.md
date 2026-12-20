# INV-LIST-001 · Kaydedilmiş ürün sessizce kaybolmaz

Kullanıcının açıkça silmediği bir ürün hiçbir işlemle kayıttan düşmez.

- Aynı tarayıcıda iki sekme açıksa her işlem güncel kaydı yeniden okur. Eski ekrandan yapılan ekleme diğer sekmenin eklediği veya işaretlediği ürünü ezmez. Diğer sekmedeki değişiklik açık ekrana yansır.
- Adet değişikliği son kaydedilmiş miktara uygulanır. Satırın kimliği, adı, sırası ve alındı işareti korunur. Silinmiş satır geri gelmez. İşaretlemek miktarı değiştirmez.
- İşaretleme istenen son durumu yazar. Aynı işlemin tekrarı işareti tersine çevirmez. Başka sekmede silinmiş ürün işaretlenmeye çalışılırsa kayıt değişmez, liste yenilenir ve neden gösterilir.
- Okunamayan veya başka sürümdeki kayıt yalnız okunurken değişmez. İlk yazmadan önce `alisveris-listesi:okunamayan` anahtarına kopyalanır.

[İş kuralı](../business-rules/RULE-LIST-001.md) · [Birim testi](../../../examples/alisveris-listesi/tests/test_list.mjs) · [Tarayıcı testi](../../../examples/alisveris-listesi/tests/test_alisveris_listesi.py)
