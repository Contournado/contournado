// The globe on the front page: it turns slowly until it is touched, turns any way it is dragged, and leads to the same pages
// as the flat map. Names, links, and colors come from the flat map, which stays when this cannot run.
//
// Every point is kept as a vector from the middle of the Earth. The view is a matrix: its rows are the right, the top, and the
// front of the picture. A point behind the edge of the globe is moved out to the edge, which closes the outline of a country
// that is partly behind it; that holds for any outline less than a quarter of the way around, and none is larger.
(function () {
  const world = document.querySelector('.world'), canvas = document.getElementById('globe'), where = document.getElementById('where');
  if (!world || !canvas || !canvas.getContext) return;
  const say = where.textContent, ctx = canvas.getContext('2d'), DEG = Math.PI / 180;
  const TONES = ['#8a5a35', '#b07a3c', '#76753f', '#a4553a', '#5d7558', '#9c8650'], LIT = '#d08a4e';
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  let view = null, lands = [], zoom = 1, over = null, spinning = !still.matches, seen = true, inside = false, queued = false, last = 0;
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
    fetch('/img/globe.json').then(r => { if (!r.ok) throw r.status; return r.json(); }).then(ready)
      .catch(() => { started = false; choose('flat'); });
  }

  const vector = (lon, lat) => [Math.cos(lon * DEG) * Math.cos(lat * DEG), Math.sin(lon * DEG) * Math.cos(lat * DEG), Math.sin(lat * DEG)];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const angle = (a, b) => Math.acos(Math.max(-1, Math.min(1, dot(a, b))));

  // an outline as one row of numbers, x y z x y z; a long side gets points along it, so that it follows the parallel
  function ring(text) {
    const n = text.match(/-?\d+/g).map(Number), at = [], out = [];
    let x = 0, y = 0;
    for (let i = 0; i < n.length; i += 2) at.push([(x += n[i]) / 100, (y += n[i + 1]) / 100]);
    at.forEach((a, i) => {
      const b = at[(i + 1) % at.length], round = Math.abs(b[0] - a[0]) > 180 ? 360 * Math.sign(b[0] - a[0]) : 0;
      const parts = Math.max(1, Math.ceil(Math.max(Math.abs(b[0] - round - a[0]), Math.abs(b[1] - a[1])) / 1.5));
      for (let k = 0; k < parts; k++) out.push(...vector(a[0] + (b[0] - round - a[0]) * k / parts, a[1] + (b[1] - a[1]) * k / parts));
    });
    return Float64Array.from(out);
  }

  // a piece of land: its rings, the middle of it, and how far from there its farthest point is
  function piece(rings) {
    const r = rings.map(ring), m = [0, 0, 0];
    for (let i = 0; i < r[0].length; i++) m[i % 3] += r[0][i];
    const long = Math.hypot(...m), middle = m.map(v => v / long);
    let reach = 0;
    for (let i = 0; i < r[0].length; i += 3) reach = Math.max(reach, angle(middle, [r[0][i], r[0][i + 1], r[0][i + 2]]));
    return { rings: r, middle, reach };
  }

  const GRID = [];
  function ready(shapes) {
    lands = [...world.querySelectorAll('svg a')].map(a => {
      const s = shapes[a.dataset.cc], kind = a.getAttribute('class');
      return { href: a.getAttribute('href'), name: a.getAttribute('aria-label'), done: kind[0] === 'c', tone: +kind[1], pieces: s.s.map(piece), at: vector(...s.at), wide: s.wide, path: null };
    });
    const line = (f, from, to) => { const o = []; for (let v = from; v <= to; v += 2) o.push(...f(v)); GRID.push(Float64Array.from(o)); };
    for (let lon = -180; lon < 180; lon += 10) line(v => vector(lon, v), lon % 90 ? -80 : -90, lon % 90 ? 80 : 90);
    for (let lat = -80; lat <= 80; lat += 10) line(v => vector(v, lat), -180, 180);
    view = facing(-40, 30);
    size();
    canvas.classList.add('ready');
  }

  // the view with this place in the middle and north up
  function facing(lon, lat) {
    const e = vector(lon + 90, 0), f = vector(lon, lat);
    return [e, [f[1] * e[2] - f[2] * e[1], f[2] * e[0] - f[0] * e[2], f[0] * e[1] - f[1] * e[0]], f];
  }

  // ---------- drawing ----------
  function size() {
    if (!view || !world.classList.contains('round')) return;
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
    draw();
  }

  function draw() {
    if (!queued) { queued = true; requestAnimationFrame(paint); }
  }

  const small = l => l.wide * DEG * radius * zoom < 9;
  const onFront = l => dot(view[2], l.at) > 0.07;
  const spot = v => [width / 2 + dot(view[0], v) * radius * zoom, height / 2 - dot(view[1], v) * radius * zoom];

  // the outline of a country as it is seen now, or null when none of it is
  function outline(l) {
    const out = new Path2D(), R = radius * zoom, X = width / 2, Y = height / 2, [a, b, c] = view;
    let any = false;
    for (const p of l.pieces) {
      if (dot(c, p.middle) < -Math.sin(Math.min(Math.PI / 2, p.reach))) continue;                                  // behind the globe
      const m = spot(p.middle), far = p.reach * R + 4;
      if (m[0] < -far || m[0] > width + far || m[1] < -far || m[1] > height + far) continue;                        // outside the picture
      let front = false;
      for (const r of p.rings) for (let i = 0; i < r.length && !front; i += 3) front = c[0] * r[i] + c[1] * r[i + 1] + c[2] * r[i + 2] > 0;
      if (!front) continue;
      any = true;
      for (const r of p.rings) {
        for (let i = 0; i < r.length; i += 3) {
          let x = a[0] * r[i] + a[1] * r[i + 1] + a[2] * r[i + 2], y = b[0] * r[i] + b[1] * r[i + 1] + b[2] * r[i + 2];
          if (c[0] * r[i] + c[1] * r[i + 1] + c[2] * r[i + 2] < 0) { const k = Math.hypot(x, y) || 1; x /= k; y /= k; }
          if (i) out.lineTo(X + x * R, Y - y * R); else out.moveTo(X + x * R, Y - y * R);
        }
        out.closePath();
      }
    }
    return any ? out : null;
  }

  function paint(now) {
    queued = false;
    if (!view || !world.classList.contains('round')) return;
    if (spinning && seen && !inside) {
      turnEast(Math.min(100, now - last) * 0.005);
      draw();
    }
    last = now;
    const R = radius * zoom, [a, b, c] = view;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, width, height);
    ctx.lineJoin = 'round';
    ctx.beginPath(); ctx.arc(width / 2, height / 2, R, 0, 7); ctx.fillStyle = colors.sea; ctx.fill();
    ctx.lineWidth = 0.5; ctx.strokeStyle = colors.line;
    ctx.beginPath();
    for (const g of GRID) {
      let on = false;
      for (let i = 0; i < g.length; i += 3) {
        if (c[0] * g[i] + c[1] * g[i + 1] + c[2] * g[i + 2] < 0) { on = false; continue; }
        const x = width / 2 + (a[0] * g[i] + a[1] * g[i + 1] + a[2] * g[i + 2]) * R, y = height / 2 - (b[0] * g[i] + b[1] * g[i + 1] + b[2] * g[i + 2]) * R;
        if (on) ctx.lineTo(x, y); else ctx.moveTo(x, y);
        on = true;
      }
    }
    ctx.stroke();
    ctx.lineWidth = 0.7; ctx.strokeStyle = colors.page;
    const fill = l => { ctx.fillStyle = l === over ? LIT : l.done ? TONES[l.tone] : hatch[l.tone]; };
    for (const l of lands) {
      l.path = outline(l);
      if (l.path) { fill(l); ctx.fill(l.path, 'evenodd'); ctx.stroke(l.path); }
    }
    ctx.lineWidth = 1.2;
    for (const l of lands) {
      if (!small(l) || !onFront(l)) continue;
      ctx.beginPath(); ctx.arc(...spot(l.at), 4, 0, 7); fill(l); ctx.fill(); ctx.stroke();
    }
    ctx.lineWidth = 1; ctx.strokeStyle = colors.line;
    ctx.beginPath(); ctx.arc(width / 2, height / 2, R, 0, 7); ctx.stroke();
  }

  // ---------- which country is at a point ----------
  function find(p, reach) {
    let best = null, near = reach;
    for (const l of lands) {
      if (!small(l) || !onFront(l)) continue;
      const q = spot(l.at), d = Math.hypot(q[0] - p[0], q[1] - p[1]);
      if (d < near) { near = d; best = l; }
    }
    if (best || Math.hypot(p[0] - width / 2, p[1] - height / 2) > radius * zoom) return best;
    // the last one drawn is the one on top
    for (let i = lands.length - 1; i >= 0; i--) if (lands[i].path && ctx.isPointInPath(lands[i].path, p[0] * dpr, p[1] * dpr, 'evenodd')) return lands[i];
    return null;
  }

  function light(l) {
    if (l === over) return;
    over = l;
    where.textContent = l ? l.name : say;
    canvas.style.cursor = l ? 'pointer' : 'grab';
    draw();
  }

  // ---------- turning: the place that was taken hold of stays under the pointer ----------
  function square(m) {                              // small errors add up over many turns: exact right angles again
    const unit = v => { const n = Math.hypot(...v); return v.map(x => x / n); };
    const f = unit(m[2]), k = dot(m[0], f), e = unit(m[0].map((v, i) => v - k * f[i]));
    return [e, [f[1] * e[2] - f[2] * e[1], f[2] * e[0] - f[0] * e[2], f[0] * e[1] - f[1] * e[0]], f];
  }
  // the view m, turned in the picture by an angle around an axis of the picture
  function turned(m, [x, y, z], t) {
    const c = Math.cos(t), s = Math.sin(t), d = 1 - c;
    const r = [[c + x * x * d, x * y * d - z * s, x * z * d + y * s], [y * x * d + z * s, c + y * y * d, y * z * d - x * s], [z * x * d - y * s, z * y * d + x * s, c + z * z * d]];
    return square(r.map(q => [0, 1, 2].map(i => q[0] * m[0][i] + q[1] * m[1][i] + q[2] * m[2][i])));
  }
  function turnEast(degrees) { view = turned(view, [view[0][2], view[1][2], view[2][2]], degrees * DEG); }
  // where a point of the picture is on the globe, seen from the front; beyond the edge, the place on the edge nearest to it
  function place(p) {
    let x = (p[0] - width / 2) / (radius * zoom), y = (height / 2 - p[1]) / (radius * zoom);
    const d = Math.hypot(x, y), k = d > 0.995 ? 0.995 / d : 1;
    x *= k; y *= k;
    return [x, y, Math.sqrt(1 - x * x - y * y)];
  }
  function dragged(m, from, to) {
    const x = [from[1] * to[2] - from[2] * to[1], from[2] * to[0] - from[0] * to[2], from[0] * to[1] - from[1] * to[0]], n = Math.hypot(...x);
    return n < 1e-9 ? m : turned(m, x.map(v => v / n), Math.atan2(n, dot(from, to)));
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
    grip = p.length ? { turn: view, at: place(middle()), apart: p.length > 1 ? Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1]) : 0, zoom } : null;
  }

  canvas.addEventListener('pointerdown', e => {
    if (!view || (e.pointerType === 'mouse' && e.button !== 0)) return;
    if (!held.size) moved = 0;
    held.set(e.pointerId, point(e));
    canvas.setPointerCapture(e.pointerId);
    spinning = false;
    take();
  });
  canvas.addEventListener('pointermove', e => {
    if (!view) return;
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
    view = dragged(grip.turn, grip.at, place(middle()));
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
    draw();
  }
  function upright() {
    const f = view[2], lat = Math.asin(Math.max(-1, Math.min(1, f[2]))) / DEG;
    // right over a pole every way is up: the picture stays as it is turned
    view = Math.abs(lat) > 89.9 ? view : facing(Math.atan2(f[1], f[0]) / DEG, lat);
    draw();
  }
  const acts = { in: () => setZoom(zoom * 1.6), out: () => setZoom(zoom / 1.6), up: upright };
  world.querySelectorAll('[data-globe]').forEach(b => b.addEventListener('click', () => { if (view) { spinning = false; acts[b.dataset.globe](); } }));
  // the wheel scrolls the page; with Ctrl, or as a pinch on a trackpad, it zooms the globe
  canvas.addEventListener('wheel', e => {
    if (!e.ctrlKey || !view) return;
    e.preventDefault();
    spinning = false;
    setZoom(zoom * Math.exp(-e.deltaY * 0.01));
  }, { passive: false });
  canvas.addEventListener('keydown', e => {
    const turn = { ArrowLeft: [10, 0], ArrowRight: [-10, 0], ArrowUp: [0, 10], ArrowDown: [0, -10] }[e.key];
    if (!view || !(turn || e.key === '+' || e.key === '=' || e.key === '-')) return;
    e.preventDefault();
    spinning = false;
    if (!turn) return setZoom(e.key === '-' ? zoom / 1.6 : zoom * 1.6);
    if (turn[0]) turnEast(turn[0] / zoom); else view = turned(view, [1, 0, 0], turn[1] / zoom * DEG);
    draw();
  });

  new ResizeObserver(size).observe(canvas);
  new IntersectionObserver(s => { seen = s[0].isIntersecting; draw(); }).observe(canvas);
  matchMedia('(prefers-color-scheme: dark)').addEventListener('change', size);
  still.addEventListener('change', () => { if (still.matches) spinning = false; });

  if (world.classList.contains('round')) choose('globe');
})();
