# Writing a dashboard for a library model

One page per model, `dashboards/main.html`. This guide says what a good page is, how to write it and how to check it. The
reference of the elements (`cs-value`, `cs-input`, `cs-schematic`, `cs-plot`, `data-cs-*`, `CoolSolve.*`) is the document
`docs/dashboards.md` of CoolSolve (`../CoolSolve/docs/dashboards.md`): read it first. The page reads the model and never
changes it: **do not edit the `.eescode`, `.initials` or `.sol` files.** An error found in a model goes in the report.

## 1. What a good page is

A student who opens the page understands in ten seconds what machine or configuration the model describes, sees the two to
five results that matter, and moves a slider to see what changes. In order of importance:

1. **Right.** Names, units, signs, directions of the flows and state numbers come from the equations, not from habit.
2. **A drawing of *this* configuration.** A cycle or a plant: `<cs-schematic>`. Anything with a geometry (wall, fin, tube,
   tank, piston, exchanger, collector): an SVG drawn for the model, with its dimensions and temperatures written on it, and
   parts that follow the results (thickness, level, colour of the temperature, length of an arrow).
3. **A picture of the physics**, one or two: a thermodynamic diagram of the cycle (§4), a temperature profile through the
   wall or along the exchanger, a characteristic curve with the operating point (§5). Choose what explains the model best;
   pages may differ from each other. Two good pictures are better than five.
4. **Few numbers.** Two to five `cs-kpis`, a table of the states when there are states. Never a list of all the variables.
5. **Sliders that work**: two to six inputs that a user wants to change, each solved at both ends of its range (§6).

Typical order of the cards: header; drawing (two-thirds or half) beside results and inputs; pictures; table. No card may
be left half empty: change the widths or the order until the rows are balanced.

## 2. Rules

- One file `dashboards/main.html`, at most 30 kB (typically 4 to 18 kB), and `diagrams.json` when needed. No image, no other file, no network:
  the library is embedded in the CoolSolve program. Drawings are inline SVG.
- Start from the skeleton of the CoolSolve guide: header with `<cs-status>`, `<main class="cs-page">`, `cs-card` sections,
  solve and reset buttons. Little CSS in a `<style>`: the classes of CoolSolve do most of it.
- Colours: only `var(--cs-fg)`, `--cs-muted`, `--cs-line`, `--cs-card`, `--cs-accent`, `--cs-s0`, `--cs-s1`, `--cs-cycle` for text, lines and
  surfaces, so that the dark theme works. Fixed colours only for materials and temperatures: blue `#2563eb` cold, red
  `#dc2626` hot, orange `#f97316` between, steel `#94a3b8`, water `#60a5fa`, insulation `#fde68a`, copper `#d97706`, brick `#c2643f`.
- Text of a drawing at least 12 px on screen, never over a line or another text, values outside the coloured parts or on a
  contrasting ground. Arrows for heat are red or orange, dimension lines thin and grey.
- English, short labels, symbols in the text only when the label has no room. No emoji.
- Say what the page shows, not how it was made.

## 3. Drawings

`viewBox="0 0 640 380"` or so, in a `cs-half` or `cs-two-thirds` card; `role="img"` and `aria-label`. Bind values with
`data-cs-value="T_w" data-cs-unit="°C" data-cs-decimals="1"`, colours with `data-cs-fill="T_w" data-cs-colormap="20:#2563eb,80:#dc2626"`. An
expression takes the unit of its variables: `data-cs-value="V_o+L*Area" data-cs-unit="cm3"` converts from m³, do not convert by hand as well.
For a geometry that follows the inputs, compute the attributes in `CoolSolve.onData(() => { … })` with `CoolSolve.value('name')`
(steady models) or in `CoolSolve.onFrame((ctx) => { … })` with `ctx.get('name')` (dynamic models, called for each frame).
**In the `values` list of a schematic an expression is not converted**: `Q: M_dot*q_ev in kW` writes watts with the label kW. Use a variable, or
divide by hand and put the unit in the label (`Q (kW): M_dot*q_ev/1000`). Compare every expression on the page with the `.sol` file.
A schematic with more than four columns needs a full-width card: in a narrower one it is clipped, and no check says so.
A style such as `svg text {…}` also changes the diagrams of CoolSolve: write `#drawing text {…}` or a class.
Clamp a size that a slider can make too small or too large; write *not to scale* where it is not.

