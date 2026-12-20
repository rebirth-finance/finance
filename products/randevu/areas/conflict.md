<!-- workspace.py generated -->
# Çakışma denetimi · Ekransız

[Başlangıç](../../../README.md) · [Ürünler](../../README.md) · [Disiplinler](../../../disciplines/README.md) · [Durum](../../../workspace/STATUS.md) · [Kılavuz](../../../workspace/GUIDE.md)

Prototip · Küçük bir işletmenin personel randevularını masaüstü ve telefondan oluşturması ve değiştirmesi, aynı personelde çakışmanın engellenmesi. Dahili, sentetik veri.

[Kuaför Nil · Randevu](../README.md) / [Randevu oluşturma](booking.md) · **Çakışma denetimi · Ekransız** · [Randevu değiştirme](reschedule.md)

| Disiplin | İlgili kaynaklar |
| --- | --- |
| [Ürünler ve kapsam](../../../disciplines/product/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../../examples/randevu/README.md) |
| [Ar-Ge](../../../disciplines/research/README.md) | Kayıt yok |
| [Tasarım](../../../disciplines/design/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../../examples/randevu/README.md) |
| [Mühendislik](../../../disciplines/engineering/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../../examples/randevu/README.md) · [Yerel sunucu ve tek kilitli kayıt](../../../examples/randevu/server.py) · [Çakışma ve değiştirme kuralı, girdi doğrulama](../../../examples/randevu/schedule.py) |
| [Görsel kütüphane](../../../disciplines/visuals/README.md) | [Masaüstü (3)](../../../disciplines/visuals/desktop.md) · [Mobil (1)](../../../disciplines/visuals/mobile.md) |
| [Pazarlama](../../../disciplines/marketing/README.md) | Kayıt yok |
| [Kararlar](../../../disciplines/decisions/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../../examples/randevu/README.md) |
| [İş kuralları](../../../disciplines/business-rules/README.md) | [RULE-APT-001 · Aynı personelde çakışan randevu yok](../business-rules/RULE-APT-001.md) · [RULE-APT-002 · Randevu değiştirme](../business-rules/RULE-APT-002.md) |
| [System Invariants · Sistem değişmezleri](../../../disciplines/invariants/README.md) | [INV-APT-001 · Kayıtlı programda çakışma olmaz](../invariants/INV-APT-001.md) |
| [Yol haritası](../../../disciplines/roadmap/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../../examples/randevu/README.md) |
| [Güncel durum](../../../disciplines/status/README.md) | [Kapsam, kararlar D01–D08, çalıştırma ve doğrulama](../../../examples/randevu/README.md) |
| [Kalite ve denetim](../../../disciplines/quality/README.md) | [Kural, değiştirme, sunucu, eşzamanlılık, belirsiz yazma ve iki cihaz testi](../../../examples/randevu/tests/test_randevu.py) · [RULE-APT-001 · Aynı personelde çakışan randevu yok](../business-rules/RULE-APT-001.md) · [RULE-APT-002 · Randevu değiştirme](../business-rules/RULE-APT-002.md) · [INV-APT-001 · Kayıtlı programda çakışma olmaz](../invariants/INV-APT-001.md) |

### Masaüstü

| Görsel | Kullanım | Kaynaklar |
| --- | --- | --- |
| [APT-02 · Masaüstünde çakışma reddi · Deniz Aydın 11.15](../../../examples/randevu/visuals/desktop/conflict.png) | internal_review | — |
| [APT-03 · Masaüstünde bitişik ve farklı personel randevuları](../../../examples/randevu/visuals/desktop/created.png) | internal_review | — |
| [APT-06 · Masaüstünde çakışan değişiklik reddi · randevu eski saatinde](../../../examples/randevu/visuals/desktop/reschedule-conflict.png) | internal_review | — |

### Mobil

| Görsel | Kullanım | Kaynaklar |
| --- | --- | --- |
| [APT-04 · Telefonda çakışma reddi · Mert Demir 10.00](../../../examples/randevu/visuals/mobile/conflict.png) | internal_review | — |

Görünüm sürümü · 2269f1ed3162
