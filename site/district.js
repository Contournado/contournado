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

  const LIBRARIES = [
    ['link', 'https://unpkg.com/maplibre-gl@5.24.2/dist/maplibre-gl.css', 'sha384-uTttxo/aOKbdE5RlD/SPzSDoDmNvGlUYPjONi2MN/b7c9HPSvW07OIuyP7uL6jxK'],
    ['script', 'https://unpkg.com/maplibre-gl@5.24.2/dist/maplibre-gl.js', 'sha384-X6kbdejl82fAIaiA17OIV7LfhWyT6rQvwuUjE6h1+vcrMM+DMjVkzy6lgHDrNksF'],
    ['script', 'https://unpkg.com/pmtiles@4.5.0/dist/pmtiles.js', 'sha384-pbKNZbDshUsLnZMIVsn/t+j3xEY9PGfuX5Z22l5rcy/obXz3EwaMx1F5d9sRsJMn']];

  function load([kind, url, integrity]) {
    return new Promise((done, failed) => {
      const e = document.createElement(kind);
      if (kind === 'link') { e.rel = 'stylesheet'; e.href = url; } else e.src = url;
      e.integrity = integrity;
      e.crossOrigin = 'anonymous';
      e.onload = done;
      e.onerror = failed;
      document.head.append(e);
    });
  }

  async function start() {
    await Promise.all(LIBRARIES.map(load));
    const [lon, lat] = box.dataset.at.split(',').map(Number);
    const reach = 0.075, wide = reach / Math.cos(lat * Math.PI / 180);
    maplibregl.addProtocol('pmtiles', new pmtiles.Protocol().tile);
    box.textContent = '';
    map = new maplibregl.Map({
      container: box, style: 'https://tiles.openfreemap.org/styles/liberty', center: [lon, lat], zoom: 12.6, minZoom: 11, maxZoom: 16,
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
