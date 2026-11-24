# Energy absorption in a lens (volumetric radiation absorption)

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0370`

A radiation flux incident on a lens is absorbed in its volume with an
exponential (Beer-Lambert) decay of the flux with depth. The absorbed flux
acts as a volumetric heat source decaying as exp(-αx) from the illuminated
face; the analytic solution of the 1-D conduction equation is imposed and its
two integration constants are fixed by convection to the ambient air at both
faces. The model returns the face temperatures, the position and value of the
maximum temperature, a temperature profile and the lens energy balance.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | — (constant properties, solid) |
| **Size** | 88 equations (largest block: 6) |
| **Source** | Nellis & Klein, *Heat Transfer*, Cambridge University Press, 2009, Example 1.3-2 — [EES example file](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.3-2_absorption_in_a_lens.ees) |
| **Authors** | S. A. Klein (F-Chart Software); textbook G. F. Nellis and S. A. Klein |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified (see *Verification*) |

## Problem statement

A lens of thickness L = 1 cm and conductivity k = 1.5 W/m-K receives an
incident energy flux qf_dot_rad = 0.1 W/cm²; its absorption coefficient is
α = 0.1 1/mm, so the absorbed flux per unit volume decays exponentially with
depth. Both faces exchange heat by convection with air at 20 °C
(h_bar = 20 W/m²-K). Determine the temperature distribution, the position and
value of the maximum temperature, and check the energy balance.

## Model

The conduction equation with the exponential source term,

$$k\,\frac{d^2T}{dx^2} = -\frac{d\dot q_f''}{dx} = -\alpha\,\dot q_f''\,e^{-\alpha x},$$

has the analytic solution used by the original file:

$$T(x) = -\frac{\dot q_f''}{\alpha k}e^{-\alpha x} + C_1 x + C_2 .$$

The constants `C_1` (K/m) and `C_2` follow from the two convective boundary
conditions, `-k dT/dx = h (T - T_infinity)` at x = 0 and at x = L; the
maximum of T is at x_max where the gradient vanishes. All properties are
constant; the problem is carried out per unit area (`A_c = 1 m²`).

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `k` | 1.5 W/m-K | `T0` temperature at x=0 | 35.96 °C |
| `L` | 0.01 m | `TL` temperature at x=L | 35.64 °C |
| `alpha` | 100 1/m | `x_max` position of the maximum | 3.846 mm |
| `qf_dot_rad` | 1000 W/m² | `T_max` maximum temperature | 36.35 °C |
| `h_bar` | 20 W/m²-K | `C_1` gradient constant | -453.80 K/m |
| `T_infinity` | 20 °C | `qf_dot_abs` absorbed flux | 632.12 W/m² |

The maximum sits inside the lens, near the illuminated face where most of the
flux is absorbed; both faces are warmer than the air, so convection removes
heat on both sides.

## Niche

The library had no 1-D plane-wall conduction model with a distributed
(exponential) source: `CSL-0106` (the closest model named in the inventory) is
a resistance/shape-factor function library without volumetric generation, and
`CSL-0348` treats exponential generation on a *sphere* by 50-node finite
volumes with one convective boundary. This model adds the plane-wall
Beer-Lambert case solved analytically, with convection at *both* faces and an
explicit energy-balance closure (absorbed flux = convection at the two faces).

## How to run

```bash
coolsolve ./lens_volumetric_absorption.eescode
```

The evaluation abscissa `x_mm` (default 0, as in the original outside a
parametric-table run) and the guess file `.initials` are the only companions.
`x_mm` is the input the original varied in EES parametric runs to draw the
profile.

## Results

| Quantity | Value |
|---|---:|
| `T0` / `TL` [°C] | 35.965 / 35.641 |
| `x_max` [mm] / `T_max` [°C] | 3.846 / 36.348 |
| `C_1` [K/m] / `C_2` [°C] | -453.801 / 42.632 |
| `dTdx0` / `dTdxL` [K/m] | 212.87 / -208.55 |
| `qf_dot_abs` [W/m²] | 632.12 |
| `qf_dot_conv_0` + `qf_dot_conv_L` [W/m²] | 319.30 + 312.82 = 632.12 |

![Temperature profile in the lens, from the CoolSolve solution](figures/lens_volumetric_absorption_profile.png)

Temperature profile T(x) over the 10 mm thickness, computed by the model
(post-processing array `T_prof[i]`, 21 points) and plotted from the
CoolSolve solution; the interior maximum (36.35 °C at 3.85 mm) sits nearer
the illuminated face x = 0.

## Verification

1. **EES stored solution** (extracted from the `.eez` of the ees-examples
   repository with `tools/ees_extract.py`): the stored *input* records agree
   exactly — 9 common variables, 0 differ (rtol=0.001), with
   `T_infinity` converted K→°C by `compare_solution.py --ees-units`. The
   stored *output* records are stale (value = guess default 1, flagged
   suspect/suspect-range by the tool; `T_infinity` is stored in K, `x_max`
   holds its guess 0.005 m), so no output was taken from the file.
2. **Analytic solution**: the CoolSolve results (C_1 = -453.801, C_2 =
   42.6316, T0 = 35.9649, TL = 35.6411 °C, x_max = 3.84632 mm, T_max =
   36.3481 °C) agree with the hand solution of the same boundary-value
   problem to 1e-12 relative.
3. **Energy balance**: absorbed flux 632.1206 W/m² = 319.299 + 312.822 W/m²
   convected at the two faces (relative deviation 9e-17); the post-processing
   equations `qf_dot_abs`, `qf_dot_conv_0`, `qf_dot_conv_L` display it.

## Source and attribution

EES example file *Example 1.3-2: Energy absorption in a lens* of the
*Heat Transfer* textbook example set, © G. F. Nellis and S. A. Klein /
F-Chart Software, distributed under MIT by
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
(commit `5c703d0`, plain-text mirror
`Case_Study/example_1.3-2_absorption_in_a_lens.ees`); the binary `.eez`
(stored solution) is `ees-examples-raw/Case_Study/example_1.3-2_absorption_in_a_lens.eez`
of the same repository. Textbook: Nellis & Klein, *Heat Transfer*, Cambridge
University Press, 2009, Example 1.3-2.

## Conversion log

- **2026-11-22 — import** (`tools/ees_extract.py` on the inner `.EES` of the
  `.eez`, EES X11.908): unit system `SI MASS RAD PA K J` → SI-°C-Pa-J by hand
  (`L = 0.01 [m]`, `alpha = 100 [1/m]`, `qf_dot_rad = 1000 [W/m^2]`,
  `T_infinity = 20 [°C]`; `Convert`/`ConvertTemp` removed, original values in
  the comments); `$UnitSystem`, `$Tabstops` and the download-note comment of
  the mirror dropped; the commented-out Maple statements (`T0 := …`,
  "copied from Maple") dropped, the equations themselves kept; no
  Diagram-window/animation content in the file. The equations are otherwise
  unchanged (the `$ifnot ParametricTable` block keeping `x_mm = 0` is native
  and supported by CoolSolve). No temperature relation uses an absolute
  temperature, so K → °C changes only the values of `T`, `T0`, `TL`, `T_max`,
  `C_2`; the gradients and `C_1` (K/m) are unchanged. `T_C` and `T_max_C`
  (K→°C conversions of the original) are kept as equal to `T` and `T_max`.
- **2026-11-22 — additions, post-processing only**: energy-balance block
  (`qf_dot_abs`, `qf_dot_conv_0`, `qf_dot_conv_L`) and temperature-profile
  array (`N_prof = 21`, `x_prof[i]`, `x_prof_mm[i]`, `T_prof[i]` via
  `DUPLICATE`) for the figure; no effect on the solution of the original
  equations (checked: the original variables keep the analytic values above).
- **Level**: equations after analysis 88 (1) + largest block 6 (1) +
  arrays/`DUPLICATE` present (1) + no discretisation (0) + no calibration (0)
  + default guesses suffice (0) = 3 → level 2 (an introductory textbook
  exercise; the score reflects only the array post-processing and the
  6-equation boundary-value block).

## Limitations and CoolSolve gaps

- Constant properties, 1-D, steady state; the transmitted flux
  `qf_dot_rad*exp(-alpha*L)` = 367.88 W/m² leaves the lens at x = L and is
  not part of the balance.
- No CoolSolve gap blocks the native file.

## Related models

- `CSL-0348` *fuel_element_sphere*: exponential volumetric generation on a
  sphere, 50-node finite-volume discretisation and one convective boundary —
  the discretised counterpart of this analytic plane-wall case.
- `CSL-0106` *conduction_resistances_and_shapes*: conduction function library
  (resistances and shape factors); no distributed-source relation.
