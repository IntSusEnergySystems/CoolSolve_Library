# Temperature-sensor error from mounting and self-heating

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0381`

A temperature sensor mounted on a wall by a cylindrical rod reads too warm:
the rod conducts heat from the wall (20 °C), the surrounding liquid (5 °C)
cools it, and the sensor itself dissipates 2.5 mW at the tip. The model is the
N-node discretisation of the rod energy balance with a position-dependent
convection coefficient `h(x) = 2000*x^0.8`, and gives the sensor temperature
and the measurement error `deltaT = T[N] - T_infinity`, compared with the
constant-h analytical fin solution (valid for `q_dot_sh = 0`).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none |
| **Size** | 511 equations (largest block: 99) |
| **Source** | [Nellis & Klein, *Heat Transfer* (2009) ex. 1.9-1](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.9-1_temperature_sensor_error.ees) (EES-Community/ees-examples, MIT) |
| **Authors** | G. F. Nellis, S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-LINE-CONTINUATION`, `CS-BUG-CONVERT-MILLIW`, `CS-GAP-INDEX-VAR`; runnable variant `temperature_sensor_mounting_error_coolsolve.eescode` verified (see *Verification*) |

## Problem statement

A cylindrical rod (diameter 0.5 mm, length 5 cm, conductivity 10 W/m-K) is
fixed to a wall at 20 °C and protrudes into a liquid at 5 °C. A temperature
sensor attached at the rod tip dissipates 2.5 mW. The convection coefficient
along the rod grows with the distance from the wall as h = 2000·x^0.8
(W/m²-K with x in m; the coefficient is zero at the wall, as in the original).
What temperature does the sensor indicate, and by how much does it differ from
the liquid temperature? (Paraphrased from Nellis & Klein 2009, example 1.9-1.)

## Model

Energy balance on N control volumes along the rod (perimeter P = π·D, section
A = π·D²/4):

- internal nodes i = 2…N−1: `k·A·(T[i-1]-T[i])/Δx + k·A·(T[i+1]-T[i])/Δx +
  P·Δx·h(x[i])·(T_infinity - T[i]) = 0`;
