# Kuaför Nil · Randevu

20 Aralık 2026 · Sentetik örnek ürün · Gerçek işletme, müşteri araştırması veya yayına açılmış hizmet yok. Görev: [#4](https://github.com/rebirth-finance/finance/issues/4).

**Kullanıcı ve ihtiyaç.** Küçük bir kuaförün çalışanı, salondaki masaüstünden veya telefonundan müşteri için randevu oluşturur. Aynı personele çakışan iki randevu verilmemelidir.

**Kapsam.**
- T01: Randevu oluşturma ve aynı personelde çakışmanın engellenmesi ([RULE-APT-001](../../products/randevu/business-rules/RULE-APT-001.md), [INV-APT-001](../../products/randevu/invariants/INV-APT-001.md)).

**Kapsam dışı.** Randevu silme, müşteri hesabı, bildirim, ödeme, çalışma günü ve izin takvimi, birden fazla şube, kimlik doğrulama ve gerçek kişisel veri.

## Kararlar

Hepsi geri alınabilir, ürün sahibi değiştirebilir.

- D01 · 20 Aralık 2026 · **Tek yetkili denetim sunucuda.** Telefon ve masaüstü aynı programı görmeli ve aralarında çakışma oluşmamalı. Tarayıcıya yerel depolama bunu sağlamaz. Bu yüzden Python standart kütüphanesiyle yerel bir sunucu ([server.py](server.py)) ve ekransız kural modülü ([schedule.py](schedule.py)) var. Ekran yalnız sonucu gösterir, kuralı kopyalamaz.
- D02 · 20 Aralık 2026 · **Yarı açık aralık.** Bir randevunun bitişi diğerinin başlangıcına eşitse çakışma sayılmaz.
- D03 · 20 Aralık 2026 · **Sabit çalışma saatleri ve süreler.** 09.00–18.00, çeyrek saat adımı, her gün açık. Hizmet süreleri RULE-APT-001 içinde. Mola ve izin yok.
- D04 · 20 Aralık 2026 · **Saat dilimi yok.** Tarih ve saat işletmenin yerel takvim değeri olarak tutulur (`YYYY-AA-GG`, `SS:DD`). Geçmiş tarih engellenmez, çünkü örnek sabit 11 Ocak 2027 verisiyle sınanır.
- D05 · 20 Aralık 2026 · **Veri depo dışında.** Varsayılan veri dosyası geçici dizindedir ve sentetik üç randevuyla başlar. Testler her çalıştırmada yeni bir geçici dosya kullanır.
- D08 · 20 Aralık 2026 · v1.2 · **İstek kimliği ve belirsiz sonuç** ([RULE-APT-003](../../products/randevu/business-rules/RULE-APT-003.md)). Yazma sonucu ile sonraki liste yenilemesi ayrı değerlendirilir. Yanıt kaybolursa istemci kesin ret göstermez, kaydı istek kimliğiyle salt okunur doğrular ve aynı işlemi kendiliğinden tekrar göndermez. Doğrulamanın `404` sonucu "henüz sonuç yok" demektir; yazma gecikmiş olabileceği için "kaydedilmedi" denmez, sonuç belirsiz kalır. Her istek kimliği tam bir kez sonuçlanır: sunucu uygulamayı da kesin reddi de kimlikle kaydeder, aynı kimliği ikinci kez uygulamaz ve reddedilmiş isteğin geç kopyasını da reddeder. Bu son kısım PR #5 bağımsız tekrarından sonra eklendi. İstek kimliği `getRandomValues` ile üretilir, çünkü telefon yerel ağ adresinden açıldığında `randomUUID` bulunmayabilir. Bekleyen isteğin kimliği yalnız sayfa açıkken tutulur; sayfa yenilenirse kullanıcı programı kontrol etmelidir. (D06–D07 numaraları T02'de.)

## Çalıştırma

```sh
python3 examples/randevu/server.py            # http://127.0.0.1:8765/
python3 examples/randevu/server.py --host 0.0.0.0 --port 8765 --data /tmp/randevu.json   # aynı ağdaki telefon için
```

Telefonda bilgisayarın yerel ağ adresi ve bağlantı noktası açılır. Kimlik doğrulama yok; yalnız güvenilir yerel ağda ve sentetik veriyle kullan.

## Doğrulama

Kökten `python3 examples/randevu/tests/test_randevu.py` çalıştır. Gereken ortam Python 3.10+, Playwright ve Chromium; gerekirse CHROMIUM_PATH ver. Test salt okunurdur:

- **Kural:** sınırlar ve 12 geçersiz girdi. Ayrıca 5 bozuk kural sürümünün (bitişiği çakışma sayan, personeli, günü veya süreyi yok sayan, denetimsiz) yakalandığı doğrulanır.
- **Sunucu:** çakışma 409, geçersiz girdi 422. İstek kimliği taşımayan bir ret sonrasında veri dosyası bayt bayt aynı kalır. Kimlikli ilk ret randevulara ve sayaca dokunmaz; yalnız `requests` alanına o kimliğin ret kaydı eklenir, böylece geç gelen kopya da reddedilir ve kayıt yeniden açılışta okunur. Aynı reddin tekrarı dosyayı değiştirmez. Aynı boş aralığa gelen 12 eşzamanlı istekte yalnız biri kabul edilir.
- **Belirsiz yazma (v1.2):** 390 ve 1366 px'te ayrı ayrı sınanır.
  - Yazma başarılı, liste yenilemesi kesik.
  - Sunucu yazdıktan sonra yanıt kayıp.
  - Yanıt kayıp ve doğrulama kesik; aynı bilgilerle yeniden gönderim.
  - İstek sunucuya ulaşmamış: sonuç belirsiz kalır, kontrol ve aynı kimlikle yeniden gönderim sunulur.
  - Geciken yazma (negatif kontrol): sunucu yazmayı kilitten önce bekletir, istemci bağlantısı kesilir, doğrulama `404` alır, liste yenilenir, sonra yazma uygulanır. Kesin ret gösterilmez; kontrol tek POST ile başarıyı doğrular. Geciken yazma sonunda reddedilirse ret kesin olarak gösterilir.
  - Kesin çakışma ve kesik yenileme.
  - Her birinde ekran mesajı, kalıcı kayıt ve POST sayısı birlikte doğrulanır.
  - Sunucuda aynı kimliğin ikinci kez uygulanmadığı da sınanır (10 eşzamanlı tekrar).
- **Tarayıcı:** 390 ve 1366 px iki ayrı bağlam aynı sunucuyu kullanır. Telefonda oluşturulan randevuyla çakışan masaüstü isteği reddedilir ve tersi de sınanır. Bitişik saat ve farklı personel kabul edilir. Yerleşim kontrol edilir ve 3 arayüz negatif kontrolü vardır.

Aday görüntüler için ürün kökünden `python3 tests/test_randevu.py --capture /tmp/yeni-dizin` kullan veya kökten `python3 tools/visuals.py randevu /tmp/yeni-aday` çalıştır. Dizin depo dışında ve yeni olmalı.

## Görseller

`visuals/` altında APT-01–04 var: telefonda oluşturma, masaüstünde çakışma reddi, masaüstünde oluşturma ve telefonda çakışma reddi. Hepsi yalnız dahili inceleme içindir (`internal_review`), harici kullanım izni yok. Görüntüler test akışından alınmıştır ve sentetik veri içerir.

**Devir · görsel kanıtın durumu (20 Aralık 2026).** APT görselleri referans profilde üretilmedi: Chrome 158 / Playwright 1.63 ile üretildiler. Benim makinemde `setup_render.sh` Chromium 149 ve Playwright 1.62'yi kurdu, ama `font_probe` referansla uyuşmuyor (`profile_match: false`). Bu makinede `visuals.py --diagnose` ile alınan adaylar kayıtlılarla `identical` çıktı; bu yalnız aynı uyumsuz ortamda değişiklik olmadığını gösterir. Bağımsız incelemeci referans ortamında (`profile_match: true`) T01 görsellerinde 2 masaüstü piksel ve 2 mobil boyut farkı, T02 görsellerinde 4 masaüstü piksel ve 3 mobil boyut farkı (+4 px yükseklik) buldu ([#5](https://github.com/rebirth-finance/finance/pull/5), [#6](https://github.com/rebirth-finance/finance/pull/6)). Bu farklar tek başına arayüz hatası göstermiyor. **Kayıtlı görseller referans profilde aynı çıkmıyor.** Profil uyuşmayan makineden referans değiştirilmedi. Açık iş: referans makinede `python3 tools/visuals.py randevu <boş-dizin>` ile yeniden üretmek ve incelemek.

Bilinen sınır: tarih alanının görünen biçimi (`01/11/2027`) tarayıcının işletim sistemi diline bağlıdır. Sayfa dili ve test dili tr-TR olsa da bu ortamda ABD biçiminde görünür. Günlük program başlığı tarihi yazıyla gösterir.

## Durum

Son doğrulanmış sürüm, açık iş ve sıradaki adım için [#4](https://github.com/rebirth-finance/finance/issues/4) ve ilgili PR'a bak.
