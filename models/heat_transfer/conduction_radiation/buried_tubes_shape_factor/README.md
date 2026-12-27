# Heat transfer between two buried tubes with convection

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0426`

Two parallel tubes buried in soil (`k = 0.52 W/m-K`) at a spacing
`W = 3 inch`, carrying a cold fluid at 25 °C and a hot fluid at 40 °C: the
heat rate between them follows from the two-tube conduction shape factor
`S = 2*pi*L/ArcCosh((4*W^2-2*D^2)/(2*D^2))` in series with the two
inner-tube convection resistances,
`q_dot = (T_h - T_c)/(R_conv + R_SF + R_conv)`.
Example 4.2 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (constant `k` and `h_bar`, no property call) |
| **Size** | 11 equations (largest block: 1) |
| **Source** | EES example of F-Chart Software, `Case_Study/example_4.2.ees` |
| **Authors** | G. F. Nellis, S. A. Klein (textbook); EES file: F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement

As stated in the original: two tubes of diameter `D = 0.5 inch` and length
`L = 15 ft` are buried in soil with a centre-to-centre spacing `W = 3 inch`;
the soil conductivity is `k = 0.52 W/m-K` and the inner heat-transfer
coefficient is `h_bar = 43 W/m^2-K`. Determine the rate of heat transfer
between the cold fluid (25 °C) and the hot fluid (40 °C).

## Niche

The nearest library model, `CSL-0106` (*conduction_resistances_and_shapes*),
is a catalogue of conduction resistances and shape-factor **functions**; its
`S_isothermal_pipe_to_isothermal_pipe` with equal diameters is the same `S`
as here. `CSL-0397` (*buried_sphere_power*) is a worked sphere-to-plane
conduction example without convection. This model is the worked **two-tube
example of the textbook**: the geometry factor combined with the two
inner-tube convection resistances in series, closing on a numeric heat rate.
It is not a re-implementation of the catalogue.

## Model

Inputs: `D` tube diameter [m], `L` tube length [m], `W` tube-to-tube spacing
[m], `T_c`/`T_h` fluid temperatures [°C], `k` soil conductivity [W/m-K],
`h_bar` heat-transfer coefficient [W/m^2-K]. Outputs: `S` shape factor [m],
`R_SF` conduction resistance [K/W], `R_conv` convection resistance [K/W],
`q_dot` heat-transfer rate [W].

- Geometry, as in the original, with the original `Convert` calls kept:
  `D = 0.5 [inch]*Convert(inch, m)`, `L = 15 [ft]*Convert(ft, m)`,
  `W = 3 [inch]*Convert(inch, m)`; all three evaluate in CoolSolve.
- Shape factor, as in the original:
  `S = 2*pi*L/ArcCosh((4*W^2 - 2*D^2)/(2*D^2))` (the equal-diameter form of
  the pipe-to-pipe relation of `CSL-0106`; `ArcCosh` and `pi` evaluate).
- Resistances in series, as in the original: `R_SF = 1/(S*k)`,
  `R_conv = 1/(h_bar*pi*D*L)`, and
  `q_dot = (T_h - T_c)/(R_conv + R_SF + R_conv)`.
- `T_c` and `T_h` are already in °C in the original and enter only through
  their difference: no temperature offset is needed.

| Input | Value | Unit |
|---|---:|---|
| `D` | 0.0127 | m |
| `L` | 4.572 | m |
| `W` | 0.0762 | m |
| `T_c` | 25 | °C |
| `T_h` | 40 | °C |
| `k` | 0.52 | W/m-K |
| `h_bar` | 43 | W/m^2-K |

## How to run

```bash
coolsolve ./buried_tubes_shape_factor.eescode
```

Fully explicit equations; solved in 0 iterations, no `.initials` needed.

## Results

| Variable | Value | Unit |
|---|---:|---|
| `S` | 5.79661 | m |
| `R_SF` | 0.331759 | K/W |
| `R_conv` | 0.127489 | K/W |
| `q_dot` | 25.5652 | W |

Hand recomputation (one-liner, same inputs): the ArcCosh argument is
`(4*0.0762^2 - 2*0.0127^2)/(2*0.0127^2) = 71`, `S = 2*pi*4.572/acosh(71) =
5.796612833 m`, `R_SF = 1/(S*0.52) = 0.331758732 K/W`,
`R_conv = 1/(43*pi*0.0127*4.572) = 0.127488711 K/W`, and
`q_dot = 15/(2*R_conv + R_SF) = 25.5651538 W` — the stored EES values.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7) -->

## Verification

Reference: the solution stored in the `.eez` companion of the example (a zip
holding `Example 4.2.EES`, unpacked and extracted with `tools/ees_extract.py`,
EES X11.917). `compare_solution.py --ees-units`:

> 11 common variables, 0 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 1

With `--all`, the largest relative difference is **1.25e-10** (`R_conv`; then
`R_SF` 1.16e-10, `S` 3.64e-11, `q_dot` 7.43e-12; `D`, `L`, `W`, `k`,
`h_bar`, `T_c`, `T_h` exact), from the 10-significant-digit storage of EES.
The only-in-EES record is `c` (= 4183.115454), a leftover Variable
Information entry with no equation in the file — excluded from the
comparison. The only-in-CoolSolve record is the built-in constant `pi`. No
variable was converted: the stored units are already m, °C, W/m-K, W/m^2-K,
K/W and W, so `--ees-units` reports no conversion.

## Source and attribution

Example 4.2 of G. F. Nellis and S. A. Klein, *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021. EES example file distributed
by F-Chart Software
(https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%204/example%204.2.eez).
Credit: (c) F-Chart Software. Plain-text mirror published under MIT by
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
(commit `5c703d0`, `Case_Study/example_4.2.ees`); the stored solution comes
from `ees-examples-raw/Case_Study/example_4.2.eez` of the same repository.

## Conversion log

- **2026-11-26 — import** (task card C-519, inventory row EEX-212): the
  `.eez` (zip) was unpacked and the inner `Example 4.2.EES` extracted with
  `tools/ees_extract.py` (EES X11.917, no tables, no property calls). The
  plain-text mirror of the repository is equation-identical to the extracted
  file. The `$UnitSystem SI MASS RAD PA K J` and `$TabStops` directives were
  removed. No numeric conversion: the inputs are already in m (via the
  original `Convert(inch, m)`/`Convert(ft, m)`, **kept** and evaluated),
  °C, W/m-K and W/m^2-K, and only the temperature *difference* enters
  `q_dot`; the `RAD` setting has no effect (`ArcCosh` is not a circular
  trigonometric function, `pi` is the built-in constant). SI units added to
  the trailing comments (`S` in m, the resistances in K/W, `q_dot` in W); no
  equation changed, no `[-]` annotation. No gap found: `ArcCosh`, `pi` and
  `Convert` all evaluate in CoolSolve.
- **Level**: equations 11 (< 50 → 0), largest block 1 (≤ 5 → 0), no
  functions/arrays (→ 0), no multi-zone (→ 0), no calibration/off-design
  (→ 0), explicit numerics, no curated guesses (→ 0); score 0 → **level 1**.
- **2026-12-27 — dashboard** `dashboards/main.html`: soil cross-section with isotherms and flow lines between the two tubes, the resistances in series, the temperature between the centres and the heat leak against the spacing. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- Physical: two-dimensional steady conduction between two isothermal
  parallel tubes in an infinite medium, constant `k` and constant `h_bar`, as
  in the original; the fluid-side convection is a single lumped resistance
  per tube and no contact resistance is modelled.
- No CoolSolve gap blocks this model (`missing_features` empty).

## Related models

None (`related` empty). Nearest library models, by prose only: `CSL-0106`
(*conduction_resistances_and_shapes*, the shape-factor catalogue whose
equal-diameter pipe-to-pipe relation is the `S` used here) and `CSL-0397`
(*buried_sphere_power*, a worked buried-shape-factor example without
convection).
