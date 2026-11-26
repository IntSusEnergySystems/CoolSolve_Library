# Ammonia-water desorber with equilibrium vapour (Herold Example 4.2)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0431`

Desorber component of an ammonia/water absorption machine, analysed per kg of
vapour as in Example 4.2 of Herold, Radermacher & Klein: a saturated rich
solution (ammonia mass fraction 0.30) enters at 100 °C, vapour leaves in
equilibrium with the inlet liquid and a poor liquid solution (x = 0.20) leaves
at the bubble temperature of the outlet composition. The NH3H2O property calls
give the equilibrium vapour composition and the state points; the overall mass
and energy balances give the circulation ratio and the heat input. *Niche*:
the library had the whole single-effect chiller (`CSL-0249`) and other
absorption cycles, but no desorber component alone.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | NH3H2O |
| **Size** | 20 equations (largest block: 1) |
| **Source** | F-Chart EES example of the book: `ex4_2_nh3h2o.eez` (fchartsoftware.com), collection `ees_examples`, inventory row EEX-094 |
| **Authors** | K.E. Herold, R. Radermacher, S.A. Klein (book); example file F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement
Example 4.2 (*Desorber — ammonia/water version*) of *Absorption Chillers and
Heat Pumps* (Herold, Radermacher, Klein, CRC Press, 2nd edition, 2015). A
desorber is treated per kg of vapour: point 1 is the incoming rich solution
(saturated liquid at `Tsat` = 100 °C, x = 0.30), point 2 the vapour leaving in
equilibrium with the liquid at point 1 (saturated vapour, same T and P), point
3 the poor solution leaving (saturated liquid, x = 0.20). The process is
isobaric (`dTs` = 0, no pressure losses).

## Model
- Point 1: `T[1] = Tsat - dTs`, saturated liquid (`Q[1] = 0`), x = 0.30; h and P from the NH3H2O (T, x, Q) call.
- Point 3: x = 0.20, saturated liquid, `P[3] = P[1]`; h and T from the (P, x, Q) call.
- Point 2: `T[2] = T[1]`, `P[2] = P[1]`, saturated vapour (`Q[2] = 1`); the vapour composition x[2] and h[2] from the (T, P, Q) call.
- Mass balance: `f = (x[2]-x[3])/(x[1]-x[3])` — kg of rich solution per kg of vapour.
- Energy balance: `q = h[2]-h[3]+f*(h[3]-h[1])` — heat input per kg of vapour; `h_d = h[3]-f*(h[3]-h[1])` (Equation 4.21 of the book).

| Input | Value | Output | Value (CoolSolve) |
|---|---|---|---|
| Tsat | 100 °C | P (points 1-3) | 957 377 Pa |
| dTs | 0 °C | T[3] | 123.33 °C |
| x[1] | 0.30 | x[2] | 0.9240 |
| x[3] | 0.20 | f | 7.240 |
| | | q | 2 256 858 J/kg |
| | | h_d | -371 129 J/kg |

State points (CoolSolve): 1: T = 100 °C, x = 0.30, Q = 0, h = 341 719 J/kg; 2: T = 100 °C, x = 0.9240, Q = 1, h = 1 885 729 J/kg; 3: T = 123.33 °C, x = 0.20, Q = 0, h = 455 960 J/kg.

## How to run
`coolsolve ./nh3h2o_desorber.eescode` — fully explicit (23 blocks of one
equation), no guesses needed (no `.initials`).

## Results
See the tables above. With the model inputs the desorber needs ≈ 2.26 MJ per
kg of vapour and circulates ≈ 7.2 kg of rich solution per kg of vapour.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![desorber states on the P-h diagram](figures/nh3h2o_desorber_ph.png)  + one-line caption -->

## Verification
Compared with the EES solution stored in the `.eez` companion of the example
(inner `Ex4_2_NH3H2O.EES`, EES X11.925, extracted with `tools/ees_extract.py`),
`compare_solution.py nh3h2o_desorber.sol reference/ees_variables.csv --ees-units`:

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| f | 7.21552 | 7.23985 | 3.36e-03 | **DIFF** |
| h[1] | 245922 | 341719 | 2.80e-01 | **DIFF** |
| h[2] | 1.57541e+06 | 1.88573e+06 | 1.65e-01 | **DIFF** |
| h[3] | 396502 | 455960 | 1.30e-01 | **DIFF** |
| h_d | -690.01 | -371129 | 9.98e-01 | **DIFF** |
| P[1] | 919072 | 957377 | 4.00e-02 | **DIFF** |
| P[2] | 919072 | 957377 | 4.00e-02 | **DIFF** |
| P[3] | 919072 | 957377 | 4.00e-02 | **DIFF** |
| q | 2.26542e+06 | 2.25686e+06 | 3.78e-03 | **DIFF** |
| T[3] | 123.572 | 123.331 | 1.95e-03 | **DIFF** |
| x[2] | 0.921552 | 0.923985 | 2.63e-03 | **DIFF** |

