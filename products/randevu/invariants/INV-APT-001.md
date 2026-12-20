# INV-APT-001 · Kayıtlı programda çakışma olmaz

Kalıcı randevu listesinde aynı personelin [RULE-APT-001](../business-rules/RULE-APT-001.md) anlamında kesişen iki randevusu hiçbir anda bulunmaz. Masaüstü ve telefon aynı [sunucuya](../../../examples/randevu/server.py) yazar. Denetim ekranda değil, tek kilit altında sunucuda yapılır. Aynı anda gelen istekler de buna dahildir. Reddedilen işlem kayıtlı veriyi değiştirmez. Randevu listesine yazan her yeni yol (ör. değiştirme) aynı denetimden geçmelidir. [Test](../../../examples/randevu/tests/test_randevu.py)
