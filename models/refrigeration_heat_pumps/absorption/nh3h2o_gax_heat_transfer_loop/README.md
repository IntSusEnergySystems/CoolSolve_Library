# GAX absorption cycle with heat-transfer loop (NH3-H2O)

🟠 **Level 3 · Advanced** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0374`

Conventional **GAX** (generator-absorber heat exchange) ammonia-water absorption
refrigeration cycle **with a heat-transfer loop**, Example 11.1b of Herold,
Radermacher & Klein, *Absorption Chillers and Heat Pumps* (CRC Press, 2nd ed.,
2015). The heat available at the hot end of the absorber (above the
intermediate equilibrium state 13) and the heat required at the cold end of the
desorber (below the intermediate equilibrium state 14) are computed from mass,
ammonia and energy balances on the overlapping solution branches, and
transferred between them through a heat-transfer loop; the `decide` procedure
compares the two heat rates and reduces the external absorber cooling and
desorber heating accordingly. A solution recirculation loop around the
absorber and a condensate precooler (effectiveness model, `shx` procedure)
complete the internal heat recovery, all with a 5 K minimum approach
temperature (`DELTA_T`). Given the temperatures (evaporator 5 °C, condenser and
absorber 40 °C), the rectified concentration x[7] = 0.995, the concentration
difference DELTA_x = 0.35 and the solution pump flow m_dot[1] = 1 kg/s, the
model computes the 15 state points, the component heat rates and the COP.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | NH3H2O |
| **Size** | 139 equations (largest block: 7) |
| **Source** | F-Chart EES example `ex11_1_loop.ees` (EES-Community/ees-examples, Case_Study) |
| **Authors** | S. A. Klein (F-Chart Software); Example 11.1b of Herold, Radermacher & Klein, *Absorption Chillers and Heat Pumps*, CRC Press, 2nd ed., 2015 |
| **License** | MIT |
| **CoolSolve** | 0.5.0@e7e814d — native file solves and is verified against the stored EES solution (see Verification) |

## Problem statement

Example 11.1b of the book, paraphrased: analyse the performance of a
conventional GAX cycle in which the absorber/desorber heat match is realised by
a heat-transfer loop. Inputs (as in the original file): eta_p = 0.50 (pump
efficiency), esc = 0.8 (condensate-precooler effectiveness), T[11] = 5 °C
(evaporator outlet), T[8] = 40 °C (condenser outlet), T[1] = 40 °C (absorber
outlet), DELTA_T = 5 K (minimum approach temperature of the solution
recirculation and of both GAX heat exchangers; the book varies it in Example
11.3), x[7] = 0.995, x[1] − x[3] = DELTA_x = 0.35, m_dot[1] = 1 kg/s, and the
saturated-state qualities of states 1–8 and 11.

## Model

States 1–12 and 17 (absorber, pump, desorber, rectifier, condenser, precooler,
valves, evaporator) carry the arrays P[i], T[i], h[i], x[i], Q[i], m_dot[i];
points 13 (absorber hot end, at T[13] = T[2] + DELTA_T) and 14 (desorber cold
end, at T[14] = T[4] − DELTA_T) are vapour/liquid equilibrium pairs (x13v/l,
h13v/l, x14v/l, h14v/l). Components, as in the original: absorber with solution
recirculation (Q_dot_recirc), GAX balances up to 13/14 giving Q_dot_avail and
Q_dot_req, desorber, `CALL decide(...)` — the GAX heat matching: if the
available heat exceeds the required heat, the surplus heats the desorber, else
the available heat is fully transferred (Q_dot_abs and Q_dot_gen are the
external heat rates; `Diff` is the mismatch), rectifier, pump (specific work
v[1]·ΔP/eta_p), expansion valves, condenser, evaporator, and `CALL shx(...)` —
the condensate precooler as an effectiveness heat exchanger on `Min()` of the
two capacitance rates. `LMTD_gax = LMTD_F(T[4]−T[14], T[13]−T[2])` reports the
log-mean temperature difference of the loop overlap; DELTA_T_gax = T[14]−T[13]
is the feasible overlap. The two "redundant" desorber balances of the original
are kept as residual variables bal_m and bal_a.

Pressures: P_high is fixed by the saturated liquid at the condenser outlet
(T[8], x[8] = 0.995), P_low by the evaporator outlet (T[11], x[11], Q[11] =
0.94). The original assigns Q[6] = 0 *and* computes Q[6] = Quality(P[6],
h[6], x[6]): both equations are kept — the second pins h[6] to the saturated
liquid at P_high — and the system is square in CoolSolve (139/139).

A post-processing block at the end adds
s[i] = Entropy(NH3H2O, P=P[i], X=x[i], H=h[i]) for the thermodynamic diagrams —
no effect on the results.

## How to run

```bash
coolsolve ./nh3h2o_gax_heat_transfer_loop.eescode   # solves (299 iterations, ~20 s)
```

The `.initials` are the values stored by EES, pressures and heat rates
converted to Pa/W, and the enthalpies **shifted from the EES to the CoolProp
NH3H2O reference state** (+38 to +341 kJ/kg depending on composition and
phase, measured with a probe at the stored states): as in `CSL-0372`, the
reference-state offset makes the raw EES enthalpy guesses inconsistent with the
CoolProp property calls (`docs/ees_import.md` §6.2, step 9). The equations are
unmodified. The parser prints one cosmetic warning, `Unknown function
'LMTD_F'` (line of the LMTD_gax equation); the call evaluates correctly
(LMTD_F(20, 10) = 14.427 in CoolSolve).

## Niche

First **GAX** cycle of the library. Nearest library models (inventory row
EEX-082 and a grep of `models/`): `CSL-0249` (single-effect NH3-H2O chiller
with rectifier — no GAX), `CSL-0363` (single-stage NH3H2O cycle with
rectifier), and `CSL-0372` (two-stage triple-effect, Example 10.2 — internal
heat recovery between *stages*, not within one GAX stage). This model adds the
GAX temperature overlap of the absorber and desorber branches of one solution
loop, the `decide` heat-matching logic, the solution recirculation around the
absorber, the condensate precooler and the DELTA_T approach-temperature
parameter that Example 11.3 of the book sweeps. The sibling conventional-GAX file `ex11_1.ees` (inventory row EEX-081, no
heat-transfer loop) is merged here (2026-11-22): its equations are identical to
this model's, with `DELTA_T = 0` (its `$ifnot ParametricTable` default) instead
of 5 K and without the `LMTD_gax` reporting line (equation-diff, no import).

## Results (CoolSolve, DELTA_T = 5 as in the file text)

| Quantity | Value |
|---|---:|
| P_high / P_low | 15.47 bar / 4.738 bar |
| Strong / weak solution mass fraction (x[1] / x[3]) | 0.4777 / 0.1277 |
| Desorber outlet / absorber hot-end / desorber cold-end temperature | 163.0 °C / 89.2 °C / 118.8 °C |
| GAX heat available / required (Q_dot_avail / Q_dot_req) | 357.7 kW / 410.4 kW |
| External driving heat Q_dot_gen (Q_dot_gentot) | 458.2 kW (816.0 kW) |
| External absorber heat Q_dot_abs (Q_dot_abstot) | 402.8 kW (760.5 kW) |
| Solution recirculation / rectifier / condensate precooler heat | 208.4 kW / 36.8 kW / 54.1 kW |
| Condenser / evaporator heat | 481.4 kW / 460.1 kW |
| Pump work W_dot_p | 2.63 kW |
| **COP** (Q_dot_evap/(W_dot_p + Q_dot_gen)) | **0.998** |
| Closure of the overall energy balance (check_Q) | −1.9e-09 W |

Because Q_dot_req > Q_dot_avail (Diff = 52.7 kW), the `decide` procedure
transfers only the available 357.7 kW through the loop (the ELSE branch) and
the rest is exchanged externally; the COP rises from 0.848 (DELTA_T = 14 K,
below) to 0.998 (DELTA_T = 5 K), the expected direction of the approach
temperature.

![T-x diagram of the GAX cycle, matplotlib of the CoolSolve solution](figures/nh3h2o_gax_heat_transfer_loop_tx.png)
*Absorber and desorber solution paths with the GAX overlap (states 13/14 are
vapour/liquid equilibrium pairs), refrigerant path near x = 0.995; state
numbers as in the original.*

Example 11.2 of the book is this same system with the approach temperature as
the parameter (candidate row EEX-083, `ex11_2.ees`, merged here — its
equations are identical to this model's with DELTA_T = 0 and without the
LMTD_gax line): a CoolSolve sweep of DELTA_T = 0–20 K gives COP 1.110 →
0.770, and the GAX overlap closes (DELTA_T_gax = 0) at about DELTA_T = 20 K.

![COP vs approach temperature DELTA_T, CoolSolve sweep](figures/nh3h2o_gax_heat_transfer_loop_cop_deltat.png)
*COP and COP_c versus the approach temperature DELTA_T (CoolSolve sweep of
this model, the parameter of Example 11.2 of the book, merged row EEX-083);
the feasible overlap closes near DELTA_T = 20 K.*

## Verification

The **native file** was solved unmodified in CoolSolve (139 equations / 139
variables, square; largest block 7) and compared with the EES stored solution
of the binary `Ex11_1_loop.EES`. That stored run used **DELTA_T = 14 K** (the
records show T[13] − T[2] = 14.0 exactly and LMTD_gax = 14; the value shipped
in the file text is 5, and the record DELTA_T = 14 is flagged stale by
`ees_extract.py`), so the comparison was made on a copy with DELTA_T = 14
(`compare_solution.py`, 139 common variables; `--ees-units` was not used — the
EES records store cp_89/cp_1112 in J/g-K, which the tool does not convert,
CS-BUG-COMPARE-JGK; a hand-converted reference (kPa/kJ/kW/J-g-K → Pa/J/W/J-kg-K)
was used instead). The DELTA_T = 14 copy converges from the same `.initials`
(299 iterations).

COP 0.8484 vs 0.8493 (rel. diff 1.07e-03), pressures within 9.6e-03, mass
flows within 1.4e-02; the largest printed deviations on physical quantities are
x[3]/x[4] 8.32e-02, m_dot[6] 6.13e-02 and Q_dot_rect 5.64e-02 — all explained
by the **NH3H2O property backend**, evidenced by identical-input probes:

| Property call (identical inputs) | EES | CoolSolve (CoolProp) |
|---|---:|---:|
| P at T = 5 °C, x = 0.995, Q = 0.94 (fixes P_low) | 478.42 kPa | 473.82 kPa (−0.96 %) |
| x of saturated liquid at T = 97.66 °C, P = 478.42 kPa (state 13 liquid) | 0.1998 | 0.1921 (−3.9 %) |

EES uses its own NH3H2O formulation (Ibrahim & Klein), CoolSolve the CoolProp
(IAPWS G4-01) model; the VLE liquid composition differs by up to ~4 % at
identical inputs, which shifts the GAX balances. Excluded from the comparison,
as printed by `compare_solution.py` (94 of 139 variables flagged at rtol =
0.001):

- `h[1..12]`, `h[17]`, `h13v/l`, `h14v/l` — absolute NH3H2O enthalpies carry a
  different reference state in EES and CoolProp (+38 to +341 kJ/kg depending on
  composition and phase, measured with a probe at the stored states); the
  import card says to ignore those differences. Enthalpy *differences* are
  checked through the heat rates and temperatures;
- `s[1..12]`, `s[17]` — the EES records are stale (this file computes no
  entropy; the stored records, e.g. s[1] = 0.4387, belong to another run).
  The CoolSolve values were checked with a direct probe:
  Entropy(NH3H2O, T=40, P=478419, X=0.477693) = 1086.2 J/kg-K, the value the
  solved model reports for s[1];
- `check_Q` — 5.6e-14 W (EES) vs −1.6e-09 W (CoolSolve) on 816 kW: both are
  the closure residual of the overall energy balance, the relative diff of two
  zeros is meaningless;
- `Diff` (2.44e-01) — |Q_dot_avail − Q_dot_req|, a difference of large numbers;
  its two terms agree within 1.6e-02.

Status decision: the deviations on COP (1.07e-03), pressures and temperatures
are within the property-backend tolerance evidenced above, as in `CSL-0372`;
the model is `verified` with those numbers quoted.

## Source and attribution

Source: F-Chart Software EES example `ex11_1_loop.ees`
(https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex11_1_loop.ees,
MIT, (c) F-Chart Software / S. A. Klein), Example 11.1b of Herold, Radermacher
and Klein, *Absorption Chillers and Heat Pumps*, CRC Press, 2nd ed., 2015.
The binary `.EES` inside the `.eez` companion (EES X11.926, licence of
S. A. Klein, F-Chart Software) provided the stored solution used as reference.
Candidate row EEX-082 of `sources/ees_examples/inventory.csv`.

## Conversion log

- **2026-11-21 — import**: `ees_extract.py` on the binary `Ex11_1_loop.EES`
  (extracted from `ex11_1_loop.eez`, a zip): 238 variable records with stored
  solution, no lookup or parametric table, licence/display tags removed
  ({$ID$ S.A. Klein, F-Chart Software}, {$PX$144}, {$ST$ON}). Report flags
  DELTA_T as stale (stored 14 vs equation value 5) — confirmed and used above.
- **2026-11-21 — unit conversion**: original `$UnitSystem SI C kPa kJ mass deg`
  converted by hand to SI-°C-Pa-J. The directive and `$Tabstops` are removed;
  **no numeric value changed**: every input is dimensionless, a temperature, or
  m_dot[1] = 1 kg/s, and every equation is scale-homogeneous (mass, ammonia and
  energy balances, pump work v·ΔP, effectiveness relations, LMTD), only the
  property functions change scale (kPa→Pa, kJ→J). The `.initials` and the
  comparison reference were converted the same way (CS-BUG-COMPARE-JGK).
- **2026-11-21 — directives**: the `$ifnot ParametricTable … $elseif
  $ShowWindow Plot … $endif` block around DELTA_T replaced by its kept branch
  (`DELTA_T=5`) given unconditionally (CoolSolve always keeps a
  `$ifnot ParametricTable` branch; the `$elseif` branch held only the dropped
  `$ShowWindow Plot` line). Equations unchanged.
- **2026-11-21 — comments**: comment typos fixed (*capcitance* → capacitance,
  *absober* → absorber, *trasfner in condesnate precooler* → transfer in
  condensate precooler); the original nomenclature comment kept; standard
  header added.
- **2026-11-21 — post-processing**: `DUPLICATE i=1,12` +
  `s[17]=Entropy(NH3H2O,P=P[i],X=x[i],H=h[i])` block added at the end for the
  thermodynamic diagrams (states 13/14 have no h[13]/h[14]/x[13]/x[14] in this
  file; T[i], h[i], x[i], Q[i], m_dot[i] already exist as arrays); no effect on
  the results.
- **2026-11-21 — initial values**: `.initials` from the stored solution;
  pressures and heat rates ×1000 (kPa/kW-class → Pa/W), cp_89/cp_1112 ×1000
  (J/g-K → J/kg-K), and the 17 enthalpy entries shifted to the CoolProp NH3H2O
  reference (+38 to +341 kJ/kg, measured with a probe at the stored states);
  DELTA_T set to 5 (the stored 14 is stale).
- **PROCEDUREs kept**: `shx` (effectiveness model with `Min()`) and `decide`
  (IF/THEN/ELSE heat matching) exactly as in the original; both evaluate in
  CoolSolve. The duplicate assignment of Q[6] (= 0 and = Quality(...)) kept as
  in the original; the system is square (139/139).
- No (T, H) or other unsupported property input pair in this file (all calls
  are (T, P, X), (T, P, Q), (T, X, Q) or (P, X, H), all supported by the
  CoolSolve NH3H2O evaluator); no decision D11/D12 rewrite needed. No
  Diagram-window lines beyond the dropped `$ShowWindow Plot`.
- **Level**: equations 139 → 1; largest block 7 → 0; PROCEDUREs + arrays → 1;
  ≥ 3 coupled components (absorber + recirculation + GAX loop + desorber +
  rectifier + precooler) → 1; no off-design/dynamics → 0; needs curated
  `.initials` (reference-state shift) → 1. Score 4 → **level 3** (matches the
  level_guess 3 of the inventory row).

## Limitations and CoolSolve gaps

- One operating point; no sizing of the heat-transfer loop (the book's Example
  11.3 sweeps DELTA_T, not implemented here as a table); the pump work is small
  and the pressure losses neglected except across the valves.
- The model is valid while the `decide` logic stays on one branch; no warning
  is printed if the GAX overlap disappears (DELTA_T_gax < 0).
- Transport properties of NH3H2O are not implemented in CoolSolve; not needed
  here. The NH3H2O bubble/VLE pressure of CoolProp differs by up to ~4 % from
  EES at identical inputs (documented on `CSL-0372`); this shifts compositions
  and heat rates by the amounts quoted above.
- No gap blocks the native file. Known registered issues, not hit here:
  CS-BUG-PROP-QLIMIT (all quality inputs of this file are constants),
  CS-BUG-COMPARE-JGK (worked around with a hand-converted reference).

## Related models

- `CSL-0375` nh3h2o_gax_branched: the branched GAX of the same chapter
  (Example 11.3) — a branch stream 15 → 16 with its own pump carries absorber
  heat into the desorber, closing the GAX match with Q_dot_avail = Q_dot_req.
- `CSL-0372` nh3h2o_two_stage_triple_effect: the triple-effect Example 10.2 of
  the same book chapter — the other internal-heat-recovery topology (between
  stages), imported the same way from the same source collection.
- `CSL-0363` nh3h2o_absorption_rectifier: single-stage NH3H2O cycle with
  rectifier — the single-stage baseline of the family.
- `CSL-0249` nh3h2o_absorption_chiller: single-effect NH3H2O absorption
  chiller with rectifier and solution/RHX heat exchangers (written for the
  library).
