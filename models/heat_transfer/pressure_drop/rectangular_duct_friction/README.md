# Rectangular-duct average friction factor from a measured pressure drop

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0434`

Example 9.2 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021): a gas of given constant properties
(rho = 0.1625 kg/m^3, mu = 19.93e-6 Pa-s) flows at m_dot = 0.001 kg/s through
a rectangular duct (W = 0.01 m, H = 0.008 m, L = 10 m) with a measured
pressure drop of 17 kPa. The model computes the hydraulic diameter of the
non-circular section, the Reynolds number, the length-to-diameter ratio and
the average friction factor implied by the measured pressure drop.

| | |
|---|---|
| **Category** | Heat transfer › Pressure drop |
| **Fluids** | none (constant properties, no property call) |
| **Size** | 14 equations (largest block: 1) |
| **Source** | EES example of F-Chart Software, `Case_Study/example_9.2.ees` |
| **Authors** | G.F. Nellis, S.A. Klein (textbook); EES file: F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement

As stated in the original: a gas of the given constant properties flows through a rectangular duct
(width 0.01 m, height 0.008 m, length 10 m) at 0.001 kg/s; the measured
pressure drop across the duct is 17000 Pa. Determine the average friction
factor (Example 9.2 of Nellis & Klein, ITHT 2021).

## Niche

The nearest library models are CSL-0018 (pipe friction factor *predicted*
from the implicit Colebrook-White equation on a real fluid) and CSL-0422
(developing-laminar friction loss of a circular drug-delivery micro-tube).
This model is different in kind: the *inverse* determination of the average
friction factor of a **rectangular** (non-circular) duct from a measured
pressure drop — no friction correlation is evaluated, the factor follows
from Dp, the hydraulic diameter and the dynamic pressure. No other library
model does this inverse determination for a non-circular section.

## Model

Inputs: `rho` density [kg/m^3], `mu` viscosity [Pa-s], `m_dot` mass flow rate
[kg/s], `W` width [m], `H` height [m], `L` length [m], `Dp` measured pressure
drop [Pa]. Outputs: `A_c` cross-sectional area [m^2], `per` perimeter [m],
`D_h` hydraulic diameter [m], `u_m` mean velocity [m/s], `Re` Reynolds
number, `L\D_h` length-to-diameter ratio, `f_bar` average friction factor.

- Geometry and flow, as in the original: `A_c = W*H`, `per = 2*(W+H)`,
  `D_h = 4*A_c/per`, `u_m = m_dot/(rho*A_c)`, `Re = u_m*D_h*rho/mu`.
- Friction, as in the original: `L\D_h = L/D_h` and
  `f_bar = (Dp/L)*2*D_h/(rho*u_m^2)`, i.e. the average friction factor that
  makes Dp = f_bar*(L/D_h)*rho*u_m^2/2 hold (checked back: 17000.0 Pa).

The original also contains a commented-out `CALL pipeflow('He',…)` line; it
is not part of the active equations and was dropped (its stored variables
appear in the EES file but not in the model).

## How to run

```bash
coolsolve ./rectangular_duct_friction.eescode
```

Explicit equations, no guesses needed (0 iterations), no `.initials`.

## Results

| Variable | Value | Unit |
|---|---:|---|
| `A_c` | 8.000e-05 | m^2 |
| `per` | 0.036 | m |
| `D_h` | 8.8889e-03 | m |
| `u_m` | 76.9231 | m/s |
| `Re` | 5575.07 | — |
| `L\D_h` | 1125 | — |
| `f_bar` | 0.0314311 | — |

The duct is hydraulically long (L\D_h = 1125) and turbulent
(Re = 5575 > 2300); the average friction factor implied by the measured
17 kPa pressure drop is f_bar = 0.0314. A hand recomputation of the whole
chain (one-liner, same inputs) reproduces every CoolSolve value.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7) -->

## Verification

Reference: the solution stored in the EES file of the `.eez` companion of the
example (from fchartsoftware.com, chapter 9; the zip was unpacked and the
inner `.EES` extracted with `tools/ees_extract.py`). `compare_solution.py
--ees-units` (stored units already SI, nothing to convert):

> 14 common variables, 0 differ (rtol=0.001); only in EES: 6; only in CoolSolve: 0

with `--all`, the maximum relative difference is **7.41e-11** (`Re`; the
others at 4.0e-11 or less, inputs exact). The six only-in-EES records (`D`,
`DELTAP`, `f`, `h_H`, `h_T`, `Nusselt_T`) are the inputs and outputs of the
commented-out `CALL pipeflow` line, not part of the active equations. The
binary unit system (`SI MASS RAD PA K J`) has no effect here: the model
contains no temperature and no trigonometric function, so only the
`$UnitSystem`/`$TabStops` directives were removed.

## Source and attribution

Example 9.2 of G.F. Nellis and S.A. Klein, *Introduction to Engineering Heat
Transfer*, Cambridge University Press, 2021. EES example file distributed by
F-Chart Software
(https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%209/example%209.2.eez).
Credit: (c) F-Chart Software. The binary `.eez` companion holds the stored
solution used as verification reference.

## Conversion log

- **2026-11-26 — import** (task card C-519, inventory row EEX-318):
  `ees_extract.py` on the `.EES` file extracted from `example_9.2.eez` (a zip
  containing `Example 9.2.EES`, EES 11.919). Unit system of the binary
  `SI MASS RAD PA K J`: no numeric conversion needed (no temperature, no
  trigonometry, values already Pa/m/kg/s); the `$UnitSystem` and `$TabStops`
  directives were removed. The commented-out `//CALL pipeflow('He',…)` line
  was dropped (card instruction; it is not an active equation and its
  variables would be undefined). The `L\D_h` variable name (with the
  backslash, valid EES) is kept and parses in CoolSolve. Tabs replaced by
  spaces; comments kept (English in the original); no equation changed.
- **Level**: equations 14 (< 50 → 0), largest block 1 (≤ 5 → 0), no
  functions/arrays (→ 0), no multi-zone (→ 0), no calibration/off-design (→ 0),
  explicit numerics (→ 0); score 0 → **level 1**.

## Limitations and CoolSolve gaps

- Constant fluid properties, single operating point and measured Dp, as in
  the original: no friction correlation is evaluated, the factor follows
  from the data; fully developed flow is implicitly assumed by the Darcy
  form of the Dp relation.
- No CoolSolve gap blocks this model (`missing_features` empty).

## Related models

None (`related` empty). Nearest neighbours, both different closures: CSL-0018
(Colebrook-White prediction on a real fluid) and CSL-0422 (developing-laminar
circular micro-tube loss).
