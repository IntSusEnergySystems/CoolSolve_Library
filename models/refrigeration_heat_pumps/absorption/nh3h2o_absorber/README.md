# Ammonia-water absorber (Herold Example 4.4)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0432`

Absorber component of an ammonia/water absorption machine, analysed per kg of
vapour as in Example 4.4 of Herold, Radermacher & Klein: a saturated poor
solution (ammonia mass fraction 0.20) enters at 35 °C, nearly pure saturated
vapour (x = 0.999) arriving from an evaporator at the same pressure is
absorbed, and a saturated rich solution (x = 0.30) leaves. The NH3H2O property
calls give the state points; the overall mass and energy balances give the
circulation ratio f, the enthalpy h_a of the solution equivalent to 1 kg of
vapour (Equation 4.25 of the book) and the heat of absorption q_a per kg of
vapour. *Niche*: the library had the whole single-effect NH3H2O chiller
(`CSL-0249`) and the desorber component alone (`CSL-0431`), but no absorber
component alone.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | NH3H2O |
| **Size** | 18 equations (largest block: 1) |
| **Source** | F-Chart EES example of the book: `ex4_4.eez` (fchartsoftware.com), collection `ees_examples`, inventory row EEX-096 |
| **Authors** | K.E. Herold, R. Radermacher, S.A. Klein (book); example file F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement
Example 4.4 (*Absorber using NH3/H2O*, process of Figure 4.7 of the book) of
*Absorption Chillers and Heat Pumps* (Herold, Radermacher, Klein, CRC Press,
2nd edition, 2015). Point 1 is the incoming poor solution (saturated liquid at
35 °C, x = 0.20), point 2 the entering vapour (saturated, x = 0.999, from an
evaporator of the same pressure), point 3 the rich solution leaving
(saturated liquid, x = 0.30). The process is isobaric (`P[2] = P[3] = P[1]`).
The problem statement of the original carries a garbled temperature phrase
("T1(1) = 310 35°C K"): the equations use `T[1] = 35 °C`, as retained here.

## Model
- Point 1: `T[1] = 35 °C`, saturated liquid (`Q[1] = 0`), x = 0.20; P and h from the NH3H2O (T, x, Q) call.
- Point 2: x = 0.999, saturated vapour (`Q[2] = 1`), `P[2] = P[1]`; T and h from the (P, x, Q) call.
- Point 3: x = 0.30, saturated liquid (`Q[3] = 0`), `P[3] = P[1]`; T and h from the (P, x, Q) call.
- Mass balance: `f = (x[2]-x[1])/(x[3]-x[1])` — kg of rich solution per kg of vapour.
- `h_a = h[1]-f*(h[1]-h[3])` (Equation 4.25 of the book) — enthalpy of the liquid solution equivalent to 1 kg of vapour.
- Energy balance: `q_a = h[2]-h_a` — heat of absorption per kg of vapour.

| Input | Value | Output | Value (CoolSolve) |
|---|---|---|---|
| T[1] | 35 °C | P (points 1-3) | 62 108 Pa |
| x[1] | 0.20 | T[2] | -10.59 °C |
| x[2] | 0.999 | T[3] | 16.00 °C |
| x[3] | 0.30 | f | 7.99 |
| Q[1]/Q[2]/Q[3] | 0 / 1 / 0 | h_a | -721 862 J/kg |
| | | q_a | 2 338 922 J/kg |

State points (CoolSolve): 1: T = 35 °C, x = 0.20, Q = 0, h = 61 973 J/kg; 2: T = -10.59 °C, x = 0.999, Q = 1, h = 1 617 060 J/kg; 3: T = 16.00 °C, x = 0.30, Q = 0, h = -36 129 J/kg.

## How to run
`coolsolve ./nh3h2o_absorber.eescode` — fully explicit (18 blocks of one
equation), no guesses needed (no `.initials`).

## Results
See the tables above. The absorber must reject ≈ 2.34 MJ per kg of absorbed
vapour and circulates ≈ 8.0 kg of rich solution per kg of vapour. The rich
solution leaves colder than the incoming poor solution (16 °C against 35 °C)
because the cold entering vapour must be heated to equilibrium — as in the
original, whose purpose is to quantify this heat of absorption.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![absorber states on the T-x diagram](figures/nh3h2o_absorber_tx.png)  + one-line caption -->

## Verification
Compared with the EES solution stored in the `.eez` companion of the example
(inner `Ex4_4.EES`, EES X11.925, extracted with `tools/ees_extract.py`),
`compare_solution.py nh3h2o_absorber.sol reference/ees_variables.csv --ees-units`:

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| h[1] | 14063.6 | 61973.2 | 7.73e-01 | **DIFF** |
| h[2] | 1.27812e+06 | 1.61706e+06 | 2.10e-01 | **DIFF** |
| h[3] | -119808 | -36128.9 | 6.98e-01 | **DIFF** |
| h_a | -1055.57 | -721862 | 9.99e-01 | **DIFF** |
| P[1] | 58481.2 | 62107.8 | 5.84e-02 | **DIFF** |
| P[2] | 58481.2 | 62107.8 | 5.84e-02 | **DIFF** |
| P[3] | 58481.2 | 62107.8 | 5.84e-02 | **DIFF** |
| q_a | 2333.69 | 2.33892e+06 | 9.99e-01 | **DIFF** |
| T[2] | -11.4745 | -10.5909 | 7.70e-02 | **DIFF** |
| T[3] | 16.3086 | 16.0036 | 1.87e-02 | **DIFF** |

