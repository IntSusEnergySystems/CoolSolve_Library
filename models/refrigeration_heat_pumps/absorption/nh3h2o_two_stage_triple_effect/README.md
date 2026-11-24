# Two-stage triple-effect ammonia-water absorption cycle

🟠 **Level 3 · Advanced** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0372`

A two-stage **triple-effect** NH3H2O absorption refrigeration cycle, solved as one
simultaneous system of 210 equations over the 27 state points. Desorber 1 (low
temperature) is *not* heated externally: its driving heat is the heat rejected
internally by Absorber 2 **and Condenser 2** (as in Example 10.2 of the book, the
condensation heat of the second stage is recovered, which raises the COP to
about 1.17). Desorber 2 receives the external driving heat. Each rectifier
(R1, R2) rejects its heat to the inlet of the corresponding desorber; the
solution heat exchangers SHX1 and SHX2 are effectiveness models. Given the heat
rejection temperatures (absorber and condenser 1 at 35 °C), the evaporator
temperature (4 °C) and the design inputs (rectified vapour x[9] = 0.995,
concentration step DELTAx = 0.06), the model computes all state points, the
component heat rates and the COP.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | NH3H2O |
| **Size** | 210 equations (largest block: 42) |
| **Source** | F-Chart EES example `ex10_2.ees` (EES-Community/ees-examples, Case_Study) |
| **Authors** | S. A. Klein (F-Chart Software); Example 10.2 of Herold, Radermacher & Klein, *Absorption Chillers and Heat Pumps*, CRC Press, 2nd ed., 2015 |
| **License** | MIT |
| **CoolSolve** | 0.5.0@e7e814d — native file solves and is verified against the stored EES solution (see Verification) |

## Problem statement

Example 10.2 of the book: *Model of a two-stage triple-effect cycle*. Inputs
(as in the original): m_dot[2] = 1 kg/s (solution pump flow of the inner
stage), epsilon_shx = 0.8, DT = 3 K (heat-exchanger temperature difference for
states 12 and 20, a simple heat-transfer model), DX = 0.06 (ammonia mass
fraction difference in each solution loop), T[2] = T[10] = 35 °C (absorber 1 /
condenser 1 heat rejection), T[25] = 4 °C (evaporator saturation temperature),
x[9] = 0.995 (rectified vapour), saturated liquid at states 2, 5, 10, 12, 15,
20, 21, 23 and saturated vapour at 8, 9, 18, 19, evaporator outlet quality
Q[1] = 0.98. The commented design goal {x[19] = 0.995} of the original is left
commented: x[19] follows from the Rectifier 2 balance and happens to reach
0.995 exactly.

## Model

Each of the 27 states carries arrays m_dot[i], P[i] (see below), T[i], h[i],
x[i], Q[i]. Components (mass, ammonia and energy balances, as in the original):
Absorbers 1 and 2, Desorbers 1 and 2, Rectifiers R1 and R2, Pumps 1 and 2,
expansion valves, Solution Heat Exchangers 1 and 2 (`PROCEDURE shx` of the
original: an effectiveness model that takes the maximum possible heat transfer
on both sides and uses `Min()` — the smaller of the two heat rates, *not* an
optimiser), Condensers 1 and 2, Evaporator, and the splitter of the evaporator
outlet between the two absorbers. Design/heat-exchange equations written as in
the original: T[12] = T[20] = T[4] + DT, T[8] = T[21] and T[18] = T[23]
(equilibrium between the rectifier inlet vapour and outlet liquid),
Q_dot_des1 = Q_dot_abs2 + Q_dot_cond2 (internal heat exchange), and
h[22] = h[3] + Q_dot_rect1/m_dot[3], h[24] = h[13] + Q_dot_rect2/m_dot[13]
(rectifier heat added to the desorber inlets). The redundant Desorber balances
are kept as `err_des2_mass` / `err_des2_amm` residuals (as in the original).

Pressures: PL is fixed by the absorber-1 liquid (saturated at T[2] = 35 °C)
together with the evaporator closure T[25] = 4 °C; PH1 by the condenser-1
conditions (T[10], x[10], Q = 0); PH2 by the condenser-2 conditions
(T[20] = T[4] + DT, x[20], Q = 0).

The original defines P[4], P[6], P[14], P[16] only; a post-processing block at
the end adds P[i] for the other states (from PL/PH1/PH2 per state) and
s[i] = ENTROPY(NH3H2O, P, x, h) for the thermodynamic diagrams — no effect on
the results.

## How to run

```bash
coolsolve ./nh3h2o_two_stage_triple_effect.eescode   # solves (18 iterations)
```

The `.initials` are the values stored by EES, pressures and heat rates
converted to Pa/W, and the enthalpies **shifted from the EES to the CoolProp
NH3H2O reference state** (+89 to +346 kJ/kg depending on composition and
phase, measured at the stored states, 30 entries shifted): with the raw EES
enthalpies the 42-variable loop does not converge (the reference-state offset
makes the enthalpy guesses inconsistent with the CoolProp property calls;
`docs/ees_import.md` §6.2, step 9). The equations are unmodified.

## Niche

Nearest library models (sources/ees_examples inventory row EEX-079, and a grep
of `models/`): `CSL-0352` nh3h2o_absorption_two_stage (Example 10.1,
**double-effect**, blocked) and the single-stage set `CSL-0249`,
`CSL-0347`, `CSL-0363`. This model adds the **triple-effect topology** of
Example 10.2: the second internal heat exchange (Condenser 2 → Desorber 1), so
the driving heat is used three times in series and the COP doubles (1.17 vs
0.50); no condensate precooler (the RHX of Example 10.1 is gone), only two
rectifiers, and the second rectifier design goal x[19] is *solved* (not
imposed). The equations are a different system (27 vs 29 states, different
heat-exchange closure), not a variant of `CSL-0352`.

## Results (CoolSolve vs EES stored solution)

| Quantity | EES | CoolSolve | rel. diff as printed |
|---|---:|---:|---:|
| COP | 1.16516 | 1.14488 | 1.74e-02 |
| Q_dot_des2 (driving heat) | 156.72 kW | 156.48 kW | 1.54e-03 |
| Q_dot_evap | 182.60 kW | 179.15 kW | 1.89e-02 |
| PL | 494.75 kPa | 494.60 kPa | 3.01e-04 |
| PH1 | 1344.10 kPa | 1343.28 kPa | 6.11e-04 |
| PH2 | 3365.44 kPa | 3353.23 kPa | 3.63e-03 |
| x[2] (strong solution, loop 1) | 0.52954 | 0.52060 | 1.69e-02 |
| x[12] (strong solution, loop 2) | 0.32738 | 0.31826 | 2.78e-02 |
| x[15] (weak solution, loop 2) | 0.26738 | 0.25826 | 3.41e-02 |
| x[19] (rectified vapour 2) | 0.995 | 0.995 | < 1e-9 |
| T[1] (evaporator outlet) | 12.10 °C | 12.53 °C | 3.40e-02 |
| err_energy_overall | 5.0e-13 kW | −5.8e-11 W | — |

Whole-cycle energy balance (err_energy_overall) closes to −5.8e-11 W on
338.8 kW (EES: 5.0e-13 kW); the Desorber 2 residuals (err_des2_mass,
err_des2_amm) are 6.9e-17 in both tools.

![P-h diagram of the cycle, CoolSolve results](figures/nh3h2o_two_stage_triple_effect_ph.png)
*The three pressure levels PL/PH1/PH2, the two solution loops and the two
refrigerant paths; state numbers as in the original.*

## Verification

The **native file** was solved unmodified in CoolSolve (210 equations / 210
variables, square; largest block 42) and compared with the EES stored solution
of the binary `Ex10_2.EES` (`compare_solution.py`, 160 common variables;
`--ees-units` was not used because of CS-BUG-COMPARE-JGK — the EES records
store enthalpies in J/g and heat rates in kW, which the tool does not convert;
a hand-converted reference copy was used instead, same conversions kPa/kJ-class
→ Pa/W/J).

COP, pressures, heat rates, mass flows and temperatures agree within a few
percent; the deviations are explained by the **NH3H2O property backend**,
evidenced by identical property calls at identical inputs (EES stored values
fed to CoolProp):

| Property call (identical inputs) | EES | CoolSolve (CoolProp) |
|---|---:|---:|
| P at T = 35 °C, x = 0.52954, Q = 0 (loop-1 rich liquid bubble) | 494.75 kPa | 514.34 kPa (+4.0 %) |
| P at T = 63.72 °C, x = 0.995, Q = 1 (dew point, stage 1) | 1344.10 kPa | 1369.88 kPa (+1.9 %) |
| P at T = 70.72 °C, x = 0.995, Q = 0 (condenser 2) | 3365.44 kPa | 3346.91 kPa (−0.6 %) |

EES uses its own NH3H2O formulation, CoolSolve the CoolProp (IAPWS)
ammonia-water model. The bubble-point pressure of the rich solution — the state
that fixes PL and the loop-1 composition — differs by 4 % at identical inputs,
which shifts every composition of the cycle; the compositions of the dilute
second loop are the most sensitive (x[15] 3.41e-02). The COP stays at
1.74e-02. Largest printed deviations excluding the enthalpies: Q[7] 1.83e-01
(vapour fraction after valve 6–7: 0.25 % vs 0.30 %, a small difference of large
numbers), Q_dot_rect1 6.87e-02 and m_dot[21] 6.55e-02 (the Rectifier 1 liquid
return, 0.9 g/s: m_dot[9]·(x[9]−x[8])/(x[8]−x[21]), also a difference of large
numbers).

Excluded from the comparison, as printed by `compare_solution.py`:
- `h*`, `h_*` (34 variables) — absolute NH3H2O enthalpies carry a different
  reference state in EES and CoolProp (+89 to +346 kJ/kg depending on
  composition and phase); the import card says to ignore those differences.
  Enthalpy *differences* are checked through the heat rates and temperatures;
- `s[i]`, `P[i]` (50 variables) — post-processing added for the diagrams, only
  in CoolSolve;
- 8 EES records of variables the file does not compute (stale: x[28], x[29],
  h[28], h[29], m_dot[28], m_dot[29], Q[22] — states 28/29 belong to the
  Example 10.1 layout — and the garbage record x[175] = 1).

Status decision: the import card sets `blocked` when "a mass fraction or the
COP differs by more than a few percent". Here the COP differs by 1.7 % and the
largest mass fraction by 3.4 % — read as *within* a few percent, fully
explained by the evidenced backend difference above — so the model is
`verified` with those numbers quoted.

## Source and attribution

Source: F-Chart Software EES example `ex10_2.ees`
(https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex10_2.ees,
MIT, (c) F-Chart Software / S. A. Klein), Example 10.2 of Herold, Radermacher
and Klein, *Absorption Chillers and Heat Pumps*, CRC Press, 2nd ed., 2015.
The binary `.EES` inside the `.eez` companion (EES X11.926, licence of
S. A. Klein, F-Chart Software) provided the stored solution used as reference.
Candidate row EEX-079 of `sources/ees_examples/inventory.csv`.

## Conversion log

- **2026-11-21 — import**: `ees_extract.py` on the binary `Ex10_2.EES`
  (extracted from `ex10_2.eez`, a zip): 168 variables with stored solution, no
  lookup or parametric table, RTF equations converted, licence/display tags
  removed ({$ID$ S.A. Klein}, {$PX$144}, {$ST$ON}).
- **2026-11-21 — unit conversion**: original `$UnitSystem SI C kPa kJ mass`
  converted by hand to SI-°C-Pa-J. The directive and `$TabStops` are removed;
  **no numeric value changed**: every equation is scale-homogeneous (mass,
  ammonia and energy balances, pump work `v·ΔP`, effectiveness relations), only
  the property functions change scale (kPa→Pa, kJ→J; the EES records store
  enthalpies in J/g and powers in kW). The `.initials` were converted the same
  way; the comparison used a hand-converted reference (CS-BUG-COMPARE-JGK).
- **2026-11-21 — comments**: comment typos fixed (*absober* → absorber; the
  energy-balance comment of Q_dot_abs1 said "Absorber 2", corrected to
  Absorber 1); comments otherwise paraphrase the original. Standard header
  added; the two commented design alternatives of the original
  ({x[19] = 0.995}, the splitter alternative) kept, as in the original.
- **2026-11-21 — post-processing**: P[i] for the states that lack it and
  `DUPLICATE i=1,27 s[i]=ENTROPY(NH3H2O,P=P[i],X=x[i],H=h[i])` block added at
  the end for the thermodynamic diagrams (T[i], h[i], x[i], Q[i], m_dot[i]
  already exist as state-point arrays in the original); no effect on the
  results.
- **2026-11-21 — initial values**: `.initials` from the stored solution;
  pressures and heat rates ×1000 (kPa/kPa-class → Pa/W) and the 30 enthalpy
  entries shifted to the CoolProp NH3H2O reference (+89 to +346 kJ/kg, measured
  with a probe at the stored states), needed for convergence (above).
- **PROCEDURE shx**: kept exactly as in the original, including `Min()` — the
  smaller of the two heat rates (it parses and evaluates in CoolSolve).
- No (T, H) or other unsupported property input pair in this file (all calls
  are (T, P, Q), (T, x, P, Q) or (P, h, x)); no rewrite of decision D11/D12
  needed. No Diagram-window/animation lines in the original beyond the removed
  tags above.
- **Level**: equations 210 → 1; largest block 42 → 2; PROCEDURE + arrays → 1;
  ≥ 3 coupled components (two solution loops, two rectifiers, three
  condensers/absorbers/desorbers, two pumps, four valves) → 1; no
  off-design/dynamics → 0; needs curated `.initials` (large implicit block,
  reference-state shift) → 1. Score 6 → **level 3** (matches the level_guess 3
  of the inventory row).

## Related models

- `CSL-0352` nh3h2o_absorption_two_stage: the **double-effect** Example 10.1 of
  the same book chapter (Desorber 1 driven by Absorber 2 + Rectifier 2,
  condensate precooler, three rectifiers, x[19] imposed) — closest relative;
  this model is its triple-effect sibling of Example 10.2.
- `CSL-0363` nh3h2o_absorption_rectifier: single-stage NH3H2O cycle with
  rectifier — the single-stage baseline of the family.
- `CSL-0249` nh3h2o_absorption_chiller: single-effect NH3H2O absorption
  chiller with rectifier and solution/RHX heat exchangers (written for the
  library).
- `CSL-0373` libr_nh3_combined_triple_effect: the combined LiBr + NH3
  triple-effect cycle of Example 10.2b (sibling file `ex10_2_mixed.ees`);
  couples an NH3H2O bottom stage of this family to a LiBr-H2O top stage.
- `CSL-0374` nh3h2o_gax_heat_transfer_loop: GAX cycle with heat-transfer loop
  (Herold ex. 11.1b) — the GAX internal heat exchange within one solution loop
  instead of between stages (back-link).
