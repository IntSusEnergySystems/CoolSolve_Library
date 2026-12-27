# Area-Mach isentropic nozzle flow (converging-diverging nozzle)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0386`

Isentropic flow of ideal-gas air along a converging-diverging nozzle: the
area–Mach relation gives the Mach number from the cross-sectional area ratio
`A/A*`, together with the isentropic pressure and temperature ratios. The
relation is quadratic in `M` and has two physical solutions; the branch is
selected by the guess value of `M` — the pedagogical point of the original
EES example, which drives the guess from a Parametric-table column. The
library model ships one run point per branch (base file and `_supersonic`
variant) and reproduces the sweep as a figure.

| | |
|---|---|
| **Category** | Components › Nozzles, diffusers and ejectors |
| **Fluids** | Air (ideal gas, constant `k = 1.4` and `R = 287.04 J/kg-K`; no property calls) |
| **Size** | 18 equations (largest block: 1) |
| **Source** | EES example `nozzle.ees` (Parametric Tables), F-Chart example set |
| **Authors** | S. A. Klein / F-Chart Software |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified (see *Verification*) |

## Problem statement

Air flows isentropically through a converging-diverging nozzle whose area
varies with axial position (stagnation state 74.9 psia, 72 °F; throat area
29.528 mm²). Knowing the area ratio `A/A*` at a station, the area–Mach
relation gives two admissible Mach numbers, one subsonic and one supersonic;
EES returns the one its guess value points at. The original example
demonstrates how to drive that guess from a Parametric-table column
(`$VarInfo M Guess=Mach_guess`): subsonic along the converging section,
supersonic along the diverging section, with the Mach number, pressure ratio,
temperature ratio and velocity as results.

## Model

- area–Mach relation (isentropic flow, ideal gas):
  `A/A* = (1/M)·((2 + (k−1)·M²)/(k+1))^((k+1)/(2(k−1)))`;
- isentropic pressure ratio: `P/P₀ = (1 + (k−1)·M²/2)^(−k/(k−1))`;
- isentropic temperature ratio (absolute temperatures):
  `T_abs/T₀_abs = (1 + (k−1)·M²/2)^(−1)`, with `T` in °C and
  `T_abs = T + 273.15` (the original works in °R, absolute throughout);
- speed of sound and velocity: `C_ideal = (k·R·T_abs)^0.5`,
  `Velocity = M·C_ideal`;
- inputs: `A_ratio` (the Parametric-table input of the original), `k`, `R`,
  `A|star`, `T_o`, `P_o`, `P_atm` (unused, as in the original), `Mach_guess`;
- outputs: `A`, `M`, `P`, `T`, `P_ratio`, `T_ratio`, `C_ideal`, `Velocity`.

The guess of `M` decides the branch: below one gives the subsonic solution,
above one the supersonic one. In the original the guess is fed per row by a
Parametric-table column through `$VarInfo M Guess=Mach_guess`; in CoolSolve
`$VarInfo` is ignored (warning, `CS-GAP-BOUNDS` — the registered row for
variable information) and the guess comes from the `.initials` file, one
branch per run/variant.

## How to run

```bash
coolsolve ./area_mach_isentropic_nozzle.eescode            # subsonic branch (M guess 0.5)
coolsolve ./area_mach_isentropic_nozzle_supersonic.eescode # supersonic branch (M guess 2)
```

Both files have identical equations; the `_supersonic` variant differs only
in `Mach_guess` (2 instead of 0.5) and the `M` guess in its `.initials`. To
sweep other area ratios change `A_ratio`; keep the `M` guess on the wanted
side of 1. The shipped files carry the base case `A_ratio = 3` (a station of
the diverging contour; the original sets `A` per Parametric-table row, here
the ratio is the input, default-run convention).

## Results — base run point `A/A* = 3`, both branches

| Quantity | subsonic (base) | supersonic (`_supersonic`) |
|---|---:|---:|
| `M` | 0.1974 | 2.6374 |
| `P` [Pa] | 502 589 | 24 427 |
| `P_ratio` = `P/P₀` | 0.9732 | 0.0473 |
| `T` [°C] | 19.94 | −149.6 |
| `T_ratio` = `T/T₀` | 0.9923 | 0.4182 |
| `C_ideal` [m/s] | 343.2 | 222.8 |
| `Velocity` [m/s] | 67.76 | 587.6 |

On the subsonic branch the diverging channel decelerates the flow (pressure
close to the stagnation value); on the supersonic branch it accelerates it
(strong expansion, pressure 4.7 % of `P₀`).

![Mach number and pressure ratio versus area ratio, CoolSolve runs versus the closed-form relation](figures/area_mach_isentropic_nozzle_sweep.png)

Sweep `A/A* = 1.2…4` solved on both branches (14 CoolSolve runs, work
folder); the curves are the closed-form relation.

## Verification

No stored solution exists (the source ships the equations only; the tables
and plots live in the EES GUI), so the model is verified against the
closed-form ideal-gas relations themselves, computed independently in Python
(`brentq` inversion of the area–Mach function, reference pressure/temperature
ratios in closed form):

- 14 runs (`A/A* = 1.2, 1.5, 2, 2.5, 3, 3.5, 4` × both branches): `M`,
  `P/P₀` and `T/T₀` agree with the closed-form values, **max. rel. diff.
  3.8e-10** over all runs and quantities;
- throat limit: the critical pressure ratio `(2/(k+1))^(k/(k−1))` = 0.52828,
  the textbook isentropic-flow-table value, is reached as `A/A* → 1`
  (figure); the sweep values (e.g. `A/A* = 2`: `M` = 0.3059 / 2.197) match
  the standard isentropic-flow tables;
