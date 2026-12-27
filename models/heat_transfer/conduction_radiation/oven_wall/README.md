# Steady conduction through a brick oven wall

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0398`

Steady one-dimensional conduction through the flat brick wall of an oven: the wall
(constant conductivity, known thickness, width and height) separates oven air at a
uniform high temperature from ambient air at a uniform low temperature, and Fourier's
law on the wall area gives the heat-transfer rate. This is Example 2.2 of Nellis &
Klein, *Introduction to Engineering Heat Transfer* (2021), kept in its "heat transfer
rate" form (thickness specified, rate computed).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none |
| **Size** | 8 equations (largest block: 1) |
| **Source** | [EES examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_2.2.ees), `Case_Study/example_2.2.ees` |
| **Authors** | G. F. Nellis, S. A. Klein (EES example © F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see [Verification](#verification)) |

## Niche

The library had no basic constant-k plane wall with isothermal boundaries and the
rate computed from Fourier's law. The nearest neighbours are one level of detail
above: CSL-0392 (temperature-dependent conductivity), CSL-0340 (transient plane wall
with a convective boundary) and CSL-0370 (wall with a volumetric heat source). This
example is the reference case those models simplify to.

## Problem statement

A brick oven wall (k = 0.72 W/m-K) is 10 inch thick, 4 ft wide and 5 ft high. The
oven interior is at 450 F and the outside at 90 F; both surfaces are taken at these
uniform temperatures. Compute the heat-transfer rate through the wall.

The original EES file offers two cases selected by the string `Doing$`: the "heat
transfer rate" branch (L given, q_dot computed) and a design branch (q_dot = 900 W
given, L computed). This model keeps the **heat-transfer-rate branch only** (card
decision); the second branch and the `$If`/`$ElseIf` construct and the `Doing$`
string are dropped.

## Model

Wall area from the plate dimensions, then Fourier's law of conduction:

$$A_c = W H \qquad \dot{q} = \frac{k A_c (T_H - T_C)}{L}$$

The rate uses only the temperature difference, so the °C inputs are used directly.

| Symbol | Variable | Meaning | Unit |
|---|---|---|---|
| k | `k` | conductivity of brick | W/m-K |
| L | `L` | wall thickness (input) | m |
| W | `W` | wall width | m |
| H | `H` | wall height | m |
| T_H | `T_H` | internal temperature | °C |
| T_C | `T_C` | external temperature | °C |
| A_c | `A_c` | wall area | m^2 |
| q_dot | `q_dot` | heat-transfer rate (result) | W |

## How to run

```bash
coolsolve ./oven_wall.eescode
```

The system is fully explicit (8 equations, 8 variables, largest block 1): no
`.initials` guesses, no solver configuration needed.

## Results

| Quantity | EES reference | CoolSolve |
|---|---:|---:|
| A_c [m^2] | 1.8580608 | 1.8580608 |
| q_dot [W] | 1053.3888 | 1053.3888 |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![Wall and temperatures](figures/oven_wall_sketch.png)  + one-line caption -->

## Verification

Compared with the solution stored by EES in the binary `.eez` companion of the
source file (extracted with `tools/ees_extract.py`, EES 11.917):

```
8 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0
```

(`compare_solution.py oven_wall.sol reference/ees_variables.csv --ees-units`; the
tool converts the EES stored temperatures from K to °C and prints no table when all
variables agree.) The largest relative difference, recomputed by hand on `q_dot`, is
1.00003174357701e-12 and comes from the rounded °C conversions of the card
(232.222222222 − 32.2222222222 = 199.9999999998 K instead of exactly 200 K).
Analytical check: (450 − 90) F = 200 K exactly, so q_dot = 0.72·1.8580608·200/0.254 =
1053.3888 W, and A_c = 1.2192·1.524 = 1.8580608 m^2 — both as EES stored.

## Source and attribution

Example 2.2 of G. F. Nellis and S. A. Klein, *Introduction to Engineering Heat
Transfer*, Cambridge University Press, 2021. EES example © F-Chart Software, MIT
licence, via [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
(commit 5c703d0), file `Case_Study/example_2.2.ees`; original download page in the
file header:
<https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%202/example%202.2.eez>.
The binary `.eez` companion (EES 11.917) carries the stored solution used as
verification reference. The plain-text `.ees` in the collection ends with a few
garbage bytes, which were not copied.

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the `.eez` companion for the
  reference; model written from the plain-text source): unit system of the original
  `$UnitSystem SI MASS DEG PA K J` with °F inputs — converted by hand:
  10 inch → L = 0.254 m, 4 ft → W = 1.2192 m, 5 ft → H = 1.524 m,
  450 F → T_H = 232.222222222 °C, 90 F → T_C = 32.2222222222 °C; the `Convert` and
  `ConvertTemp` calls are gone. Only the `Doing$ = 'heat transfer rate'` branch kept
  (card decision): the `$If`/`$ElseIf` block and the string `Doing$` are dropped, L is
  the input and q_dot the result. Comments kept from the original ("conductivity of
  brick", "area of wall", "equation for heat transfer rate"…); trailing binary
  garbage of the collection's plain-text file not copied. No other equation changed.
- **Level**: score 0 (8 equations → 0; largest block ≤ 5 → 0; no functions/arrays → 0;
  no multi-zone → 0; no calibration/off-design → 0; no curated guesses → 0) → level 1.
- **2026-12-27 — dashboard** `dashboards/main.html`: cross-section and oblique view of the brick wall with its temperature line, heat loss against thickness and the thickness needed for a given loss. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

As in the original exercise, both surfaces are isothermal at the air temperatures:
no surface convection or radiation is modelled, and the wall is isothermal through
its thickness (resistance of the inner and outer films neglected). The design branch
of the original (q_dot given, L computed) is not in this model. No CoolSolve gap
blocks this model.

## Related models

None. Nearest neighbours, one level of detail above: CSL-0392, CSL-0340, CSL-0370
(see [Niche](#niche)).
