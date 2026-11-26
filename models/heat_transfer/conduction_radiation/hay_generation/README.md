# Energy generation in freshly-cut hay

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0396`

Analytical (parabolic) temperature profile of a layer of freshly-cut hay with
a uniform volumetric heat generation and a convective surface (air
temperature, heat-transfer coefficient). The default run evaluates the
profile at the position `x_bar = 0`, where `T` equals the maximum
temperature `T_max`; the original leaves the design equation
`T_max = T_fire` (self-ignition temperature) commented out.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid hay layer) |
| **Size** | 10 equations, all explicit (largest block: 1) |
| **Source** | Nellis & Klein, *Introduction to Engineering Heat Transfer*, Cambridge University Press, 2021, example 2.9 (EES file `example_2.9.ees`, MIT-licensed ees-examples repository) |
| **Authors** | G.F. Nellis, S.A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — blocked by `CS-GAP-NAME-PRIME`; runnable variant verified (see *Verification*) |

## Problem statement

Freshly-cut hay generates heat (as in the original, the file title is
"Energy Generation in Freshly-Cut Hay"). For the layer of thickness
L = 3.5 ft with generation 2.5 W/m³, conductivity 0.04 W/m-K and convection
h = 5 W/m²-K to air at 20 °C, give the temperature profile and the maximum
temperature; the self-ignition temperature is 170 °F (the equation
comparing `T_max` with `T_fire` stays commented out in the original).

## Model

Temperature profile (as in the original, with x_bar = x/L the dimensionless
position):

$$T(x) = -\dot g\,x^2/(2k) + \dot g\,L/h + \dot g\,L^2/(2k) + T_\infty$$

and its maximum $T_{max} = \dot g\,L/h + \dot g\,L^2/(2k) + T_\infty$.
Temperatures are in °C: the generation terms are temperature rises, so the
conversion from the K-based original subtracts 273.15 from the absolute
levels only (`T_fire`, `T_infinity`), not from the rises.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `T_infinity` air temperature | 20 °C | `T` at x_bar = 0 | 56.097845 °C |
| `T_fire` self-ignition temperature | 76.6666666667 °C (170 °F) | `T_max` | 56.097845 °C |
| `h_bar` heat-transfer coefficient | 5 W/m²-K | `x` | 0 m |
| `L` thickness | 1.0668 m (3.5 ft) | | |
| `k` effective conductivity of hay | 0.04 W/m-K | | |
| `g_dot``` generation | 2.5 W/m³ | | |
| `x_bar` position | 0 | | |

## How to run

The native file `hay_generation.eescode` keeps the original name
`g_dot``` (three backticks) and does **not** run in CoolSolve. The runnable
variant is:

```bash
coolsolve ./hay_generation_coolsolve.eescode
```

The variant differs from the native file only by the name of the generation
(`g_dot``` → `g_dot`, see the conversion log); it uses no CoolSolve-only
syntax.

## Results

At the default position `x_bar = 0` the profile takes its maximum value:
`T = T_max = 56.097845 °C`, below the self-ignition temperature of
76.6666666667 °C, so freshly-cut hay does not self-ignite with these data
(the comparison is commented out in the original).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric sweep of
     T vs x_bar (0 to 1) or T_max vs g_dot, figures/hay_generation_*.png -->

## Verification

The runnable **variant** (not the native file) was solved and compared with
the solution stored in the source `.eez` file:

```
python3 compare_solution.py hay_generation_coolsolve.sol reference/ees_variables.csv --ees-units
Converted EES reference values: T_fire (K->C), T_infinity (K->C), T (K->C), T_max (K->C)
9 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1
```

Maximum relative difference 4.4e-10 on `T_fire` (precision of the value
stored by EES, 10 digits: 349.8166667 K = 76.6666667 °C against
76.6666666667 °C); all other variables agree exactly (`T` =
`T_max` = 56.097845 °C = 329.247845 K). `g_dot` has no counterpart in the
reference (the stored-value export of `ees_extract.py` does not list the
name with backticks); it is an input anyway.

## Source and attribution

Example 2.9 of **G.F. Nellis and S.A. Klein**, *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021, distributed as an EES
example by F-Chart Software
(https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%202/example%202.9.eez).
Source file: MIT-licensed mirror
`Case_Study/example_2.9.ees` of the ees-examples repository
(https://github.com/EES-Community/ees-examples, inventory candidate
EEX-191); the binary companion `example_2.9.eez` holds the stored solution
used for the verification.

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the inner `.EES` of
  `example_2.9.eez`): unit system `SI MASS DEG PA K J` → converted by hand
  to CoolSolve's SI-°C-Pa-J. Converted inputs: `T_fire = 76.6666666667 °C`
  (170 °F via ConvertTemp in the original), `T_infinity = 20 °C`,
  `L = 1.0668 m` (3.5 ft via Convert in the original). The generation terms
  are temperature rises, so `T_infinity` is stored in °C without adding
  273.15 to the equations; `T` and `T_max` come out in °C. No `Convert` /
  `ConvertTemp` call is kept. Dropped: the `$ifnot Parametric` /
  `$elseif` / `$ShowWindow Plot` block replaced by its default branch
  `x_bar = 0`, the download/`$TabStops`/`{Press F3 to solve}` lines, the
  commented-out `{T_max=T_fire}` line and the trailing garbage bytes of the
  plain-text mirror. Comments kept in English.
- **2026-11-25 — runnable variant** `hay_generation_coolsolve.eescode`:
  the name `g_dot``` of the original (three backticks, valid EES) is
  refused by CoolSolve (`CS-GAP-NAME-PRIME`); the variant renames it
  `g_dot` (4 occurrences). Only change; no CoolSolve-only syntax.
- **Level**: score 0 (10 equations, largest block 1, no function, no
  discretisation, no dynamics, explicit equations) → level 1.

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME`: CoolSolve refuses the backtick in the variable name
  `g_dot``` of the original (registered gap; the native file is valid EES
  and stores a solution). The native file is blocked; the runnable variant
  renames the generation `g_dot`.
- The original allows a parametric sweep of `x_bar` (`$ifnot Parametric`
  block); the library model keeps the default run `x_bar = 0` and CoolSolve
  parametric studies can sweep `x_bar` in the GUI.

## Related models

None (`related` is empty; nearest library models are found with the
dashboard filter on the `heat generation` tag).

