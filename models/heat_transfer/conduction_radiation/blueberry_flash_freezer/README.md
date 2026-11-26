# Temperature of a blueberry in a flash freezer

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0440`

A blueberry (D = 1 cm) is dropped into a flash freezer whose air temperature ramps
down exponentially from 20 °C towards −80 °C (time constant `tau_ff` = 3 min). The
model computes the closed-form response of the lumped-capacitance berry temperature
to this ramp, evaluated at the time `time` (default 0 s, where both the air and the
berry are still at 20 °C), together with the lumped time constant and the Biot
number that justifies the lumped treatment.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid property data) |
| **Size** | 19 equations (largest block: 1) |
| **Source** | Nellis & Klein, *Introduction to Engineering Heat Transfer* (Cambridge University Press, 2021), Example 5.2 — F-Chart Software EES example |
| **Authors** | G. F. Nellis, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` in `model.json`) |

## Problem statement

Example 5.2 of Nellis & Klein (2021): a blueberry of diameter D = 1 cm, initially at
T_ini = 20 °C, is placed in a flash freezer. The freezer air temperature decreases
exponentially from T_ini by DT = 100 °C with the activation time constant
tau_ff = 3 min. The lumped-capacitance response of the berry to this ramped ambient
is evaluated at a given time, and the Biot number built on the conduction length
Vol/A_s is computed as a check of the lumped treatment.

## Model

Lumped capacitance (one uniform berry temperature) with an exponentially ramped air
temperature `T_infinity = T_ini - DT*(1-Exp(-time/tau_ff))`; the closed-form solution
of the cooling ODE for this ramp is evaluated in the equation for `T`. As in the
original, the geometry is a sphere (`Vol`, `A_s`), the conduction length is
`L_cond = Vol/A_s`, and the Biot number compares the conduction resistance on that
length with the surface convection resistance.

| Variable | Meaning | Unit |
|---|---|---|
| `D`, `k`, `c`, `rho`, `h_bar` | berry diameter, conductivity, specific heat, density, heat-transfer coefficient | m, W/m-K, J/kg-K, kg/m^3, W/m^2-K |
| `T_ini`, `DT` | initial air/berry temperature, temperature drop of the ramp | °C |
| `tau_ff`, `tau_lumped` | freezer ramp time constant, berry lumped time constant | s |
| `time` | evaluation time (default 0 s; a parametric sweep of `time` reproduces the trajectory) | s |
| `T`, `T_infinity` | berry and air temperature at `time` | °C |
| `Bi` | Biot number (dimensionless) | – |

## How to run

```bash
coolsolve ./blueberry_flash_freezer.eescode
```

No `.initials` and no `coolsolve.conf` are needed: all equations are explicit
(0 iterations). The original `$ifnot ParametricTable` / `$elseif` branch is kept:
without a parametric table the model evaluates one time instant (`time = 0`); a
parametric sweep of `time` (EES plot window) reproduces the trajectory. There is no
variant.

## Results (default run, time = 0 s)

| Variable | Value |
|---|---:|
| `T` (berry) | 20 °C |
| `T_infinity` (air) | 20 °C |
| `tau_lumped` | 194.44 s |
| `tau_ff` | 180 s |
| `Bi` | 0.0952 |

At `time = 0` the exponentials are 1 and the closed form gives `T = T_infinity =
T_ini = 20 °C`. `Bi = 0.0952 < 0.1`, so the lumped treatment is valid. For
reference, the run at `time = 600 s` (the last run stored by EES) gives
`T = −62.94 °C` and `T_infinity = −76.43 °C`.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![Berry and air temperature vs time](figures/blueberry_flash_freezer_time.png)  + one-line caption -->

## Verification

The `.eez` companion of the source file (zip) contains the binary `Example 5-2.EES`
with the solution of the last EES run: a parametric run at `time = 600 s` (the stored
`time = 600` is stale with respect to the in-file default `time = 0`, as the
extraction report warns). The model was therefore compared at `time = 600 s` with
`compare_solution.py --ees-units`:

```
19 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1
```

largest relative difference 2.28e-10 on `tau_lumped` (the EES records store 10
digits); the only variable without an EES record is the built-in constant `pi`. At
the shipped default `time = 0` the analytic limit `T = T_infinity = T_ini = 20 °C`
holds (checked in the `.sol` baseline).

## Niche

The library already has the constant-ambient lumped cooling model CSL-0343 (the ODE
solved numerically by `difeqn`) and the thermometer bead CSL-0438 (Biot number and
time constant only, no response). This model adds the *closed-form* response of a
lumped body to an **exponentially ramped** ambient — an analytic solution with no
integration — and is its own exercise. `related` stays empty (no equation-level
overlap; the models are mentioned here for orientation only).

## Source and attribution

Authors: G. F. Nellis and S. A. Klein, *Introduction to Engineering Heat Transfer*
(Cambridge University Press, 2021), Example 5.2; EES example © F-Chart Software.
Source: plain-text mirror `Case_Study/example_5.2.ees` published under MIT by
EES-Community/ees-examples (commit 5c703d0); the original distribution file is the
`.eez` of <https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%205/example%205.2.eez>
(cited in the file's first comment), which stores the binary `.EES` and its solution
used as the verification reference.

## Conversion log

- **2026-11-26 — import**: `ees_extract.py` on `Example 5-2.EES` extracted from the
  `.eez` companion (EES X11.917, 19 variables, no tables); comments kept (English),
  units added to the trailing comments; `{!Press F3 to solve}` not copied; the
  `$UnitSystem` and `$TabStops` directives were deleted (the unit system is already
  SI-°C-Pa-J, so **no value was converted**; the RAD trigonometric setting of the
  file is unused — the model calls no trigonometric function); `Convert(cm,m)`,
  `Convert(min,s)`, `pi`, and the two spellings `Exp`/`exp` of the exponential are
  kept as written; the `$ifnot ParametricTable` / `$elseif` / `$ShowWindow Plot`
  branch is kept. The EES stored solution belongs to a parametric run at
  `time = 600 s`; the in-file default `time = 0 [s]` is kept unchanged (the model
  was verified at 600 s instead, see Verification). The stored `time = 600` value
  was **not** put into equations (no `.initials` is needed).
- **Level**: equations 19 (< 50) → 0; largest block 1 (≤ 5) → 0; no
  functions/arrays → 0; no multi-zone → 0; closed-form transient, no integration →
  0; no curated guesses → 0. Score 0 → **level 1**.

## Limitations and CoolSolve gaps

Physical limitations: lumped capacitance (constant properties, uniform berry
temperature), no moisture transfer or freezing plateau (the berry temperature stays
above the freezing point in the computed range). No CoolSolve gap blocks the model
(`missing_features` empty): `$ifnot ParametricTable` / `$elseif` / `$ShowWindow`
are supported.

## Related models

None listed (`related` empty). For orientation: CSL-0343 (constant-ambient lumped
cooling, ODE solved numerically), CSL-0438 (thermometer bead: Biot number and time
constant only), CSL-0349 (1-D circular fin transient) — different systems or closures.
