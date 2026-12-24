// The globe on the front page: it turns slowly until it is touched, turns any way it is dragged, and leads to the same pages
// as the flat map. Names, links, and colors come from the flat map, which stays when this cannot run. Drawn with d3-geo.
(function () {
  const world = document.querySelector('.world'), canvas = document.getElementById('globe'), where = document.getElementById('where');
  if (!world || !canvas || !canvas.getContext) return;
  const say = where.textContent, ctx = canvas.getContext('2d'), DEG = Math.PI / 180;
  const TONES = ['#8a5a35', '#b07a3c', '#76753f', '#a4553a', '#5d7558', '#9c8650'], LIT = '#d08a4e';
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  let projection = null, lands = [], zoom = 1, over = null, spinning = !still.matches, seen = true, inside = false, queued = false, last = 0;
  let width = 0, height = 0, dpr = 1, radius = 1, colors = {}, hatch = [];

  // ---------- the switch between the two maps ----------
  function choose(kind) {
    world.classList.toggle('round', kind === 'globe');
    world.querySelectorAll('[data-map]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.map === kind)));
    where.textContent = say;
    if (kind === 'globe') { start(); size(); }
  }
  world.querySelectorAll('[data-map]').forEach(b => b.addEventListener('click', () => {
    try { localStorage.setItem('map', b.dataset.map); } catch (e) { /* no storage: the globe next time */ }
    choose(b.dataset.map);
  }));

  // ---------- loading ----------
  let started = false;
  function start() {
    if (started) return;
    started = true;
    const script = url => new Promise((done, failed) => {
      const e = document.createElement('script');
      e.src = url; e.onload = done; e.onerror = failed;
      document.head.append(e);
    });
    Promise.all([fetch('/img/globe.json').then(r => { if (!r.ok) throw r.status; return r.json(); }),
      script('/lib/d3-array.min.js').then(() => script('/lib/d3-geo.min.js'))]).then(([shapes]) => ready(shapes))
      .catch(() => { started = false; choose('flat'); });
  }

  function ring(text) {
    const n = text.match(/-?\d+/g).map(Number), out = [];
    let x = 0, y = 0;
    for (let i = 0; i < n.length; i += 2) out.push([(x += n[i]) / 100, (y += n[i + 1]) / 100]);
    out.push(out[0]);
    return out;
  }

  function ready(shapes) {
    lands = [...world.querySelectorAll('svg a')].map(a => {
      const s = shapes[a.dataset.cc], kind = a.getAttribute('class');
      const shape = { type: 'MultiPolygon', coordinates: s.s.map(p => p.map(ring)) };
      return { href: a.getAttribute('href'), name: a.getAttribute('aria-label'), done: kind[0] === 'c', tone: +kind[1], shape, at: s.at, wide: s.wide, bounds: d3.geoBounds(shape),
        reach: shape.coordinates.reduce((m, q) => q[0].reduce((n, v) => Math.max(n, d3.geoDistance(v, s.at)), m), 0) };
    });
    projection = d3.geoOrthographic().clipAngle(90).precision(0).rotate([40, -30, 0]);
    size();
    canvas.classList.add('ready');
  }

  // ---------- drawing ----------
  function size() {
    if (!projection || !world.classList.contains('round')) return;
    width = canvas.clientWidth; height = canvas.clientHeight; dpr = Math.min(2, window.devicePixelRatio || 1);
    canvas.width = Math.round(width * dpr); canvas.height = Math.round(height * dpr);
    radius = Math.min(width, height) / 2 - 6;
    const css = getComputedStyle(document.documentElement), v = n => css.getPropertyValue(n).trim();
    colors = { sea: v('--card'), line: v('--line'), page: v('--bg') };
    hatch = TONES.map(tone => {
      const t = document.createElement('canvas'), n = Math.round(6 * dpr);
      t.width = t.height = n;
      const c = t.getContext('2d');
      c.fillStyle = colors.sea; c.fillRect(0, 0, n, n);
      c.globalAlpha = 0.3; c.fillStyle = tone; c.fillRect(0, 0, n, n);
      c.globalAlpha = 0.5; c.strokeStyle = tone; c.lineWidth = dpr;
      c.beginPath();
      for (const k of [-n, 0, n]) { c.moveTo(k - 1, n + 1); c.lineTo(k + n + 1, -1); }
      c.stroke();
      const p = ctx.createPattern(t, 'repeat');
      p.setTransform(new DOMMatrix().scale(1 / dpr));
      return p;
    });
    projection.translate([width / 2, height / 2]);
    draw();
  }

  function draw() {
    if (!queued) { queued = true; requestAnimationFrame(paint); }
  }

  const small = l => l.wide * DEG * radius * zoom < 9;
  const facing = l => d3.geoDistance(projection.invert([width / 2, height / 2]), l.at) < 1.5;

  function paint(now) {
    queued = false;
    if (!projection || !world.classList.contains('round')) return;
    if (spinning && seen && !inside) {
      const r = projection.rotate(), step = Math.min(100, now - last);
      projection.rotate([r[0] + step * 0.005, r[1], r[2]]);
      draw();
    }
    last = now;
    projection.scale(radius * zoom);
    const path = d3.geoPath(projection, ctx);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, width, height);
    ctx.lineJoin = 'round';
    ctx.beginPath(); path({ type: 'Sphere' }); ctx.fillStyle = colors.sea; ctx.fill();
    ctx.lineWidth = 0.5; ctx.strokeStyle = colors.line;
    ctx.beginPath(); path(GRID || (GRID = d3.geoGraticule10())); ctx.stroke();
    ctx.lineWidth = 0.7; ctx.strokeStyle = colors.page;
    const fill = l => { ctx.fillStyle = l === over ? LIT : l.done ? TONES[l.tone] : hatch[l.tone]; };
    const center = projection.invert([width / 2, height / 2]);
    for (const l of lands) {
      if (d3.geoDistance(center, l.at) > Math.PI / 2 + l.reach) continue;          // all of it is on the far side
      ctx.beginPath(); path(l.shape); fill(l); ctx.fill(); ctx.stroke();
    }
    ctx.lineWidth = 1.2;
    for (const l of lands) {
      if (!small(l) || !facing(l)) continue;
      const [x, y] = projection(l.at);
      ctx.beginPath(); ctx.arc(x, y, 4, 0, 7); fill(l); ctx.fill(); ctx.stroke();
    }
    ctx.lineWidth = 1; ctx.strokeStyle = colors.line;
    ctx.beginPath(); path({ type: 'Sphere' }); ctx.stroke();
  }
  let GRID = null;

  // ---------- which country is at a point ----------
  function find(p, reach) {
    let best = null, near = reach;
    for (const l of lands) {
      if (!small(l) || !facing(l)) continue;
      const q = projection(l.at), d = Math.hypot(q[0] - p[0], q[1] - p[1]);
      if (d < near) { near = d; best = l; }
    }
    if (best || Math.hypot(p[0] - width / 2, p[1] - height / 2) > radius * zoom) return best;
    const g = projection.invert(p);
    // the last one drawn is the one on top
    for (let i = lands.length - 1; i >= 0; i--) {
      const b = lands[i].bounds, lon = g[0];
      const within = g[1] >= b[0][1] - 1 && g[1] <= b[1][1] + 1 && (b[0][0] <= b[1][0] ? lon >= b[0][0] - 1 && lon <= b[1][0] + 1 : lon >= b[0][0] - 1 || lon <= b[1][0] + 1);
      if (within && d3.geoContains(lands[i].shape, g)) return lands[i];
    }
    return null;
  }

  function light(l) {
    if (l === over) return;
    over = l;
    where.textContent = l ? l.name : say;
    canvas.style.cursor = l ? 'pointer' : 'grab';
    draw();
  }

  // ---------- turning: the place that was taken hold of stays under the pointer (quaternions) ----------
  const onSphere = ([l, p]) => [Math.cos(l * DEG) * Math.cos(p * DEG), Math.sin(l * DEG) * Math.cos(p * DEG), Math.sin(p * DEG)];
  function fromAngles([l, p, g]) {
    const sl = Math.sin(l * DEG / 2), cl = Math.cos(l * DEG / 2), sp = Math.sin(p * DEG / 2), cp = Math.cos(p * DEG / 2), sg = Math.sin(g * DEG / 2), cg = Math.cos(g * DEG / 2);
    return [cl * cp * cg + sl * sp * sg, sl * cp * cg - cl * sp * sg, cl * sp * cg + sl * cp * sg, cl * cp * sg - sl * sp * cg];
  }
  const toAngles = ([a, b, c, d]) => [Math.atan2(2 * (a * b + c * d), 1 - 2 * (b * b + c * c)) / DEG,
    Math.asin(Math.max(-1, Math.min(1, 2 * (a * c - d * b)))) / DEG, Math.atan2(2 * (a * d + b * c), 1 - 2 * (c * c + d * d)) / DEG];
  const times = ([a, b, c, d], [e, f, g, h]) => [a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e];
  function between(v, w) {
    const x = [v[1] * w[2] - v[2] * w[1], v[2] * w[0] - v[0] * w[2], v[0] * w[1] - v[1] * w[0]], n = Math.hypot(...x);
    if (!n) return [1, 0, 0, 0];
    const t = Math.acos(Math.max(-1, Math.min(1, v[0] * w[0] + v[1] * w[1] + v[2] * w[2]))) / 2, s = Math.sin(t) / n;
    return [Math.cos(t), x[2] * s, -x[1] * s, x[0] * s];
  }
  // the place at a point; beyond the edge of the globe, the place on the edge nearest to it
  function place(p) {
    const dx = p[0] - width / 2, dy = p[1] - height / 2, d = Math.hypot(dx, dy), most = radius * zoom * 0.995;
    const k = d > most ? most / d : 1;
    return onSphere(projection.invert([width / 2 + dx * k, height / 2 + dy * k]));
  }

  const point = e => { const b = canvas.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; };
  const held = new Map();
  let grip = null, moved = 0;

  function middle() {
    const p = [...held.values()];
    return p.length > 1 ? [(p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2] : p[0];
  }
  function take() {
    const p = [...held.values()];
    grip = p.length ? { turn: projection.rotate(), at: place(middle()), apart: p.length > 1 ? Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]) : 0, zoom } : null;
  }

  canvas.addEventListener('pointerdown', e => {
    if (!projection || (e.pointerType === 'mouse' && e.button !== 0)) return;
    if (!held.size) moved = 0;
    held.set(e.pointerId, point(e));
    canvas.setPointerCapture(e.pointerId);
    spinning = false;
    take();
  });
  canvas.addEventListener('pointermove', e => {
    if (!projection) return;
    const p = point(e);
    if (!held.has(e.pointerId)) {
      inside = true;
      if (e.pointerType === 'mouse') light(find(p, 9));
      return;
    }
    const was = held.get(e.pointerId);
    moved += Math.hypot(p[0] - was[0], p[1] - was[1]);
    held.set(e.pointerId, p);
    if (moved < 6) return;
    light(null);
    canvas.style.cursor = 'grabbing';
    if (grip.apart) {
      const q = [...held.values()];
      setZoom(grip.zoom * Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]) / grip.apart);
    }
    projection.rotate(grip.turn);
    projection.rotate(toAngles(times(fromAngles(grip.turn), between(grip.at, place(middle())))));
    draw();
  });
  function release(e) {
    if (!held.delete(e.pointerId)) return;
    canvas.style.cursor = 'grab';
    if (e.type === 'pointerup' && !held.size && moved < 6) {
      const l = find(point(e), e.pointerType === 'mouse' ? 9 : 18);
      if (l) { light(l); location.href = l.href; }
    }
    if (held.size) take();
  }
  canvas.addEventListener('pointerup', release);
  canvas.addEventListener('pointercancel', release);
  canvas.addEventListener('pointerleave', () => { inside = false; if (!held.size) { light(null); draw(); } });

  // ---------- zoom, and the globe upright again ----------
  function setZoom(z) {
    zoom = Math.max(1, Math.min(12, z));
    if (projection) projection.scale(radius * zoom);
    draw();
  }
  function upright() {
    const c = projection.invert([width / 2, height / 2]);
    projection.rotate([-c[0], -c[1], 0]);
    draw();
  }
  const acts = { in: () => setZoom(zoom * 1.6), out: () => setZoom(zoom / 1.6), up: upright };
  world.querySelectorAll('[data-globe]').forEach(b => b.addEventListener('click', () => { if (projection) { spinning = false; acts[b.dataset.globe](); } }));
  // the wheel scrolls the page; with Ctrl, or as a pinch on a trackpad, it zooms the globe
  canvas.addEventListener('wheel', e => {
    if (!e.ctrlKey || !projection) return;
    e.preventDefault();
    spinning = false;
    setZoom(zoom * Math.exp(-e.deltaY * 0.01));
  }, { passive: false });
  canvas.addEventListener('keydown', e => {
    const turn = { ArrowLeft: [10, 0], ArrowRight: [-10, 0], ArrowUp: [0, -10], ArrowDown: [0, 10] }[e.key];
    if (!projection || !(turn || e.key === '+' || e.key === '=' || e.key === '-')) return;
    e.preventDefault();
    spinning = false;
    if (!turn) return setZoom(e.key === '-' ? zoom / 1.6 : zoom * 1.6);
    const r = projection.rotate();
    projection.rotate([r[0] + turn[0] / zoom, Math.max(-90, Math.min(90, r[1] + turn[1] / zoom)), r[2]]);
    draw();
  });

  new ResizeObserver(size).observe(canvas);
  new IntersectionObserver(s => { seen = s[0].isIntersecting; draw(); }).observe(canvas);
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', size);
  still.addEventListener('change', () => { if (still.matches) spinning = false; });

  if (world.classList.contains('round')) choose('globe');
})();
