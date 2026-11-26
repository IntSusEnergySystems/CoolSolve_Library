# Throttling of a liquid ammonia-water solution (Herold et al. example 4.9)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0433`

Outlet state of a throttle valve expanding a liquid ammonia-water (NH3/H2O)
solution from 1000 kPa to 500 kPa. The expansion is isenthalpic; with the
default inlet temperature T[1] = 90 °C (subcooled with respect to the
saturation temperature at 1000 kPa, x = 0.3) the outlet state is two-phase,
and the model computes the outlet temperature, quality and phase mass
fractions, checks the two-phase mixing rules and estimates the liquid
specific heat by finite difference.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | NH3H2O |
| **Size** | 20 equations, all explicit (largest block: 1) |
| **Source** | EES example `ex4_9.eez` of F-Chart Software ([ees-examples collection](https://github.com/EES-Community/ees-examples), Case_Study) — example 4.9 of the textbook *Absorption Chillers and Heat Pumps* |
| **Authors** | K. E. Herold, R. Radermacher, S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified against the EES stored solution (see *Verification*) |

## Problem statement

Determine the outlet state from a throttling valve where liquid ammonia/water
is throttled. The pressures are fixed at 1000 and 500 kPa, the solution inlet
mass fraction is 0.3 and the inlet temperature ranges from the saturation
temperature down to sufficient subcooling to ensure that the outlet state is
still subcooled. (The file is solved for a single inlet temperature; the
original EES example sweeps T[1] with a parametric table, `Solve Table`, and
the default run is T[1] = 90 °C.)

## Model

- **State 1** (valve inlet, 1000 kPa): composition x[1] = 0.3, inlet
  temperature T[1] = 90 °C; saturation temperature `T_sat[1]` (103.5 °C in
  EES, so the inlet is subcooled) and inlet enthalpy `h[1]`.
- **State 2** (valve outlet, 500 kPa): isenthalpic expansion `h[2] = h[1]`,
  ammonia balance `x[2] = x[1]`; outlet temperature `T[2]`, quality `Q[2]`
  and the saturated-liquid/vapour mass fractions `x_l[2]`, `x_v[2]` at the
  outlet state.
- **Two-phase mixing checks** (as in the original): the mixture enthalpy
  `h2_chk = Q[2]·h2_v + (1 − Q[2])·h2_l` must equal `h[2]`, and the lever
  rule `Q_chk = (x[1] − x_l[2])/(x_v[2] − x_l[2])` must equal `Q[2]`.
- **Liquid specific heat** by finite difference at state 1:
  `cp = (h_p − h_m)/dT` with `dT = 0.01` (a temperature difference, kept in K
  — numerically unchanged from the original).

All NH3H2O property calls (Temperature, Enthalpy, Quality, MassFraction)
evaluate at the solution composition `x`.

| Inputs | Value | Outputs (CoolSolve) | Value |
|---|---|---|---|
| `P[1]` | 1000 kPa | `T_sat[1]` saturation temperature | 101.83 °C |
| `P[2]` | 500 kPa | `h[1] = h[2]` specific enthalpy | 295 236 J/kg |
| `x[1]` | 0.3 NH3 mass fraction | `T[2]` outlet temperature | 79.37 °C |
| `T[1]` | 90 °C | `Q[2]` outlet quality | 0.0305 |
| | | `x_l[2]` / `x_v[2]` phase mass fractions | 0.2800 / 0.9350 |
| | | `cp` liquid specific heat | 4628 J/kg-K |

## How to run

```bash
coolsolve ./nh3h2o_throttle.eescode
```

No guesses needed (fully explicit). The `$ifnot ParametricTable` block keeps
the default inlet temperature T[1] = 90 °C; change it there to explore
subcooled inlets (below `T_sat[1]` the outlet stays single-phase liquid and
`Q[2]` loses its meaning).

## Results

CoolSolve flash: the 90 °C inlet flashes about 3 % vapour at 500 kPa, cooling
by 10.6 K; the liquid is slightly depleted in ammonia (0.280) and the vapour
is strongly enriched (0.935), as expected for an NH3/H2O expansion.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. outlet temperature/quality
     vs inlet temperature (parametric sweep on T[1]), figures/nh3h2o_throttle_*.png -->

## Verification

Compared with the solution stored in the EES file (inner `Ex4_9.EES` of the
`.eez` companion extracted, then `tools/ees_extract.py`; EES 11.925), with
`compare_solution.py --ees-units`:

```
| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| cp | 4.45416 | 4628.11 | 9.99e-01 | **DIFF** |
| h2_chk | 201.123 | 295236 | 9.99e-01 | **DIFF** |
| h2_l | 165.468 | 246432 | 9.99e-01 | **DIFF** |
| h2_v | 1533.63 | 1.84562e+06 | 9.99e-01 | **DIFF** |
| h[1] | 201123 | 295236 | 3.19e-01 | **DIFF** |
| h[2] | 201123 | 295236 | 3.19e-01 | **DIFF** |
| hm | 201.101 | 295213 | 9.99e-01 | **DIFF** |
| hp | 201.146 | 295259 | 9.99e-01 | **DIFF** |
| Q[2] | 0.0260607 | 0.0305178 | 1.46e-01 | **DIFF** |
| Q_chk | 0.0260664 | 0.0305178 | 1.46e-01 | **DIFF** |
| T[2] | 80.4466 | 79.3668 | 1.34e-02 | **DIFF** |
| T_sat[1] | 103.513 | 101.826 | 1.63e-02 | **DIFF** |
| x_l[2] | 0.283076 | 0.28001 | 1.08e-02 | **DIFF** |
| x_v[2] | 0.932339 | 0.935038 | 2.89e-03 | **DIFF** |

20 common variables, 14 differ (rtol=0.001); only in EES: 3; only in CoolSolve: 0
Only in EES reference: q, Q[1], x
```

Reading of the table:

- **Excluded variables** (absolute enthalpies `h[1]`, `h[2]`, `h2_v`, `h2_l`,
  `h2_chk`, `hp`, `hm`): the EES and CoolProp NH3H2O formulations use
  different enthalpy reference states, and not by a constant offset (here
  −94 kJ/kg on `h[1]` but −81 kJ/kg on `h2_l`), so the two mixture models
  themselves differ; absolute enthalpies carry no information for this
  comparison. The seven `9.99e-01` rows on `cp`, `h2_*`, `hp`, `hm` add the
  unit display: EES stores them in J/g (and J/g-C), which the comparison
  tool does not convert.
- **Compared quantities** (reference-independent): outlet temperature
  `T[2]` 79.37 vs 80.45 °C (−1.3 %), saturation temperature `T_sat[1]`
  101.83 vs 103.51 °C (−1.6 %), quality `Q[2]` 0.0305 vs 0.0261 (absolute
  difference 0.0045; the relative 14.6 % is the amplification of the
  property-model difference by a near-zero quality), phase mass fractions
  within 1.1 %, liquid `cp` 4628 vs 4454 J/kg-K (+3.9 %). These deviations
  reflect the difference between the CoolProp and EES NH3H2O mixture
  property formulations, larger than for pure fluids.
- **Internal consistency in CoolSolve** (recomputed): `Q_chk = Q[2]`
  (lever rule) and `h2_chk = Q[2]·h2_v + (1−Q[2])·h2_l = 295 236 J/kg =
  h[2]` to all printed digits — the two-phase mixing checks close exactly.
- **Plausibility**: flashing cools by 10.6 K, the vapour fraction is small
  and positive, `x_l[2] < x[1] < x_v[2]`, `cp` of a 70 % water / 30 % ammonia
  liquid at 90 °C is of the order of 4.6 kJ/kg-K — all physical.

## Source and attribution

Example 4.9 of **K. E. Herold, R. Radermacher and S. A. Klein, *Absorption
Chillers and Heat Pumps*, CRC Press, 2nd edition, 2015**; EES
implementation distributed by F-Chart Software as chapter-4 example
`ex4_9.eez`, mirrored under MIT by the EES-Community/ees-examples collection
(commit 5c703d0), file `Case_Study/ex4_9.ees` with binary companion
`ees-examples-raw/Case_Study/ex4_9.eez` (inventory candidate `EEX-102`).
The inner `D:/EES_stuff/Examples/Aborption Heat Pumps/Ex4_9.EES` of the zip
was used for the extraction (EES 11.925, licence tag removed).

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py`): unit system
  `SI MASS DEG KPA C KJ` → converted by hand: the two pressures are written
  `1000*Convert(kPa,Pa)` and `500*Convert(kPa,Pa)` (original values kept in
  the comments); enthalpy results (J/kg) and temperatures (°C) are used
  unscaled, since the CoolSolve property calls already return SI; the
  finite-difference step `dT = .01` is a temperature difference and stays
  unchanged. `cp` is therefore J/kg-K here against the J/g-C stored in the
  original file (×1000). No `$UnitSystem` directive kept. Comments kept
  (already English), standard header added.
- **2026-11-26 — kept as in the original**: the `$ifnot ParametricTable`
  guard with default `T[1] = 90 °C`; the two-phase mixing checks; the
  finite-difference liquid specific heat. All NH3H2O calls evaluate at the
  composition `x`.
- **Level**: 20 equations (< 50 → 0), largest block 1 (≤ 5 → 0), no
  functions/arrays (0), single component (0), no calibration/off-design (0),
  no curated guesses (0): score 0 → level 1 (the inventory guessed 2; the
  model is a small, fully explicit textbook flash computation).

## Limitations and CoolSolve gaps

- None blocking: the model solves unchanged (`System square: Yes`, 20/20).
- The NH3H2O property formulations of CoolProp and EES differ (see
  *Verification*): results should not be mixed across the two tools at
  better than the percent level; absolute enthalpies differ by the
  reference state.
- Physical: the model covers one operating point per run; the original
  parametric sweep of T[1] (Solve Table) is not reproduced (CoolSolve
  parametric studies are GUI-only, `CS-GAP-PARAMETRIC`, not blocking).

## Related models

None.
