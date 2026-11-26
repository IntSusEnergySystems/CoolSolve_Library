# Flat-plate boundary layer (integral solution)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0435`

Air flows over a flat plate with an imposed uniform wall heat flux. The
integral solution of the laminar boundary layer gives the velocity and thermal
boundary-layer thicknesses at the trailing edge, the wall shear stress, the
heat-transfer coefficient and the surface temperature. All properties are
given constants; no property function is called. This is the integral
boundary-layer thickness result, not the local Reynolds-Colburn analogy of
`CSL-0423` and not the Blasius similarity solution of `CSL-0336`.

| | |
|---|---|
| **Category** | Heat transfer › External convection |
| **Fluids** | none (given constant properties) |
| **Size** | 15 equations, all explicit (largest block: 1) |
| **Source** | EES-Community/ees-examples (F-Chart Software), `Case_Study/example_7.3.ees` |
| **Authors** | G. F. Nellis, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — blocked by `CS-GAP-NAME-PRIME` (runnable variant verified, see *Verification*) |

## Problem statement

Example 7.3 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021): air at u∞ = 5 m/s and T∞ = 20 °C flows over
a flat plate of length L = 0.25 m; a uniform heat flux q″ = 500 W/m² is
imposed. The air properties are ρ = 1.177 kg/m³, μ = 18.54e-6 Pa·s,
k = 0.02638 W/m-K, α = 22.27e-6 m²/s. Determine the velocity and thermal
boundary-layer thicknesses at the trailing edge, the shear stress, the
heat-transfer coefficient and the surface temperature.

## Model

- Reynolds number `Re = L·ρ·u∞/μ` and kinematic viscosity `ν = μ/ρ`;
- velocity boundary-layer thickness at the trailing edge from the integral
  solution: `delta_m = 2·sqrt(ν·L/u∞)`;
- wall shear stress at the trailing edge: `tau_s = μ·u∞/delta_m`;
- thermal boundary-layer thickness: `delta_t = 2·sqrt(α·L/u∞)`;
- heat-transfer coefficient `h = k/delta_t`;
- surface temperature `T_s = T_infinity + q``_dot/h` (q″/h is a temperature
  difference, so no 273.15 is added).

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `L` plate length | 0.25 m | `Re` Reynolds number | 79 355 |
| `u_infinity` free-stream velocity | 5 m/s | `nu` kinematic viscosity | 1.5752e-5 m²/s |
| `T_infinity` free-stream temperature | 20 °C | `delta_m` velocity BL thickness | 1.77493e-3 m |
| `q``_dot` imposed wall heat flux | 500 W/m² | `tau_s` shear stress | 0.05223 Pa |
| `rho` density | 1.177 kg/m³ | `delta_t` thermal BL thickness | 2.11045e-3 m |
| `mu` viscosity | 18.54e-6 Pa-s | `h` heat-transfer coefficient | 12.4997 W/m²-K |
| `k` conductivity | 0.02638 W/m-K | `T_s` surface temperature | 60.001 °C |
| `alpha` thermal diffusivity | 22.27e-6 m²/s | | |

## How to run

The native file `flat_plate_boundary_layer.eescode` does not parse in
CoolSolve: the backtick of `q``_dot` is refused (`CS-GAP-NAME-PRIME`). Run the
variant, which renames it `q_dot` and changes nothing else:

```bash
coolsolve ./flat_plate_boundary_layer_coolsolve.eescode
```

All equations are explicit: no guesses (`.initials`) are needed and the solve
is immediate.

## Results

`delta_m` = 1.77493e-3 m, `delta_t` = 2.11045e-3 m, `tau_s` = 0.05223 Pa,
`h` = 12.4997 W/m²-K, `T_s` = 60.001 °C (see the inputs table above for the
full set). The thermal boundary layer is thicker than the velocity one
(Pr = ν/α = 0.707 < 1), as expected for air; the plate heats from 20 °C to
about 60 °C at the trailing edge.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric sweep plot,
     e.g. T_s vs q``_dot or delta_t vs L, figures/flat_plate_boundary_layer_<type>.png -->

## Verification

The **variant** was compared with the solution stored in `Example 7.3.EES`,
extracted from the `.eez` companion, using
`tools/compare_solution.py --ees-units`. The extractor does not decode the
Variable-Information record of `q``_dot` (backtick in the name, the limitation
already met on the Blasius import `CSL-0336`), so the raw run gives:

> 14 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1

The `q``_dot` ↔ `q_dot` match is by role: the imposed flux is the only missing
input, its value 500 W/m² is read in the equation text of the file, and it
enters only `T_s = T_infinity + q``_dot/h`, which agrees. Adding that value to
the comparison copy of the reference under the variant name `q_dot` gives:

> 15 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0

Largest relative difference 3.54e-10 on `h` (the stored EES values are the
same explicit algebra rounded to 10 digits).

## Source and attribution

Example 7.3 of **G. F. Nellis and S. A. Klein**, *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021, distributed as an EES
example by F-Chart Software. Source file: the plain-text mirror of
EES-Community/ees-examples (commit 5c703d0, MIT licence)
`https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_7.3.ees`,
whose first comment cites the original distribution
`https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%207/example%207.3.eez`
(candidate `EEX-273` of the library inventory). The `.eez` companion stores
the solution used as the verification reference.

## Conversion log

- **2026-11-26 — import**: `.eez` unzipped (it stores
  `Example 7.3.EES`, EES X11.917) and `ees_extract.py` run on it: 14 of the 15
  variables decoded, no table. Unit system of the original
  `SI K Pa J mass rad`: all inputs are already SI as written (`T_infinity = 20`
  is entered `[C]` in the original and stored in °C; `q``_dot/h` is a
  temperature difference), so the `$UnitSystem` line was dropped and no value
  was changed. The `{$NC$T_s=T_infinity+q``_dot/h}` line (EES no-calc display
  copy of the last equation) was not copied. Comments paraphrased in English,
  standard headers added; equations unchanged (7 solution equations + 8 given
  constants).
- **Variant** `flat_plate_boundary_layer_coolsolve.eescode`: the variable
  `q``_dot` is renamed `q_dot` (backtick in a variable name refused by
  CoolSolve, `CS-GAP-NAME-PRIME`); nothing else is changed.
- **Level**: 15 equations (< 50 → 0), largest block 1 (≤ 5 → 0), no
  function/array/multi-zone structure (0), no calibration/off-design (0), no
  numerical difficulty (0): score 0 → level 1.

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME` (registered): a backtick in a variable name
  (`q``_dot`) does not parse — *"Invalid variable name 'q``_dot': the
  character '`' is not allowed in a name"*, on both occurrences (value line
  and `T_s` equation). The native file is valid EES and stores a solution;
  the runnable variant renames the variable.
- Physical: the integral solution gives order-of-magnitude boundary-layer
  thicknesses (the constants 2·sqrt(...) under-estimate δ by about 20 %
  against the exact Blasius values, as discussed in the textbook); `h` and
  `T_s` follow from it.

## Related models

None listed (`related` = []): `CSL-0336` *blasius_flat_plate* solves the same
laminar flat-plate boundary layer by similarity integration (and is blocked by
the same gap for its prime-notation names), and `CSL-0423`
*local_shear_nusselt* is the local Reynolds-Colburn analogy from a measured
shear stress; this model is the integral-thickness result with an imposed
flux.