- plausibility: `M < 1` on the guessed-subsonic runs and `M > 1` on the
  guessed-supersonic ones, temperature and pressure both drop with `M`,
  `Velocity = M·C_ideal` everywhere.

## Source and attribution

EES example *Setting guess values in the Parametric table* from the F-Chart
example set (download page
`https://fchartsoftware.com/ees/examples/nozzle.ees`), © F-Chart Software,
published under MIT in the EES-Community mirror:
`https://github.com/EES-Community/ees-examples/blob/5c703d0/Parametric_Tables/nozzle.ees`
(inventory candidate `EEX-467`). The file names no book; author credit
S. A. Klein / F-Chart Software.

## Niche

Nearest library model: `CSL-0310` *isentropic_nozzle_critical* — the closest
and the reason this row was checked for duplication first. `CSL-0310` solves
the **design/throat-sizing** problem on a real-gas air model (property
calls): given the supply state and mass flow, the throat state follows from
total-enthalpy conservation, an isentropic property call and the
`max(P_ex, P_crit)` choked/unchoked switch; there is no Mach number, no area
ratio and no supersonic branch. This model solves the **inverse, off-design
problem**: given `A/A*` anywhere on a converging-diverging contour, the
area–Mach relation returns `M` with two branches selected by the guess — a
different equation system and closure (three algebraic ratio equations,
no mass flow, no property calls), plus the guess-controlled branch
mechanism that the original example is built to demonstrate. The other
nozzle models are further away: `CSL-0190` (steam nozzle energy balance,
one exit state), `CSL-0118` (ejector primary nozzle, incompressible orifice),
`CSL-0199/0207/0234` (nozzle blocks embedded in turbo-expanders, same
critical-pressure closure as `CSL-0310`).

What this adds: the only library model of the area–Mach relation itself, with
both flow branches and the guess-controlled selection, verified analytically.

## Conversion log

- **2026-11-22 — import** (hand transcription from the plain-text source;
  `ees_extract.py` not applicable — no binary, no stored solution):
  - unit system `Eng F psia mass deg` converted by hand to SI-°C-Pa-J:
    `P_atm = 14.5 psia → 99974 Pa`, `T_o = 72 F → 22.222 °C`,
    `P_o = 74.9 psia → 516439 Pa`,
    `R = 53.35 ft-lbf/lbm-R → 287.04 J/kg-K`,
    `A|star = 29.529 mm² → 29.528E-6 m²` (original value 29.528 kept);
  - the original temperatures are absolute (°R): the ratio equations keep
    absolute temperatures via `T_abs = T + 273.15`, `T_o_abs = T_o + 273.15`;
  - `C_ideal`: the original `k·R·T·Convert(lb_f, lb_m-ft/s^2)` becomes
    `(k·R·T_abs)^0.5` in SI (no gc factor); `Velocity` in m/s;
  - `$UnitSystem`, `$TabStops` and `$ShowWindow Plot` lines dropped (unit
    conversion by hand; no diagram window in CoolSolve);
  - `$VarInfo M Guess=Mach_guess` kept (valid EES; CoolSolve ignores it with
    a warning, `CS-GAP-BOUNDS`); `Mach_guess` gets the default 0.5 in the
    base file and 2 in the `_supersonic` variant (its values came from the
    Parametric tables of the original);
  - `A` is defined only by the Parametric table in the original → default-run
    convention: input `A_ratio = 3` and `A = A_ratio·A|star` added (logged;
    the three EES Parametric tables themselves are GUI objects of the
    original and are not shipped);
  - variable names kept (`A|star` parses in CoolSolve); comments translated
    to English and paraphrased (the original's text is © F-Chart);
  - `.initials` hold the branch guess of `M` (0.5 subsonic, 2 supersonic).
- **2026-11-22 — verification**: 14-run sweep against the independent
  closed-form inversion, max rel diff 3.8e-10 (see *Verification*); figure
  built from those runs.
- **Level**: equations 18 < 50 → 0; largest block 1 ≤ 5 → 0; no
  functions/arrays → 0; single component → 0; no calibration/off-design → 0;
  curated guesses needed (the branch is chosen by the guess) → 1. Score 1 →
  **level 1**.
- **2026-12-27 — dashboard** `dashboards/main.html`: the nozzle with the solved subsonic station and its supersonic twin, both roots in a table and the Mach and pressure-ratio curves. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- Perfectly expanded isentropic ideal-gas flow: constant `k = 1.4`,
  `R = 287.04 J/kg-K`, no friction, no shocks, no real-gas effects; the
  model ends at `A/A* = 1` where the branch pair collapses to the sonic
  state (`P/P₀ = 0.52828`) — the throat point itself is the branch point and
  is not a regular run point.
- The original's Parametric-table mechanism (guess per row) has no
  CoolSolve counterpart: `$VarInfo` is ignored (`CS-GAP-BOUNDS`, registered;
  the file still runs, the guess comes from `.initials`), and parametric
  tables are not available as model input (`CS-GAP-PARAMETRIC`; the
  per-ratio runs of the sweep are the workaround). Neither gap blocks the
  shipped native files — `missing_features` is empty.

## Related models

- `CSL-0310` *isentropic_nozzle_critical*: the standalone nozzle in its
  throat-sizing form (mass flow, critical-pressure choking switch, real-gas
  properties); this model is the area–Mach form with both branches
  (`related` back-link there).
- `CSL-0190` *steam_nozzle_exit*: steam nozzle energy balance, single exit
  state, no Mach-number closure.