- wall node: `T[1] = T_w`;
- tip node: conduction + half-cell convection + the sensor self-heating power
  `q_dot_sh = 0` and `h` constant equal to `h(L)`, the model also evaluates the
  analytical adiabatic-fin profile `T_an[i] = T_infinity + (T_w -
  T_infinity)·cosh(m·(L-x[i]))/cosh(m·L)` with `m = sqrt(4·h(L)/(k·D))` for
  comparison (the book's own check of the discretisation).

| Inputs | Value | Outputs (default run, N = 100) | Value |
|---|---|---|---|
| `k` conductivity | 10 W/m-K | `deltaT` measurement error | 3.357 K |
| `D` rod diameter | 0.5 mm | `T[N]`, `T_C[N]` sensor temperature | 281.507 K, 8.357 °C |
| `L` rod length | 5 cm | `Bi` Biot number (at `h(L)`) | 0.004551 |
| `T_w` wall temperature | 20 °C | `m` fin parameter | 381.6 1/m |
| `T_infinity` liquid temperature | 5 °C | `T[i]`, `T_C[i]` nodal profile | 20 → 8.36 °C |
| `q_dot_sh` self-heating | 2.5 mW | | |
| `N` nodes | 100 | | |

The tip is warm by 3.36 K although the local liquid temperature is 5 °C:
the sensor reads `T[N]` instead of `T_infinity` — the sum of the mounting
(conduction from the wall) and self-heating errors. With `q_dot_sh = 0` the
error vanishes (`deltaT → 0`, adiabatic tip).

## How to run

The native file is blocked (three gaps, see *Limitations and CoolSolve gaps*);
the runnable variant is:

```bash
coolsolve ./temperature_sensor_mounting_error_coolsolve.eescode
```

It solves from the default guesses (no `.initials`, 2 iterations, largest
block 99). `N` is an input: the stored EES solution corresponds to a run with
N = 1000, for which the same variant with `N = 1000` (and the same
constant-index rewrite of the tip balance and of `deltaT`) reproduces every
stored nodal value (see *Verification*).

![Temperature profile along the mounting rod, N = 1000 verified run and N = 100 default run, with the analytical constant-h fin for comparison](figures/temperature_sensor_mounting_error_profile.png)

Profile along the rod: the temperature falls from the 20 °C wall towards the
5 °C liquid and rises again over the last centimetre because of the sensor
self-heating; the constant-h analytical fin (no self-heating) decays to the
liquid temperature.

## Verification

The stored solution of the original `.eez` holds **two runs mixed** (a stale
store, EES does not rewrite all records at save time):

- an older **N = 100 run**: the grid records `x[1..100]` (94·0.05/99 = 0.0475
  m for `x[95]`), plus the scalar records `N = 100`, `DELTAx = 5.05e-4 m`;
- the last **N = 1000 run**: `T[1]`, `T[101..1000]`, `T_C[1]`,
  `T_C[101..1000]`, `x[101..1000]`;
- every other record is cleared (value = 1 = the guess default: `T[2..100]`,
  `deltaT`, `m`, `T_an*`, and the index `i` = inf): stale, excluded.

1. **Default run (N = 100) vs the old-run records.** `compare_solution.py
   temperature_sensor_mounting_error_coolsolve.sol reference_n100.csv`: **111
   common variables, 0 differ (rtol = 0.001)**, max rel diff 3.7e-10 (`x[22]`)
   — inputs, `Bi`, `DELTAx`, `T[1]` and the full stored N = 100 grid.
2. **N = 1000 run vs the stored arrays** (same variant, indices rewritten for
   N = 1000 as the gap workaround forces): **2712 common variables, 2 differ
   (rtol = 0.001)** — the 2 are `N` and `DELTAx`, the scalar records of the
   older N = 100 run; the 2710 other records agree with max rel diff 4.4e-10
   (`T_C[125]`), e.g. `deltaT` = 3.3726935625 K against the stored
   `T[1000] - T_infinity` = 3.3726936 K.
3. **Energy balance** (default run): wall conduction `Q_wall` = 3.6365 mW +
   `q_dot_sh` = 2.5 mW − total convection 6.1365 mW = 2.0e-13 W (5.5e-11
   relative).
4. **Analytical limit** (constant `h = h(L)`, `q_dot_sh = 0`): the
   discretised profile equals the model's `T_an` to 3.0e-5 (max over the 100
   nodes) and `deltaT = 1.6e-7 K → 0`.

## Source and attribution

Example 1.9-1 of **G. F. Nellis and S. A. Klein**, *Heat Transfer*,
Cambridge University Press, 2009, from the EES example set of F-Chart
Software; the binary example was saved by EES X11.908. Plain-text mirror
published under MIT by EES-Community/ees-examples (commit 5c703d0):
`Case_Study/example_1.9-1_temperature_sensor_error.ees`; the stored solution
was extracted from `ees-examples-raw/Case_Study/example_1.9-1_temperature_sensor_error.eez`
of the same repository. Book statements are copyrighted: the problem statement
above is a paraphrase.

## Niche

The library models of this family: `CSL-0358` *coated_sensor_oscillating* is
the **lumped** sensor of the same book chapter (sinusoidal ambient, closed
form, no mounting conduction); `CSL-0349` *circular_fin_transient* is a
discretised fin but transient and without the sensor/self-heating problem;
`CSL-0109` *fin_efficiency_and_wall_factors* provides fin-efficiency
*functions*, not a sensor model; `CSL-0348` *fuel_element_sphere* is the
neighbouring discretised-conduction import of the same chapter. This model is
the discretised **mounting-error** sensor: steady 1-D fin on a real rod with a
position-dependent convection coefficient (a `FUNCTION` of the nodal
position), wall conduction, tip self-heating, and the measurement error as the
output — none of the others computes a measurement error.

## Conversion log

