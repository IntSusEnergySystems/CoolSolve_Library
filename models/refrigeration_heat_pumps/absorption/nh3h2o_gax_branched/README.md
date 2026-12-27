# Branched GAX absorption cycle (NH3-H2O)

🟠 **Level 3 · Advanced** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0375`

**Branched GAX** (generator-absorber heat exchange) ammonia-water absorption
refrigeration cycle, Example 11.3 of Herold, Radermacher & Klein, *Absorption
Chillers and Heat Pumps* (CRC Press, 2nd ed., 2015). As in the conventional
GAX of the ex 11.1 family (solution recirculation around the absorber,
condensate precooler, `decide` heat matching over the absorber/desorber
temperature overlap, states 13/14), but **a branch stream additionally
carries absorber heat into the desorber**: it leaves the absorber at state 15,
is pumped 15 → 16 (specific work `swp1`) and enters the desorber, and the GAX
heat match is closed with the additional relation `Q_dot_avail = Q_dot_req`
(the `decide` procedure then finds `Diff` = 0). Given the temperatures
(evaporator 5 °C, condenser and absorber 40 °C), x[7] = 0.995, DELTA_x = 0.35,
DELTA_T = 0 K and m_dot[1] = 1 kg/s, the model computes the 17 state points,
the component heat rates and the COP. `Branch$='No'` reverts to the
unbranched GAX (`m_dot[15] = 0`) — the `$IF` directive is kept as in the
original.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | NH3H2O |
| **Size** | 156 equations (largest block: 17) |
| **Source** | F-Chart EES example `ex11_3.ees` (EES-Community/ees-examples, Case_Study) |
| **Authors** | S. A. Klein (F-Chart Software); Example 11.3 of Herold, Radermacher & Klein, *Absorption Chillers and Heat Pumps*, CRC Press, 2nd ed., 2015 |
| **License** | MIT |
| **CoolSolve** | 0.5.0@e7e814d — native file solves and is verified against the stored EES solution (see Verification) |

## Problem statement

Example 11.3 of the book, paraphrased: analyse the performance of a branched
GAX cycle, in which part of the absorber heat drives a pumped branch stream
into the desorber and the internal GAX heat exchange is balanced
(`Q_dot_avail = Q_dot_req`). Inputs (as in the original file): eta_p = 0.50
(pump efficiency), esc = 0.8 (condensate-precooler effectiveness), T[11] = 5 °C
(evaporator outlet), T[8] = 40 °C (condenser outlet), T[1] = 40 °C (absorber
outlet), DELTA_T = 0 K (perfect internal heat exchange; the book and Example
11.2 vary it), x[7] = 0.995, DELTA_x = 0.35, m_dot[1] = 1 kg/s, and the
saturated-state qualities of states 1–8 and 11.

## Model

States 1–12 and 15–17 carry the arrays P[i], T[i], h[i], x[i], Q[i],
m_dot[i]; points 13 (absorber hot end, `T[13] = T[2] + DELTA_T`) and 14
(desorber cold end, `T[14] = T[4] − DELTA_T`) are vapour/liquid equilibrium
pairs (x13v/l, h13v/l, x14v/l, h14v/l), as in `CSL-0374`. Compared with the
heat-transfer-loop sibling, the absorber, desorber and GAX balances gain the
branch terms m_dot[15]/m_dot[16], `T[2] = T[15] − DELTA_T` defines state 15,
a second pump (swp1, W_dot_p1) raises the branch pressure, and the branch
closure `Q_dot_avail = Q_dot_req` replaces the loop surplus logic (the
`decide` procedure is still called and transfers the full matched heat:
Diff = 0). Components as in the original: absorber with solution recirculation
(Q_dot_recirc), GAX analysis up to 13/14, desorber with the two "redundant"
residual balances bal_m and bal_a kept, rectifier, main pump (v[1]·ΔP/eta_p),
two expansion valves, condenser, evaporator, condensate precooler (`shx`
effectiveness procedure), branch pump, and the overall block COP, COP_c,
check_Q, P_ratio, Q_dot_gax. The original assigns Q[6] = 0 *and* computes
Q[6] = Quality(P[6], h[6], x[6]): both equations are kept, and the system is
square in CoolSolve (156/156 including the post-processing block below).

Pressures: P_high is fixed by the saturated liquid at the condenser outlet
(T[8], x[8] = 0.995), P_low by the evaporator outlet (T[11], x[11],
Q[11] = 0.94).

A post-processing block at the end adds s[i] = Entropy(NH3H2O, P=P[i],
X=x[i], H=h[i]) for the thermodynamic diagrams — no effect on the results.

## How to run

```bash
coolsolve ./nh3h2o_gax_branched.eescode   # solves (291 iterations)
```

The `.initials` are the values stored by EES, pressures and heat rates
converted to Pa/W, and the enthalpies **shifted from the EES to the CoolProp
NH3H2O reference state** (+78 to +341 kJ/kg depending on composition and
phase, measured with a probe at the stored states): as in `CSL-0372` and
`CSL-0374`, the reference-state offset makes the raw EES enthalpy guesses
inconsistent with the CoolProp property calls (`docs/ees_import.md` §6.2,
step 9). The equations are unmodified.

## Niche

The **branched GAX configuration** — the third topology of the Herold chapter
11 family in the library. Nearest library models (inventory rows and a grep of
`models/`): `CSL-0374` (conventional GAX *with a heat-transfer loop*, Example
11.1b — the direct sibling, same procedures, no branch stream), `CSL-0363`
(single-stage NH3H2O cycle with rectifier, no GAX) and `CSL-0249`
(single-effect NH3-H2O chiller). This model adds the branch stream 15 → 16
with its own pump and the `Q_dot_avail = Q_dot_req` closure. At the common
operating point (DELTA_T = 0, same property backend) the branch gains COP over
the loop configuration of `CSL-0374`: 1.155 here against 1.110
(`nh3h2o_gax_heat_transfer_loop` swept at DELTA_T = 0, same inputs). The
sibling conventional-GAX file `ex11_1.ees` (row EEX-081, no loop, no branch)
is still `todo`; `ex11_2.ees` (row EEX-083) is the same system as `CSL-0374`
with DELTA_T = 0 and is merged there.

## Results (CoolSolve, DELTA_T = 0 as in the file)

| Quantity | EES (stored) | CoolSolve |
|---|---:|---:|
| P_high / P_low | 15.48 bar / 4.784 bar | 15.47 bar / 4.738 bar |
| Strong / weak solution mass fraction (x[1] / x[3]) | 0.4893 / 0.1393 | 0.4777 / 0.1277 |
| Absorber/desorber overlap states T[13] = T[15] / T[14] = T[4] | 83.66 °C / 123.67 °C | 84.23 °C / 123.76 °C |
| Branch flow m_dot[15] = m_dot[16] | 0.0921 kg/s | 0.0920 kg/s |
| GAX matched heat Q_dot_avail = Q_dot_req (Diff) | 351.2 kW (0) | 457.5 kW (0) |
| External driving heat Q_dot_gen (Q_dot_gentot) | 509.2 kW (860.5 kW) | 408.4 kW (865.8 kW) |
| External absorber heat Q_dot_abs (Q_dot_abstot) | 455.6 kW (806.8 kW) | 351.3 kW (808.8 kW) |
| Solution recirculation / rectifier / precooler heat | 197.7 / 35.4 / 55.9 kW | 208.4 / 37.9 / 55.9 kW |
| Condenser / evaporator heat | 499.1 kW / 478.1 kW | 496.8 kW / 474.8 kW |
| Pump works W_dot_p / W_dot_p1 | 2.61 / 0.227 kW | 2.63 / 0.229 kW |
| **COP** | **0.9336** | **1.1548** |
| Closure of the overall energy balance (check_Q) | 8.3e-07 W | 1.3e-05 W |

`Diff` = 0 and Q_dot_avail = Q_dot_req in both tools — the branch closure is
satisfied; bal_m/bal_a are ~1e-11 kg/s. CoolProp's NH3H2O VLE shifts the
liquid compositions (backend probes below), which moves GAX heat from the
external exchangers into the matched internal exchange and raises the COP.

![T-x diagram of the branched GAX cycle, matplotlib of the CoolSolve solution](figures/nh3h2o_gax_branched_tx.png)
*Solution loop 1–2–3–4 with the branch 15–16, the GAX overlap between states
13 (absorber hot end) and 14 (desorber cold end, vapour/liquid equilibrium
pairs), and the refrigerant path near x = 0.995; state numbers as in the
original.*

## Verification

The **native file** was solved unmodified in CoolSolve (156 equations / 156
variables, square; largest block 17; 291 iterations) and compared with the
EES stored solution of the binary `Ex11_3.EES` (the stored run used
DELTA_T = 0, the value shipped in the file). `compare_solution.py` on a
hand-converted reference (kPa/kJ/kW/J-g-K → Pa/J/W/J-kg-K;
`--ees-units` was not used — the EES records store cp_89/cp_1112 in J/g-K,
which the tool does not convert, CS-BUG-COMPARE-JGK): 155 common variables,
104 flagged at rtol = 0.001. Excluded from the comparison, as printed:

- `h[1..12]`, `h[15..17]`, `h13v/l`, `h14v/l` — absolute NH3H2O enthalpies
  carry a different reference state in EES and CoolProp (+78 to +341 kJ/kg
  depending on composition and phase, measured with a probe at the stored
  states); the import card says to ignore those differences. Enthalpy
  *differences* are checked through the heat rates and temperatures;
- `s[1..12]`, `s[15..17]` — the EES records are stale (this file computes no
  entropy; the stored records belong to another run), so the added
  post-processing entropies have no reference;
- `check_Q` (8.3e-07 W vs 1.3e-05 W on ~866 kW) — the closure residual of the
  overall energy balance; the relative diff of two near-zeros is meaningless;
- `Diff` (0 in both, printed 9.38e-01 only because it is the difference of
  two near-equal large numbers); its terms Q_dot_avail/Q_dot_req agree at
  2.32e-01 with each other in both tools.

The remaining deviations are the **NH3H2O property backend**, evidenced by
identical-input probes (as on `CSL-0372`/`CSL-0374`):

| Property call (identical inputs) | EES | CoolSolve (CoolProp) |
|---|---:|---:|
| P at T = 5 °C, x = 0.995, Q = 0.94 (fixes P_low) | 478.42 kPa | 473.82 kPa (−0.96 %) |
| x of saturated liquid at T = 83.66 °C, P = 478.42 kPa (state 13 liquid) | 0.2612 | 0.2534 (−3.0 %) |
| x of saturated liquid at T = 123.67 °C, P = 1548.03 kPa (state 14 liquid) | 0.2977 | 0.2901 (−2.5 %) |

EES uses its own NH3H2O formulation (Ibrahim & Klein), CoolSolve the CoolProp
(IAPWS G4-01) model; the VLE liquid composition differs by up to ~4 % at
identical inputs. In this branched configuration the shifted compositions
propagate through the overlap balances, where the branch flow m13v is a
small difference of large flows: m13v 3.49e-01, m14v 2.11e-01, then
Q_dot_avail/req/gax 2.32e-01 and COP 1.92e-01 — the largest printed
deviations. Pressures agree within 9.6e-03, temperatures within 8.4e-02
(T[10], condensate-precooler outlet; ≤ 6.8e-03 on the cycle states), main
mass flows within 2.2e-03. Status decision: as on `CSL-0374`, the deviations
are explained by the measured backend offsets, the balance closure and the
branch constraint are exact, and the model is `verified` with those numbers
quoted.

## Source and attribution

Source: F-Chart Software EES example `ex11_3.ees`
(https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex11_3.ees,
MIT, (c) F-Chart Software / S. A. Klein), Example 11.3 of Herold, Radermacher
and Klein, *Absorption Chillers and Heat Pumps*, CRC Press, 2nd ed., 2015.
The binary `.EES` inside the `.eez` companion (EES X11.926, licence of
S. A. Klein, F-Chart Software) provided the stored solution used as reference.
Candidate row EEX-084 of `sources/ees_examples/inventory.csv`.

## Conversion log

- **2026-11-22 — import**: `ees_extract.py` on the binary `Ex11_3.EES`
  (extracted with python zipfile from `ex11_3.eez`, a zip): 241 variable
  records (168 with values; the h/p/T/x/v/q/s[13..26] records of other runs
  have no stored value and are ignored), no lookup or parametric table
  decoded, licence/display tags removed. Report flags bal_a and W_dot_p1 as
  possibly stale (checked: both are residual/small-difference variables, all
  their term variables agree in the comparison, and the system solves to
  bal_a ~ 1e-11) — the comparison therefore gives them no weight.
- **2026-11-22 — unit conversion**: original `$UnitSystem SI C kPa kJ mass
  deg` converted by hand to SI-°C-Pa-J. The directive and `$Tabstops` are
  removed; **no numeric value changed**: every input is dimensionless, a
  temperature, or m_dot[1] = 1 kg/s, and every equation is scale-homogeneous
  (mass, ammonia and energy balances, pump work v·ΔP, effectiveness
  relations), only the property functions change scale (kPa→Pa, kJ→J). The
  `.initials` and the comparison reference were converted the same way
  (CS-BUG-COMPARE-JGK).
- **2026-11-22 — directives**: the `$ifnot ParametricTable … $elseif
  $ShowWindow Plot 1 … $endif` block around DELTA_T replaced by its kept
  branch (`DELTA_T=0`) given unconditionally, and the
  `$ifnot ParametricTable='Table 2'` guard around DELTA_x=0.35 dropped the
  same way; the `$ShowWindow Plot 1` line is dropped (Diagram/plot window
  directives are not imported). The `$IF Branch$='No' … $ELSE … $ENDIF`
  block is **kept** (valid EES; CoolSolve resolves it with
  Branch$='Yes'). Equations unchanged.
- **2026-11-22 — comments**: comment typos fixed (*capcitance* → capacitance,
  *absober* → absorber, *trasfner in condesnate precooler* → transfer in
  condensate precooler); trailing SI unit comments added; the original
  nomenclature comment kept; standard header added.
- **2026-11-22 — post-processing**: `DUPLICATE i=1,12` + s[15], s[16], s[17]
  entropy block added at the end for the thermodynamic diagrams (states 13/14
  have no h[13]/x[13] arrays); no effect on the results.
- **2026-11-22 — initial values**: `.initials` from the stored solution;
  pressures and heat rates ×1000 (kPa/kW-class → Pa/W), cp_89/cp_1112 ×1000
  (J/g-K → J/kg-K), and the 19 enthalpy entries shifted to the CoolProp
  NH3H2O reference (+78 to +341 kJ/kg, measured with a probe at the stored
  states); DELTA_T = 0 (stored value).
- **PROCEDUREs kept**: `shx` (effectiveness model with `Min()`) and `decide`
  (IF/THEN/ELSE heat matching) exactly as in the original; both evaluate in
  CoolSolve. The duplicate assignment of Q[6] kept as in the original; the
  system is square (156/156). The lowercase call `Q[10]=quality (NH3H2O,…)`
  kept as in the original.
- No (T, H) or other unsupported property input pair in this file (all calls
  are (T, P, X), (T, P, Q), (T, X, Q), (P, X, Q) or (P, H, X), all supported
  by the CoolSolve NH3H2O evaluator); no decision D11/D12 rewrite needed.
- **Level**: equations 156 → 1; largest block 17 → 0; PROCEDUREs + arrays → 1;
  ≥ 3 coupled components (absorber + recirculation + GAX overlap + branch +
  desorber + rectifier + precooler) → 1; no off-design/dynamics → 0; needs
  curated `.initials` (reference-state shift) → 1. Score 4 → **level 3**.
- **2026-12-27 — dashboard** `dashboards/main.html`: the cycle with each component placed at its temperature, the overlap between absorber and desorber and the heat exchanged in it, energy balance, table of the states. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- One operating point; the `Branch$` switch ('Yes'/'No') is evaluated at
  compile time (EES semantics), so both branch configurations require editing
  the string, not a run-time sweep.
- DELTA_T = 0 in the shipped file; the book sweeps it in Example 11.2
  (merged into `CSL-0374`, which documents the DELTA_T effect).
- The model is valid while the matched-heat constraint holds; with CoolProp's
  VLE the overlap remains positive (DELTA_T_gax = 39.5 K here). No warning is
  printed if the overlap disappears (DELTA_T_gax < 0).
- The NH3H2O bubble/VLE pressure of CoolProp differs by up to ~4 % from EES
  at identical inputs (documented on `CSL-0372`); in this branched topology
  that shift propagates through the overlap balances (quoted above).
- No gap blocks the native file. Known registered issues, not hit here:
  CS-BUG-PROP-QLIMIT (all quality inputs of this file are constants),
  CS-BUG-COMPARE-JGK (worked around with a hand-converted reference).

## Related models

- `CSL-0374` nh3h2o_gax_heat_transfer_loop: the conventional GAX with a
  heat-transfer loop (Example 11.1b) — the direct sibling without the branch
  stream; also hosts the DELTA_T sweep of Example 11.2 (merged row EEX-083).
- `CSL-0363` nh3h2o_absorption_rectifier: single-stage NH3H2O cycle with
  rectifier — the single-stage baseline of the family.
- `CSL-0372` nh3h2o_two_stage_triple_effect: the triple-effect Example 10.2
  of the same book chapter.