In a dynamic model only the columns of the integral table move with the player (`dashboard_tool.py info` lists them): the
other variables keep their final value. Compute them from the columns, in an expression or in the script.

A stream can move: `data-cs-flow="M_dot" data-cs-flow-ref="0.1"` on a path. Nothing else moves in a steady model, except a machine
whose motion is the subject.

## 4. Thermodynamic and psychrometric diagrams

They are drawn by CoolSolve from `diagrams.json`, which the tool writes from one line per diagram:

```bash
python3 tools/dashboard_tool.py diagram CSL-0036 "ph R134a 1-2-3-4-1 limits=ACHP" "ts R134a 1-2-3-4-1"
python3 tools/dashboard_tool.py diagram CSL-0063 "wt AirH2O 1-3-2 tlim=10,35 wlim=0,0.025 paths=straight"
```

`kind fluid loop [loop …] [key=value …]`. Kinds: `ph`, `ts`, `hs`, `ps`, `pt`, `prho`, `trho`, `wt` (psychrometric), `thxw` (Mollier). A loop is a chain of
states in the order of the flow; several loops for branches (`1-2-3-4-1 3-5-6-1`). State `1` reads `T[1]`, `T_1` or `T1`; a state may be a
suffix (`su_cp-ex_cp`). When the arrays have another name: `p=P_r T=T_r`. Limits: `limits=ACHP` (refrigeration), `ORC`, `DEF`, or a box in °C and bar
`tlim=-40,120 plim=1,40`, or the window of the axes in SI units `xlim=2e5,5e5 ylim=1e5,4e6`. A second diagram of the same kind needs `name=…`. The page shows it with `<cs-plot ref="ph"></cs-plot>` (the name
is the kind, unless `name=` says otherwise). Only the fluid of the states that are on the chart: a mixture, a solution or a gas with varying composition
has no such diagram; use a table or §5. `AirH2O` states need the humidity ratio of each state. Look at the result: a cycle that uses a small corner of the chart needs tighter limits.

A humid air chart at another pressure than 101325 Pa needs `pressure=<Pa>` in the `diagram` command. If the chart shows no state, one of them is above saturation, often by rounding.

Two cycles of the same fluid in different arrays (`P_LT`, `P_HT`) need a second entry in `cycles`, written by hand in `diagrams.json` (`CSL-0250`); the command would overwrite it.

**Animated diagram.** In a dynamic model whose fluid state moves, a cursor follows the player across the saved diagram:
`<cs-plot ref="ph" cursor="h, P"></cs-plot>`: the variable of the horizontal axis, then of the vertical one, names of columns of the integral table (no expression). Write the diagram
without loop (`"ph R134a tlim=-20,120 plim=1,40"`), the cursor is the state. For a rigid vessel `trho` is the natural chart: density = mass over volume (`CSL-0378`). Use it when both quantities are in the table or can be computed from it; put the
player close to the diagram. With computed quantities, or to show the path as well, no `cursor`: in `CoolSolve.onFrame`, `CSL.trail('ph', points, n)`, with the points in the units of the axes and `n` the number of
points already passed, draws the path and its moving end (`CSL-0378`).

## 5. Curves

`<cs-plot x="t" y="T">` draws the columns of the integral table (dynamic models). For a steady model CoolSolve has no saved curve; draw
arrays, profiles and functions with the helper `CSL`: put the two lines

```html
<script data-csl="draw">
</script>
```

after `coolsolve-dashboard.js`, run `python3 tools/dashboard_tool.py sync CSL-0398` (it fills the block of this page, 7 kB), then:

