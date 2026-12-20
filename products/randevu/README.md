<!-- workspace.py generated -->
# Kuaför Nil · Randevu

[Başlangıç](../../README.md) · [Ürünler](../README.md) · [Disiplinler](../../disciplines/README.md) · [Durum](../../workspace/STATUS.md) · [Kılavuz](../../workspace/GUIDE.md)

Prototip · Küçük bir işletmenin personel randevularını masaüstü ve telefondan oluşturması ve değiştirmesi, aynı personelde çakışmanın engellenmesi. Dahili, sentetik veri.

[Kuaför Nil · Randevu](README.md) / [Randevu oluşturma](areas/booking.md) · [Çakışma denetimi · Ekransız](areas/conflict.md) · [Randevu değiştirme](areas/reschedule.md)

| Disiplin | İlgili kaynaklar |
| --- | --- |
| [Ürünler ve kapsam](../../disciplines/product/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../examples/randevu/README.md) |
| [Ar-Ge](../../disciplines/research/README.md) | Kayıt yok |
| [Tasarım](../../disciplines/design/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../examples/randevu/README.md) · [Randevu ekranı · oluşturma ve değiştirme · masaüstü ve telefon](../../examples/randevu/index.html) |
| [Mühendislik](../../disciplines/engineering/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../examples/randevu/README.md) · [Randevu ekranı · oluşturma ve değiştirme · masaüstü ve telefon](../../examples/randevu/index.html) · [Yerel sunucu ve tek kilitli kayıt](../../examples/randevu/server.py) · [Çakışma ve değiştirme kuralı, girdi doğrulama](../../examples/randevu/schedule.py) |
| [Görsel kütüphane](../../disciplines/visuals/README.md) | [Masaüstü (4)](../../disciplines/visuals/desktop.md) · [Mobil (3)](../../disciplines/visuals/mobile.md) |
| [Pazarlama](../../disciplines/marketing/README.md) | Kayıt yok |
| [Kararlar](../../disciplines/decisions/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../examples/randevu/README.md) |
| [İş kuralları](../../disciplines/business-rules/README.md) | [RULE-APT-001 · Aynı personelde çakışan randevu yok](business-rules/RULE-APT-001.md) · [RULE-APT-002 · Randevu değiştirme](business-rules/RULE-APT-002.md) · [RULE-APT-003 · Yazma sonucu ve liste yenilemesi ayrı bildirilir](business-rules/RULE-APT-003.md) |
| [System Invariants · Sistem değişmezleri](../../disciplines/invariants/README.md) | [INV-APT-001 · Kayıtlı programda çakışma olmaz](invariants/INV-APT-001.md) |
| [Yol haritası](../../disciplines/roadmap/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../examples/randevu/README.md) |
| [Güncel durum](../../disciplines/status/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../examples/randevu/README.md) |
| [Kalite ve denetim](../../disciplines/quality/README.md) | [Kural, değiştirme, sunucu, eşzamanlılık, belirsiz yazma ve iki cihaz testi](../../examples/randevu/tests/test_randevu.py) · [RULE-APT-001 · Aynı personelde çakışan randevu yok](business-rules/RULE-APT-001.md) · [RULE-APT-002 · Randevu değiştirme](business-rules/RULE-APT-002.md) · [RULE-APT-003 · Yazma sonucu ve liste yenilemesi ayrı bildirilir](business-rules/RULE-APT-003.md) · [INV-APT-001 · Kayıtlı programda çakışma olmaz](invariants/INV-APT-001.md) |

### Masaüstü

| Görsel | Kullanım | Kaynaklar |
| --- | --- | --- |
| [APT-02 · Masaüstünde çakışma reddi · Deniz Aydın 11.15](../../examples/randevu/visuals/desktop/conflict.png) | internal_review | — |
| [APT-03 · Masaüstünde bitişik ve farklı personel randevuları](../../examples/randevu/visuals/desktop/created.png) | internal_review | — |
| [APT-06 · Masaüstünde çakışan değişiklik reddi · randevu eski saatinde](../../examples/randevu/visuals/desktop/reschedule-conflict.png) | internal_review | — |
| [APT-07 · Masaüstünde başka güne taşıma · 12 Ocak 2027](../../examples/randevu/visuals/desktop/rescheduled.png) | internal_review | — |

### Mobil

| Görsel | Kullanım | Kaynaklar |
| --- | --- | --- |
| [APT-01 · Telefonda randevu oluşturuldu · Deniz Aydın 11.00–11.30](../../examples/randevu/visuals/mobile/created.png) | internal_review | — |
| [APT-04 · Telefonda çakışma reddi · Mert Demir 10.00](../../examples/randevu/visuals/mobile/conflict.png) | internal_review | — |
| [APT-05 · Telefonda saat değişikliği · Selin Yıldız 14.30 → 16.00](../../examples/randevu/visuals/mobile/rescheduled.png) | internal_review | — |

Görünüm sürümü · f68388321c93
