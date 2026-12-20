// Alışveriş listesinin kalıcı kaydı. Tarayıcıda window.ShoppingList, Node testinde module.exports.
(function (root) {
  'use strict';
  const KEY = 'alisveris-listesi';
  const BACKUP = KEY + ':okunamayan';
  const VERSION = 1;
  const MAX_NAME = 80;

  const validQuantity = q => Number.isSafeInteger(q) && q >= 1 && q <= 999;

  // Kayıt her işlemden önce yeniden okunur. Ekran yalnız kalıcı kayıttaki listeyi gösterir.
  function read(storage) {
    let raw;
    try { raw = storage.getItem(KEY); } catch (e) { return { items: [], error: 'unavailable' }; }
    if (raw === null) return { items: [], raw: null };
    try {
      const data = JSON.parse(raw);
      if (!data || data.version !== VERSION || !Array.isArray(data.items)) throw new Error('format');
      const items = data.items
        .filter(i => i && typeof i.id === 'string' && typeof i.name === 'string' && i.name.trim())
        .map(i => ({ id: i.id, name: i.name, done: i.done === true, quantity: validQuantity(i.quantity) ? i.quantity : 1 }));
      return { items, raw };
    } catch (e) {
      return { items: [], raw, error: 'unreadable' };
    }
  }

  function change(storage, apply) {
    const current = read(storage);
    if (current.error === 'unavailable') return { ok: false, error: 'unavailable', items: [] };
    const outcome = apply(current.items.map(i => Object.assign({}, i)));
    if (outcome.error) return { ok: false, error: outcome.error, items: current.items };
    try {
      // Okunamayan eski kayıt sessizce kaybolmasın: ilk yazmadan önce ayrı anahtara kopyalanır.
      if (current.error === 'unreadable' && storage.getItem(BACKUP) === null) storage.setItem(BACKUP, current.raw);
      storage.setItem(KEY, JSON.stringify({ version: VERSION, items: outcome.items }));
    } catch (e) {
      return { ok: false, error: 'write', items: read(storage).items };
    }
    return { ok: true, items: read(storage).items };
  }

  function cleanName(name) {
    return String(name == null ? '' : name).replace(/\s+/g, ' ').trim().slice(0, MAX_NAME);
  }

  function add(storage, name, id, quantity = 1) {
    const clean = cleanName(name);
    return change(storage, items => {
      if (!clean) return { error: 'empty' };
      if (!validQuantity(quantity)) return { error: 'quantity' };
      return { items: items.concat({ id, name: clean, done: false, quantity }) };
    });
  }

  // Bir adımı ekrandaki eski değere değil, son kaydedilmiş adede uygula.
  function adjust(storage, id, delta) {
    return change(storage, items => {
      const item = items.find(i => i.id === id);
      if (!item) return { error: 'missing' };
      if (![1, -1].includes(delta) || !validQuantity(item.quantity + delta)) return { error: 'quantity' };
      item.quantity += delta;
      return { items };
    });
  }

  // İstenen son durum açıkça verilir. Eski ekrandan gelen tekrar, diğer pencerenin işaretini tersine çevirmez.
  function setDone(storage, id, done) {
    return change(storage, items => {
      const item = items.find(i => i.id === id);
      if (!item) return { error: 'missing' };
      item.done = done === true;
      return { items };
    });
  }

  function remove(storage, id) {
    return change(storage, items => ({ items: items.filter(i => i.id !== id) }));
  }

  function newId() {
    if (root.crypto && typeof root.crypto.randomUUID === 'function') return root.crypto.randomUUID();
    return Date.now().toString(36) + Math.random().toString(36).slice(2);
  }

  const api = { KEY, BACKUP, VERSION, MAX_NAME, read, add, adjust, setDone, remove, newId, cleanName };
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.ShoppingList = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
