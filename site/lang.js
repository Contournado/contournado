// The language of the site. A page lists itself in every language it has as <link rel="alternate" hreflang>; with two or
// more, a picker goes into its head, and the choice is kept for the next pages. Without a choice nothing is changed.
(function () {
  const here = document.documentElement.lang.split('-')[0];
  const pages = {};
  document.querySelectorAll('link[rel="alternate"][hreflang]').forEach(l => {
    if (l.hreflang !== 'x-default') pages[l.hreflang] = new URL(l.href).pathname;
  });
  const codes = Object.keys(pages);
  if (codes.length < 2) return;

  let choice = null;
  try { choice = localStorage.getItem('language'); } catch (e) { /* no storage: the page as it is */ }
  if (choice && choice !== here && pages[choice]) {
    location.replace(pages[choice] + location.search + location.hash);
    return;
  }

  document.addEventListener('DOMContentLoaded', () => {
    const own = code => {
      try { const n = new Intl.DisplayNames([code], { type: 'language' }).of(code); return n.charAt(0).toLocaleUpperCase(code) + n.slice(1); } catch (e) { return code; }
    };
    const pick = document.createElement('select');
    pick.className = 'language';
    pick.setAttribute('aria-label', 'Language');
    pick.style.cssText = 'position:absolute;top:0.8em;inset-inline-end:0.8em;font:inherit;font-size:0.9em;padding:0.3em 0.5em;' +
      'border:1px solid var(--line,#ccc);border-radius:8px;background:var(--card,#fff);color:var(--ink,#222)';
    codes.forEach(code => {
      const o = new Option(own(code), code, code === here, code === here);
      o.lang = code;
      pick.append(o);
    });
    pick.addEventListener('change', () => {
      try { localStorage.setItem('language', pick.value); } catch (e) { /* no storage: this once */ }
      location.href = pages[pick.value] + location.hash;
    });
    const head = document.querySelector('header') || document.body;
    if (getComputedStyle(head).position === 'static') head.style.position = 'relative';
    head.append(pick);
  });
})();