```html
<div id="profile"></div>
<script>
  CoolSolve.onData(() => {
    const L = CSL.v('L', 1000);                       // value, times 1000: mm
    CSL.chart('profile', {
      height: 260, x: { label: 'Position [mm]' }, y: { label: 'Temperature [°C]' },
      series: [{ name: 'wall', pts: CSL.zip(CSL.arr('x', 0, 10, 1000), CSL.arr('T', 0, 10)) },
               { name: 'fluid', pts: CSL.fn((x) => CSL.v('T_f'), 0, L), dash: true }],
      marks: [{ x: L, y: CSL.v('T_s'), label: 'surface' }] });
  });
</script>
```

Also `hlines`, `vlines`, `bands`, `dots`, `step`, `log` and `range` for an axis (see the head of `chart` in `templates/dashboard/csl-draw.js`). A curve that the page computes
must use **the equation of the model** with its solved values (conduction profile, fin, lumped body, fan or compressor polynomial) and pass through the
solved point; add the point with `marks` to show it. Never invent data. One unit per axis, never two y axes, at most four curves.

## 6. Check

```bash
python3 tools/dashboard_tool.py info  CSL-0398     # inputs, arrays, integral table
python3 tools/dashboard_tool.py check CSL-0398     # must say OK
python3 tools/dashboard_tool.py shot  CSL-0398     # must report nothing; then LOOK at work/dashboards/CSL-0398.png
python3 tools/dashboard_tool.py shot  CSL-0398 --dark
python3 tools/dashboard_tool.py shot  CSL-0398 --set "L=0.4; k=0.8"   # the drawing with other inputs (SI)
python3 tools/dashboard_tool.py shot  CSL-0024 --at 0.3                # dynamic: another instant
python3 tools/dashboard_tool.py sweep CSL-0398     # each slider at both ends, each preset
```

- Keep two `cs-value` elements at least: `sweep` prints their values.
- `sweep`: every line `ok`, results physical at both ends (no negative thickness, no efficiency above 1, no crossing temperatures, right sign), and never
  *same result as the reference*: that input does nothing visible, remove its slider. Narrow a range that fails or that leaves the physical domain.
- `ok` only says that the solver converged. Read the values it prints; for the others (a COP, a quality, a pinch), look at a `shot --set` at the ends: a model
  can converge on a liquid at a compressor inlet, or on a negative COP.
- Look at the picture as a stranger would: overlapping words, arrows that end nowhere, an empty half card, a number without unit, a wrong direction.

Then add one line at the end of the *Conversion log* of the README of the model, and nothing else in the README:

`- **YYYY-MM-DD — dashboard** \`dashboards/main.html\`: <what it shows, one sentence>. The model is unchanged. Needs a CoolSolve newer than 0.6.`

## 7. Models to copy from

| Kind of page | Model |
|---|---|
| Cycle with schematic, table of states and diagrams | `CSL-0036`, `CSL-0133` |
| Plant with branches, energy bars, T-s of the water | `CSL-0029`, `CSL-0143` |
| Energy-flow (Sankey) diagram, T-s of an ideal gas | `CSL-0052`, `CSL-0060` |
| Machine in section, profiles aligned with its stations | `CSL-0295` |
| Heat exchanger temperature profiles with the pinch | `CSL-0019`, `CSL-0147` |
| Condenser coil, plate condenser, evaporator in cells: zones to scale | `CSL-0008`, `CSL-0113`, `CSL-0115` |
| Function library, one card per correlation (§8) | `CSL-0093`, `CSL-0092`, `CSL-0100` |
| Pump, fan or turbine with its curves and operating point | `CSL-0125`, `CSL-0205`, `CSL-0135` |
| Air-standard cycle, Stirling engine | `CSL-0049`, `CSL-0280`, `CSL-0201` |
| Losses as steps of enthalpy, parameters identified from a catalogue | `CSL-0037`, `CSL-0022` |
| A person, a greenhouse, a solar receiver, the path of the sun | `CSL-0012`, `CSL-0333`, `CSL-0082`, `CSL-0119` |
| Humid air: wet coil, spray tower, psychrometric chart | `CSL-0031`, `CSL-0032` |
| Two loops coupled in series, temperature ladder, profiles of several exchangers | `CSL-0250` |
| Refrigerator cabinet, heat pump and its building | `CSL-0061`, `CSL-0025` |
| Large plant drawn as a flow sheet in SVG, generated by the script | `CSL-0147` |
| Components placed on a temperature axis, internal heat exchanges | `CSL-0375` |
| Wall, fin, isotherms in the ground, radiation shield, boundary layers | `CSL-0398`, `CSL-0416`, `CSL-0397`, `CSL-0453`, `CSL-0441` |
| Tank that empties, gauge, animated p-V diagram | `CSL-0379` |
| Drawing that follows the results, animation, curves with `CSL` | `CSL-0339` |

