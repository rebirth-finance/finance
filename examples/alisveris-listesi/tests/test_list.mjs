// Kalıcı kayıt kuralları. Kökten: node --test examples/alisveris-listesi/tests/test_list.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const L = createRequire(import.meta.url)('../list.js');

function memory (initial = {}) {
  const data = new Map(Object.entries(initial));
  return {
    data, failWrites: false,
    getItem: k => data.has(k) ? data.get(k) : null,
    setItem (k, v) { if (this.failWrites) throw new Error('QuotaExceededError'); data.set(k, String(v)); }
  };
}
const names = items => items.map(i => i.name + (i.done ? '✓' : ''));

test('ekle, işaretle, sil ve yeniden açınca aynı liste gelir', () => {
  const s = memory();
  assert.deepEqual(L.read(s).items, []);
  assert.ok(L.add(s, '  Süt ', 'a').ok);
  assert.ok(L.add(s, 'Ekmek', 'b').ok);
  assert.ok(L.add(s, 'Yumurta', 'c').ok);
  assert.ok(L.setDone(s, 'b', true).ok);
  assert.deepEqual(names(L.remove(s, 'c').items), ['Süt', 'Ekmek✓']);
  // Sayfayı kapatıp açmak: yalnız kalıcı kayıttan okunur.
  const reopened = memory(Object.fromEntries(s.data));
  assert.deepEqual(names(L.read(reopened).items), ['Süt', 'Ekmek✓']);
  assert.deepEqual(JSON.parse(reopened.getItem(L.KEY)).version, 1);
});

test('boş ad eklenmez, uzun ad kısaltılır, boşluklar sadeleşir', () => {
  const s = memory();
  for (const bad of ['', '   ', null, undefined]) {
    const r = L.add(s, bad, 'x');
    assert.equal(r.ok, false); assert.equal(r.error, 'empty');
  }
  assert.equal(s.getItem(L.KEY), null);
  assert.equal(L.add(s, 'a'.repeat(200), 'l').items[0].name.length, L.MAX_NAME);
  assert.equal(L.add(s, 'Kuru   üzüm\n', 'k').items[1].name, 'Kuru üzüm');
});

test('yazma başarısızsa önceki kayıt korunur ve ekran onu gösterir', () => {
  const s = memory();
  L.add(s, 'Süt', 'a');
  const before = s.getItem(L.KEY);
  s.failWrites = true;
  for (const r of [L.add(s, 'Ekmek', 'b'), L.setDone(s, 'a', true), L.remove(s, 'a')]) {
    assert.equal(r.ok, false); assert.equal(r.error, 'write');
    assert.deepEqual(names(r.items), ['Süt']);
  }
  assert.equal(s.getItem(L.KEY), before);
});

test('depolama kapalıysa hata bildirilir, liste uydurulmaz', () => {
  const s = { getItem () { throw new Error('SecurityError'); }, setItem () { throw new Error('SecurityError'); } };
  assert.equal(L.read(s).error, 'unavailable');
  const r = L.add(s, 'Süt', 'a');
  assert.equal(r.ok, false); assert.equal(r.error, 'unavailable'); assert.deepEqual(r.items, []);
});

test('iki sekme: eski ekrandan gelen işlem diğer sekmenin kaydını ezmez', () => {
  const s = memory();
  L.add(s, 'Süt', 'a');
  const staleView = L.read(s).items;          // Sekme A bu listeyi gösteriyor.
  L.add(s, 'Ekmek', 'b');                     // Sekme B ekler.
  L.setDone(s, 'a', true);                    // Sekme B işaretler.
  const r = L.add(s, 'Peynir', 'c');          // Sekme A eski görünümle ekler.
  assert.deepEqual(names(staleView), ['Süt']);
  assert.deepEqual(names(r.items), ['Süt✓', 'Ekmek', 'Peynir']);
  // A'nın eski ekranında Süt işaretsiz. A işaretlemek isterse sonuç yine işaretli kalır, tersine dönmez.
  assert.deepEqual(names(L.setDone(s, 'a', true).items), ['Süt✓', 'Ekmek', 'Peynir']);
  assert.deepEqual(names(L.setDone(s, 'a', true).items), ['Süt✓', 'Ekmek', 'Peynir']);
});

test('başka sekmede silinmiş ürün: işaretleme kaydı değiştirmez, silme tekrarı etkisiz', () => {
  const s = memory();
  L.add(s, 'Süt', 'a'); L.add(s, 'Ekmek', 'b');
  L.remove(s, 'a');
  const before = s.getItem(L.KEY);
  const r = L.setDone(s, 'a', true);
  assert.equal(r.ok, false); assert.equal(r.error, 'missing');
  assert.deepEqual(names(r.items), ['Ekmek']);
  assert.equal(s.getItem(L.KEY), before);
  assert.ok(L.remove(s, 'a').ok);
  assert.deepEqual(names(L.read(s).items), ['Ekmek']);
});

test('okunamayan veya başka sürümdeki kayıt sessizce silinmez', () => {
  for (const raw of ['{bozuk', JSON.stringify({ version: 2, items: [{ id: 'z', name: 'Gelecek' }] }), '[]']) {
    const s = memory({ [L.KEY]: raw });
    const state = L.read(s);
    assert.equal(state.error, 'unreadable'); assert.deepEqual(state.items, []);
    assert.equal(s.getItem(L.KEY), raw, 'yalnız okuma kaydı değiştirmez');
    assert.ok(L.add(s, 'Süt', 'a').ok);
    assert.equal(s.getItem(L.BACKUP), raw);
    assert.deepEqual(names(L.read(s).items), ['Süt']);
  }
});

test('v1 kaydındaki eksik alanlar güvenle okunur', () => {
  const raw = JSON.stringify({ version: 1, items: [{ id: 'a', name: 'Süt' }, { id: 'b', name: '' }, null, { id: 'c', name: 'Çay', done: 'evet' }, { id: 'd', name: 'Un', done: true }] });
  assert.deepEqual(names(L.read(memory({ [L.KEY]: raw })).items), ['Süt', 'Çay', 'Un✓']);
});

test('Eski v1 kayıt okunurken değişmez, işaret ve sıra korunur', () => {
  const raw = JSON.stringify({version:1,items:[{id:'a',name:'Süt',done:true}]});
  const s = memory({[L.KEY]:raw});
  assert.equal(L.read(s).items[0].quantity, 1);
  assert.equal(s.getItem(L.KEY),raw);
  L.add(s,'Süt','b',4);
  L.adjust(s,'a',1);
  assert.deepEqual(L.read(s).items.map(i=>[i.id,i.quantity,i.done]),[['a',2,true],['b',4,false]]);
  L.setDone(s,'b',true);
  assert.equal(L.adjust(s,'b',-1).items[1].quantity,3);
});

test('Sınır, geçersiz miktar ve silinmiş satır yazmayı engeller', () => {
  const s = memory();
  for (const q of [0,-1,1.2,1000,NaN,null,'2']) assert.equal(L.add(s,'Un','x',q).error,'quantity');
  assert.equal(s.getItem(L.KEY),null);
  L.add(s,'Un','x',999);
  L.add(s,'Çay','y');
  const before = s.getItem(L.KEY);
  assert.equal(L.adjust(s,'x',1).error,'quantity');
  assert.equal(L.adjust(s,'y',-1).error,'quantity');
  assert.equal(L.adjust(s,'z',1).error,'missing');
  assert.equal(s.getItem(L.KEY),before);
});
