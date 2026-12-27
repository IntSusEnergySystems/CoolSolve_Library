# Plane wall with temperature-dependent conductivity

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0392`

One-dimensional steady conduction through a plane wall whose thermal
conductivity is linear in absolute temperature (k = b·T). Integrating
d²T/dx² = 0 with k = b·T gives a quadratic absolute-temperature profile,
T² = T_H² − x·(T_H² − T_C²)/L, and a constant heat rate
q̇ = b·A_c·(T_H² − T_C²)/(2·L). Textbook Example 2.3 of Nellis & Klein,
*Introduction to Engineering Heat Transfer* (2021); as in the original, the
profile is evaluated at the single point x = 0.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid wall) |
| **Size** | 8 equations, all explicit (largest block: 1) |
| **Source** | EES example of F-Chart Software (`ees-examples`, `Case_Study/example_2.3.ees`, companion `example_2.3.eez`) |
| **Authors** | G. F. Nellis and S. A. Klein (textbook); EES example (c) F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified against the EES stored solution (see *Verification*) |

## Problem statement

A plane wall of thickness L = 0.5 m and cross-sectional area A_c = 1 m² has a
thermal conductivity that varies linearly with absolute temperature, k = b·T
with b = 5 W/m-K². The face at x = 0 is held at T_H = 300 K and the face at
x = L at T_C = 20 K. Determine the temperature profile and the heat transfer
rate through the wall.

## Model

With k = b·T, steady 1-D conduction gives d(T²)/dx = 2·q̇/(b·A_c) = const:
the integrated solution is

$$T^2 = T_H^2 - x\,\frac{T_H^2 - T_C^2}{L}, \qquad \dot q = \frac{b\,A_c\,(T_H^2 - T_C^2)}{2 L}.$$

Temperatures are stored in °C; the squares carry the absolute values
`(T + 273.15)` (the solution uses absolute temperature). The original wrote
the profile result as `T^2`; the library names it `T_sq` (see conversion log).

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `b` slope of k(T) | 5 W/m-K² | `T_sq` profile value T² at `x` | 90 000 K² |
| `L` wall thickness | 0.5 m | → T at x = 0 | 26.85 °C (300 K) |
| `T_H` face at x=0 | 26.85 °C (300 K) | `q_dot` heat rate | 448 000 W |
| `T_C` face at x=L | −253.15 °C (20 K) | | |
| `A_c` / `x` | 1 m² / 0 m | | |

## How to run

```bash
coolsolve ./variable_conductivity_wall.eescode
```

No guesses needed (all equations are explicit; no `.initials`).

## Results

| Variable | Value |
|---|---:|
| `T_sq` at x = 0 | 90 000 K² (T = 300 K = 26.85 °C, the hot face) |
| `q_dot` | 448 000 W |

The heat flows from the hot face (300 K) to the cold face (20 K) as expected;
the profile is quadratic in the absolute temperature.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric sweep of the
     profile T_sq vs x or q_dot vs b, e.g.  ![Profile](figures/variable_conductivity_wall_profile.png)  + one-line caption -->

## Verification

Compared with the EES stored solution extracted from the `.eez` companion of
the source file (EES 11.917), `tools/compare_solution.py --ees-units`
(converts the K-stored `T_H`, `T_C` to °C):

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| A_c | 1 | 1 | 0.00e+00 | ok |
| b | 5 | 5 | 0.00e+00 | ok |
| L | 0.5 | 0.5 | 0.00e+00 | ok |
| q_dot | 448000 | 448000 | 0.00e+00 | ok |
| T_C | -253.15 | -253.15 | 1.12e-16 | ok |
| T_H | 26.85 | 26.85 | 7.94e-16 | ok |
| x | 0 | 0 | 0.00e+00 | ok |

7 common variables, 0 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 1
Only in EES reference: T

- `T` is the implicit unknown of the original equation (`T^2 = …`, EES solved
  it numerically: stored value 299.999999 K). The library model keeps the
  explicit squared profile `T_sq = 90 000 K²` instead; √(90 000) = 300 K =
  26.85 °C agrees with the stored `T`.
- The analytic values were recomputed by hand:
  q̇ = 5·1·(300² − 20²)/(2·0.5) = 448 000 W, T²(x=0) = 90 000 K².

## Source and attribution

Textbook Example 2.3 of **G. F. Nellis and S. A. Klein**, *Introduction to
Engineering Heat Transfer*, Cambridge University Press, 2021. EES example
distributed by F-Chart Software (MIT, EES-Community/ees-examples); original
download page in the file header:
https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%202/example%202.3.eez

Source: `Case_Study/example_2.3.ees` of the ees-examples collection (inventory
candidate `EEX-181`); the binary companion `ees-examples-raw/Case_Study/example_2.3.eez`
carried the stored solution used as verification reference.

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the inner `.EES` of the
  `.eez` companion, EES 11.917): unit system `SI MASS DEG PA K J` → converted
  by hand to °C (`T_H` = 300 K → 26.85 °C, `T_C` = 20 K → −253.15 °C) with
  `+273.15` inside the squares, since the solution uses absolute temperatures;
  `q_dot` and `T_sq` are unchanged. Directives dropped: `$UnitSystem`,
  `$TabStops` (display), and the `$Ifnot ParametricTable / $elseif /
  $ShowWindow` GUI block, whose only effect was `x = 0` (kept as a plain
  equation). Licence tag `{$ID$…}` and display tags removed by the extractor.
- **2026-11-25 — variable `T^2` renamed `T_sq`** (card decision): the original
  wrote the profile result as `T^2` and EES treats it as the implicit unknown
  `T` of that equation; the library writes the squares as powers and names the
  explicit result `T_sq`. A test of the unmodified native form in the work
  folder showed that CoolSolve also solves it (implicit equation in `T`,
  T = 300 K, square system, all equations satisfied); the rename keeps the
  model fully explicit and avoids a K-unit unknown among °C temperatures.
  Values identical (T_sq = T² = 90 000 K²).
- **Level**: 8 equations (< 50) → 0; largest block 1 (≤ 5) → 0; no
  functions/arrays → 0; no multi-zone → 0; no off-design/dynamics → 0; no
  curated guesses → 0. Score 0 → level 1.
- **2026-12-27 — dashboard** `dashboards/main.html`: the curved temperature profile in the wall against the straight line of a constant conductivity, with k(x) and the gradient. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- Physical limitation (as in the original): constant b (k = b·T) is a
  textbook material constant, not a real solid; the huge resulting k
  (~1500 W/m-K at 300 K) is inherent to the exercise values.
- No CoolSolve gap blocks this model (`missing_features` is empty).

## Related models

None yet (`related` = []); per the source inventory, the library had no other
variable-conductivity conduction model.