## 8. Function libraries: one card per correlation

A library file holds several correlations: the page shows **what each one describes** (a drawing of its own), its formula, where it is valid, and how they
compare. Copy the page nearest to your case: `CSL-0093` (short, start here), `CSL-0094` (flow regimes), `CSL-0092` (bodies tested by each author),
`CSL-0101` (one form per range of Pr), `CSL-0100` (functions without a common abscissa: two charts, `at` and `axis` in the cards).

The page has: 1. a large drawing of the present case, which changes with the sliders (use the inputs of the second case of the demonstration program, `Re_B`,
`Pr_B`…: they are plain constants) and, beside it, the bars; 2. the chart of all correlations, each over its own range; 3. the grid of cards. The helper
`csl-cards` writes the bars, the chart and the cards:

```html
<div id="bars"></div> … <div id="chart"></div> … <div id="cards" class="cards"></div>
<script src="coolsolve-dashboard.js"></script>
<script data-csl="draw">
</script>
<script data-csl="cards">
</script>
<script>
  const AXIS = [1e2, 1e13], SYM = 'Nu';                 // range of the chart
  let Pr;
  const C = [
    { name: 'Vertical plate', on: true,                 // on: coloured at the start, four at most
      v: 'Nu_vertical_plate_Churchill_B',               // variable of the model
      f: (R) => 0.59 * R ** 0.25,                       // the equation of the model, for the curve
      eq: 'Nu = 0.59 Ra^{1/4}', range: [1e4, 1e9],      // formula with ^{} and _{}; validity, left out when the source gives none
      note: 'McAdams', draw: (Ra) => `<rect …/>` + T(130, 114, 'laminar layer', 'tick') },   // SVG in 260 x 120
  ];
  function draw() { Pr = CoolSolve.value('Pr_B'); const x = Pr * CoolSolve.value('Gr_B');
    main(x); bars(x); cards(x); chart(x, { x: 'Rayleigh number', y: 'Nusselt number', at: 'this Ra' }); }
  CoolSolve.onData(draw);
</script>
```

- `f` is the equation of the `.eescode` file, every branch included, **not** the one of a textbook. `shot` compares each curve with the value of the model at the present
  point and reports a difference: run it also with `--set` in each branch and for another Pr.
- The drawing says what makes this correlation different: geometry, regime, characteristic length, fluid, body tested by the author, heated length, inlet
  condition. Two cards with the same picture are allowed only when nothing else distinguishes them (then draw it with one function). Draw to scale when the source gives the
  dimensions, and follow the present point (laminar or turbulent, active branch).
- `range` comes from the comment block of the function. A condition on another number (Pr, L/D) goes in `note`.
- A name of a parameter in your code must not make `t, s` or `p, h`: the checker takes it for a thermodynamic diagram.
- Functions that are not correlations of one number (view factors, shapes, fin efficiency): same grid of cards, with their own `at`, `axis` and `sym`; one chart per family.
- Limit 30 kB with both helpers (12 kB): more than about twelve functions need shared drawing functions.