18 common variables, 10 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 0.

Deviations, all explained:
- **Compositions match exactly** (`Q[1]`, `Q[2]`, `Q[3]`, `T[1]`, `x[1]`,
  `x[2]`, `x[3]` and the circulation ratio `f` = 7.99 on both sides, i.e.
  8 of the 18 common variables agree to the printed digits) and the **heat of
  absorption q_a agrees within 2.2e-03** once its stored unit is converted by
  hand: EES stored `q_a` = 2333.694024 J/g = 2 333 694.02 J/kg against
  2 338 922.11 J/kg (the tool leaves J/g untouched, register
  `CS-BUG-COMPARE-JGK`; the printed 9.99e-01 is this display effect).
- **Absolute enthalpies h[1], h[2], h[3], h_a differ by 21–77 %**: the NH3H2O
  enthalpy of CoolProp (IAPWS G4-01) and of EES (Ibrahim & Klein 1993) use a
  different reference state; `h_a` inherits the offsets of h[1] and h[3]
  (`h_a = h[1]-f*(h[1]-h[3])`, hand-converted EES −1 055 573 J/kg against
  −721 862 J/kg). Compare differences and derived results, not absolute
  values; `q_a = h[2]-h_a` closes exactly on both sides.
- **Saturation pressure differs by 5.8e-02** (62 108 Pa vs 58 481 Pa at
  T = 35 °C, x = 0.20): EES and CoolProp use different NH3H2O formulations
  (CoolSolve register `CS-GAP-NH3H2O`); `T[3]` (1.9e-02) and `T[2]` (7.7e-02)
  follow from it through the saturation calls.
- The EES-only record `q` (2 333.694024 kJ/kg) is no longer defined by the
  equations of the file — a leftover of an earlier naming of `q_a`, whose
  value it repeats; it has no CoolSolve counterpart.

The stored EES solution is not stale: `f` recomputed from the stored
compositions reproduces 7.99 exactly, and `h_a` recomputed from the stored
enthalpies reproduces all its stored digits (−1055.573261).

## Source and attribution
Book: K.E. Herold, R. Radermacher, S.A. Klein, *Absorption Chillers and Heat
Pumps*, CRC Press, 2nd edition, 2015, Example 4.4. EES example file of
F-Chart Software (`ex4_4.eez`, EES X11.925; the text dump `ex4_4.ees` of the
collection carries stray bytes after the last equation, not copied).
Source: `sources/ees_examples` (row EEX-096),
https://fchartsoftware.com/ees/examples/examples_achp_2015/chapter%204/ex4_4.eez —
not stored in the library. Credit: (c) F-Chart Software, MIT via
EES-Community/ees-examples.

## Conversion log
- **2026-11-26 — import**: `tools/ees_extract.py` on the inner `.EES` of the
  `.eez` zip (18 equations, no tables). Original unit system
  `$UnitSystem SI MASS DEG BAR C KJ`: temperatures are already in °C and
  pressure/enthalpy enter only through NH3H2O property calls, which return Pa
  and J/kg in CoolSolve; the balances are homogeneous, so **no value was
  scaled and no `Convert` call was made** — the results are simply in
  Pa/J/kg instead of bar/kJ/kg. `{Press F2 to solve.}`, `$TabStops` and the
  stray bytes after the last equation dropped; typo "transfder" → "transfer"
  in the `q_a` comment; units added to comments (`[-]` never used, `f` as
  [kg/kg]); the imposed `x[2] = 0.999`, `Q = 0/1` and the Equation 4.25
  reference kept as in the original.
- **Level**: 18 equations < 50 → 0; largest block 1 → 0; arrays present → 1;
  no multi-zone/discretised structure → 0; no calibration/off-design → 0;
  no curated guesses → 0. Score 1 → **level 1** (the inventory guessed 2:
  a one-component explicit textbook example rates level 1).

## Limitations and CoolSolve gaps
- The saturation pressure of the mixture differs between the EES (Ibrahim &
  Klein 1993) and CoolProp (IAPWS G4-01) formulations by 5.8e-02 at this
  state (register `CS-GAP-NH3H2O`, whose open remainder concerns transport
  properties only — not used here); the balances stay within 2.3e-03.
- The example evaluates its saturated calls at x = 0.999, 1e-3 from the pure
  limit; the pure-limit flash defect (`CS-BUG-NH3H2O-PURE`) starts only
  within 1e-5 of pure and did not occur here.
- None of the equations of the native file needs a missing CoolSolve feature
  (`missing_features` empty).

## Related models
None (`related` empty): this is the absorber component alone, the counterpart
of the desorber component `CSL-0431` (Example 4.2 of the same book, same
balances in the generator). The whole single-effect NH3H2O chiller including
its absorber is `CSL-0249`; the NH3H2O stream mixing and the two-stage mass
balances are `CSL-0402` and `CSL-0419`.
