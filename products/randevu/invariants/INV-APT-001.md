# INV-APT-001 · Kayıtlı programda çakışma olmaz

Kalıcı randevu listesinde aynı personelin [RULE-APT-001](../business-rules/RULE-APT-001.md) anlamında kesişen iki randevusu hiçbir anda bulunmaz. Masaüstü ve telefon aynı [sunucuya](../../../examples/randevu/server.py) yazar. Denetim ekranda değil, tek kilit altında sunucuda yapılır. Aynı anda gelen istekler de buna dahildir.

Listeye yazan iki yol var: oluşturma (RULE-APT-001) ve değiştirme ([RULE-APT-002](../business-rules/RULE-APT-002.md)). İkisi aynı kilidi ve aynı çakışma denetimini kullanır. Reddedilen işlem kayıtlı veriyi değiştirmez. Yeni bir yazma yolu eklenirse bu denetimden geçmeli ve [testte](../../../examples/randevu/tests/test_randevu.py) eşzamanlı istekle sınanmalıdır.