20 common variables, 11 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0.

Deviations, all explained:
- **Compositions and temperatures agree** within 2.63e-03 (x[2], T[3]) and the
  **mass and energy balances within 3.78e-03** (f, q), i.e. the property
  differences of the two mixture formulations nearly cancel in the balances.
- **Absolute enthalpies h[1], h[2], h[3], h_d differ by 13–28 %**: the NH3H2O
  enthalpy of CoolProp (IAPWS G4-01) and of EES (Ibrahim & Klein 1993) use a
  different reference state; h_d inherits the offset of h[2] (h_d = h[2] - q).
  Compare differences and derived results, not absolute values.
- **Saturation pressure differs by 4.17e-02** (957 377 Pa vs 919 072 Pa at
  T = 100 °C, x = 0.30): EES and CoolProp use different NH3H2O formulations
  (CoolSolve register `CS-GAP-NH3H2O`); the temperatures and compositions of
  the two remain within 3e-03 here.
- The printed 9.98e-01 on `h_d` adds a tool display effect: EES stored the
  value in `J/g`, which `compare_solution.py --ees-units` does not convert
  (register `CS-BUG-COMPARE-JGK`); the converted EES value is -690 010 J/kg
  against -371 129 J/kg, i.e. the reference-state offset described above.

The stored EES solution is not stale: `f` recomputed from the stored
compositions reproduces all its stored digits, and the stored balances close
(`q = h[2]-h[3]+f*(h[3]-h[1])`, `h_d = h[2]-q`).

## Source and attribution
Book: K.E. Herold, R. Radermacher, S.A. Klein, *Absorption Chillers and Heat
Pumps*, CRC Press, 2nd edition, 2015, Example 4.2. EES example file of
F-Chart Software (`ex4_2_nh3h2o.eez`, EES X11.925; the text dump
`ex4_2_nh3h2o.ees` of the collection carries stray bytes after the last
equation, not copied). Source: `sources/ees_examples` (row EEX-094),
https://fchartsoftware.com/ees/examples/examples_achp_2015/chapter%204/ex4_2_nh3h2o.eez —
not stored in the library. Credit: (c) F-Chart Software, MIT via
EES-Community/ees-examples.

## Conversion log
- **2026-11-26 — import**: `tools/ees_extract.py` on the inner `.EES` of the
  `.eez` zip (20 equations, no tables). Original unit system
  `$UnitSystem SI MASS DEG BAR C KJ`: temperatures are already in °C and every
  pressure/enthalpy enters only through NH3H2O property calls, which return Pa
  and J/kg in CoolSolve; the balances are homogeneous, so **no value was
  scaled and no `Convert` call was made** — the results are simply in Pa/J/kg
  instead of bar/kJ/kg. `{Press F2 to solve.}`, `$TabStops` and the stray
  bytes after the last equation dropped; typo "Equatiion" → "Equation" in the
  h_d comment; units added to comments (`[-]` never used).
- **Level**: 20 equations < 50 → 0; largest block 1 → 0; arrays present → 1;
  no multi-zone/discretised structure → 0; no calibration/off-design → 0;
  no curated guesses → 0. Score 1 → **level 1** (the inventory guessed 2:
  a one-component explicit textbook example rates level 1).

## Limitations and CoolSolve gaps
- The saturation pressure of the mixture differs between the EES (Ibrahim &
  Klein 1993) and CoolProp (IAPWS G4-01) formulations by 4.2e-02 at this
  state (register `CS-GAP-NH3H2O`, whose open remainder concerns transport
  properties only — not used here); compositions and temperatures stay within
  3e-03.
- None of the equations of the native file needs a missing CoolSolve feature
  (`missing_features` empty).

## Related models
None (`related` empty): this is the desorber component alone. The whole
single-effect NH3H2O chiller including its generator is `CSL-0249`; the
NH3H2O stream mixing and the two-stage mass balances are `CSL-0402` and
`CSL-0419`.