- **2026-11-22 — import** (`tools/ees_extract.py` on the inner `.EES` of the
  `.eez`): unit system already `SI MASS DEG PA C J` (no conversion); EES
  licence and display tags (`{$ID$…}`, `{$PX$144}`, `{$ST$ON}`) removed by the
  tool; the `$Tabstops` line dropped (GUI formatting); comments already
  English. The 19 MB `.eez` stores a Diagram window with plot objects — not
  imported (policy, `CS-GAP-DIAGRAM-WINDOW`); the equations do not depend on
  it. No lookup or parametric table was decoded from the file; the
  `$ifnot Parametrictable` guards reference `'Table 2'` (k) and `'Table 1'`
  (N) of the original GUI, and the stored records show that its last run used
  N = 1000 (a table run). The default run keeps the equation-window values
  (k = 10 W/m-K, N = 100).
- **Stored-solution analysis**: the records mix an older N = 100 run (grid
  `x[1..100]`, scalars `N`, `DELTAx`) and the last N = 1000 run
  (`T`/`T_C`/`x[101..1000]`); the cleared records (value = guess default 1,
  and `i` = inf — `ees_extract.py` warns) were excluded from the reference
  CSVs; see *Verification*.
- **2026-11-22 — runnable variant** `temperature_sensor_mounting_error_coolsolve.eescode`,
  three changes forced by CoolSolve gaps, physics unchanged, valid EES:
  1. `q_dot_sh = 2.5e-3 [W]` written out instead of
     `2.5 [milliW]*Convert(milliW,W)` — CoolSolve rejects the unit `milliW`
     (`CS-BUG-CONVERT-MILLIW`; `milliPa` of `CS-GAP-CONVERT-MILLI` works, the
     milli-prefix fix was not generalised);
  2. the line continuation `&` of the internal-balance `DUPLICATE` joined
     into single equations (`CS-GAP-LINE-CONTINUATION`);
  3. the variable indices of the tip balance and of `deltaT` written as
     constants (`T[N-1]→T[99]`, `T[N]→T[100]`, `x[N]→x[100]`,
     `CS-GAP-INDEX-VAR`), which pins the tip equations to N = 100; a
     verification copy with the indices rewritten for N = 1000 is what was
     compared with the stored arrays.
- **Level**: equations 511 → 2; largest block 99 → 2; `FUNCTION` +
  `DUPLICATE` arrays → 1; discretised (100 nodes) → 1; no off-design/dynamics → 0;
  solves from the default guesses → 0. Score 6 → level 3, moved to **2** for
  the pedagogical intent of the book example (a chapter-1 exercise; ±1 move of
  taxonomy.md §3).

## Limitations and CoolSolve gaps

The native file `temperature_sensor_mounting_error.eescode` is valid EES and
is blocked by three CoolSolve items (`missing_features` of `model.json`):

- `CS-GAP-LINE-CONTINUATION` — the trailing `&` of the internal-balance
  equation is not parsed;
- `CS-BUG-CONVERT-MILLIW` — the unit `milliW` of `Convert` is unknown to
  CoolSolve (registered with this model; `milliPa` works, so the
  `CS-GAP-CONVERT-MILLI` fix was not generalised);
- `CS-GAP-INDEX-VAR` — the indices `T[N-1]`, `T[N]`, `x[N]` with `N` set to a
  constant become separate unknowns.

Physical limitations: `h(0) = 0` at the wall (the book's correlation), so the
first cell exchanges no heat by convection — as in the original; the
analytical `T_an` assumes a constant h (valid for `q_dot_sh = 0`) and is a
comparison, not the solution of the variable-h problem.

## Related models

- `CSL-0358` *coated_sensor_oscillating*: the lumped sensor of the same book
  chapter (sinusoidal ambient, closed form) — its README *Niche* announced
  this discretised counterpart.
- `CSL-0349` *circular_fin_transient*: discretised 1-D fin, transient
  (`INTEGRAL`), no self-heating.
- `CSL-0348` *fuel_element_sphere*: the neighbouring discretised-conduction
  import of the same chapter (sphere, exponential generation).
