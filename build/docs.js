{
  const root = document.documentElement;
  const TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>';
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));

  /* ── Colour mode ── js/color-mode.js does all of it: build_docs.py puts that script in the <head> of this page,
        so the docs keep, carry and switch the mode the same way as every other page of the ASH family. */

  /* ── Copy ── */
  const outlet = $('.toast-outlet');
  function toast(text) {
    const t = document.createElement('div');
    t.className = 'toast toast-success';
    t.innerHTML = TICK + '<span></span>';
    t.querySelector('span').textContent = text;
    outlet.append(t);
    requestAnimationFrame(() => requestAnimationFrame(() => t.classList.add('is-in')));
    setTimeout(() => { t.classList.remove('is-in'); setTimeout(() => t.remove(), 320); }, 1800);
  }
  function fallbackCopy(text) {
    const a = document.createElement('textarea');
    a.value = text; a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = '0';
    document.body.append(a); a.select();
    let ok = false;
    try { ok = document.execCommand('copy'); } catch (e) {}
    a.remove();
    return ok;
  }
  function copy(text, button, what) {
    const done = () => {
      if (button.dataset.tip) {
        const tip = button.dataset.tipDefault || button.dataset.tip;
        button.dataset.tipDefault = tip; button.dataset.tip = 'Copied';
        clearTimeout(button._t);
        button._t = setTimeout(() => { button.dataset.tip = tip; }, 1600);
      }
      toast(what || ('Copied ' + (text.length > 48 ? text.slice(0, 46) + '…' : text)));
    };
    const fail = () => { if (fallbackCopy(text)) done(); else toast('Copy is blocked here: select the text and copy it'); };
    try {
      if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, fail);
      else fail();
    } catch (e) { fail(); }
  }

  /* ── Downloads: links carry a plain download attribute, which any web host serves as a download.
        The Claude artifact viewer doesn't allow plain downloads, so there the file goes through its downloads capability. ── */
  const viewer = () => !!(window.claude && typeof window.claude.use === 'function');
  async function fileBlob(href) {
    const res = await fetch(href);
    if (!res.ok) throw { code: 'fetch' };
    return res.blob();
  }

  /* The kit: the zip itself where it's served. Where it isn't (the artifact viewer can't hold a .zip),
     build the same zip here from the files it holds, listed in #kit-data. Stored, not compressed. */
  async function kitBlob(href) {
    try {
      const res = await fetch(href);
      if (res.ok) {
        const blob = await res.blob();
        const head = new Uint8Array(await blob.slice(0, 2).arrayBuffer());
        if (head[0] === 0x50 && head[1] === 0x4b) return blob;   // "PK": a real zip, not a fallback page
      }
    } catch (e) {}
    const kit = JSON.parse($('#kit-data').textContent);
    const entries = [];
    for (const [file, name] of kit.files) {
      const res = await fetch(file);
      if (!res.ok) throw { code: 'fetch' };
      entries.push({ name: kit.root + name, data: new Uint8Array(await res.arrayBuffer()) });
    }
    return zipStore(entries);
  }
  const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  const crc32 = (b) => { let c = 0xffffffff; for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 0xff] ^ (c >>> 8); return (c ^ 0xffffffff) >>> 0; };
  function zipStore(entries) {
    const enc = new TextEncoder(), parts = [], central = [];
    const DATE = ((2026 - 1980) << 9) | (1 << 5) | 1;   // 1 Jan 2026, the same fixed date as the built zip
    let offset = 0;
    for (const e of entries) {
      const name = enc.encode(e.name), crc = crc32(e.data), size = e.data.length;
      const l = new DataView(new ArrayBuffer(30));
      l.setUint32(0, 0x04034b50, true); l.setUint16(4, 20, true); l.setUint16(6, 0x0800, true); l.setUint16(12, DATE, true);
      l.setUint32(14, crc, true); l.setUint32(18, size, true); l.setUint32(22, size, true); l.setUint16(26, name.length, true);
      parts.push(l, name, e.data);
      const c = new DataView(new ArrayBuffer(46));
      c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true); c.setUint16(14, DATE, true);
      c.setUint32(16, crc, true); c.setUint32(20, size, true); c.setUint32(24, size, true); c.setUint16(28, name.length, true); c.setUint32(42, offset, true);
      central.push(c, name);
      offset += 30 + name.length + size;
    }
    const cdSize = central.reduce((n, p) => n + p.byteLength, 0);
    const end = new DataView(new ArrayBuffer(22));
    end.setUint32(0, 0x06054b50, true); end.setUint16(8, entries.length, true); end.setUint16(10, entries.length, true);
    end.setUint32(12, cdSize, true); end.setUint32(16, offset, true);
    return new Blob([...parts, ...central, end], { type: 'application/zip' });
  }
  let saver = null;
  const getSaver = () => (saver = saver || Promise.resolve(window.claude.use('downloads')).catch(() => null));
  const hideDownloads = () => $$('a[data-download]').forEach((a) => { a.style.display = 'none'; });
  if (viewer()) getSaver().then((d) => { if (!d) hideDownloads(); });
  document.addEventListener('click', async (e) => {
    const a = e.target.closest('a[data-download]');
    if (!a || !viewer()) return;
    e.preventDefault();
    const name = a.getAttribute('download');
    try {
      const d = await getSaver();
      if (!d) { hideDownloads(); toast('Downloads aren’t available here: use Open instead'); return; }
      const data = a.hasAttribute('data-kit') ? await kitBlob(a.href) : await fileBlob(a.href);
      await d.save({ filename: name, data });
      toast('Saved ' + name);
    } catch (err) {
      const code = err && err.code;
      if (code === 'declined') return;
      if (code === 'rate_limited') { toast('A download is already waiting for you to confirm'); return; }
      if (code === 'host_unavailable') { toast('Open these docs in a browser to download files'); return; }
      if (code === 'fetch' || code === 'bad_request' || code === 'transform_error') { toast('Couldn’t download ' + name); return; }
      hideDownloads(); toast('Downloads aren’t available here: use Open instead');
    }
  });

  /* ── Pages: one per hash ── */
  const pages = $$('[data-page]');
  const navLinks = $$('.sidebar a[data-nav]');
  let current = null, tocObserver = null;

  function setupToc(page) {
    if (tocObserver) tocObserver.disconnect();
    const links = $$('.toc a', page);
    const byId = Object.fromEntries(links.map((a) => [a.dataset.toc, a]));
    links.forEach((a, i) => (i === 0 ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')));
    if (!('IntersectionObserver' in window)) return;
    tocObserver = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting || !byId[en.target.id]) return;
        links.forEach((a) => a.removeAttribute('aria-current'));
        byId[en.target.id].setAttribute('aria-current', 'true');
      });
    }, { rootMargin: '-80px 0px -70% 0px' });
    $$('.doc-sec h2', page).forEach((h) => tocObserver.observe(h));
  }

  // A table that scrolls sideways takes the keyboard focus when nothing in it can, so the arrow keys scroll it in Safari too
  function setupTables(page) {
    $$('.table-wrap', page).forEach((box) => {
      const alone = box.scrollWidth > box.clientWidth + 1 && !box.querySelector('a[href], button, input, select, [tabindex="0"]');
      if (alone) box.tabIndex = 0; else box.removeAttribute('tabindex');
    });
  }
  window.addEventListener('resize', () => { if (current) setupTables(current); });

  function show(id, fromNav) {
    let target = id ? document.getElementById(id) : null;
    let page = target ? (target.matches('[data-page]') ? target : target.closest('[data-page]')) : null;
    if (!page) { page = pages[0]; target = page; }
    const changed = page !== current;
    if (changed) {
      pages.forEach((p) => { p.hidden = p !== page; });
      current = page;
      navLinks.forEach((a) => (a.dataset.nav === page.id ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current')));
      $('[data-crumb-group]').textContent = page.dataset.group;
      $('[data-crumb-page]').textContent = page.dataset.title;
      document.title = page.dataset.title + ' · ASH Design Docs';
      setupToc(page);
      setupTables(page);
      const sideLink = navLinks.find((a) => a.dataset.nav === page.id);
      if (sideLink) sideLink.scrollIntoView({ block: 'nearest' });
    }
    if (target === page) {
      window.scrollTo(0, 0);
      if (changed && fromNav) { const h1 = $('h1', page); h1.setAttribute('tabindex', '-1'); h1.focus({ preventScroll: true }); }
    } else {
      target.scrollIntoView();
    }
    closeNav();
  }
  window.addEventListener('hashchange', () => show(location.hash.slice(1), true));

  const main = $('#main');
  $('.skip').addEventListener('click', (e) => { e.preventDefault(); main.focus(); });   // stays on this page: #main isn't one of them

  /* ── While search or the drawer is open, what is behind it can't be reached with Tab ── */
  const behind = (open, ...parts) => parts.forEach((el) => { el.inert = open; });

  /* ── Mobile navigation drawer ── */
  const sidebar = $('#sidebar'), scrim = $('.scrim'), menuBtn = $('.menu-btn');
  function openNav() { sidebar.classList.add('is-open'); scrim.hidden = false; root.classList.add('nav-open'); behind(true, main, $('.topbar')); menuBtn.setAttribute('aria-expanded', 'true'); const a = $('a[aria-current="page"]', sidebar) || $('a', sidebar); a.focus(); }
  function closeNav() { if (!sidebar.classList.contains('is-open')) return; sidebar.classList.remove('is-open'); scrim.hidden = true; root.classList.remove('nav-open'); behind(false, main, $('.topbar')); menuBtn.setAttribute('aria-expanded', 'false'); }
  window.addEventListener('resize', () => { if (!menuBtn.offsetParent) closeNav(); });   // made wide with the drawer open: the page is free again

  /* ── Search ── */
  const DATA = JSON.parse($('#search-data').textContent);
  const layer = $('[data-search]'), input = $('[data-search-input]'), list = $('[data-search-results]'), empty = $('[data-search-empty]');
  let results = [], active = 0, lastFocus = null;
  function esc(s) { return String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])); }
  function search(q) {
    q = q.trim().toLowerCase();
    if (!q) return DATA.filter((d) => d.h && document.getElementById(d.h) && document.getElementById(d.h).matches('[data-page]')).slice(0, 40);
    const words = q.split(/\s+/);
    return DATA.map((d) => {
      const t = d.t.toLowerCase(), s = (d.s + ' ' + d.k).toLowerCase();
      if (!words.every((w) => t.includes(w) || s.includes(w))) return null;
      const score = (t === q ? 8 : 0) + (t.startsWith(q) ? 4 : 0) + (t.includes(q) ? 2 : 0) ;
      return { d, score };
    }).filter(Boolean).sort((a, b) => b.score - a.score).slice(0, 30).map((x) => x.d);
  }
  function render() {
    results = search(input.value);
    active = 0;
    list.innerHTML = results.map((d, i) => `<li role="option" id="sr-${i}" aria-selected="${i === 0}" data-i="${i}"><span class="sr-t">${esc(d.t)}</span><span class="sr-s">${esc(d.s)}</span></li>`).join('');
    empty.hidden = results.length > 0;
    input.setAttribute('aria-activedescendant', results.length ? 'sr-0' : '');
  }
  function move(step) {
    if (!results.length) return;
    active = (active + step + results.length) % results.length;
    $$('li', list).forEach((li, i) => li.setAttribute('aria-selected', String(i === active)));
    const li = $(`#sr-${active}`); li.scrollIntoView({ block: 'nearest' });
    input.setAttribute('aria-activedescendant', li.id);
  }
  function go(i) {
    const d = results[i]; if (!d) return;
    closeSearch(false);
    if (location.hash.slice(1) === d.h) show(d.h, true); else location.hash = d.h;
  }
  function openSearch() { lastFocus = document.activeElement; closeNav(); layer.hidden = false; behind(true, $('.topbar'), $('.layout')); input.value = ''; render(); input.focus(); }
  function closeSearch(restore = true) { if (layer.hidden) return; layer.hidden = true; behind(false, $('.topbar'), $('.layout')); if (restore && lastFocus) lastFocus.focus(); }
  input.addEventListener('input', render);
  input.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown') { e.preventDefault(); move(1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
    else if (e.key === 'Enter') { e.preventDefault(); go(active); }
  });
  list.addEventListener('click', (e) => { const li = e.target.closest('li'); if (li) go(+li.dataset.i); });
  layer.addEventListener('mousedown', (e) => { if (e.target === layer) closeSearch(); });

  document.addEventListener('keydown', (e) => {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); layer.hidden ? openSearch() : closeSearch(); return; }
    if (e.key === '/' && layer.hidden && !e.target.closest('input, textarea, [contenteditable]')) { e.preventDefault(); openSearch(); return; }
    if (e.key === 'Escape') { if (!layer.hidden) closeSearch(); else if (sidebar.classList.contains('is-open')) { closeNav(); menuBtn.focus(); } }
  });
  const isMac = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent);
  if (!isMac) $$('.search-btn .kbd').forEach((k) => { k.textContent = 'Ctrl K'; });

  /* ── Clicks ── */
  document.addEventListener('click', (e) => {
    const t = e.target;
    const b = t.closest('[data-set-mode]');
    if (b) return;   // color-mode.js
    if (t.closest('[data-open-search]')) { openSearch(); return; }
    if (t.closest('.menu-btn')) { openNav(); return; }
    if (t.closest('[data-close-nav]')) { closeNav(); menuBtn.focus(); return; }
    const c = t.closest('[data-copy]');
    if (c) { copy(c.dataset.copy, c); return; }
  });
  show(location.hash.slice(1), false);
}
