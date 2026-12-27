# De-superheater in a two-stage ammonia refrigeration plant

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0377`

Two-stage ammonia compression with a **liquid-quench desuperheater** (direct liquid
injection intercooler) between the stages: the discharge of the low-stage
compressor is mixed with saturated liquid throttled from the high-pressure
receiver until saturated vapour leaves at the intermediate pressure. The states
are prescribed by the exercise; the mass and energy balances give the quench
flow and the compressor powers. It is the textbook example of a mixing closure
(mass + energy balance on a two-inlet adiabatic mixer), which the single-stage
cycle models of the library do not have.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Refrigeration systems and chillers |
| **Fluids** | Ammonia (R717) |
| **Size** | 46 equations (largest block: 2) |
| **Source** | [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_4.4-1.ees), `Case_Study/example_4.4-1.ees` (stored solution in the companion `.eez`) |
| **Authors** | S. A. Klein, G. F. Nellis (textbook), F-Chart Software (EES example) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@e7e814d — verified (see verification field) |

## Problem statement

Paraphrased (the book statement is copyrighted): an ammonia refrigeration plant
compresses in two stages. The low-stage compressor receives 2.5 kg/min of
ammonia at −32 °C and 0.90 bar and discharges at 750 kPa, 75 °C. Between the
stages, a desuperheater mixes this superheated discharge with saturated liquid
throttled from 1.65 MPa down to 750 kPa, so that saturated vapour at 750 kPa
leaves the desuperheater and enters the high-stage compressor, which discharges
at 1.7 MPa, 70 °C. The exercise asks for the state properties, the injected
(quench) mass flow rate and the power of each compressor.

## Model

States (EES naming kept):

| State | Where | Given |
|---|---|---|
| 1 | evaporator outlet / compressor 1 inlet | T = −32 °C, P = 0.90 bar, ṁ = 2.5 kg/min |
| 2 | compressor 1 outlet | T = 75 °C, P = 750 kPa |
| 3 | saturated liquid at the valve inlet | P = 1.65 MPa, x = 0 |
| 4 | valve outlet = quench liquid | P = 750 kPa, isenthalpic |
| 5 | desuperheater outlet | P = 750 kPa, x = 1 |
| 6 | compressor 2 outlet | T = 70 °C, P = 1.7 MPa |

Equations: property calls at each state (`Enthalpy`, `Volume`, `Temperature`,
`Quality`, `Phase$`), mass balances around each compressor (`ṁ₁ = ṁ₂`,
`ṁ₅ = ṁ₆`), energy balances of the compressors (`Ẇ_c1 = ṁ₁(h₂−h₁)`,
`Ẇ_c2 = ṁ₅(h₆−h₅)`), isenthalpic valve (`h₄ = h₃`) and the mixing closure of
the adiabatic desuperheater, `ṁ₂ + ṁ₄ = ṁ₅` and `ṁ₂h₂ + ṁ₄h₄ = ṁ₅h₅`. The
condenser and evaporator are not modelled: state 1 is an input and state 3 a
saturated-liquid input, as in the original.

Inputs: T[1], P[1], m_dot[1], P[2], T[2], P[3], x[3], P[6], T[6], x[5] (P[4] = P[5] = P[2]).
Outputs: all state properties, m_dot[4] (quench), m_dot[5], W_dot_c_1, W_dot_c_2.

## How to run

```bash
coolsolve ammonia_two_stage_desuperheater.eescode
```

No `.initials` needed (default guesses converge in 21 iterations). The state
variables are already the arrays `P[i]`, `h[i]`, `T[i]`, i = 1..6; the block
*State points for the thermodynamic diagrams* adds `s[i]` (post-processing, no
effect on the results) so the P-h and T-s diagrams can be overlaid in the GUI
(*Diagrams* tab → *Array overlay*, *Close loop*).

## Results

| Quantity | EES (.eez, stored) | CoolSolve | Note |
|---|---:|---:|---|
| h[1] [J/kg] | 1 422 910 | 1 568 791 | +145.9 kJ/kg reference offset |
| h[2] [J/kg] | 1 630 992 | 1 776 897 | +145.9 kJ/kg reference offset |
| h[3] = h[4] [J/kg] | 401 236 | 546 843 | +145.6 kJ/kg reference offset |
| h[5] [J/kg] | 1 477 005 | 1 622 469 | +145.5 kJ/kg reference offset |
| h[6] [J/kg] | 1 576 627 | 1 722 696 | +146.1 kJ/kg reference offset |
| Ẇ_c1 [W] | 8 670.09 | 8 671.07 | agrees (rel. diff 1.1e-4) |
| x[4] [–] | 0.105781 | 0.105589 | rel. diff 1.8e-3 |
| T[4] = T[5] [°C] | 15.8662 | 15.8919 | rel. diff 1.6e-3 |
| ṁ₄ quench [kg/s] | stale (stored 1) | 0.0059821 | hand recomputation: 0.0059642 (0.30 %) |
| ṁ₅ [kg/s] | stale (stored 1) | 0.0476488 | hand recomputation: 0.0476309 (0.04 %) |
| ṁ₅ [kg/min] | stale (stored 1) | 2.8589 | hand recomputation: 2.8579 (0.04 %) |
| Ẇ_c2 [W] | stale (stored 1) | 4 775.7 | hand recomputation: 4 745.0 (0.65 %) |

![P-h diagram of the cycle states](figures/ammonia_two_stage_desuperheater_ph.png)
*P-h diagram of the six states (saturation dome from CoolSolve property calls;
the figure was produced with matplotlib from the CoolSolve results, not in the
GUI).*

## Niche

What this model adds compared with the nearest library models:

- `CSL-0216` (*refrigeration_compressor_r22_r134a*, named closest in the task
  notes) is a **single-stage** compressor exercise on R22/R134a with a
  volumetric-efficiency model; no second stage and no mixing closure.
- `CSL-0313` (*heat_pump_nh3_two_stage_flooded*) has two NH3 compression
  stages, but desuperheats with a **water-cooled intercooler heat exchanger**
  (UA/LMTD model), not with direct liquid injection, and adds a flooded
  evaporator/drum with off-design characteristics.

This model is the only library example of the **liquid-quench closure**: the
intermediate cooler is an adiabatic mixer whose injected flow is an unknown
determined by the saturated-vapour condition at its outlet — a mass + energy
balance on a two-inlet control volume, with no heat exchanger and no UA. It is
also a short (46-equation) textbook exercise on real-fluid states, all six
prescribed.

## Verification

`compare_solution.py ammonia_two_stage_desuperheater.sol reference/ees_variables.csv --ees-units`
(reference = the solution stored in the `.eez` companion of the EES example,
EES X11.912; T values converted from K):

> 35 common variables, 15 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0

- **5 of the 15 are stale records of the .eez**: `m_dot[4]`, `m_dot[5]`,
  `m_dot[6]`, `m_dot_5_kgpm` and `W_dot_c_2` are stored as exactly 1 (the EES
  default guess — the file was saved without a final solve; the extract tool
  warns only on `inf`/NaN, docs/ees_import.md §5). They were recomputed by
  hand from the stored EES enthalpies (energy-balance check): 0.0059642 kg/s,
  0.0476309 kg/s, 2.8579 kg/min, 4 745.0 W vs CoolSolve 0.0059821 kg/s,
  0.0476488 kg/s, 2.8589 kg/min, 4 775.7 W — relative deviations 0.30 %,
  0.04 %, 0.04 % and 0.65 %, consistent with the property-backend differences
  below.
- **The 6 absolute enthalpies differ by a constant reference-state offset**
  (+145.5 to +146.1 kJ/kg, CoolSolve − EES; EES uses the ASHRAE reference
  h = 0 for saturated liquid at −40 °C, CoolProp its own default). The offset
  cancels in Ẇ_c1 (m_dot[1]·(h[2]−h[1])), which agrees within rtol.
- **`T[4]`, `T[5]`, `x[4]`, `v[4]`** (all at the 750 kPa saturation point)
  differ by 1.5–1.8e-3 relative: the saturation curve of ammonia differs
  slightly between the EES and CoolProp/CoolSolve property backends (within
  the ≤ 0.5 % typical, docs/ees_import.md §11).
- Maximum relative difference printed: **1.00e+00** (on the stale `W_dot_c_2`);
  excluding the 5 stale records the maximum is **2.66e-01** (on the offset
  enthalpies h[3]/h[4]); excluding absolute enthalpies entirely: **1.81e-03**
  (`x[4]`).

`verification.checks`: `ees-stored-solution`, `energy-balance` (hand
recomputation of the stale records from the stored enthalpies). The five
`Phase_i$` strings are display-only outputs and are not compared numerically.

## Source and attribution

- Textbook: S. A. Klein and G. F. Nellis, *Thermodynamics*, Cambridge
  University Press, 2011 — Example 4.4-1 "De-Superheater in an Ammonia
  Refrigeration Plant" (problem statement paraphrased in this README; the
  statement text is copyrighted).
- EES example: EES-Community/ees-examples (MIT, commit 5c703d0),
  [`Case_Study/example_4.4-1.ees`](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_4.4-1.ees),
  stored solution from the companion `example_4.4-1.eez` (© F-Chart Software,
  MIT per the repository). The maintainer's `~/Nextcloud/thermo_models/EES_library/`
  copy of the collection does not contain this example (checked 2026-11-22);
  the GitHub repository is the citable source.

## Conversion log

- **2026-11-22 — import**: `ees_extract.py` on the `.EES` extracted from the
  `.eez` zip (EES X11.912, plain text, no tables, tags `{$ID$}`, `{$PX$144}`,
  `{$ST$ON}` removed by the tool). The plain-text `.ees` of the repository and
  the extracted equations agree.
- **2026-11-22 — unit conversion (by hand, report §6)**: original
  `$UnitSystem SI MASS RAD PA K J` → SI-°C-Pa-J. `T[1] = ConvertTemp(C,K,-32)`
  → `T[1] = -32` (the original values are °C converted to K), same for
  T[2] = 75 and T[6] = 70; `P[1] = 0.90 bar*Convert(bar,Pa)` → `0.90E5 [Pa]`;
  `P[2] = 750 kPa` → `750E3 [Pa]`; `P[3] = 1.65 MPa` → `1.65E6 [Pa]`;
  `P[6] = 1.7 MPa` → `1.7E6 [Pa]`; `m_dot[1] = 2.5 kg/min` → `2.5/60 [kg/s]`;
  output `m_dot_5_kgpm = m_dot[5]*Convert(kg/s,kg/min)` → `m_dot[5]*60`
  (kept in kg/min as in the original). No absolute-temperature relation, no
  trigonometry (the RAD setting is irrelevant); the property calls are
  homogeneous and unchanged. Dropped directives: `$UnitSystem`, `$TABSTOPS`,
  `$ShowWindow Plot` (GUI window selection, no equations).
- **2026-11-22 — string array (decision D14)**: CoolSolve does not support
  string arrays; the five write-only display variables `Phase$[i]` (assigned,
  never read by an equation) are renamed to scalar strings `Phase_1$`,
  `Phase_2$`, `Phase_4$`, `Phase_5$`, `Phase_6$`. Same results; the file stays
  valid EES. No lookup table is needed (no constant string list to store).
- **2026-11-22 — post-processing added**: the `DUPLICATE i=1,6` block computes
  `s[i] = Entropy(Ammonia,h=h[i],P=P[i])` for the diagram overlay; no effect
  on the results (checked: all other variables unchanged).
- **2026-11-22 — comments**: translated/kept as in the original; the download
  link comment of the repository file moved to this README.
- **Level**: equations 46 (< 50) → 0; largest block 2 (≤ 5) → 0; arrays/DUPLICATE
  present → 1; ≥ 3 coupled components (two compressors, valve, mixer) → 1;
  no semi-empirical/off-design physics → 0; default guesses converge → 0.
  Score 2 → **level 2** (matches the level guessed in the inventory row).
- **2026-12-27 — dashboard** `dashboards/main.html`: schematic between the two stages, the quench vessel with its mass flows and heat balance, p-h diagram and state table. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- The plant is **open** at the evaporator and condenser (state 1 and state 3
  are inputs, not connected through those components), as in the original
  exercise: no mass flow closure through the low-pressure side, and the
  surplus liquid of state 4 (the fraction of the valve flow that is not
  injected) is not followed.
- The desuperheater is adiabatic with a saturated-vapour outlet: the quench
  flow is whatever satisfies the mixing balances (ṁ₄ = 0.36 kg/min, i.e.
  14 % of ṁ₁).
- No CoolSolve gap blocks this model (`missing_features` empty): the string
  array was rewritten per decision D14 (see conversion log), which does not
  require a registered gap.

## Related models

- `CSL-0313` (*heat_pump_nh3_two_stage_flooded*): two-stage NH3 heat pump with
  a water-cooled intercooler (UA/LMTD) instead of the liquid quench, plus a
  flooded evaporator and off-design characteristics.
- `CSL-0216` (*refrigeration_compressor_r22_r134a*): single-stage compressor
  exercise with a volumetric-efficiency model on R22/R134a.
