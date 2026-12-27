/* csl-draw 2: curves from arrays, profiles and functions of the solved values. Copied into the pages by tools/dashboard_tool.py sync; edit the original in templates/dashboard/. */
const CSL = {
  colors: ['var(--cs-s0)', 'var(--cs-cycle)', '#9333ea', 'var(--cs-ok)'],
  v: (n, k = 1) => CoolSolve.value(n) * k,
  /* values of name[a] .. name[b], times k plus o */
  arr(n, a, b, k = 1, o = 0) { const r = []; for (let i = a; i <= b; i++) r.push(CoolSolve.value(`${n}[${i}]`) * k + o); return r; },
  zip: (x, y) => x.map((v, i) => [v, y[i]]),
  /* n + 1 points of the function f between a and b */
  fn: (f, a, b, n = 80) => Array.from({ length: n + 1 }, (_, i) => { const x = a + (b - a) * i / n; return [x, f(x)]; }),
  num: (v) => !isFinite(v) ? '–' : v === 0 ? '0' : Math.abs(v) >= 1e5 || Math.abs(v) < 1e-3 ? v.toExponential(2) : String(+v.toPrecision(4)),
  /* label of a tick: 10⁶ on a log axis */
  tick: (t, l) => l && (t > 9e4 || t < 9e-4) ? '10' + String(Math.round(Math.log10(t))).replace(/./g, (c) => '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'['-0123456789'.indexOf(c)]) : CSL.num(t),
  ticks(a, b, n) {
    const r = (b - a) / n, p = 10 ** Math.floor(Math.log10(r)), s = [1, 2, 2.5, 5, 10].find((m) => m * p >= r * 0.999) * p, t = [];
    for (let v = Math.ceil(a / s - 1e-9) * s; v <= b + s * 1e-9; v += s) t.push(+v.toPrecision(10));
    return t;
  },
  /* chart('id', { x: {label, range, log}, y: {label, range, log}, height, width,
       series: [{ name, pts: [[x, y], ...], color, dash, dots, line, step, width }],   without a name: not in the legend
       marks: [{ x, y, label, color }], vlines: [{ x, label }], hlines: [{ y, label }], bands: [{ from, to, label }] }) */
  chart(id, o) {
    const el = document.getElementById(id), W = o.width || 560, H = o.height || 300, C = CSL.colors;
    const S = o.series.map((s, i) => ({ ...s, color: s.color || C[i % 4], pts: s.pts.filter((p) => isFinite(p[0]) && isFinite(p[1])) }));
    const M = (o.marks || []).filter((m) => isFinite(m.x) && isFinite(m.y));
    const all = S.flatMap((s) => s.pts).concat(M.map((m) => [m.x, m.y]));
    if (!all.length) { el.innerHTML = '<p class="cs-muted">Solve the model to see this chart.</p>'; return; }
    const lim = (k, ax) => {
      const v = all.map((p) => p[k]).filter((u) => !ax.log || u > 0), r = ax.range || [];
      let a = r[0] ?? Math.min(...v), b = r[1] ?? Math.max(...v);
      if (ax.log) return [Math.log10(a), Math.log10(b) > Math.log10(a) ? Math.log10(b) : Math.log10(a) + 1];
      const d = (b - a) || Math.abs(b) || 1;
      if (k && r[0] == null) a = a >= 0 && a < 0.25 * d ? 0 : a - 0.06 * d;
      if (k && r[1] == null) b += 0.08 * d;
      return b > a ? [a, b] : [a - d / 2, a + d / 2];
    };
    const X = o.x || {}, Y = o.y || {}, [x0, x1] = lim(0, X), [y0, y1] = lim(1, Y);
    const tk = (a, b, l, n) => l ? Array.from({ length: Math.floor(b + 1e-9) - Math.ceil(a - 1e-9) + 1 }, (_, i) => 10 ** (Math.ceil(a - 1e-9) + i)) : CSL.ticks(a, b, n);
    const tx = tk(x0, x1, X.log, 7), ty = tk(y0, y1, Y.log, 5);
    const N = S.filter((s) => s.name), lg = N.length > 1 ? 20 : 4, L = 28 + 7 * Math.max(...ty.map((t) => CSL.tick(t, Y.log).length)) + 4, R = 18, T = lg + 6, B = 40;
    const px = (v) => L + ((X.log ? Math.log10(v) : v) - x0) / (x1 - x0) * (W - L - R), py = (v) => H - B - ((Y.log ? Math.log10(v) : v) - y0) / (y1 - y0) * (H - T - B);
    const f = (v) => v.toFixed(1), clip = `${id}-c`, esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;');
    let g = `<defs><clipPath id="${clip}"><rect x="${L - 6}" y="${T - 6}" width="${W - L - R + 12}" height="${H - T - B + 12}"/></clipPath></defs>`;
    for (const b of o.bands || []) { const a = px(b.from), c = px(b.to); g += `<rect x="${f(Math.min(a, c))}" y="${T}" width="${f(Math.abs(c - a))}" height="${H - T - B}" fill="${b.color || 'var(--cs-muted)'}" opacity=".12"/><text class="cs-tick" x="${f((a + c) / 2)}" y="${T + 13}" text-anchor="middle">${esc(b.label || '')}</text>`; }
    for (const t of tx) g += `<path class="cs-grid" d="M${f(px(t))} ${T}V${H - B}"/><text class="cs-tick" x="${f(px(t))}" y="${H - B + 15}" text-anchor="middle">${CSL.tick(t, X.log)}</text>`;
    for (const t of ty) g += `<path class="cs-grid" d="M${L} ${f(py(t))}H${W - R}"/><text class="cs-tick" x="${L - 6}" y="${f(py(t) + 4)}" text-anchor="end">${CSL.tick(t, Y.log)}</text>`;
    g += `<path class="cs-frame" d="M${L} ${T}V${H - B}H${W - R}"/><text class="cs-axis" x="${(L + W - R) / 2}" y="${H - 6}" text-anchor="middle">${esc(X.label || '')}</text><text class="cs-axis" transform="translate(15 ${(T + H - B) / 2}) rotate(-90)" text-anchor="middle">${esc(Y.label || '')}</text><g clip-path="url(#${clip})">`;
    for (const h of o.hlines || []) g += `<path d="M${L} ${f(py(h.y))}H${W - R}" stroke="var(--cs-muted)" stroke-dasharray="5 4"/><text class="cs-tick" x="${W - R - 4}" y="${f(py(h.y) - 5)}" text-anchor="end">${esc(h.label || '')}</text>`;
    for (const h of o.vlines || []) g += `<path d="M${f(px(h.x))} ${T}V${H - B}" stroke="var(--cs-muted)" stroke-dasharray="5 4"/><text class="cs-tick" x="${f(px(h.x) + 5)}" y="${T + 13}">${esc(h.label || '')}</text>`;
    for (const s of S) {
      if (s.line !== false) g += `<path fill="none" stroke="${s.color}" stroke-width="${s.width || 2}" stroke-linejoin="round" ${s.dash ? 'stroke-dasharray="6 4"' : ''} d="${s.pts.map((p, i) => i && s.step ? `H${f(px(p[0]))}V${f(py(p[1]))}` : `${i ? 'L' : 'M'}${f(px(p[0]))} ${f(py(p[1]))}`).join('')}"/>`;
      if (s.dots) g += s.pts.map((p) => `<circle cx="${f(px(p[0]))}" cy="${f(py(p[1]))}" r="4" fill="${s.color}" stroke="var(--cs-card)" stroke-width="1.5"/>`).join('');
    }
    g += '</g>';
    /* a label goes to the corner of its point where it meets the fewest curves */
    const dots = S.filter((s) => s.line !== false).flatMap((s) => s.pts.slice(1).flatMap((p, i) => { const q = s.pts[i], n = Math.min(60, Math.ceil(Math.abs(px(p[0]) - px(q[0])) / 4) + 1); return Array.from({ length: n }, (_, k) => [px(q[0]) + (px(p[0]) - px(q[0])) * k / n, py(q[1]) + (py(p[1]) - py(q[1])) * k / n]); })).concat(M.map((m) => [px(m.x), py(m.y)]), (o.hlines || []).flatMap((h) => CSL.fn(() => py(h.y), L, W, 99)));
    for (const m of M) {
      const t = String(m.label || ''), w = 6.8 * t.length, cx = px(m.x), cy = py(m.y);
      const c = [[10, -8], [-10 - w, -8], [10, 18], [-10 - w, 18], [-w / 2, -13], [-w / 2, 23]].map(([a, b], i) => { const l = cx + a, y = cy + b; return [dots.filter((p) => p[0] > l - 3 && p[0] < l + w + 3 && p[1] > y - 13 && p[1] < y + 4).length + (l < L + 2 || l + w > W || y - 12 < T || y > H - B - 2 ? 1000 : 0) + i / 10, l, y]; }).sort((a, b) => a[0] - b[0])[0];
      g += `<circle cx="${f(cx)}" cy="${f(cy)}" r="5.5" fill="${m.color || 'var(--cs-fg)'}" stroke="var(--cs-card)" stroke-width="2"/><text class="cs-axis" x="${f(c[1] + w / 2)}" y="${f(c[2])}" text-anchor="middle">${esc(t)}</text>`;
      dots.push([c[1] + w / 4, c[2] - 5], [c[1] + w / 2, c[2] - 5], [c[1] + 3 * w / 4, c[2] - 5]);
    }
    if (N.length > 1) { let u = L; for (const s of N) { g += `<path d="M${u} 11h18" stroke="${s.color}" stroke-width="3" ${s.dash ? 'stroke-dasharray="6 4"' : ''}/><text class="cs-axis" x="${u + 23}" y="15">${esc(s.name)}</text>`; u += 40 + 6.4 * s.name.length; } }
    el.innerHTML = `<svg class="cs-plot-svg" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(o.title || Y.label || '')}">${g}<path class="cs-cursor-line" d=""/><g></g><rect x="${L}" y="${T}" width="${W - L - R}" height="${H - T - B}" fill="transparent"/></svg>`;
    const svg = el.firstChild, box = svg.lastChild, tip = box.previousSibling, cur = tip.previousSibling;
    box.onpointerleave = () => { tip.innerHTML = ''; cur.setAttribute('d', ''); };
    box.onpointermove = (e) => {
      const q = svg.getBoundingClientRect(), mx = (e.clientX - q.left) * W / q.width;
      const hit = S.filter((s) => s.pts.length).map((s) => [s, s.pts.reduce((a, p) => Math.abs(px(p[0]) - mx) < Math.abs(px(a[0]) - mx) ? p : a)]);
      const cx = px(hit[0][1][0]), rows = [`${X.label || 'x'}: ${CSL.num(hit[0][1][0])}`, ...hit.map(([s, p]) => `${s.name || Y.label || 'y'}: ${CSL.num(p[1])}`)];
      const w = 14 + 6.3 * Math.max(...rows.map((r) => r.length)), bx = cx + w + 12 > W ? cx - w - 8 : cx + 8;
      cur.setAttribute('d', `M${f(cx)} ${T}V${H - B}`);
      tip.innerHTML = `<rect x="${f(bx)}" y="${T + 4}" width="${f(w)}" height="${rows.length * 15 + 8}" rx="5" fill="var(--cs-card)" stroke="var(--cs-line)"/>` + rows.map((r, i) => `<text class="cs-axis" x="${f(bx + 7)}" y="${T + 19 + 15 * i}">${esc(r)}</text>`).join('') + hit.map(([s, p]) => `<circle cx="${f(px(p[0]))}" cy="${f(py(p[1]))}" r="4" fill="${s.color}"/>`).join('');
    };
    return { svg, px, py }; // to add a moving point: positions in the drawing of a value of x, of y
  },
  /* path on the saved diagram <cs-plot ref="...">: pts in the units of its axes, the first n in full with a dot at the end, the others pale */
  trail(ref, pts, n = pts.length, color = 'var(--cs-cycle)') {
    const s = document.querySelector(`cs-plot[ref="${ref}"] svg.cs-diagram`), b = s && s.querySelector('.cp-background');
    if (!b) return;
    const a = (k) => +b.getAttribute(k), at = (z, v, p, w) => {
      const [l, h] = s.getAttribute(`data-${z}-limits`).split(' ').map(Number);
      return p + w * (s.getAttribute(`data-${z}-log`) === '1' ? Math.log(v / l) / Math.log(h / l) : (v - l) / (h - l));
    };
    const d = (P) => P.length ? 'M' + P.map(([x, y]) => `${at('x', x, a('x'), a('width')).toFixed(1)} ${at('y', y, a('y') + a('height'), -a('height')).toFixed(1)}`).join('L') : '';
    let g = s.querySelector('.csl-trail');
    if (!g) {
      (s.querySelector('.cs-diagram-overlay') || s.lastChild).insertAdjacentHTML('beforebegin', `<g class="csl-trail" fill="none" stroke="${color}" stroke-width="3"><path opacity=".3"/><path/><circle r="6.5" fill="${color}" stroke="#fff" stroke-width="2"/></g>`);
      g = s.querySelector('.csl-trail');
    }
    const c = d(pts.slice(0, n)), e = (n ? c : 'M-9 -9').split(/[ML ]/).slice(-2);
    g.children[0].setAttribute('d', d(pts)); g.children[1].setAttribute('d', c); g.children[2].setAttribute('cx', e[0]); g.children[2].setAttribute('cy', e[1]);
  },
};
