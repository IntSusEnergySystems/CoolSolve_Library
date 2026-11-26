# Two-stage absorption cycle mass balances (example 10.1b)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0419`

Mass balances of the two-stage NH3-H2O absorption cycle of Herold, Radermacher
and Klein (example 10.1): overall mass and ammonia balances around the six
components (splitter, mixer, absorber 1, desorber 1, desorber 2, absorber 2)
written for 9 states. Mass flow rates and mass fractions only — no properties,
temperatures, pressures or heat rates. It is the mass-balance teaching subset
of the full two-stage cycle model `CSL-0352`.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | none (balance network of the NH3-H2O cycle; no property call) |
| **Size** | 20 equations (largest block: 4) |
| **Source** | EES example `ex10_1_mass.ees` (F-Chart Software), example 10.1b of *Absorption Chillers and Heat Pumps* |
| **Authors** | S. A. Klein (F-Chart Software); book: K. E. Herold, R. Radermacher, S. A. Klein (2015) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified against the stored EES solution |

## Problem statement

Example 10.1b of the book: write the mass balances of the two-stage cycle of
example 10.1 for its 18 variables (9 mass flow rates `m_dot[i]`, 9 mass
fractions `x[i]`), with `m_dot[1]`, `m_dot[4]` and 5 independent mass
fractions given, and check that the redundant balances of absorber 2 close
(their residuals are the unknowns `DELTA_m`, `DELTA_a`).

## Model

One overall and one ammonia balance per component (as in the original):
splitter (7 → 8 + 9, same composition on both branches), mixer (6 + 3 → 7),
absorber 1 (8 + 2 → 1), desorber 1 (1 → 2 + 3), desorber 2 (4 → 5 + 6), and
absorber 2 (9 + 5 → 4) whose balances are redundant and carry the residuals
`DELTA_m` and `DELTA_a`.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `m_dot[1]`, `m_dot[4]` | 1 kg/s | `m_dot[2]` | 0.83051 kg/s |
| `x[1]` | 0.5 | `m_dot[3]` = `m_dot[8]` | 0.16949 kg/s |
| `x[2]` | 0.4 | `m_dot[5]` | 0.88764 kg/s |
| `x[3]` | 0.99 | `m_dot[6]` = `m_dot[9]` | 0.11236 kg/s |
| `x[4]` | 0.2 | `m_dot[7]` | 0.28185 kg/s |
| `x[5]` | 0.1 | `x[6]` = `x[7]` = `x[8]` = `x[9]` | 0.99 |
| | | `DELTA_m`, `DELTA_a` | 0 (≈ 4e-16 kg/s) |

The redundant absorber-2 balances close exactly (`DELTA_m` = `DELTA_a` ≈ 0,
machine epsilon).

## How to run

```bash
coolsolve ./two_stage_mass_balances.eescode
```

No guesses needed (`.initials` not required).

## Results

See the table above; all values agree with the solution stored in the EES file
(§ Verification).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): no thermodynamic state exists in this
     balance-only model; a component/flow sketch of the two-stage cycle would fit,
     e.g. ![Two-stage cycle balance network](figures/two_stage_mass_balances_sketch.png) -->

## Verification

Compared with the EES stored solution of the binary `Ex10_1_mass.EES`
(extracted to `ees_variables.csv`), `compare_solution.py --ees-units`:

```
20 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0
```

Largest relative difference outside the residuals: 3.4e-10 (`m_dot[9]`);
`DELTA_m` is 0 in EES and −4.4e-16 in CoolSolve, `DELTA_a` 3.9e-15 vs
−4.4e-16 (both are convergence-noise zeros on 1 kg/s). Hand check (analytical,
in closed form): `m_dot[2]` = 0.49/0.59 = 0.830508, `m_dot[5]` = 0.79/0.89 =
0.887640, `m_dot[8]` = 0.1/0.59 = 0.169492, `m_dot[9]` = `m_dot[6]` = 0.1/0.89
= 0.112360, `m_dot[7]` = 0.281851 — all as solved; residuals exactly 0.

## Source and attribution

EES example file `ex10_1_mass.ees` of F-Chart Software, distributed by the
EES-Community/ees-examples repository
(`https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex10_1_mass.ees`,
inventory candidate `EEX-078`). It is example 10.1b of K. E. Herold,
R. Radermacher and S. A. Klein, *Absorption Chillers and Heat Pumps*, CRC
Press, 2nd edition, 2015. Credit: (c) F-Chart Software / S. A. Klein, MIT via
EES-Community/ees-examples.

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py`, CoolSolve repository): the
  binary `.EES` was taken out of the `.eez` companion (a zip, EES 11.926).
  Unit system `SI MASS DEG KPA C KJ`: no value converted — the model contains
  only mass flow rates (kg/s, unscaled by the kJ/kPa setting) and dimensionless
  mass fractions; `$UnitSystem` and `$TabStops` lines and the EES GUI tags
  (`$ID$`, `$PX$`, `$ST$`) removed; comments kept (already English); standard
  header added. Equations unchanged. Stored EES values used as reference only.
- **2026-11-25 — level**: score of taxonomy.md §3: equations 20 (< 50) → 0;
  largest block 4 (≤ 5) → 0; arrays present → 1; six coupled components → 1;
  no semi-empirical/off-design/dynamic content → 0; no curated guesses → 0.
  Total 2 → level 2, moved down to level 1 (pedagogical exception: short
  textbook balance exercise, almost fully explicit).

## Limitations and CoolSolve gaps

- Balance network only: no state, no properties, no heat rates — the cycle
  performance is not computed here (see `CSL-0352` for the full example 10.1
  cycle). Consequently there are no state-point arrays for the thermodynamic
  diagrams.
- No CoolSolve gap blocks this model (`missing_features` empty).

## Related models

- `CSL-0352` *nh3h2o_absorption_two_stage*: the full two-stage cycle of the
  same book example (all 29 states, heat rates and COP); this model is its
  mass-balance-only teaching subset (kept here in prose; `related` left empty).
