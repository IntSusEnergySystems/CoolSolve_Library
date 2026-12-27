/* Cards of a function library: one drawing, formula and range per correlation, bars, comparison chart. Needs csl-draw. See docs/dashboards.md §8.
   The page defines AXIS = [from, to], SYM = 'Nu', draw(), and C = list of
   { name, on (coloured at the start, four at most), v: variable of the model, f: (x) => the equation of the model, eq: text with ^{} and _{} (or (x) => text),
     range: [from, to] or absent, note, draw: (x) => SVG in 260 x 120; own abscissa: at: () => x, axis: [from, to], sym, hue }
   then calls cards(x), bars(x), chart(x, { x: label, y: label, at: label of the present point }). */
document.head.insertAdjacentHTML('beforeend', `<style>.cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(262px, 1fr)); gap: 12px; } .corr { display: flex; flex-direction: column; gap: 4px; text-align: left; font: inherit; color: var(--cs-fg); background: none; border: 1px solid var(--cs-line); border-top: 4px solid; border-radius: 8px; padding: 8px 10px; cursor: pointer; } .corr .eq { font-size: 13px; line-height: 1.5; flex: 1; } .corr .foot { display: flex; justify-content: space-between; gap: 8px; font-size: 12.5px; color: var(--cs-muted); } .corr .foot strong { color: var(--cs-fg); white-space: nowrap; font-size: 14px; } .draw text, #bars text, #main text, #jacket text { fill: var(--cs-fg); font: 12px system-ui, sans-serif; } .rule text, #bars .tick, #main .tick, .draw .tick { fill: var(--cs-muted); font: 11.5px system-ui, sans-serif; } #main text { font-size: 13px; } #main .big { font-weight: 700; font-size: 15px; }</style>`);
/* --- cards of a function library: one drawing, formula and range per correlation --- */
const $ = (id) => document.getElementById(id), V = (n) => CoolSolve.value(n), HUES = CSL.colors;
const fx = (s) => s.replace(/\^\{(.+?)\}/g, '<sup>$1</sup>').replace(/_\{(.+?)\}/g, '<sub>$1</sub>');
const T = (x, y, t, c = '', a = 'middle') => `<text x="${x}" y="${y}" class="${c}" text-anchor="${a}">${t}</text>`;
/* 1.2·10⁵ */
const pow = (t) => { if (t >= 0.01 && t < 1e4) return CSL.num(t); const e = Math.floor(Math.log10(t) + 1e-9), m = +(t / 10 ** e).toPrecision(3); return (m === 1 ? '' : m + '·') + CSL.tick(10 ** (e < 0 ? Math.min(e, -4) : Math.max(e, 5)), true).replace(/⁵$|⁻⁴$/, (u) => e === 4 ? '⁴' : e > -4 && e < 0 ? '⁻' + '¹²³'[-e - 1] : u); };
/* a correlation may have its own abscissa (at), axis and symbol (sym) */
const at = (c, x) => c.at ? c.at() : x, ax = (c) => c.axis || AXIS, hue = (c, on) => c.hue || HUES[on.indexOf(c)];
const inside = (c, x) => !c.range || (x >= c.range[0] && x <= c.range[1]);
const span = (c) => c.range ? [Math.max(c.range[0], ax(c)[0]), Math.min(c.range[1], ax(c)[1])] : ax(c);
const ALL = () => C;
/* range of validity on the axis of the chart, with the present point */
function ruler(c, x) {
  const [a, b] = ax(c).map(Math.log10), p = (v) => 14 + 232 * (Math.min(b, Math.max(a, Math.log10(v))) - a) / (b - a);
  const [u, w] = span(c).map(p), end = (v, q) => v > 0 && v < 1e30 ? T(q, 28, pow(v), 'tick') : '', ok = inside(c, x), px = p(x);
  let g = `<path d="M14 10H246" stroke="var(--cs-line)" stroke-width="5"/><path d="M${u} 10H${w}" stroke="${c.range ? 'var(--cs-s0)' : 'var(--cs-muted)'}" stroke-width="5" ${c.range ? '' : 'stroke-dasharray="3 3"'}/>`;
  g += c.range ? end(c.range[0], Math.max(24, u)) + end(c.range[1], Math.min(236, w)) : T(130, 28, 'no range given', 'tick');
  return `<svg viewBox="0 0 260 32" class="rule">${g}<path d="M${px - 5} 0h10l-5 9z" fill="${ok ? 'var(--cs-fg)' : '#dc2626'}"/></svg>`;
}
function cards(x) {
  CSL.x = x;
  const on = C.filter((c) => c.on);
  $('cards').innerHTML = C.map((c, i) => `<button type="button" class="corr" data-i="${i}" aria-pressed="${!!c.on}" style="border-top-color:${c.on ? hue(c, on) : 'var(--cs-line)'}">
    <b>${c.name}</b><svg viewBox="0 0 260 120" class="draw">${c.draw(at(c, x))}</svg><span class="eq">${fx(typeof c.eq === 'function' ? c.eq(at(c, x)) : c.eq)}</span>${ruler(c, at(c, x))}
    <span class="foot"><span>${typeof c.note === 'function' ? c.note(at(c, x)) : c.note}</span><strong>${c.sym || SYM} = ${CSL.num(+V(c.v).toPrecision(3))}</strong></span></button>`).join('');
  document.querySelectorAll('.corr').forEach((e) => { e.onclick = () => { const c = C[e.dataset.i]; if (!c.on && on.length > 3) on[0].on = false; c.on = !c.on; draw(); }; });
}
function bars(x, C = ALL(), id = 'bars') {
  const m = Math.max(...C.map((c) => V(c.v))), h = 25, on = C.filter((c) => c.on);
  $(id).innerHTML = `<svg viewBox="0 0 420 ${h * C.length + 4}">` + C.map((c, i) => { const y = h * i, ok = inside(c, x), v = V(c.v);
    return T(158, y + 17, c.name, ok ? '' : 'tick', 'end') + `<rect x="166" y="${y + 4}" width="${190 * v / m}" height="17" rx="2" fill="${c.on ? hue(c, on) : 'var(--cs-muted)'}" opacity="${ok ? 0.85 : 0.3}"/>` + T(172 + 190 * v / m, y + 17, CSL.num(+v.toPrecision(3)), ok ? '' : 'tick', 'start'); }).join('') + '</svg>';
}
function chart(x, o, C = ALL(), id = 'chart') {
  const on = C.filter((c) => c.on), S = (c) => { const [a, b] = span(c).map(Math.log10); return CSL.fn((e) => c.f(10 ** e), a, b, 160).map((p) => [10 ** p[0], p[1]]); };
  CSL.chart(id, { width: o.width || 1180, height: 400, x: { label: o.x, log: true, range: ax(C[0]) }, y: { label: o.y, log: true, ...(o.yrange ? { range: o.yrange } : {}) },
    series: C.filter((c) => !c.on).map((c) => ({ pts: S(c), color: '#94a3b8', width: 1.2 })).concat(on.map((c) => ({ name: c.name, pts: S(c), color: hue(c, on) })))
      .concat([{ pts: C.map((c) => [x, V(c.v)]), line: false, dots: true, color: 'var(--cs-fg)' }]),
    vlines: [{ x, label: o.at }] });
}
