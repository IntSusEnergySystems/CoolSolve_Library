# Local and average heat-transfer coefficients of a laminar flat plate

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0436`

Nellis & Klein, *Introduction to Engineering Heat Transfer* (2021), Example 7.5:
a fluid with constant properties in laminar flow along a flat plate, treated
with the integral solution. The local (trailing-edge) Nusselt number
`Nusselt_s = 0.52·Re^0.5·Pr^(1/3)` gives the local wall heat flux
`q``_dot`, and the average coefficient `h_bar = 1.04·k·Re^0.5·Pr^(1/3)/L`
gives the total heat rate `q_dot` over the plate (length L, width W).

The **native file** `laminar_plate_average.eescode` is valid EES but cannot be
read by CoolSolve, which refuses the backticks in the name `q``_dot`
(`CS-GAP-NAME-PRIME`). The **runnable variant**
`laminar_plate_average_coolsolve.eescode` renames the local flux to `q_flux`
and changes nothing else; it is verified against the EES stored solution.

| | |
|---|---|
| **Category** | Heat transfer › External convection |
| **Fluids** | – (constant-property inputs, no fluid call) |
| **Size** | 18 equations (largest block: 1, all explicit) |
| **Source** | EES example library of F-Chart Software — plain-text mirror [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_7.5.ees) (MIT); inventory row `EEX-281` |
| **Authors** | G. F. Nellis, S. A. Klein — the examples are © F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file **blocked** by `CS-GAP-NAME-PRIME`; the runnable variant is **verified** against the EES stored solution (see *Verification*) |

## Problem statement

A flat plate of length L = 0.14 m and width W = 0.1 m is covered by a fluid
with ρ = 600 kg/m³, c = 3850 J/kg-K, μ = 0.001 Pa-s and k = 0.2 W/m-K flowing
at u_infinity = 2.3 m/s. The plate is at T_s = 100 °C, the free stream at
T_infinity = 20 °C. The flow is laminar (Re_s = 193 200 at the trailing edge).
For the integral solution of the laminar boundary layer, compute the local
heat flux at the trailing edge, the average heat-transfer coefficient and the
total rate of heat transfer from the plate.

**Niche.** The library already holds two neighbouring examples of the same
chapter, which are *not* this model: `CSL-0435` *flat_plate_boundary_layer*
(Example 7.3, the integral solution for the boundary-layer thickness with an
imposed heat flux) and `CSL-0423` *local_shear_nusselt* (Example 7.4, the
Reynolds–Colburn analogy between measured shear stress and local Nusselt
number). This model is the correlation result itself — local and average
Nusselt numbers turned into a heat flux and a total heat rate; `CSL-0101`
*external_forced_convection_over_a_flat_plate* is the related function
library. `related` is left empty (no direct coupling).

## Model

The nine inputs are the properties and geometry above; the equations are all
explicit:

| Equation | Meaning |
|---|---|
| `Re_s=rho*L*u_infinity/mu` | Reynolds number at the trailing edge |
| `nu=mu/rho`, `alpha=k/(rho*c)`, `Pr=nu/alpha` | kinematic viscosity [m^2/s], thermal diffusivity [m^2/s], Prandtl number |
| `Nusselt_s=0.52*Re_s^0.5*Pr^(1/3)` | local Nusselt number at the trailing edge |
| `h=Nusselt_s*k/L` | local heat-transfer coefficient at the trailing edge [W/m^2-K] |
| `q``_dot=h*(T_s-T_infinity)` | local heat flux at the trailing edge [W/m^2] (`q_flux` in the variant) |
| `h_bar=1.04*k*Re_s^0.5*Pr^(1/3)/L` | average heat-transfer coefficient [W/m^2-K] (twice the local one) |
| `q_dot=h_bar*W*L*(T_s-T_infinity)` | total rate of heat transfer of the plate [W] |

The temperatures are entered in °C and only their **difference**
T_s − T_infinity = 80 K enters the equations, so a °C transcription is exact.

## How to run

The native file cannot be parsed by CoolSolve (backticks in `q``_dot`,
`CS-GAP-NAME-PRIME`). Run the **variant** instead:

```bash
coolsolve ./laminar_plate_average_coolsolve.eescode
```

No guess file is needed (all equations are explicit; the solver reports
`System square: Yes`, 18 blocks of 1, SUCCESS in 0 iterations). The variant is
regression-tested as `CSL-0436:coolsolve` against the committed `.sol`
baseline.

## Results

Run of `laminar_plate_average_coolsolve.eescode` (CoolSolve 0.5.0):

| Quantity | Value | Unit |
|---|---:|---|
| Re_s | 193 200 | – |
| Pr | 19.25 | – |
| Nusselt_s | 612.5626 | – |
| h | 875.0894 | W/m^2-K |
| q_flux (`q``_dot` in the original) | 70 007.155 | W/m^2 |
| h_bar | 1750.1789 | W/m^2-K |
| q_dot | 1960.2003 | W |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric plot,
     e.g. q_dot vs u_infinity from the CoolSolve GUI *Parametric* tab,
     figures/laminar_plate_average_qdot.png -->

## Verification

The verification concerns the **variant** (the native file does not parse in
CoolSolve).

1. **Against the EES stored solution** of the binary `Example 7.5.EES`
   extracted from `example_7.5.eez` (17 variables decoded by
   `tools/ees_extract.py`), with `compare_solution.py --ees-units`:

   ```
   17 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1
   ```

   The largest relative difference over the 17 common variables is **2.07e-10**
   (on `q_dot`: EES 1960.200343 W, CoolSolve 1960.200343405 W) — the equations
   are explicit, so exact agreement is expected.

   The one CoolSolve-only variable is `q_flux`: the extractor skips the
   backticked name `q``_dot`, so the EES record for the local flux does not
   exist in the reference. **It was matched to the local flux by the
   surface-temperature difference**: the original equation
   `q``_dot=h*(T_s-T_infinity)` with the stored h = 875.089439 W/m^2-K and
   ΔT = T_s − T_infinity = 80 °C = 80 K gives 875.089439 × 80 =
   70007.15512 W/m^2, which is CoolSolve's `q_flux` = 7.000715512161e+04
   exactly.

2. **Hand recomputation of the explicit equations**: Re_s = 600·0.14·2.3/0.001
   = 193 200, Nusselt_s = 0.52·√193200·19.25^(1/3) = 612.56260731,
   q_dot = 1750.178878·0.1·0.14·80 = 1960.200343 W, h_bar = 2·h exactly
   (the 1.04 coefficient doubles the 0.52 one at the same Re and Pr).

## Source and attribution

Example 7.5 of **Nellis, G. F. and Klein, S. A., *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021**, published as an EES example
by F-Chart Software (© F-Chart Software; the licence stamp of the binary file
names S. A. Klein). The plain-text mirror is published under the MIT licence by
the EES-Community project:
<https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_7.5.ees>.
The binary original distributed with the book is the `.eez` (zip) of the same
repository (`ees-examples-raw/Case_Study/example_7.5.eez`); it holds the stored
solution used as verification reference. Published under the MIT licence of the
library.

## Conversion log

- **2026-11-26 — import**: `tools/ees_extract.py` on the `.EES` file extracted
  from the `.eez` zip (inner file `D:\EES_stuff\Examples\Heat Transfer (2021)\Chapter 7\Example 7.5.EES`),
  EES X11.917, plain-text equations window, 27 lines, 17 stored variables
  (the backticked `q``_dot` has no Variable-Information record: the extractor
  skips the name), no lookup or parametric table. Tags removed:
  `{$ID$ #0002: For developmental use by S.A. Klein, F-Chart Software Klein}`,
  `{$PX$144}`, `{$ST$ON}`.
- **2026-11-26 — units**: the file declares `$UnitSystem SI MASS RAD PA K J`,
  but the two temperatures are entered with explicit `[C]` annotations
  (T_s = 100 °C, T_infinity = 20 °C) and only their **difference** (80 K)
  enters the equations; every other number is already SI. The transcription in
  CoolSolve's °C system is therefore exact — no 273.15 offset, no `CONVERT`
  call; the `$UnitSystem` and `$TabStops` directives were deleted (the RAD
  setting concerns no trigonometric call).
- **2026-11-26 — native file blocked** (`CS-GAP-NAME-PRIME`, already
  registered): CoolSolve refuses the backtick in the variable name
  `q``_dot`, while EES accepts it. The name is kept in the native file
  `laminar_plate_average.eescode` (valid EES); the runnable variant
  `laminar_plate_average_coolsolve.eescode` renames the local flux to
  `q_flux` and changes nothing else. `q_dot` keeps its name and remains the
  **total** heat rate — hence the different choice from the variant of
  `CSL-0435`, whose free name `q_dot` could absorb the local flux, which is
  not possible here. The variant is valid EES (no CoolSolve-only syntax).
- **2026-11-26 — comments**: the source comments are English and were kept;
  SI units were added to each trailing comment.
- **Level**: 0 (equations 18 < 50 → 0; largest block 1 ≤ 5 → 0; no function
  and no array → 0; no multi-zone → 0; no calibration/off-design → 0; no
  curated guesses → 0) → **level 1**.

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME` (registered): CoolSolve refuses a backtick (or a prime)
  in a variable name, while EES accepts it. The native file stops at
  `Line 38: Invalid variable name 'q``_dot': the character '`' is not allowed
  in a name`. The runnable variant renames the local flux to `q_flux`; no new
  register row was needed (the gap was already registered with reproducers).
- The model uses constant properties given as inputs (as in the original);
  no property call, no fluid.
- The local coefficient applies at the trailing edge; the average value
  h_bar = 2·h is the length-averaged value of the laminar integral solution,
  valid for Re_s below the transition value (as in the original).

## Related models

- `CSL-0435` *flat_plate_boundary_layer*: Example 7.3 of the same book — the
  integral solution for the boundary-layer thickness with an imposed heat
  flux; not this correlation result (its blocked native file carries the same
  `q``_dot` name, renamed `q_dot` in its variant).
- `CSL-0423` *local_shear_nusselt*: Example 7.4 of the same book — the
  Reynolds–Colburn analogy from a measured wall shear stress; a different
  route to a local Nusselt number.
- `CSL-0101` *external_forced_convection_over_a_flat_plate*: function library
  of flat-plate forced-convection correlations (closest library model noted at
  triage).

None of them is linked in `model.json` `related` (no direct coupling); this
model is the standalone Example 7.5.
