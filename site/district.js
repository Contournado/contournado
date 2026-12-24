// The district pages: the switch between U.S. and metric units, and the live map of the contour lines.
(function () {
  const root = document.documentElement;
  let map = null, scale = null;

  function units() { return root.dataset.units; }

  function setUnits(u) {
    root.dataset.units = u;
    try { localStorage.setItem('units', u); } catch (e) { /* no storage: the page's own units next time */ }
    document.querySelectorAll('[data-set-units]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.setUnits === u)));
    if (scale) scale.setUnit(u === 'us' ? 'imperial' : 'metric');
    if (map && map.getLayer('contour-labels')) map.setLayoutProperty('contour-labels', 'text-field', label());
  }

  function label() {
    return units() === 'us' ? ['concat', ['to-string', ['get', 'ele']], ' ft'] : ['concat', ['to-string', ['round', ['get', 'ele_m']]], ' m'];
  }

  document.querySelectorAll('[data-set-units]').forEach(b => b.addEventListener('click', () => setUnits(b.dataset.setUnits)));
  setUnits(units());

  const box = document.getElementById('live');
  if (!box) return;

  // MapLibre GL JS 5.24.2 and PMTiles 4.5.0, served from this site; their licenses are beside them
  const LIBRARIES = [['link', '/lib/maplibre-gl.css'], ['script', '/lib/maplibre-gl.js'], ['script', '/lib/pmtiles.js']];

  // the map under the lines; without it, the lines are drawn on plain paper
  const BASE = 'https://tiles.openfreemap.org/styles/liberty';
  const PAPER = { version: 8, sources: {}, layers: [{ id: 'paper', type: 'background', paint: { 'background-color': '#f2efe4' } }] };

  function base() {
    const stop = new AbortController();
    const timer = setTimeout(() => stop.abort(), 8000);
    return fetch(BASE, { signal: stop.signal }).then(r => { if (!r.ok) throw r.status; return r.json(); })
      .catch(() => PAPER).finally(() => clearTimeout(timer));
  }

  function load([kind, url]) {
    return new Promise((done, failed) => {
      const e = document.createElement(kind);
      if (kind === 'link') { e.rel = 'stylesheet'; e.href = url; } else e.src = url;
      e.onload = done;
      e.onerror = failed;
      document.head.append(e);
    });
  }

  async function start() {
    const [style] = await Promise.all([base(), ...LIBRARIES.map(load)]);
    const [lon, lat] = box.dataset.at.split(',').map(Number);
    const reach = 0.075, wide = reach / Math.cos(lat * Math.PI / 180);
    maplibregl.addProtocol('pmtiles', new pmtiles.Protocol().tile);
    box.textContent = '';
    map = new maplibregl.Map({
      container: box, style, center: [lon, lat], zoom: 13, minZoom: 13, maxZoom: 16,
      maxBounds: [[lon - wide * 1.6, lat - reach], [lon + wide * 1.6, lat + reach]], cooperativeGestures: true
    });
    map.addControl(new maplibregl.NavigationControl());
    scale = new maplibregl.ScaleControl({ unit: units() === 'us' ? 'imperial' : 'metric' });
    map.addControl(scale);
    map.on('style.load', () => {
      const layers = map.getStyle().layers;
      const symbol = (layers.find(l => l.type === 'symbol') || {}).id;
      const road = (layers.find(l => ['waterway', 'transportation', 'building', 'boundary'].includes(l['source-layer'])) || {}).id;
      map.addSource('relief', {
        type: 'raster-dem', tiles: ['https://tiles.mapterhorn.com/{z}/{x}/{y}.webp'], encoding: 'terrarium', tileSize: 512, maxzoom: 12,
        attribution: 'Elevation: <a href="https://mapterhorn.com/attribution">Mapterhorn</a>'
      });
      map.addSource('contours', {
        type: 'vector', url: 'pmtiles://' + new URL(box.dataset.tiles, location.href).href,
        attribution: 'Contour lines: <a href="https://contournado.com">Contournado</a>, CC BY 4.0'
      });
      map.addLayer({ id: 'relief', type: 'hillshade', source: 'relief', paint: { 'hillshade-exaggeration': 0.35 } }, road);
      map.addLayer({
        id: 'contours', type: 'line', source: 'contours', 'source-layer': 'contours',
        paint: { 'line-color': '#8a5a35', 'line-width': ['case', ['==', ['get', 'idx'], true], 1.4, 0.6], 'line-opacity': 0.8 }
      }, symbol);
      map.addLayer({
        id: 'contour-labels', type: 'symbol', source: 'contours', 'source-layer': 'contours', filter: ['==', ['get', 'idx'], true],
        layout: { 'symbol-placement': 'line', 'text-field': label(), 'text-font': ['Noto Sans Regular'], 'text-size': 11 },
        paint: { 'text-color': '#5c3a1e', 'text-halo-color': 'rgba(255,255,255,0.85)', 'text-halo-width': 1.5 }
      }, symbol);
    });
  }

  // the map and its libraries are loaded only when the reader comes near it
  new IntersectionObserver((seen, watcher) => {
    if (!seen.some(s => s.isIntersecting)) return;
    watcher.disconnect();
    start().catch(() => { box.textContent = 'The map could not be loaded.'; });
  }, { rootMargin: '300px' }).observe(box);
})();
