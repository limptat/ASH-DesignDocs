/* Draws the hero of a solution's page as one plain SVG, from the page itself. build_assets.py runs it in the website's page:
   heroSvg() returns the text of the file. Every colour, width and opacity is written on the shape it belongs to, so the
   file needs no CSS and opens the same in a browser, Figma and Illustrator. */
window.heroSvg = () => {
  const view = document.querySelector('.band-view'), scene = view.querySelector('.scene');
  const B = view.getBoundingClientRect(), W = Math.round(B.width), H = Math.round(B.height);
  const n = (v, d = 2) => String(+(+v).toFixed(d));
  const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
  const defs = [], layers = [];
  const layer = (id, body, attrs = '') => { if (body) layers.push(`<g id="${id}"${attrs}>\n${body}\n</g>`); };
  let ids = 0;

  /* ── Colours: any CSS colour as #rrggbb and an opacity ── */
  const probe = Object.assign(document.createElement('canvas'), { width: 1, height: 1 }).getContext('2d', { willReadFrequently: true });
  function colour(css) {
    const alpha = /\/\s*([\d.]+)\s*\)$/.exec(css) || /^rgba\([^)]*,\s*([\d.]+)\)$/.exec(css);
    const solid = css.replace(/\s*\/\s*[\d.]+\s*\)$/, ')').replace(/^rgba\((.*),\s*[\d.]+\)$/, 'rgb($1)');
    probe.clearRect(0, 0, 1, 1); probe.fillStyle = '#000'; probe.fillStyle = solid; probe.fillRect(0, 0, 1, 1);
    const [r, g, b] = probe.getImageData(0, 0, 1, 1).data;
    return { hex: '#' + [r, g, b].map((v) => v.toString(16).padStart(2, '0')).join('').toUpperCase(), a: alpha ? +alpha[1] : css === 'transparent' ? 0 : 1 };
  }
  const css = getComputedStyle(view), ground = colour(css.getPropertyValue('--color-abyss').trim()).hex;

  /* ── The light behind the drawing: the CSS gradients of .band-view ── */
  const ruler = document.body.appendChild(Object.assign(document.createElement('div'), { style: 'position:absolute;top:0;left:0;height:0;visibility:hidden' }));
  const mark = ruler.appendChild(Object.assign(document.createElement('div'), { style: 'position:absolute' }));
  const px = (value, of) => { ruler.style.width = of + 'px'; mark.style.left = value; return parseFloat(getComputedStyle(mark).left); };   // 80%, calc() and so on, in px
  const split = (text, by) => { const out = ['']; let deep = 0; for (const c of text) { if (c === '(') deep++; if (c === ')') deep--; if (!deep && (by === ',' ? c === ',' : c === ' ')) out.push(''); else out[out.length - 1] += c; } return out.map((s) => s.trim()).filter(Boolean); };
  function stops(list) {
    const at = list.map((s) => { const m = /^(.*?)(?:\s+([\d.]+)%)?$/.exec(s); return { ...colour(m[1]), o: m[2] === undefined ? null : +m[2] / 100 }; });
    at.forEach((s, i) => { if (s.o === null) s.o = i / (at.length - 1); if (!s.a) s.hex = (at[i - 1] || at[i + 1]).hex; });   // CSS fades to nothing without a change of colour
    return at.map((s) => `<stop offset="${n(s.o, 3)}" stop-color="${s.hex}"${s.a < 1 ? ` stop-opacity="${n(s.a, 3)}"` : ''}/>`).join('');
  }
  let light = '';
  for (const g of split(css.backgroundImage, ',').reverse()) {
    if (g === 'none') continue;
    const id = `light-${++ids}`, [kind, inside] = [g.slice(0, g.indexOf('(')), g.slice(g.indexOf('(') + 1, -1)], parts = split(inside, ',');
    if (kind === 'radial-gradient') {
      const [size, place] = parts[0].split(' at '), [rx, ry] = split(size, ' '), [cx, cy] = split(place, ' '), X = px(cx, W), Y = px(cy, H), RX = px(rx, W), RY = px(ry, H);
      defs.push(`<radialGradient id="${id}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="matrix(${n(RX)} 0 0 ${n(RY)} ${n(X)} ${n(Y)})">${stops(parts.slice(1))}</radialGradient>`);
    } else {
      const has = /^(to |[\d.]+deg)/.test(parts[0]);
      if (has && !/^(to bottom|180deg)/.test(parts[0])) throw new Error('hero-svg.js: a light that does not run down: ' + g);
      defs.push(`<linearGradient id="${id}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="${H}">${stops(has ? parts.slice(1) : parts)}</linearGradient>`);
    }
    light += `\n<rect width="${W}" height="${H}" fill="url(#${id})"/>`;
  }
  layer('ground', `<rect width="${W}" height="${H}" fill="${ground}"/>${light}`);

  /* ── An SVG of the page, with its styles written out ── */
  const SHAPES = ['path', 'circle', 'rect', 'line', 'polyline', 'polygon', 'ellipse', 'text'];
  const GEOMETRY = ['d', 'cx', 'cy', 'r', 'rx', 'ry', 'x', 'y', 'x1', 'y1', 'x2', 'y2', 'width', 'height', 'points', 'transform', 'text-anchor'];
  const DEFS = { pattern: 1, lineargradient: 1, radialgradient: 1, mask: 1, clippath: 1 };
  const attrsOf = (el, names) => names.filter((a) => el.hasAttribute(a)).map((a) => ` ${a}="${esc(el.getAttribute(a))}"`).join('');
  function paint(kind, value, opacity) {
    if (value === 'none' || !+opacity) return ` ${kind}="none"`;
    const url = /^url\(["']?#([^"')]+)["']?\)/.exec(value);
    if (url) return ` ${kind}="url(#${url[1]})"${+opacity < 1 ? ` ${kind}-opacity="${n(opacity, 3)}"` : ''}`;
    const c = colour(value), a = c.a * opacity;
    return a ? ` ${kind}="${c.hex}"${a < 1 ? ` ${kind}-opacity="${n(a, 3)}"` : ''}` : ` ${kind}="none"`;
  }
  function shape(el, scale) {
    const s = getComputedStyle(el), k = s.vectorEffect === 'non-scaling-stroke' ? scale : 1;
    if (s.display === 'none' || s.visibility === 'hidden' || !+s.opacity) return '';
    const r = el.getBoundingClientRect();
    if (el.closest('g') && (r.right < B.left - 9 || r.left > B.right + 9 || r.bottom < B.top - 9 || r.top > B.bottom + 9)) return '';   // out of the picture
    const width = parseFloat(s.strokeWidth) / k, both = s.fill !== 'none' && s.stroke !== 'none' && width > 0, dim = both ? 1 : +s.opacity;   // one paint: its opacity can go on the paint itself
    let fill = paint('fill', s.fill, s.fillOpacity * dim), line = width ? paint('stroke', s.stroke, s.strokeOpacity * dim) : ' stroke="none"';
    if (line !== ' stroke="none"') {
      line += ` stroke-width="${n(width, 3)}"`;
      if (s.strokeLinecap !== 'butt') line += ` stroke-linecap="${s.strokeLinecap}"`;
      if (s.strokeLinejoin !== 'miter') line += ` stroke-linejoin="${s.strokeLinejoin}"`;
      const whole = el.hasAttribute('pathLength') && Math.abs(parseFloat(s.strokeDashoffset)) < 0.03;     // a line that draws itself, drawn
      if (s.strokeDasharray !== 'none' && !whole) line += ` stroke-dasharray="${s.strokeDasharray.split(/[ ,]+/).map((v) => n(parseFloat(v) / k)).join(' ')}"` + (parseFloat(s.strokeDashoffset) ? ` stroke-dashoffset="${n(parseFloat(s.strokeDashoffset) / k)}"` : '');
    }
    if (fill === ' fill="none"' && line === ' stroke="none"') return '';
    const tag = el.tagName.toLowerCase(), geo = attrsOf(el, GEOMETRY), op = both && +s.opacity < 1 ? ` opacity="${n(s.opacity, 3)}"` : '';
    const text = tag === 'text' ? ` data-font="${esc(s.fontFamily)}" data-weight="${s.fontWeight}" font-size="${n(parseFloat(s.fontSize))}" letter-spacing="${n(parseFloat(s.letterSpacing) || 0, 3)}"` : '';
    const out = (f, l) => (tag === 'text' ? `<text${geo}${text}${f}${l}${op}>${esc(el.textContent)}</text>` : `<${tag}${geo}${f}${l}${op}/>`);
    if (s.paintOrder.startsWith('stroke') && line !== ' stroke="none"' && fill !== ' fill="none"') return `${out(' fill="none"', line)}\n${out(fill, ' stroke="none"')}`;
    return out(fill, line === ' stroke="none"' ? '' : line);
  }
  function walk(el, scale) {
    const tag = el.tagName.toLowerCase();
    if (SHAPES.includes(tag)) return shape(el, scale);
    if (tag !== 'g') return '';
    const s = getComputedStyle(el), body = [...el.children].map((c) => walk(c, scale)).filter(Boolean).join('\n');
    if (!body || s.display === 'none' || !+s.opacity) return '';
    const own = attrsOf(el, ['transform', 'mask', 'clip-path']) + (+s.opacity < 1 ? ` opacity="${n(s.opacity, 3)}"` : '');
    return own ? `<g${own}>\n${body}\n</g>` : body;
  }
  function define(root, scale) {
    for (const el of root.querySelectorAll('defs > *')) {
      const tag = el.tagName, low = tag.toLowerCase();
      if (!DEFS[low]) continue;
      const attrs = [...el.attributes].filter((a) => !['class', 'style'].includes(a.name)).map((a) => ` ${a.name}="${esc(a.value)}"`).join('');
      const body = low.endsWith('gradient')
        ? [...el.children].map((s) => { const c = getComputedStyle(s), p = colour(c.stopColor), a = p.a * c.stopOpacity; return `<stop offset="${n(s.getAttribute('offset'), 3)}" stop-color="${p.hex}"${a < 1 ? ` stop-opacity="${n(a, 3)}"` : ''}/>`; }).join('')
        : [...el.children].map((c) => walk(c, scale)).join('');
      defs.push(`<${tag}${attrs}>${body}</${tag}>`);
    }
  }
  function drawing(svg, id) {
    if (getComputedStyle(svg).display === 'none') return;
    const m = svg.getScreenCTM(), body = [...svg.children].map((c) => walk(c, m.a)).filter(Boolean).join('\n');
    if (!body) return;
    define(svg, m.a);
    let clip = '';
    const inset = /^inset\((.+)\)$/.exec(getComputedStyle(svg).clipPath);
    if (inset) {
      const r = svg.getBoundingClientRect(), [t, rt, b, l] = ((v) => [v[0], v[1] ?? v[0], v[2] ?? v[0], v[3] ?? v[1] ?? v[0]])(inset[1].split(' ')), y0 = r.top - B.top + px(t, r.height), x0 = r.left - B.left + px(l, r.width);
      defs.push(`<clipPath id="${id}-part"><rect x="${n(x0)}" y="${n(y0)}" width="${n(r.right - B.left - px(rt, r.width) - x0)}" height="${n(r.bottom - B.top - px(b, r.height) - y0)}"/></clipPath>`);
      clip = ` clip-path="url(#${id}-part)"`;
    }
    layer(id, `<g transform="matrix(${n(m.a, 5)} 0 0 ${n(m.d, 5)} ${n(m.e - B.left, 3)} ${n(m.f - B.top, 3)})">\n${body}\n</g>`, clip);
  }

  /* ── AIROV: the fade over the contours, and the contacts ── */
  function airov() {
    const f = scene.querySelector('.depth-fade').getBoundingClientRect(), y = f.top - B.top;
    defs.push(`<linearGradient id="fade" gradientUnits="userSpaceOnUse" x1="0" y1="${n(y + f.height)}" x2="0" y2="${n(y)}"><stop offset="0" stop-color="${ground}"/><stop offset=".5" stop-color="${ground}" stop-opacity=".7"/><stop offset="1" stop-color="${ground}" stop-opacity="0"/></linearGradient>`);
    layer('depth-fade', `<rect y="${n(y)}" width="${W}" height="${n(H - y)}" fill="url(#fade)"/>`);
    const ship = scene.querySelector('#sonar-vehicle path').getAttribute('d'), dots = [...scene.querySelectorAll('.sonar-dot')].filter((d) => getComputedStyle(d).visibility !== 'hidden');
    const c = getComputedStyle(dots[0].querySelector('.sonar-dot-core')), core = colour(c.backgroundColor).hex, glow = [...c.boxShadow.matchAll(/(rgba?\([^)]*\)) 0px 0px (\d+)px (\d+)px/g)].map((m) => ({ a: colour(m[1]).a, blur: +m[2], r: 6 + +m[3] }));
    const soft = glow.find((g) => g.blur), ring = glow.find((g) => !g.blur), far = soft.r + soft.blur, at = [];
    for (let i = 0; i <= 10; i++) {                       // a disc blurred by a Gaussian, as box-shadow does it, read from the middle outwards
      const d = (far * i) / 10, sd = soft.blur / 2; let sum = 0, all = 0;
      for (let x = -3 * sd; x <= 3 * sd; x += 1) for (let z = -3 * sd; z <= 3 * sd; z += 1) { const w = Math.exp(-(x * x + z * z) / (2 * sd * sd)); all += w; if (Math.hypot(d + x, z) <= soft.r) sum += w; }
      at.push(`<stop offset="${i / 10}" stop-color="${core}" stop-opacity="${n(i === 10 ? 0 : (soft.a * sum) / all, 4)}"/>`);
    }
    defs.push(`<radialGradient id="glow">${at.join('')}</radialGradient>`);
    const line = getComputedStyle(dots[0].querySelector('.sonar-dot-vehicle'));
    layer('contacts', dots.map((d) => {
      const r = d.querySelector('.sonar-dot-core').getBoundingClientRect(), s = r.width / 12, v = d.querySelector('.sonar-dot-vehicle').getBoundingClientRect();
      return `<g transform="translate(${n(r.left + r.width / 2 - B.left)} ${n(r.top + r.height / 2 - B.top)}) scale(${n(s, 3)})"><circle r="${far}" fill="url(#glow)"/><circle r="${ring.r}" fill="${core}" fill-opacity="${ring.a}"/><circle r="6" fill="${core}"/>`
        + `<path transform="translate(${n((v.left - r.left - r.width / 2) / s)} ${n((v.top - r.top - r.height / 2) / s)}) scale(${n(26 / 24, 4)})" d="${esc(ship)}" fill="none" stroke="${colour(line.stroke).hex}" stroke-width="${n(parseFloat(line.strokeWidth))}" stroke-linecap="round" stroke-linejoin="round"/></g>`;
    }).join('\n'));
  }

  /* ── SeabedAI: its canvases, as lines. window.__floor comes from scene-seabedai.js (build_assets.py opens it up) ── */
  function seabed() {
    const { C, ripples, forms, snow, lit, dpr, mix } = window.__floor(), line = colour(C.line).hex, glint = colour(C.glint).hex;
    const STEP = 3;
    // A row of points at even steps across, each with how far it lifts
    const even = (pts) => { const out = []; let i = 1; for (let x = Math.max(-STEP, Math.ceil(pts[0][0] / STEP) * STEP); x <= Math.min(W + 3, pts[pts.length - 1][0]); x += STEP) { while (i < pts.length - 1 && pts[i][0] < x) i++; const [a, b] = [pts[i - 1], pts[i]], t = (x - a[0]) / (b[0] - a[0] || 1); out.push([x, a[1] + (b[1] - a[1]) * t, (a[2] || 0) + ((b[2] || 0) - (a[2] || 0)) * t]); } return out; };
    // What stands in front hides what is behind: nearer rows cover the part between their lifted line and the sand
    const drape = (rows, amp, box) => {
      const all = rows.map((r) => new Map(even(r.pts).map((p) => [p[0], p])));
      return rows.map((r, i) => [...all[i].values()].map(([x, y, d]) => {
        const at = y - d * amp;
        for (let j = i + 1; j < all.length; j++) { const q = all[j].get(x); if (q && q[2] > 0 && at > q[1] - q[2] * amp && at < q[1]) return null; }
        return [x, at];
      })).map((pts) => runs(pts).flatMap((r) => cut(r, box)[0]));
    };
    // A line, cut on the edge of a box: [the runs inside, the runs outside]
    const cut = (pts, b) => {
      const parts = [[], []]; let on = -1;
      const add = (k, p, q) => { if (k !== on) { parts[k].push([p]); on = k; } parts[k][parts[k].length - 1].push(q); };
      for (let i = 1; i < pts.length; i++) {
        const [p, q] = [pts[i - 1], pts[i]], dx = q[0] - p[0], dy = q[1] - p[1], at = (s) => [p[0] + dx * s, p[1] + dy * s]; let s0 = 0, s1 = 1;
        for (const [d, m] of [[-dx, p[0] - b[0]], [dx, b[2] - p[0]], [-dy, p[1] - b[1]], [dy, b[3] - p[1]]]) { if (!d) { if (m < 0) s1 = -1; } else if (d < 0) s0 = Math.max(s0, m / d); else s1 = Math.min(s1, m / d); }
        if (s0 >= s1) { add(1, p, q); continue; }
        if (s0 > 0) add(1, p, at(s0));
        add(0, at(s0), at(s1));
        if (s1 < 1) add(1, at(s1), q);
      }
      return parts;
    };
    const runs = (pts) => { const out = [[]]; for (const p of pts) { if (p) out[out.length - 1].push(p); else if (out[out.length - 1].length) out.push([]); } return out.filter((r) => r.length > 1); };
    const path = (rs) => rs.map((r) => 'M' + r.map(([x, y]) => `${n(x, 1)} ${n(y, 1)}`).join('L')).join('');
    const floor = ripples.filter((r) => r.a > 0.01).map((r) => ({ a: r.a, w: r.w, runs: forms.reduce((rs, f) => rs.flatMap((q) => cut(q, f.box)[1]), [even(r.pts).map(([x, y]) => [x, y])]) }));
    for (const f of forms) { const own = f.rows.filter((r) => r.own); drape(own, f.amp, f.box).forEach((pts, i) => floor.push({ a: own[i].a, w: own[i].w, runs: pts })); }
    layer('ripples', floor.map((r) => ({ ...r, d: path(r.runs) })).filter((r) => r.d).map((r) => `<path d="${r.d}" stroke="${line}" stroke-opacity="${n(C.lineAlpha * r.a, 3)}" stroke-width="${r.w}"/>`).join('\n'), ' fill="none" stroke-linejoin="round"');
    // The light on the sand: a faint web, as areas of the same strength laid on each other
    const S = 4, gw = Math.ceil(W / S) + 3, gh = Math.ceil(H / S) + 3, web = new Float32Array(gw * gh), q = Math.max(1, Math.round(S * dpr));
    for (let y = 1; y < gh - 1; y++) for (let x = 1; x < gw - 1; x++) {      // a rim of nothing all round closes every area
      let sum = 0, all = 0; const X = Math.round((x - 1) * S * dpr - q / 2), Y = Math.round((y - 1) * S * dpr - q / 2);
      for (let j = Math.max(0, Y); j < Math.min(lit.height, Y + q); j += 2) for (let i = Math.max(0, X); i < Math.min(lit.width, X + q); i += 2) { sum += lit.data[(j * lit.width + i) * 4 + 3]; all++; }
      web[y * gw + x] = all ? sum / all / 255 : 0;
    }
    function areas(level) {
      const next = new Map(), at = new Map(), side = (x, y, down) => {
        const id = 2 * (y * gw + x) + down; if (!at.has(id)) { const a = web[y * gw + x], b = web[(y + down) * gw + x + 1 - down], s = (level - a) / (b - a); at.set(id, [(x - 1 + (down ? 0 : s)) * S, (y - 1 + (down ? s : 0)) * S]); } return id; };
      const link = (a, b) => { for (const [p, r] of [[a, b], [b, a]]) { if (!next.has(p)) next.set(p, []); next.get(p).push(r); } };
      for (let y = 0; y < gh - 1; y++) for (let x = 0; x < gw - 1; x++) {
        const [a, b, c, d] = [web[y * gw + x], web[y * gw + x + 1], web[(y + 1) * gw + x + 1], web[(y + 1) * gw + x]].map((v) => v >= level), cross = [];
        if (a !== b) cross.push(side(x, y, 0)); if (b !== c) cross.push(side(x + 1, y, 1)); if (d !== c) cross.push(side(x, y + 1, 0)); if (a !== d) cross.push(side(x, y, 1));
        if (cross.length === 2) link(cross[0], cross[1]); else if (cross.length === 4) { if (a) { link(cross[0], cross[1]); link(cross[2], cross[3]); } else { link(cross[0], cross[3]); link(cross[1], cross[2]); } }
      }
      let d = ''; const seen = new Set();
      for (const from of next.keys()) {
        if (seen.has(from)) continue;
        const loop = []; let was = null, now = from;
        do { seen.add(now); loop.push(at.get(now)); const [a, b] = next.get(now), to = a === was && b !== undefined ? b : a; was = now; now = to; } while (now !== from && !seen.has(now));
        const area = Math.abs(loop.reduce((s, p, i) => { const r = loop[(i + 1) % loop.length]; return s + p[0] * r[1] - r[0] * p[1]; }, 0)) / 2;
        if (area > 24) d += 'M' + loop.map(([x, y]) => `${n(Math.min(W, Math.max(0, x)), 1)} ${n(Math.min(H, Math.max(0, y)), 1)}`).join('L') + 'Z';
      }
      return d;
    }
    const LEVELS = [0.06, 0.12, 0.2, 0.3, 0.42, 0.56, 0.72];
    layer('light-on-the-sand', LEVELS.map((v, i) => { const d = areas(v); return d ? `<path d="${d}" fill-opacity="${n(C.wash * ((LEVELS[i + 1] ?? 0.9) + v - (i ? LEVELS[i - 1] + v : 0)) / 2, 4)}"/>` : ''; }).filter(Boolean).join('\n'), ` fill="${glint}" fill-rule="evenodd"`);
    // The glints: where the light meets a ripple. Stretches of the same strength go into one path
    const STRENGTHS = 16, by = new Map(), strength = (x, y) => { const X = Math.min(lit.width - 1, Math.max(0, Math.round(x * dpr))), Y = Math.min(lit.height - 1, Math.max(0, Math.round(y * dpr))); return lit.data[(Y * lit.width + X) * 4 + 3] / 255; };
    for (const r of floor) for (const run of r.runs) {
      let last = null, open = null;
      for (let i = 1; i < run.length; i++) {
        const a = run[i - 1], b = run[i], q = Math.round(strength((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) * r.a * C.glintAlpha * STRENGTHS), key = q ? `${q} ${n(r.w * 1.6)}` : null;
        if (key !== last || !open) { open = key ? [a] : null; if (key) { if (!by.has(key)) by.set(key, []); by.get(key).push(open); } last = key; }
        if (open) open.push(b);
      }
    }
    layer('glints', [...by].sort((a, b) => parseFloat(a[0]) - parseFloat(b[0])).map(([key, rs]) => { const [q, w] = key.split(' '); return `<path d="${path(rs)}" stroke-opacity="${n(q / STRENGTHS, 3)}" stroke-width="${w}"/>`; }).join('\n'), ` fill="none" stroke="${glint}"`);
    // What rises under the sand: a pool of light, and the lines over it
    forms.forEach((f, k) => {
      if (f.glow <= 0.01) return;
      const [l, , r] = f.box, rows = f.rows.filter((q) => q.lifts);
      defs.push(`<radialGradient id="pool-${k}">${[[0, 1], [0.3, 0.7], [0.6, 0.25], [0.9, 0]].map(([o, a]) => `<stop offset="${o}" stop-color="${glint}" stop-opacity="${a}"/>`).join('')}</radialGradient>`);
      const lines = drape(rows, f.amp, f.box).map((pts, i) => {
        const d = path(pts); if (!d) return '';
        defs.push(`<linearGradient id="rise-${k}-${i}" gradientUnits="userSpaceOnUse" x1="${n(l, 1)}" y1="0" x2="${n(r, 1)}" y2="0">${Array.from(rows[i].lit, (v, q) => `<stop offset="${n(q / 16, 4)}" stop-color="${glint}" stop-opacity="${n(mix(v, q / 16, f.age), 3)}"/>`).join('')}</linearGradient>`);
        return `<path d="${d}" stroke="url(#rise-${k}-${i})" stroke-width="${rows[i].own ? 1.1 : 0.8}"${rows[i].own ? '' : ' stroke-opacity=".7"'}/>`;
      }).filter(Boolean).join('\n');
      layer(`rising-shape-${k + 1}`, `<ellipse cx="${n(f.cx)}" cy="${n(f.cy)}" rx="${n(f.rx)}" ry="${n(f.ry)}" fill="url(#pool-${k})" opacity=".12"/>\n${lines}`, ` fill="none" stroke-linejoin="round" opacity="${n(f.glow, 3)}"`);
    });
    layer('snow', snow.map((s) => `<circle cx="${n(s.x, 1)}" cy="${n(s.y, 1)}" r="${n(s.s)}" fill-opacity="${n(s.a, 3)}"/>`).join('\n'), ` fill="${colour(C.snow).hex}"`);
  }

  if (scene.classList.contains('scene-seabedai')) seabed();
  else {
    scene.querySelectorAll('svg.roads, svg.roads-live, svg.bathymetry, svg.relief')
      .forEach((s) => drawing(s, s.classList.contains('roads-live') ? 'moving-parts' : s.matches('.roads-more, .bathymetry-more') ? 'drawing-right' : 'drawing'));
    if (scene.classList.contains('scene-airov')) airov();
  }
  ruler.remove();
  const drawn = layers.join('') + defs.join(''), used = defs.filter((d) => { const id = /^<\w+ id="([^"]+)"|^<\w+[^>]* id="([^"]+)"/.exec(d); return drawn.includes(`url(#${id[1] || id[2]})`); });
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">\n<defs>\n<clipPath id="frame"><rect width="${W}" height="${H}"/></clipPath>\n${used.join('\n')}\n</defs>\n<g clip-path="url(#frame)">\n${layers.join('\n')}\n</g>\n</svg>\n`;
};
