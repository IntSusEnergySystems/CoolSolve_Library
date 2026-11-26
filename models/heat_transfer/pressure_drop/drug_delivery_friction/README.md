# Developing-flow friction pressure drop of a drug-delivery micro-tube

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0422`

Example 9.5 of Nellis & Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021): a drug-delivery micro-tube
(D = 500 micron, L = 2.5 cm) carries a volumetric flow of 24 cm^3/min of a
fluid with constant properties (rho = 1030 kg/m^3, mu = 0.004 Pa-s). The flow
is laminar (Re = 262) and the hydraulic entry length (8.3 mm, one third of the
tube) is not negligible, so the average friction factor is corrected by an
entrance-region ratio before the pressure drop is computed.

| | |
|---|---|
| **Category** | Heat transfer › Pressure drop |
| **Fluids** | none (constant properties, no property call) |
| **Size** | 14 equations (largest block: 1) |
| **Source** | EES example of F-Chart Software, `Case_Study/example_9.5.ees` |
| **Authors** | G.F. Nellis, S.A. Klein (textbook); EES file: F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement

As stated in the original: a drug-delivery system pumps a volumetric flow rate
of 24 cm^3/min through a tube of diameter 500 micron and length 2.5 cm
(rho = 1030 kg/m^3, mu = 0.004 Pa-s). Determine the pressure drop, accounting
for the developing boundary layer.

## Niche

The nearest library models are CSL-0018 (turbulent pipe friction from the
implicit Colebrook-White equation on a real fluid) and CSL-0421 (laminar
hydrodynamic entry length only, no friction factor and no pressure drop).
This model is a different closure: the *laminar developing-flow friction
correction* — the fully-developed 64/Re factor multiplied by an
entrance-region ratio fratio(Ld) — applied to the pressure drop of a
micro-tube. No other library model carries this correction.

## Model

Inputs: `D` diameter [m], `L` length [m], `V_dot` volumetric flow rate
[m^3/s], `mu` viscosity [Pa-s], `rho` density [kg/m^3]. Outputs: `A_c`
cross-sectional area [m^2], `u_m` mean velocity [m/s], `Re` Reynolds number,
`x_fd_h_lam` hydraulic entry length [m], `f_fd` fully-developed friction
factor, `Ld` dimensionless tube length, `fratio` ratio of average to
fully-developed friction factor, `fbar` average friction factor, `DELTAp`
pressure drop [Pa].

- Geometry and flow, as in the original: `A_c = pi*D^2/4`, `u_m = V_dot/A_c`,
  `Re = u_m*D*rho/mu`, `x_fd_h_lam = 0.063*Re*D`.
- Friction, as in the original: `f_fd = 64/Re`, `Ld = L/(Re*D)`, the
  entrance-region correction
  `fratio = 0.215*Ld^(-0.5) + (0.01953125*Ld^(-1) + 1 - 0.215*Ld^(-0.5))/(1 + 0.00021*Ld^(-2))`,
  `fbar = f_fd*fratio`, `DELTAp = fbar*(L/D)*rho*u_m^2/2`.

## How to run

```bash
coolsolve ./drug_delivery_friction.eescode
```

Explicit equations, no guesses needed (0 iterations), no `.initials`.

## Results

| Variable | Value | Unit |
|---|---:|---|
| `u_m` | 2.037183 | m/s |
| `Re` | 262.287 | — |
| `x_fd_h_lam` | 0.00826205 | m |
| `f_fd` | 0.244007 | — |
| `Ld` | 0.190631 | — |
| `fratio` | 1.098951 | — |
| `fbar` | 0.268152 | — |
| `DELTAp` | 28656.19 | Pa |

The entry length is ≈ 16.5 diameters (one third of the tube), so the
correction raises the average friction factor by ≈ 10 % (fratio = 1.099 > 1)
and the pressure drop is ≈ 0.287 bar. A hand recomputation of the whole chain
(one-liner, same inputs) reproduces every CoolSolve value.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7) -->

## Verification

Reference: the solution stored in the EES file of the `.eez` companion of the
example (from fchartsoftware.com, chapter 9; the zip was unpacked and the
inner `.EES` extracted with `tools/ees_extract.py`). `compare_solution.py
--ees-units` (all stored units already SI, nothing to convert):

> 14 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1

with `--all`, the maximum relative difference is **2.52e-10** (`A_c`; all
other common variables at 5.9e-11 or less). The only-in-CoolSolve record is
the built-in constant `pi`. The binary unit system (`SI MASS RAD PA K J`) has
no effect here: the model contains no temperature and no trigonometric
function, so only the `$UnitSystem`/`$TabStops` directives were removed.

## Source and attribution

Example 9.5 of G.F. Nellis and S.A. Klein, *Introduction to Engineering Heat
Transfer*, Cambridge University Press, 2021. EES example file distributed by
F-Chart Software
(https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%209/example%209.5.eez).
Credit: (c) F-Chart Software. The binary `.eez` companion holds the stored
solution used as verification reference.

## Conversion log

- **2026-11-26 — import** (task card C-519, inventory row EEX-326):
  `ees_extract.py` on the `.EES` file extracted from `example_9.5.eez` (a zip
  containing `Example 9.5.EES`, EES 11.919). Unit system of the binary
  `SI MASS RAD PA K J`: no numeric conversion needed (no temperature, no
  trigonometry); the `$UnitSystem` and `$TabStops` directives were removed.
  The original call `Convert(micron, m)` — a unit name unknown to CoolSolve —
  was written `D = 500*Convert(um, m)` (Convert(um, m) = 1e-6, same value:
  D = 5e-4 m); the `Convert(cm, m)` and `Convert(cm^3/min, m^3/s)` calls were
  **kept** (both evaluate in CoolSolve). The comment under the `fratio`
  equation was moved onto the equation line as a trailing comment; the typo
  "firction" of the original comment was corrected. Comments kept (English in
  the original); no equation changed.
- **Level**: equations 14 (< 50 → 0), largest block 1 (≤ 5 → 0), no
  functions/arrays (→ 0), no multi-zone (→ 0), no calibration/off-design (→ 0),
  explicit numerics (→ 0); score 0 → **level 1**.

## Limitations and CoolSolve gaps

- Constant fluid properties, the 64/Re fully-developed factor and the
  entrance-region correction of the textbook, as in the original: laminar
  straight circular pipe, single operating point.
- No CoolSolve gap blocks this model (`missing_features` empty).

## Related models

None (`related` empty). Nearest neighbours, both different closures: CSL-0018
(turbulent Colebrook-White friction factor on a real fluid) and CSL-0421
(laminar hydrodynamic entry length, no friction correction and no pressure
drop).
