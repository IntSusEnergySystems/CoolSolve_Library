# Ammonia/water condenser, expansion valve and evaporator (Herold et al. example 4.6)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0460`

The refrigerant (rich-vapour) side of an ammonia/water absorption system: a
stream of 0.15 kg/s of NH3/H2O vapour with an ammonia mass fraction
x = 0.99 at 50 °C and 10 bar is condensed to a saturated liquid, expanded in
a valve to 1 bar at constant enthalpy and evaporated to a saturated vapour.
The model computes the outlet states from NH3H2O saturation and flash calls
and the condenser and evaporator heat rates from energy balances. It is the
condenser + valve + evaporator fragment of example 4.6 of Herold,
Radermacher & Klein; the absorber, pump, rectifier and desorber of the same
example are not part of it.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | NH3H2O |
| **Size** | 23 equations (largest block: 1) |
| **Source** | [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex4_6_nh3h2o.ees), `Case_Study/ex4_6_nh3h2o.ees` (raw file `ex4_6_nh3h2o.eez`) |
| **Authors** | K. E. Herold, R. Radermacher, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see verification field) |

## Problem statement

Example 4.6 of *Absorption Chillers and Heat Pumps* (K. E. Herold,
R. Radermacher and S. A. Klein, CRC Press, 2nd edition, 2015) considers the
condenser, expansion valve and evaporator of an ammonia/water absorption
system, with all states at the same ammonia mass fraction x = 0.99 (the
model of the textbook fragment, as in the original: the pure-refrigerant
assumption for the high-pressure vapour loop). Given the vapour flow rate
0.15 kg/s, its state (50 °C, 10 bar), the condenser pressure 10 bar and the
evaporator pressure 1 bar, compute the condenser outlet state (saturated
liquid), the state after the valve (two-phase), the evaporator outlet state
(saturated vapour) and the two heat transfer rates.

## Model

All equations are explicit (23 variables, 23 blocks of one equation):

- **Condenser**: `h[7]` at the inlet from (T[7], x[7], P_cond); the outlet is
  saturated liquid (`Q[8] = 0`) at P_cond, giving T[8] and h[8]; the heat rate
  follows from the energy balance `Q_dot_cond = m_dot[7]*(h[7] - h[8])`.
- **Expansion valve**: isenthalpic (`h[9] = h[8]`) at P_evap; the outlet
  quality Q[9] and temperature T[9] come from NH3H2O flash calls with the
  (h, x, P) input triple.
- **Evaporator**: outlet saturated vapour (`Q[10] = 1`) at P_evap, giving
  T[10] and h[10]; `Q_dot_evap = m_dot[9]*(h[10] - h[9])`.

Mass and ammonia balances give the constant mass fraction (x[8] = x[9] =
x[10] = x[7] = 0.99) and the constant mass flow rate. The unit system is
SI (°C, Pa, J): the original writes the pressures in bar and gets enthalpies
in kJ/kg, here `P_cond = 10*Convert(bar, Pa)` and the enthalpy calls return
J/kg, so the heat rates are in W.

Inputs: m_dot[7] = 0.15 kg/s, T[7] = 50 °C, P_cond = 10 bar, P_evap = 1 bar,
x[7] = 0.99.
Outputs: T[8], h[8], Q_dot_cond, Q[9], T[9], T[10], h[10], Q_dot_evap.

## How to run

```
coolsolve ./nh3h2o_condenser_valve_evaporator.eescode
```

The file solves from a zero start. No `coolsolve.conf`, no variant.

## Results

| Variable | EES (stored, original units) | CoolSolve |
|---|---:|---:|
| T[8] (condenser outlet) | 25.22 °C | 25.24 °C |
| Q_dot_cond | 184.00 kW | 183.69 kW |
| Q[9] (valve outlet quality) | 0.1962 | 0.1973 |
| T[9] (valve outlet) | −33.36 °C | −33.35 °C |
| T[10] (evaporator outlet) | 18.37 °C | 18.36 °C |
| Q_dot_evap | 185.67 kW | 185.02 kW |

