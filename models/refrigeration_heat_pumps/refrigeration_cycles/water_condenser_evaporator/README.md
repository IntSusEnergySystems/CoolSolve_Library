# Condenser, expansion valve and evaporator on water

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0420`

A condenser and an evaporator connected by an expansion valve: the
refrigerant-circuit fragment of a vapour-absorption machine (Example 4.6 of
Herold, Radermacher and Klein, *Absorption Chillers and Heat Pumps*). Given
the refrigerant mass flow rate, the condenser inlet temperature and the two
saturation pressures, the model computes the condenser-outlet state
(saturated liquid), the valve-outlet quality and the heat rejected by the
condenser and absorbed by the evaporator. Water is the refrigerant.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Refrigeration cycles |
| **Fluids** | Water |
| **Size** | 17 equations (largest block: 1) |
| **Source** | [EES example `ex4_6_h2o.eez` (F-Chart Software)](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex4_6_h2o.ees), Example 4.6 of Herold, Radermacher & Klein 2015 |
| **Authors** | K. E. Herold, R. Radermacher, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see verification field) |

## Problem statement

Consider a condenser and an evaporator connected by an expansion valve.
Based on given pressures and flow rate, determine the heat transfer rates in
the components. The high pressure is 10 kPa and the low pressure is 1 kPa.
The mass flow rate of refrigerant into the condenser is 0.15 kg/s and its
inlet temperature is 50 °C. The condenser outlet is assumed saturated liquid
and the evaporator outlet saturated vapour (states 7–10 as numbered in the
book).

## Model

Mass balances around each component, isenthalpic expansion
(`h[9] = h[8]`), energy balances of the two heat exchangers
(`Q_dot = m_dot·Δh`) and saturated-state property calls: the condenser
outlet at `x=0`, the evaporator outlet at `x=1`, the valve-outlet quality
from the (h, P) pair. All equations are explicit — the system solves in a
single pass, without iteration.

Inputs: `m_dot[7]` [kg/s], `T[7]` [°C], `P_cond` [Pa], `P_evap` [Pa].
Outputs: `Q_dot_cond`, `Q_dot_evap` [W], quality `Q[9]` and the states
7–10 (`T[i]`, `h[i]`).

## How to run

```bash
coolsolve ./water_condenser_evaporator.eescode
```

No `.initials` needed: every equation is explicit (0 iterations). No
`coolsolve.conf`, no variants.

## Results

| Variable | EES (stored) | CoolSolve |
|---|---:|---:|
| h[7] [J/kg] | 2 591 967 | 2 591 967 |
| T[8] [°C] | 45.8056 | 45.8063 |
| h[8] = h[9] [J/kg] | 191 804.4 | 191 805.9 |
| Q_dot_cond [W] | 360 024.4 | 360 024.2 |
| Q[9] (valve-outlet quality) | 0.065410 | 0.065412 |
| T[9] = T[10] [°C] | 6.9705 | 6.9696 |
| h[10] [J/kg] | 2 513 679 | 2 513 667 |
| Q_dot_evap [W] | 348 281.2 | 348 279.2 |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![P-h diagram of the cycle](figures/water_condenser_evaporator_ph.png)  + one-line caption -->

## Verification

Compared with the EES stored solution of the binary `Ex4_6_H2O.EES`
recovered from the `.eez` companion zip (`ees_variables.csv`), with
`tools/compare_solution.py … --ees-units`:

> 17 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0

Largest relative difference 3.7e-05 on `Q[9]`, within the real-fluid
property tolerance (≤ 0.1 %).

## Source and attribution

Example 4.6 of K. E. Herold, R. Radermacher and S. A. Klein, *Absorption
Chillers and Heat Pumps*, CRC Press, 2nd edition, 2015; EES example of
F-Chart Software, distributed by the EES-Community/ees-examples repository
(commit `5c703d0`, `Case_Study/ex4_6_h2o.ees`; the local copy is
`/tmp/opencode/ees-examples/Case_Study/ex4_6_h2o.ees`). The binary `.EES`
inside the `.eez` companion (a zip) stores the solution used as the
verification reference. Credit: (c) F-Chart Software / S. A. Klein, MIT via
EES-Community/ees-examples.

## Niche

The closest library model, `CSL-0345` (*r134a_isenthalpic_throttle*), models
a single R134a throttle with kinetic-energy terms. This model is the
condenser–valve–evaporator fragment of the Herold absorption-cycle chapter
on pure Water: saturated-state property calls at very low pressures
(10 kPa / 1 kPa), condenser and evaporator energy balances, no velocity
effects — another system and another fluid behaviour.

## Conversion log

- **2026-11-26 — import**: `tools/ees_extract.py` on the binary
  `Ex4_6_H2O.EES` extracted from the `.eez` companion zip (EES X11.925, 17
  variables with stored solution, no tables). Unit system
  `SI MASS DEG KPA C KJ` converted by hand to SI-°C-Pa-J:
  `P_cond = 10000 [Pa]` (10 kPa in the original), `P_evap = 1000 [Pa]`
  (1 kPa in the original); `m_dot[7]` [kg/s] and `T[7]` [°C] unchanged;
  property results now J/kg and the heat rates W — no scaling factor added;
  comments translated to SI units, typos of the original comments
  ("termperature", "enthapy") fixed.
- **2026-11-26 — CS-GAP-PROP-HQ (decision D12 style)**: the original call
  `T[9]=Temperature(Water,h=h[9],x=Q[9])` (input pair (h, x)) fails in
  CoolProp (*"CoolProp returned invalid result (NaN or Inf) for T(Water)
  with inputs: H=191806 J/kg, Q=0.0654"*); rewritten as the equivalent
  (P, x) call of the same two-phase state,
  `T[9]=Temperature(Water,P=P_evap,x=Q[9])` (in the dome T = Tsat(P)).
  T[9] and T[10] are 0.0009 °C below the stored values. The `x=0`/`x=1` calls of the
  original evaluate as written. Not listed in `missing_features` (D12
  rewrite, precedent `CSL-0294`).
- **Level**: equations 17 (<50 → 0), largest block 1 (≤5 → 0), arrays
  present (→ 1), no multi-zone coupling (0), no off-design/dynamics (0), no
  curated guesses (0): score 1 → level 1.

## Limitations and CoolSolve gaps

Steady-state fragment: no compressor/absorber, no pressure drops, constant
pressures in each component (as in the original). No CoolSolve gap blocks
the model: the (h, x) call of the original was rewritten in the file itself
(`CS-GAP-PROP-HQ`, decision D12 style, not a blocking gap).

## Related models

None (`related` is empty). See *Niche* for the nearest neighbour.
