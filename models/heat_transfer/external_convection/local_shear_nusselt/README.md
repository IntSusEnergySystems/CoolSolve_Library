# Local Nusselt number from a measured wall shear stress

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0423`

The Reynolds (Chilton-Colburn) analogy applied at a point of a flat-plate
boundary layer: a measured local wall shear stress gives the local friction
coefficient, and the local Nusselt number and heat-transfer coefficient follow
through `Pr^(1/3)`. All fluid properties are given constants; no property
function is called and no temperature appears. This is the analogy from a
measured shear stress, not the flat-plate correlation set of `CSL-0101`.

| | |
|---|---|
| **Category** | Heat transfer › External convection |
| **Fluids** | none (given constant properties) |
| **Size** | 14 equations, all explicit (largest block: 1) |
| **Source** | EES-Community/ees-examples (F-Chart Software), `Case_Study/example_7.4.ees` |
| **Authors** | G. F. Nellis, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified (see *Verification*) |

## Problem statement

Example 7.4 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021): a boundary layer develops over a surface;
at a distance x = 0.5 m from the leading edge the free-stream velocity is
u∞ = 7.2 m/s and the measured local shear stress is τ = 65 Pa. The fluid has
μ = 0.05 Pa·s, k = 0.62 W/m-K, ρ = 800 kg/m³ and c = 1200 J/kg-K. Determine
the local friction coefficient and the local heat-transfer coefficient.

## Model

- local Reynolds number `Re = ρ·u∞·x/μ`, kinematic viscosity `ν = μ/ρ`,
  thermal diffusivity `α = k/(ρ·c)`, `Pr = ν/α`;
- local friction coefficient from the measured shear stress:
  `C_f = 2·τ/(ρ·u∞²)`;
- Reynolds analogy with the Chilton-Colburn `Pr^(1/3)` correction:
  `Nusselt = Pr^(1/3)·C_f·Re/2`;
- local heat-transfer coefficient: `h = Nusselt·k/x`.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `mu` viscosity | 0.05 Pa-s | `Re` local Reynolds number | 57 600 |
| `k` conductivity | 0.62 W/m-K | `nu` kinematic viscosity | 6.25e-5 m²/s |
| `rho` density | 800 kg/m³ | `alpha` thermal diffusivity | 6.4583e-7 m²/s |
| `c` specific heat | 1200 J/kg-K | `Pr` Prandtl number | 96.77 |
| `u_infinity` free-stream velocity | 7.2 m/s | `C_f` local friction coefficient | 3.1346e-3 |
| `x` distance | 0.5 m | `Nusselt` local Nusselt number | 414.48 |
| `tau` local shear stress | 65 Pa | `h` local heat-transfer coefficient | 513.95 W/m²-K |

## How to run

Open `local_shear_nusselt.eescode` in the CoolSolve GUI and press *Solve*, or
from a terminal:

```bash
coolsolve ./local_shear_nusselt.eescode
```

All equations are explicit: no guesses (`.initials`) are needed and the solve
is immediate.

## Results

`C_f` = 3.1346e-3, `Nusselt` = 414.48, `h` = 513.95 W/m²-K (see the inputs
table above for the full set). The large Prandtl number (Pr = 96.8, typical of
an oil-like liquid) and the resulting Nu are consistent with the analogy:
`Nusselt = Pr^(1/3)·C_f·Re/2` grows as `Pr^(1/3)` ≈ 4.59 over the
`C_f·Re/2` = 90.27 of the momentum side.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric sweep plot,
     e.g. h vs x or vs tau, figures/local_shear_nusselt_<type>.png -->

## Verification

Compared with the solution stored in `Example 7.4.EES`, extracted from the
`.eez` companion, using `tools/compare_solution.py --ees-units`:

> 14 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0

Largest relative difference 8.7e-11 on `C_f`. Re = 57600, Pr = 96.774,
C_f = 0.0031346, Nusselt = 414.34, h = 513.78 W/m²-K.

## Source and attribution

Example 7.4 of **G. F. Nellis and S. A. Klein**, *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021, distributed as an EES
example by F-Chart Software. Source file: the plain-text mirror of
EES-Community/ees-examples (commit 5c703d0, MIT licence)
`https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_7.4.ees`,
whose first comment cites the original distribution
`https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%207/example%207.4.eez`
(candidate `EEX-276` of the library inventory). The `.eez` companion stores
the solution used as the verification reference.

## Conversion log

- **2026-11-26 — import**: `ees_extract.py` on `Example 7.4.EES` from the
  `.eez` companion. Unit system of the original `SI K Pa J mass rad`: all
  inputs are already SI as written and no temperature or trigonometric
  quantity appears, so the `$UnitSystem` line was dropped and no value was
  changed. Comments
  paraphrased in English, standard header added; equations unchanged (7
  analogy equations + 7 given constants). Input values and comments carry
  their SI units; no property function is called, as in the original.
- **Level**: 14 equations (< 50 → 0), largest block 1 (≤ 5 → 0), no
  function/array/multi-zone structure (0), no calibration/off-design (0), no
  numerical difficulty (0): score 0 → level 1.

## Limitations and CoolSolve gaps

None: the model is plain explicit algebra and runs as extracted. The analogy
itself is valid for Pr near 1 to moderate Pr with the `Pr^(1/3)` correction
and neglects the pressure-gradient and property-variation terms.

## Related models

- `CSL-0101` *external_forced_conv_plates*: the library flat-plate
  correlation set (average Nusselt numbers of an isothermal plate); this
  model instead derives the local coefficient from a measured shear stress
  through the Reynolds-Colburn analogy.