Q_dot_evap exceeds Q_dot_cond by m_dot[9]*(h[10]-h[9]) - m_dot[7]*(h[7]-h[8])
= m_dot[7]*(h[10]-h[7]) = 1.66 kW (0.15 kg/s x 11.08 kJ/kg): the saturated
vapour at 1 bar has a slightly higher enthalpy than the superheated vapour
at 50 °C, 10 bar (h[10] - h[7]), as in the original.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![T-s diagram of the four states](figures/nh3h2o_condenser_valve_evaporator_ts.png)  + one-line caption -->

## Verification

Reference: the solution stored in the original EES file (extracted from the
binary `Ex4_6_NH3H2O.EES` inside `ex4_6_nh3h2o.eez`, EES 11.925), compared
with `tools/compare_solution.py nh3h2o_condenser_valve_evaporator.sol
reference/ees_variables.csv --ees-units` (which converts bar → Pa and
kJ → J on the EES side).

- 23 common variables; the four temperatures T[7]–T[10] and the mass
  fractions x[7]–x[10] agree within rtol=0.001.
- Maximum relative difference over the temperatures, the qualities and the
  heat rates: **5.48e-03** (valve-outlet quality Q[9], 0.1973 vs 0.1962);
  heat rates 1.73e-03 (condenser) and 3.46e-03 (evaporator).
- The absolute enthalpies h[7]–h[10] differ by ~335–340 kJ/kg: this is the
  mixture reference-state offset between the EES NH3H2O formulation
  (Ibrahim & Klein) and the IAPWS G4-01 formulation used by CoolSolve; it
  cancels in the heat rates, which are the quantities of interest. They are
  excluded from the maximum.
- The residual differences on Q[9] and the heat rates (0.2–0.5 %) are of the
  order of the agreement between the two mixture formulations (the register
  reports ~1 % between EES and the IAPWS guideline on NH3H2O states).

## Source and attribution

Example file `ex4_6_nh3h2o.ees` distributed by F-Chart Software with the
textbook *Absorption Chillers and Heat Pumps* (K. E. Herold, R. Radermacher
and S. A. Klein, CRC Press, 2nd ed., 2015), chapter 4 examples, via
EES-Community/ees-examples (MIT). Credit: (c) F-Chart Software /
Herold, Radermacher & Klein. Source referenced in `model.json` (`origin`);
the source file is not stored in the library.

## Conversion log

- **2026-11-26 — import**: `tools/ees_extract.py` run on the binary
  `Ex4_6_NH3H2O.EES` extracted from the zip `ex4_6_nh3h2o.eez`
  (EES-Community/ees-examples, commit 5c703d0); EES 11.925, 23 variables with
  stored solution, no tables. Unit system `SI C bar kJ mass` converted by
  hand: `P_cond = 10*Convert(bar, Pa)` and `P_evap = 1*Convert(bar, Pa)`
  (10 bar and 1.0 bar in the original); the temperatures are already °C and
  are not converted; the property calls are unchanged (EES returns kJ/kg,
  CoolSolve J/kg, so the heat rates are in W); `x[7]=.99` written `0.99`.
  Directives `$UnitSystem` and `$TabStops` removed. The file solves from a
  zero start, so no `.initials` file is kept. Comment typos corrected
  ("ov vapor" → "of vapor", "ammmonia" → "ammonia", "condesner" →
  "condenser", "enthapy" → "enthalpy"); the tab-styled original comments are
  otherwise kept verbatim.
- **Level**: equations 23 (< 50 → 0); largest block 1 (≤ 5 → 0); arrays
  present (→ 1); no multi-zone/discretised/≥ 3 coupled components (→ 0);
  no semi-empirical/off-design physics (→ 0); no curated guesses needed
  (→ 0). Score 1 → **level 1**.

## Limitations and CoolSolve gaps

No physical limitation beyond those of the fragment itself (constant
composition x = 0.99, saturated-state assumptions at the condenser and
evaporator outlets, as in the original). No CoolSolve gap: the NH3H2O flash
calls with the (h, x, P) input triple (`Quality`, `Temperature`) and the
(T, x, Q) saturation calls are supported. `missing_features` is empty.

## Related models

None declared in `model.json` `related` (the absorption category holds the
other NH3/H2O component and cycle models, e.g. the throttle-fragment example
4.9).
