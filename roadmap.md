# CoolSolve Library — Roadmap

Living work programme of the library. It lists **what has been done** (summary
only — the detailed log of each model is in its README, section *Conversion
log*) and **what remains to be done**, as a sequence of small steps that are
each tested and marked done. *How* each step is executed is described in
[docs/model_workflow.md](docs/model_workflow.md); the classification rules are
in [docs/taxonomy.md](docs/taxonomy.md).

*Last update: 2027-01-02. HTML dashboards: 156 models, 223 to do (batch B11 in progress: `CSL-0429`, `CSL-0446`, `CSL-0355`, `CSL-0045`, `CSL-0056`, `CSL-0057`, `CSL-0186` done, next `CSL-0193`; see §1); `CSL-0261` and `CSL-0279` removed (ill-posed exercises); the model errors that they showed are corrected. Previous state (2026-12-28): 141 dashboards after removals. Previous state (2026-12-27): 75 dashboards, guide and work list. Previous state (2026-12-26): first ten dashboards. Previous state (2026-12-25): `CSL-0137` and `CSL-0260` corrected (an equation was missing, see §1). Previous state (2026-12-03): new source `upheat_hthp` (Abedini et al. 2023, binary mixtures in HTHPs; the maintainer's co-authored paper and code): three design models CSL-0463 (water/methanol), CSL-0464 (zeotropic toluene/ethanol with IHX), CSL-0465 (transcritical R1234ze(Z)), all verified against the publication and a source re-run — batch B-24, nothing committed. CSL-0462 stays reserved for EEX-260 (draft only, 2026-11-26). Previous state (2026-11-26): CSL-0461 last merge; index 431 models, 0 errors. CoolSolve was rebuilt from `main` @9dc4e70 (0.5.0, CoolProp pin 4e195377 = 8.1.0): the library `.sol` baselines of the other models were made with CoolProp 8eb3b778, see the B-24 note.*

---

## 1. Status at a glance

| Library (2026-11-22, CoolSolve `main` @b90fef3 = 0.5.0, CoolProp 8eb3b778) | Count |
|---|---:|
| Models (`library.json`) | 362 |
| … verified / blocked / failing / modified (`runs` merged into `verified`, D15) | 326 / 35 / 1 / 0 |
| … blocked with a runnable `_coolsolve` variant (with `.sol`) / not runnable at all | 33 / 2 (`CSL-0040` `CS-GAP-IF-NO-CONSTANT`, `CSL-0081` `CS-GAP-INTEGRALVALUE`) on 2026-11-22; `CSL-0385` (optimisation) runs through its variant at the EES optimum |
| … steady / function / dynamic / optimization | 294 / 48 / 18 / 2 |
| Functions and procedures (`library.json`) | 639 |
| Regression (`test_models.py`) | 387 targets (326 main files + 61 variants), 0 failure on 2026-11-22 (CoolSolve `main` @b90fef3 = 0.5.0, CoolProp 8eb3b778 = `COOLPROP_BASELINE`); not tested: `CSL-0158:liquid_line` (no `.sol`), `CSL-0390:rectifier_plates` (blocked native second file) |
| CoolSolve gaps and bugs open (register §4–§5 of branch `library/register-2026-11`, see the SESSION block) | 80 rows (2026-11-22; 9 added this session) |
| … closed (§7) | 115 (47 gaps, 67 bugs, 1 doc issue) |
| … unverified suggestions (§8 *Unverified by a reviewer*) | 9 |

Not runnable at all (no verified variant): `CSL-0081` (borefield, dynamic; `CS-GAP-INTEGRALVALUE`),
`CSL-0040` (biomass ORC CHP; `CS-GAP-IF-NO-CONSTANT`). `CSL-0264` (dissociation composition) is verified
since 2026-11-17, with `CSL-0278` and `CSL-0331` (§8). `CSL-0150`, the flame with dissociation, is verified
since 2026-11-16. Failing: 1,
`CSL-0116` (Vitocal heat pump; reclassified by the maintainer on 2026-11-05: with `$INCLUDE`
(`CS-GAP-INCLUDE` closed) it stops at the compressor catalogue table `ZH38K4E-TFD`, missing from
the source collection — missing data, not a CoolSolve gap; no runnable variant). The maintainer's
commits of 2026-11-04/05 (taxonomy v0.3 applied, `CSL-0332` HX function, `$INCLUDE`-based
re-checks, BrineProp rewrite) took the library from 302 to 303 models and unblocked 6 models
(`CSL-0011`, `CSL-0149`, `CSL-0162`, `CSL-0163`, `CSL-0272`, `CSL-0286` → verified).

| Backlog (source inventories, 2026-11-03) | Candidates | todo | added | merged | duplicate | discarded | parked |
|---|---:|---:|---:|---:|---:|---:|---:|
| ULiège collection `thermo_models` | 602 | 27 (all `skip`) | 218 | 116 | 166 | 74 | 1 |
| EES example library `ees_library` | 122 | 38 | 0 | 0 | 4 | 79 | 1 |
| CoolSolve examples | 47 | 0 | 34 | 9 | 1 | 3 | 0 |
| `ht` (Caleb Bell), one row per correlation family | 24 | 0 | 24 | 0 | 0 | 0 | 0 |
| ThermoCycle | 21 | 0 | 4 | 3 | 0 | 14 | 0 |
| LaboThapPy | 82 | 14 (all `skip`) | 22 | 20 | 14 | 12 | 0 |
| TESPy | 54 | 0 | 21 | 19 | 2 | 12 | 0 |
| External leads (`ext_leads`) | 10 | 0 | 5 | 1 | 4 | 0 | 0 |

The tables count inventory **rows**, not models: a model imported from a
CoolSolve example and from its EES original in `thermo_models` has two `added`
rows (workflow §2). Every library model has its `added` row (cross-check of
2026-10-09).

Priorities of the candidates (wave1 / high / medium / low / skip):
`thermo_models` 38 / 37 / 154 / 268 / 105 · CoolSolve examples 12 / 24 / 7 / 0 / 3 ·
`ht` 4 / 9 / 8 / 3 / 0 · ThermoCycle 1 / 1 / 2 / 3 / 14 · LaboThapPy 9 / 8 / 17 / 26 / 14 ·
TESPy 8 / 8 / 23 / 13 / 0 · EES example library 0 / 5 / 13 / 20 / 84.

Refresh with `python3 tools/build_index.py` (models) and
`python3 tools/backlog_stats.py` (candidates).

### DASHBOARDS, THIRD WAVE (2026-12-28; continued 2027-01-02) — 156 models have a page, B11 in progress

**State**: 83 new pages, 158 in all (156 since `CSL-0261` and `CSL-0279` are removed), merged into `main` on 2026-12-28 (branch `feat/dashboards-third-wave`; not deployed yet). The other models that run (306 at the start) were
cut into 45 batches of 3 to 8. **B01 to B10 are done; B11 is in progress (`CSL-0429`, `CSL-0446`, `CSL-0355`, `CSL-0045`, `CSL-0056`, `CSL-0057`, `CSL-0186` done, next `CSL-0193`); B12 to B45 are waiting: 223 models.**
The run was interrupted by a usage limit on 2026-12-27; continued model-by-model from 2027-01-02 (B10 completed 2027-01-02). No equation of a model was changed by the pages; the errors that they showed are corrected since, see the list below.

| Category | New pages |
|---|---|
| buildings | `CSL-0168`, `CSL-0175`, `CSL-0184`, `CSL-0239`, `CSL-0335` |
| components | `CSL-0006`, `CSL-0075`, `CSL-0080`, `CSL-0118`, `CSL-0120`, `CSL-0122`, `CSL-0158`, `CSL-0170`, `CSL-0180`, `CSL-0190`, `CSL-0196`, `CSL-0219`, `CSL-0263`, `CSL-0265`, `CSL-0310`, `CSL-0311`, `CSL-0325`, `CSL-0345`, `CSL-0386`, `CSL-0394`, `CSL-0401` |
| energy_systems | `CSL-0142`, `CSL-0146`, `CSL-0154`, `CSL-0233`, `CSL-0323` |
| engines | `CSL-0034`, `CSL-0149`, `CSL-0151`, `CSL-0152`, `CSL-0178`, `CSL-0185`, `CSL-0188`, `CSL-0192`, `CSL-0206`, `CSL-0221`, `CSL-0223`, `CSL-0244`, `CSL-0272` to `CSL-0278`, `CSL-0331`, `CSL-0403` |
| fundamentals | `CSL-0044`, `CSL-0045`, `CSL-0046`, `CSL-0047`, `CSL-0056`, `CSL-0057`, `CSL-0139`, `CSL-0150`, `CSL-0186`, `CSL-0225`, `CSL-0237`, `CSL-0238`, `CSL-0241`, `CSL-0264`, `CSL-0285`, `CSL-0355`, `CSL-0365`, `CSL-0366`, `CSL-0376`, `CSL-0393`, `CSL-0399`, `CSL-0418`, `CSL-0429`, `CSL-0446` |
| heat_transfer | function libraries, one drawing per correlation: `CSL-0092`, `CSL-0093`, `CSL-0094`, `CSL-0100`, `CSL-0101` |

**To resume**: `python3 tools/dashboard_run.py status`, check unticked models in `docs/dashboard_backlog.md` (currently B11: next `CSL-0193`). State of the batches:
[docs/dashboard_run.md](docs/dashboard_run.md); hints: [docs/dashboard_backlog.md](docs/dashboard_backlog.md).

**Remaining work**, in this order:

- [ ] Batches B11 to B39: 182 models, exercises and machines (B11: `CSL-0193` left).
- [ ] Batches B40 to B45: 41 function libraries, with one explanatory drawing per correlation (`docs/dashboards.md` §8, helper `templates/dashboard/csl-cards.js`; `shot` compares each curve with the model).
- [ ] **Decision on the size**: 1.9 MB now. About 380 pages will take some 5 MB, above the limit of 4 MB (`TOTAL_BYTES` in `tools/dashboard_tool.py`). Compressed together they are
  about 9 times smaller. Raise the limit, or let CoolSolve serve the helpers itself (7.6 kB repeated in most pages): to add to the wishes for CoolSolve.
- [x] Correct the models listed below (2026-12-28).
- [x] Merge into `main` and push (2026-12-28).
- [ ] Deploy on the server (`tools/update_coolsolve.sh` of CoolSolve, run by the maintainer).

**Corrected in `tools/dashboard_tool.py`** meanwhile: a slider was sometimes tested on the wrong line (equation starting with a number, comment over several lines, inactive `$IF` branch).

**To correct in the models** (found by the agents; corrected or stated on 2026-12-28; the evidence is in [docs/dashboard_notes.md](docs/dashboard_notes.md); *checked*: the equation was read again by the main session):

- [x] `CSL-0273` (*checked*): `K` uses `(T_victoria/T_ref)^n_det`, the inverse of `CSL-0151` and `CSL-0274`: a hot site raises the power (273 instead of about 261 kW). `m_dot_CO2_victoria` leaves out the
  12 kmol of CO2 per kmol of C12H26: 298 instead of about 3580 g/km. The page says it for the CO2 only: its derating curve follows the model, to update with the equation.
  **2026-12-28**: `(T_ref/T_victoria)^n_det` and `m_c` kmol of CO2: `W_dot_victoria` 273.2 -> 260.7 kW, `emission_CO2` 298.4 -> 3580.6 g/km.
- [x] `CSL-0311` (*checked*): `DELTAp_duct_01 = lambda*(L/D)*C^2/2` has no density: 233.9 is in J/kg, the pressure drop is about 274 Pa. `DELTAp_duct_n` = 234.2 of `CSL-0170` comes from it.
  **2026-12-28**: density added: `DELTAp_duct` 233.9 -> 263.2 Pa (not 274: more air leaks in, less enters), leakage 0.191 -> 0.207 kg/s; nominal values and fits renewed. `CSL-0170` follows: 63.2 -> 71.5 Pa, `t_ex_duct` 15.67 -> 15.55 °C.
- [x] `CSL-0100` (*checked*): in `h_jacket_Stein_Schmidt`, `Gr_J` keeps its sign where the header writes `|Gr_J|`: buoyancy counts the wrong way when the jacket fluid is cooled (default case B). Same line in
  `ht`, according to the header. In `Nu_Nusselt_vertical_Thess`, `L` is probably the gap, not the length of the plate. The range of Holling-Herwig is a misprint.
  **2026-12-28**: `|Gr_J|`: 1266.7 -> 1231.6 W/(m²·K) for the cooled jacket (checked by a separate calculation); comments on Thess and Holling-Herwig.
- [x] `CSL-0080` (*checked*): `HHV = LHV + q_cond_H2O` takes the latent heat at 100 °C instead of 25 °C: `eta_HHV` about 0.8 point too high.
  **2026-12-28**: latent heat at 25 °C: `HHV` 48.95 -> 49.35 MJ/kg, `eta_HHV` 0.9788 -> 0.9708.
- [x] `CSL-0122` (*checked*): humid-air flow divided by the density per kg of dry air: throat velocity 0.74 % too high (flow and Reynolds number are right).
  **2026-12-28**: humid-air density: 31.03 -> 30.81 m/s.
- [x] `CSL-0158` (*checked*): `PIPE_GAS` sets the roughness to 0.046 mm and ignores `e_mm` of the table of pipes (0.0015 mm for copper). README: *heat gain*, the line loses heat.
  **2026-12-28**: `epsilon = e`: gas line (steel) 42 012 -> 42 054 Pa, liquid line (copper) 21 220 -> 18 055 Pa; texts on the heat loss.
- [x] `CSL-0261` (*checked*): the boiler effectiveness takes `M_dot_steam*4187` as the capacity of water that boils: the exhaust is fixed at 862 °C whatever the engine, with 82 % of excess air for a gasoline engine.
  **2026-12-28**: stated, equation kept: with the gas as the smaller capacity, the data of the exercise give 1018 % of excess air. Output `epsilon_gw_gas` = 0.509. **Removed** afterwards at the request of the maintainer: ill-posed exercise (`retired.csv`).
- [x] `CSL-0279`: 90 g/kWh, a brake efficiency of 94 %: the intake pressure (0.98 bar) does not go with 2440 kW. Data of the exercise: to state, or to correct (about 2.3 bar).
  **2026-12-28**: stated, data kept; output `p_me` = 30.6 bar. **Removed** afterwards at the request of the maintainer: ill-posed exercise, the printed statement has the same data (`retired.csv`).
- [x] `CSL-0196` (*checked*): insulation resistance of a flat wall on a pipe, AU about 30 % too high (as in the original): use `LN(r2/r1)`, or state it.
  **2026-12-28**: cylindrical layer: `AU` 19.81 -> 15.26 W/K, `Q_dot_pipe` 474 -> 366 W.
- [x] `CSL-0092`: the Carne correlation gives more than three times most of the others: check 1.07 and 0.152 with Morgan (1975).
  **2026-12-28**: caution in the function and the README. The coefficients are those of `ht`; not compared with Morgan (1975), which could not be read.
- [x] `CSL-0219`, `CSL-0263`: 1300 J/kg-K in the exchanger and `cpbar` in the chamber: the balance of the gas is open by 1.2 to 1.3 %. To state.
  **2026-12-28**: stated.
- [x] `CSL-0146`: no check of the pinch: it converges with crossed temperatures (-60 K). Add an output.
- [x] `CSL-0446` (*checked*, found in B11): line 44 of `new_refrigerant_clapeyron.eescode` omitted `^0.5` on `(1-T_1/T_crit)` in `dPsatdT_1/P_1 = -a2/T_1^2+a3-1.5*a4*(1-T_1/T_crit)/T_crit` (matches original Klein & Nellis stored EES solution). **2027-01-02**: added `^0.5` (`dPsatdT_1` 924.43 -> 864.15 Pa/K, central FD agrees to 9.3e-8; `Dh_fg_1` 261.24 -> 244.20 kJ/kg; `Q_dot_evap\m_dot` 213.91 -> 196.88 kJ/kg); re-solved `.sol`, README, and dashboard updated. (Textbook fit itself still gives `P_sat(T_crit)` = 44.47 vs stated `P_crit` = 42.50 bar.)
  **2026-12-28**: outputs `DELTAT_pinch` (47.3 K) and `DELTAT_cold` (132.3 K).
- [x] `CSL-0331`: `M_dot_O2 = 0.3*M_dot_oxydant` should use `y_O2_oxydant`.
  **2026-12-28**: mass fractions used; same results.
- [x] `CSL-0325`: the energy balance of the README leaves out the kinetic energy at the outlet (1.8 kJ/kg).
  **2026-12-28**: stated in the README: +0.62 % with the kinetic energy at the outlet.
- [x] Titles and texts: `CSL-0034` (called *full power*, it is the stand-by point), `CSL-0233` (called cogeneration, it is solar hot water, two months), `CSL-0401` (called converging-diverging), `CSL-0120` (*authority* not
  computed, procedure that does not exist), `CSL-0118` (suction at 7.5 bar, not atmospheric), `CSL-0265` (counterflow, not cross-flow), `CSL-0154` (payback in year 13, not 12), `CSL-0142` (18.55 mm), `CSL-0261` (pumping
  power is 108 W), `CSL-0274` (engine 3 is 393 kW, the DI16 is a V8), `CSL-0278` (`V` in km/s).
  **2026-12-28**: corrected; folders and ids keep their names.
- [x] Results tables of the README older than the `.sol`: `CSL-0075`, `CSL-0146`, `CSL-0178`, `CSL-0192`, `CSL-0219`, `CSL-0265`, `CSL-0272`, `CSL-0310`.
  **2026-12-28**: renewed. The comparisons of `CSL-0146`, `CSL-0178`, `CSL-0192` too: the deviations from the references are smaller with the present ideal-gas data.
- [x] `CSL-0376` (*checked*): the oxygen balance of the theoretical reaction uses `b` (water of the real reaction) instead of `b_theo`: `a_theo` = 12.67 instead of 12.5, 1.4 % too much air (40 % with saturated air at
  60 °C and 70 kPa). As in the EES original; the README explains it as physics, to correct too.
  **2026-12-28**: `b_theo`: `a_theo` 12.67 -> 12.5 kmol, `T` 1699 -> 1718 °C.
- [x] `CSL-0366` (*checked*): in the Lagrange variant, `dG[i]` is inside the sum over `j` and counts four times: `Lambda` is four times the element potential (composition right). README: `a` is 15 kmol, not 12.6. The main
  file has no solution at high temperature and pressure, and `y_NO` < 0 at 1900 °C and 1 bar.
  **2026-12-28**: `dG[i]` out of the sum: `Lambda` divided by four, same composition; texts and limits.
- [x] `CSL-0047`: the README says the gas receives work; it expands and delivers 403 kJ. `CSL-0285`: the README has older values (`W_s` 19 708 instead of 19 625 J).
  **2026-12-28**: texts and results.

**More CoolSolve wishes** (to add to the list of the second wave): a `cs-input` that depends on the `$IF` branch (elements added by the script are never set up); labels and units for the legends of
`cs-plot` and the player (`CSL-0335`: `tau` in seconds); in the check, *the page seems to draw a thermodynamic diagram* also reads the script (`(t, s)` in a list of arguments is enough).

### DASHBOARDS, SECOND WAVE (2026-12-27) — how the rest is organised

**Guide**: [docs/dashboards.md](docs/dashboards.md) (what a good page is, rules, checks). **Work list**: [docs/dashboard_backlog.md](docs/dashboard_backlog.md),
one line per model with the type of page and what to draw, and a procedure written for a small local model.
**Tool**: `tools/dashboard_tool.py` (`info`, `diagram`, `sync`, `minify`, `check`, `shot`, `sweep`, `list`; it needs CoolSolve built in `../CoolSolve/build` and Playwright for
the pictures). **Helper**: `templates/dashboard/csl-draw.js`, shortened by `minify` and copied into the pages by `sync` (curves from arrays or equations, path on a saved diagram).

Rules kept: one page per model, 30 kB at most, no image and no other file than `diagrams.json`, 4 MB for all the pages (`check` refuses more).

**65 new pages on 2026-12-27**, 75 in all. Written by Claude (Opus: the 11 hardest, marked `*`, most of them animated; Sonnet: the others), then reviewed on
their pictures and corrected. Every slider was solved at both ends of its range. The sentence of each page is in the conversion log of its model.

| Category | Models |
|---|---|
| buildings | `CSL-0012`, `CSL-0333`, `CSL-0334`* |
| engines | `CSL-0024`*, `CSL-0049`, `CSL-0201`, `CSL-0280` |
| fundamentals | `CSL-0003`, `CSL-0176`, `CSL-0210`, `CSL-0214`, `CSL-0339`*, `CSL-0342`, `CSL-0378`*, `CSL-0379`* |
| heat_exchangers | `CSL-0008`, `CSL-0014`, `CSL-0031`, `CSL-0032`, `CSL-0113`, `CSL-0115`, `CSL-0138`, `CSL-0326`* |
| heat_transfer | `CSL-0358`, `CSL-0392`, `CSL-0397`, `CSL-0398`, `CSL-0413`, `CSL-0416`, `CSL-0417`, `CSL-0426`, `CSL-0428`, `CSL-0441`, `CSL-0450`, `CSL-0453`, `CSL-0454` |
| hvac | `CSL-0016`, `CSL-0063`, `CSL-0076` |
| machines | `CSL-0007`*, `CSL-0022`, `CSL-0037`, `CSL-0067`, `CSL-0125`, `CSL-0135`, `CSL-0205` |
| power_cycles | `CSL-0011`, `CSL-0019`, `CSL-0029`, `CSL-0052`, `CSL-0060`, `CSL-0143`, `CSL-0147`*, `CSL-0295` |
| refrigeration_heat_pumps | `CSL-0025`, `CSL-0061`, `CSL-0145`, `CSL-0250`, `CSL-0313`, `CSL-0375`*, `CSL-0377`, `CSL-0465`* |
| renewables | `CSL-0082`, `CSL-0119`, `CSL-0160`* |

**CoolSolve improvements** wanted (not implemented; found while writing the pages, to weigh with the planned plots from parametric, lookup or array tables):

1. *Wrong value without a warning*: in the `values` list of `<cs-schematic>`, an expression with a unit is not converted (`M_dot*q_ev in kW` writes
   watts followed by kW). `data-cs-value` converts. The check does not see it. To fix first.
2. *Curves of a steady model*: a page can draw only integral or parametric specs, and the parametric studies are not embedded with the library. Plots from array
   ranges (`T[1..10]` against `x[1..10]`), from lookup tables and from parametric tables, with `data-cs` names, marks and shaded zones, would replace the
   helper `CSL.chart` (7 kB in each page that uses it).
3. *Saved diagram and animation*: `cursor` accepts names of columns only, not expressions; no trace behind the cursor; an operating point of a
   steady model cannot be added. The helper `CSL.trail` does it by hand.
4. *Diagram definitions*: isolines have no labels unless `"labels": true, "rounding": true`; there is no T-s diagram for an ideal gas and none for a mixture; the
   diagram keeps a light background in the dark theme of an exported page.
5. *`cs-plot`*: legend with the names of the variables, no label of one's own; the legend can cover the curves; no second style for a reference curve.
6. *`cs-input`*: no `scale`, some units unknown (`mm2`, `mbar`), long units overflow or wrap (`W/m-K`, `(kg/s)*sqrt(K)/bar`).
7. *Inputs*: `x = 1200+273` or `D = 0.5*Convert(in,m)` is not an input, so it can have no slider.
8. *Player*: time in the unit of the model only (no hours or days), no text of its own.
9. *Units deduced*: a temperature written `T_74 = T_33 + ttd_eva` gets the unit K while its value is in °C; the page then refuses `°C`.
10. *Property functions in a page*: none, so a profile through a phase change has only the states that the model computes.
11. *Schematic*: clipped without a warning when it is wider than its card.
12. *Diagram legend*: fixed place, can hide states; an option to move it or leave it out.
13. *Psychrometric chart*: one state slightly above saturation makes CoolSolve drop all the states of the process, without a message in the page. It happens with saturated
  air read from the `.sol`: 12 decimals are enough to round `w` above saturation (`CSL-0032`; with `w_ex` lowered by 0.003 % the states are back, and so after a solve).
  Accept a small tolerance, and drop only the wrong state. The page of `CSL-0032` draws its two points itself meanwhile.
14. *Lookup tables in a page*: a page cannot read a lookup table; the catalogue curves of `CSL-0125` and `CSL-0135` are copied in their script. To cover with the new plots.
15. *Diagram with `T[i]` in kelvin*: a temperature kept in kelvin in a °C model is read as °C, without a warning, and the picture is wrong (`CSL-0201` draws its own).
16. *Units*: the specific volumes `v_r_*` of `CSL-0037` are labelled `kg/m^3` in the `.sol`.
17. *Diagram command*: `tools/dashboard_tool.py diagram` cannot write two cycles (`CSL-0250`, `CSL-0037`, `CSL-0135`: `diagrams.json` completed by hand, do not regenerate).

**To correct in the models** (found while writing the pages; corrected or stated on 2026-12-27):

- [x] `CSL-0147`: `s[3] = s_4` gives state 3 (exhaust of HP turbine 2) the entropy of its inlet; use `ENTROPY(Water, P=p_5, h=h_5)`. Only the T-s diagram is wrong.
  **2026-12-27**: `s[3] = ENTROPY(Water, P=p_5, h=h_5)`: 6144 -> 6181 J/(kg·K), T-s diagram only.
- [x] `CSL-0019`: the third term of `pinch_ev` compares the oil at the saturated-vapour point with the expander inlet (`T_hf_su_tp - T_su_exp`); it should be
  `T_hf_su_ev - T_su_exp`. No effect at the default inputs, where the pinch is elsewhere.
  **2026-12-27**: third candidate of `pinch_ev` is `T_hf_su_ev - T_su_exp`; no result moves.
- [x] `CSL-0441`: `Lr = 0.5` is typed, as in the source, so `Nu_ratio` does not follow `L_uh` and `L`: write `Lr = L_uh/L`? The comment calls the plate *heated*
  while it is colder than the oil.
  **2026-12-27**: `Lr = L_uh/L`, comment of `T_s`; no result moves.
- [x] `CSL-0453`: the shield is called *cylindrical*, the areas are those of spheres.
  **2026-12-27**: texts: the shield is a sphere.
- [x] `CSL-0060`: the cooling water of the intercooler leaves at 178 °C without a pressure in the model: check the flow of the source.
  **2026-12-27**: stated: the flow is that of the exercise, the water needs at least 9.6 bar to stay liquid.
- [x] `CSL-0295`: the afterburner and turbine balances ignore the fuel already burnt, the thrust counts it: simplification to state, or to correct.
  **2026-12-27**: fuel mass flow in the shaft balance and at the afterburner inlet: `Fs` 1045.7 -> 1055.6 m/s, `Cs` 4.502e-5 -> 4.489e-5.
- [x] `CSL-0160`: the module table gives `A_c` = 1.0 m² for II-10, probably a placeholder; the page shows no efficiency.
  **2026-12-27**: stated: `A_c` is a placeholder, no equation uses it.
- [x] `CSL-0025`: `DELTA_T_oh` (superheat, 0 at the design point) has no correct effect: `h_1 = ENTHALPY(P, x)` ignores it, `s_1 = ENTROPY(T, x)` takes a saturated
  value at the superheated temperature.
  **2026-12-27**: `h_1` and `s_1` follow `DELTA_T_oh`; no result moves at 0 K; superheat slider added.
- [x] `CSL-0061`: README and comments give the flows at the valves as 9.34 L/s and 319.8 L/s; the results are 0.0093 and 0.32 L/s.
  **2026-12-27**: texts: 0.00934 and 0.32 L/s.
- [x] `CSL-0250`: called a cascade, but the two loops are in series on the water sides, without a common exchanger; the header still describes the old `MIN(…) = pinch`.
  **2026-12-27**: texts: two loops in series, header of the pinch equations.
- [x] `CSL-0313`: at `p_2` = 20 bar and `T_3_set` = 40 °C the second compressor sucks liquid and the model converges with a negative COP: add a guard or a note.
  **2026-12-27**: outputs `DELTAT_sh_3_d` and `DELTAT_sh_3_o` (superheat at the suction of compressor 2), limitation stated.
- [x] `CSL-0115`: the loop `i := i+1 … until i>=N` of `hxfem` computes N − 1 cells of area `A/N`: 2.7 m² of 3 m² exchange heat with N = 10. Check whether the
  source does the same; the baseline moves if corrected.
  **2026-12-27**: `until i>N`, all the area exchanges heat: `Q_dot` 15 581 -> 16 895 W, `T_hf_ex` 158.0 -> 157.0 °C.
- [x] `CSL-0032`: sign of the spray-water term. `M_dot_cd` is negative here (the air takes up water), so `Q_dot_cd = M_dot_a*(…) - M_dot_cd*cp_w*T_w_cd` adds what it
  should subtract; corrected, `M_dot_a` goes from 0.739 to about 0.843 kg/s. The line comes from the original (cooling coil, where the water leaves).
  **2026-12-27**: sign of the spray water: `M_dot_a` 0.7394 -> 0.8426 kg/s, `M_dot_cd` -0.01137 -> -0.01296 kg/s.
- [x] `CSL-0031`: `h_1 = ENTHALPY(R134a, T=T_ev+DELTAT_oh, x=1)` is saturated vapour at 8 °C, not superheated vapour at `P_ev`; `s[1]` uses (T, P).
  **2026-12-27**: `h_1` superheated: `M_dot_r` 0.18152 -> 0.17933 kg/s.
- [x] `CSL-0014`: the condensing pressure found by the pinch (63.5 bar) is above the CO2 supply (60 bar), with no pressure drop in the model.
  **2026-12-27**: `P_su_H = P_sat`: `Q_dot` 2382 -> 2235 kW, `T_ex_C` 20.69 -> 20.34 °C.
- [x] `CSL-0138`: the propane leaves the largest exchanger 0.03 K above the hot inlet (smoothed LMTD): a remark in the README is enough.
  **2026-12-27**: stated in the README.
- [x] `CSL-0113`: `kuo` is called with 1E5 W/m², the mean flux of the solution is 6.8 kW/m² (kept from the original).
  **2026-12-27**: stated, equation kept: with the flux of the solution the area goes from 5.9 to 29.7 m², at a mass flux far below the range of the correlation. 1E5 W/m² is a setting.
- [x] `CSL-0333`, `CSL-0334`, `CSL-0335`: `U_air_flr` uses the law 1.7·ΔT^0.33 when the air is warmer than the floor; the README of `CSL-0333` gives 1.3·ΔT^0.25 for
  that case (1.76 instead of 2.54 W/m²K). Compare with the source before touching the baselines.
  **2026-12-27**: translation error, checked in `FreeConvection.mo`: `Q_pip` 197.7 -> 196.7 W/m², `T_flr` 14.6 -> 14.2 °C; the two dynamic models too (floor up to 0.5 K colder), and the three reference scripts.
- [x] `CSL-0119`: `gamma_s = omega` is the hour angle, not the solar azimuth (documented in the README, kept from the original); the page computes the azimuth.
  **2026-12-27**: azimuth computed (`FUNCTION solar_azimuth`), in agreement with a vector calculation.
- [x] `CSL-0012`: the PPD polynomial has its maximum near |PMV| = 2.4 and falls beyond (documented). The default point, PMV = −2.69, is already there: 77 %, against 97 %
  with the exponential law of Fanger. Consider that law, or a default point inside the fit.
  **2026-12-27**: Fanger's law: `PPD` 76.97 -> 96.62 %.
- [x] `CSL-0067`: README and `model.json` propose a sweep from 1500 to 6000 rpm, but the model has no solution at 1550 rpm and above (the fixed admission nozzle is choked).
  The README also gives `W_dot` = 13 936 W and `W_dot_loss_0` = 6276 W; the `.sol` has 13 921 and 6244 W.
  **2026-12-27**: README and `model.json`: no solution above 1500 rpm, results of the present `.sol`.
- [x] `CSL-0125`: outside the catalogue curves, or with vapour at the suction, it converges on a negative flow; only `V_dot_flag` says so. A guard would help.
  **2026-12-27**: output `suction_flag`, meaning of `V_dot_flag` stated, warning in the page.
- [x] `CSL-0201`: the comment (from the original) says about 55 % of Carnot without the regenerator; the ratio printed next to it in the README is 51.6 %.
  **2026-12-27**: texts: 51.6 %.
- [x] `CSL-0135`: the table of the README puts the Traupel line on the flow ratios of the default line; the CSV has its own (0, 0.1905, 0.381 …).
  **2026-12-27**: README: the Traupel line has its own flow ratios.
- [x] `CSL-0037`: many values of `d_su` and `A_leak` do not converge (0.0052 m, 6E-6 m²); the comments give the sign of the two wall heat flows the wrong way round.
  **2026-12-27**: sign in the comments, convergence stated.
- [x] `CSL-0428`: `F[2,1]` counted the string `L_bc` twice and left out `L_bd` (as in the source). Corrected on 2026-12-27: 0.5248 instead of 0.0987.
- [x] `CSL-0358`: frequency converted twice (as in the source). Corrected on 2026-12-27, `f = 0.5` Hz: `Temp` = 301.547 °C instead of 323.138 °C at 10 s.
- [x] `CSL-0226`: same shaft balance as `CSL-0295`, found while correcting it.
  **2026-12-27**: `Fs` 796.9 -> 808.2 m/s, `Cs` 3.054e-5 -> 3.012e-5.
- [x] `CSL-0450`: README, a sleeve on *part of one pipe*; equations, a sleeve on both pipes, next to the joint.
  **2026-12-27**: texts: a sleeve on each pipe.
- [x] `CSL-0003`: `m_evap = V_evap/v_l` leaves out the vapour that fills the space of the liquid (about 2 %): simplification to state.
  **2026-12-27**: stated in the comment and the README.

### DASHBOARDS (2026-12-26) — ten models have an HTML dashboard

`dashboards/main.html` in the model folder, opened from the *Dashboards* menu of CoolSolve. The pages were written in one
shot by a small local model (Qwen 35B) from the prompt of CoolSolve, then reviewed against the equations and corrected by
hand where the table says so. Each passes `coolsolve --dashboard-check` without finding. In the GUI, every slider was solved at both
ends of its range; the supply temperatures of `CSL-0133` at every degree. **They need a CoolSolve newer than 0.6** (`<cs-schematic>`,
`<cs-table>`): CoolSolve 0.6 does not draw them.

| Model | Dashboard shows | Corrected by hand |
|---|---|---|
| `CSL-0002` *counterflow_hx_oil_water* | two streams, power, effectiveness, 6 sliders | – |
| `CSL-0009` *dhw_tank_dynamic* | animated tank, temperature and powers over time, 4 sliders | loss arrow, heater, time axis in h, colours |
| `CSL-0036` *orc_extraction_r134a* | cycle, efficiency, T-s and p-h diagrams, 1 slider | range of the slider, limits of the diagrams |
| `CSL-0042` *building_rc_network_3r2c* | temperatures and heat flows over the week, 6 sliders | – |
| `CSL-0043` *libr_water_absorption_chiller* | refrigerant and solution loops, COP, concentrations, table of the states, 4 sliders | ranges (the COP is not physical at `T_gen` = 80 °C) |
| `CSL-0050` *gas_turbine_two_shaft_intercooled_regenerative* | ten states, powers, table of the states, 6 sliders | names of the states (one off), colours, one range |
| `CSL-0062` *cooling_coil_condensate_ratio* | humid-air states, condensate, 2 sliders | humidity slider removed, back on 2026-12-27, units |
| `CSL-0065` *cooling_tower_condenser_water* | water and air streams, make-up water, 6 sliders | sign of the rejected heat, humidity in %, air flows |
| `CSL-0133` *heat_pump_propane_pinch* | cycle, COP, table of the states, p-h diagram, 4 sliders | ranges, two sliders added, limits of the diagram |
| `CSL-0144` *sco2_recompression_brayton* | cycle, powers, table of the states, 4 sliders | names of the states, pressure sliders removed |

Tried and left out:

- `CSL-0385` (regenerative Rankine) and `CSL-0028` (air-handling unit): blocked, the main file does not solve in the page.
- `CSL-0160` (PV module): the page was correct but only a list of numbers; it needs the I-V curve.

To correct (found while writing the pages; the two models were corrected on 2026-12-27):

- [x] `CSL-0062`: `HUMRAT` and `enthalpy` at the coil supply have `R=0.8` typed in the call instead of `R_su`: changing `R_su`
  changes only `P_eau_su`. Use `R_su`, then put the humidity slider back.
  **2026-12-27**: the humid-air calls use `R_su`, `R_ex` and `P`; no result moves; humidity slider back.
- [x] `CSL-0133`: the plain *Solve* stops at many supply temperatures outside 60–65 °C / 12–20 °C (line search, block of
  38 equations); better guesses or bounds would allow wider sliders.
  **2026-12-27**: `.initials` holds the whole solution: solves for `T_HS` 30 to 80 °C and `T_CS` 4 to 24 °C; sliders widened.
- [ ] `.sol` baselines written before CoolSolve 0.6 hold a line `fluid$ = 0` next to `fluid$ = 'R134a'`; CoolSolve 0.6 writes only the
  second, so `test_models.py` reports `fluid$ missing` (seen on 5 of the first 9 models with a dashboard; all numbers agree). Skip string variables in the
  comparison, or renew the baselines.

### CORRECTED (2026-12-25) — two models with an equation missing

`CSL-0137` *hx_lmtd_ua* and `CSL-0260` *scroll_compressor_reed_valve* had as many equations as unknowns, but one equation
repeated what others already said and an input was missing. Some unknowns were determined by nothing: CoolSolve up to 0.5
left them at the guess of the `.initials` file, which was the reference value, so both models looked verified. CoolSolve
0.6 refuses such a model and names the variables. Corrected: the hot outlet temperature of the TESPy doctest in `CSL-0137`
(`T_h_ex_1 = 17.5`), the swept volume of the EES diagram window in `CSL-0260` (`V_dot_s_cp_m3h = 17.74`), and the repeated
equation removed in both. Details in the conversion logs of the two READMEs.

**Check to make at each import**: solve once more with all the guesses multiplied by 1.05 (`pi` excepted); the solution must
not move.

### SESSION 2026-11-21 → 22 — CoolSolve 0.5 re-baseline + B-22 imports 

Orchestrated with two opencode workers (z.ai `glm-5.3-flash`, opencode `mimo-v2.6-flash-free`; `glm-5.3-flash-free`
no longer exists). GLM did 28 cards; mimo 2 (the shared free quota was out for most of the session). GLM ended on the
**weekly** z.ai limit (reset 2026-11-25 15:25 UTC+8). State at the end:

- **Library: 362 models** (326 verified / 35 blocked / 1 failing; 294 steady, 48 function, 18 dynamic, 2 optimization),
  639 functions. **26 new models CSL-0366 … CSL-0391** (log §8): chemical equilibrium by mass action/Lagrange (+ adiabatic
  variant), humid-air octane flame, the Herold absorption set (double effect, heat transformer, triple effects, two GAX
  cycles, UA single effect, zero-order models, reflux cooler/rectifier), Klein & Nellis thermodynamics (TXV bulb, two-stage
  NH3 desuperheater, H2 tank filling, fire extinguisher, micro compressor), Nellis & Klein heat transfer (LOx Dewar,
  thermoseed, lens, bent beam steady, sensor error, 2-D strip series), Barron Giauque-Hampson exchanger, area-Mach nozzle,
  AHRI 540 compressor map, regenerative Rankine at the optimum extraction (borderline pair with `CSL-0029`, kept).
- **CoolSolve 0.5 re-baseline (C-522):** all 356 targets re-solved, 199 `.sol` regenerated, `COOLPROP_BASELINE` =
  `8eb3b778`; `CSL-0225`/`CSL-0283` re-documented (ideal gases exactly ideal), quality wording of 9 READMEs (C-523).
  Final regression with CoolSolve `main` b90fef3: see the last §8 row.

### SESSION 2026-11-11 — new source `ees_library` (B-22) + domain expansion (B-23); read the 2026-11-08 handover for the library state

The maintainer added `~/Nextcloud/thermo_models/EES_library/` (the F-Chart EES example set,
124 files) and asked for a triage and an exploration of *new domains* for library models
(anything that needs a solver, ideally with substance properties — material strength and
chemical reactions named). Done this session, nothing committed:

- **`sources/ees_library/`** (new): sweep + triage of all 122 EES files
  (`inventory.csv`, `curation.csv`, `make_inventory.py`, README with the **review table**).
  38 `todo` (5 high / 13 medium / 20 low), 79 feature/animation demos discarded, 4 intra
  duplicates, 1 merged companion. Highlights: a **four-method chemical-equilibrium set**
  (ChemEq / LaGrange / min_G / janaf, octane + 120 % air), Blasius and von Karman boundary
  layers, a supermarket system (CAE 1993), 2-D and transient conduction, Curzon-Ahlborn max
  power, gas-spring and spring-piston dynamics, a psychrometric calculator. Three **new
  CoolSolve gaps** surfaced for the register: diagram windows (import policy in the README
  §3), `$Complex` complex-number mode (`Steam_flow vectors`), the EES solid-property
  functions (`Solid-Liquid_Props`, ties into `docs/solid_phase_properties.md`). **Licence
  largely resolved after the triage:** F-Chart's official EES-Community/ees-examples GitHub
  repo publishes the same examples under **MIT** (113 of 121 local files matched) — and holds
  **366 additional files** (331 distinct: Nellis & Klein heat-transfer textbook set, ACHP
  absorption book set, statics with `$Vector2D`, ice properties) plus `ees-examples-raw.zip`
  (280 `.eez` binary originals = stored solutions, tables and provenance for verification),
whose sweep is card **C-519**. **Batch B-22 holds the import cards.**

**Orchestrator decisions, 2026-11-12** (add / defer / duplicate). Licence accepted
for publication: MIT via EES-Community/ees-examples, credit © F-Chart / S. A. Klein.

- **Add** (no library counterpart, or a different level of detail): EEL-025 Blasius
  (done, `CSL-0336`; not a duplicate of the correlation library `CSL-0101`),
  EEL-121 von Karman (done, `CSL-0338`), EEL-110 supermarket bypass (done, `CSL-0337`;
  AirH2O, CAEE 1993; not the R744 booster `CSL-0145`),   EEL-009 2-D conduction field and EEL-117 transient
  plane wall (not the resistance library `CSL-0106`), EEL-058 gas spring (done, `CSL-0339`),
  EEL-106 spring piston (done, `CSL-0342`; not the steady water exercise `CSL-0210`),
  EEL-049 lumped cooling (done, `CSL-0343`),
  EEL-026 effectiveness heat pump (done, `CSL-0344`),
  EEL-014 ideal absorption cycle (done, `CSL-0347`; no rectifier, not `CSL-0249`).
- **Defer**: the combustion set EEL-015/029/030/057/068/069/077 until `CS-GAP-FLUIDS-NASA-SPECIES`
  closes (EEL-015 and EEL-057 are then re-checked against `CSL-0046` / `CSL-0150` before any add);
  EEL-104 solid properties (solid-phase design); EEL-107 velocity triangles (`$Complex`);
  EEL-076 Curzon-Ahlborn and EEL-094 optimum extraction (need Min/Max, or an import at the
  known optimum); the two property calculators EEL-091 and EEL-092 (not system models);
  EEL-105 speed of sound (discarded: the file says the built-in SoundSpeed replaces it).
- **Duplicate-likely, not imported** (equation diff still required before the inventory
  cell is written, card C-517): EEL-034, EEL-099 (Min/Max, deferred with that class).
  Decided 2026-11-14 after an equation diff: EEL-080 duplicate of `CSL-0130` (Churchill
  already there); EEL-095 duplicate of `CSL-0001`; EEL-059 merged into `CSL-0204`,
  EEL-063 into `CSL-0002`, EEL-083 into `CSL-0310`, EEL-096 into `CSL-0001`,
  EEL-108 into `CSL-0191`, EEL-036 into `CSL-0101`, EEL-097 into `CSL-0143`,
  EEL-101 into `CSL-0162`. EEL-014 done (`CSL-0347`).
  EEL-024 done (`CSL-0346`). EEL-115 done (`CSL-0345`). EEL-034 left todo:
  a refrigeration compressor map on `INTERPOLATE2D`, not `CSL-0035`, still blocked by `CS-GAP-INTERP2D`.
- **Domain expansion (B-23, first instalment done)**: domain map, fit criteria and a
  10-candidate table in `sources/domain_expansion/README.md` — EES ecosystem beyond
  thermodynamics (ees-examples, C-519; F-Chart add-on property libraries as CoolSolve feature
  leads), chemical reactions/ChE (Cantera BSD, gated on `CS-GAP-FLUIDS-NASA-SPECIES`; pycse
  GPL — ideas only), material strength (EES Statics + python-mechanics as oracle → authored
  models), propulsion (CEA/RocketCEA as oracle → authored models). Recommendation: raise the
  NASA-species gap priority (unlocks three domains) and decide the authored-models policy.

### HANDOVER of 2026-11-08 (review + B-21 closed; history)

**State (2026-11-08).** 303 models (284 verified / 18 blocked / 1 failing), 623 functions. Full regression on the
current CoolSolve `main` (@9c8a3a4, CoolProp 8eb3b778): 320 targets (284 main + 36 variants), **0 failure** (excl.
`CSL-0009:coolsolve`; the run notes the CoolProp pin changed vs the baselines). The maintainer's commits
`12149ac`…`fd2a6ef` (2026-11-03 → 05: taxonomy v0.3, `CSL-0332`, `$INCLUDE` re-checks, BrineProp) are in and clean;
`build_index` 0 errors, `backlog_stats` clean. **Working tree: only this session's B-21 output is uncommitted**
(`sources/thermo_models/python_refs/C-500.*`, `C-503.*`, the `other-tool` entries of 28 models, this roadmap).

**Done this session (B-21 closed, all three cards):**
- **C-500** (2022-2023 + Aout 2022, 82 scripts): 26 `match` (28 models), 6 `differs` (all diagnosed: 4 statement-data
  variants — Otto/Diesel data, 14-bar extraction Rankine, first-law turbine — and 2 script-side property-reference
  errors: the flame-T script mixes CoolProp HEOS sensible enthalpies with JANAF formation values, 48 K low, while the
  model `CSL-0046` matches the textbook 962 K for octane + 400 % air; the gasoline-exhaust script has the same class
  of mismatch vs `CSL-0266`), 3 `no-model` (none worth a card), 10 `not-comparable`, 36 `duplicate-of`, 1 NumPy-2
  `not-runnable`. **Two C-501 verdicts upgraded to match:** `CSL-0210` (−258.05 kJ) and `CSL-0230` (−155.56 kJ).
- **C-503** (Exam janv 2020, 146 scripts): all are per-student copies of one tri-generation exam question
  (`ThAp_R12E01` family) with randomised data — 74 `duplicate-of` their `_corr`, 60 `no-model` (assembled system, no
  library counterpart — consistent with C-501), 12 `not-runnable`; anonymised throughout; **no verification entries
  and no import cards**. The glmfree lane CSV was reviewed, spot-checked (3 re-runs) and adopted; the `.md` written here.
- **C-502**: `other-tool` added to `verification.checks` (+ reference line + README *Verification* paragraph) of the
  28 matched models: C-501's 20 + `CSL-0210`, `CSL-0230`, `CSL-0182`, `CSL-0055`, `CSL-0065`, `CSL-0228`, `CSL-0229`,
  `CSL-0248`. No `differs` row indicted a model; nothing else edited.
- Worker lanes `glm` (C-500, t264) and `glmfree` (C-503, t266) were stuck `limited` since 2026-11-03 — both tasks
  aborted, the partial C-503 output salvaged as above, C-500 redone in-session.

**Open items after this session (for the maintainer, in rough order).**
1. Commit the B-21 output (D9); then the library backlog is *fully* exhausted (only `skip` rows remain in every source).
2. P6.3: tag the library at the next CoolSolve release (`origin/main` is at `7e8677e`; the local `main` is 1 commit
   ahead — `fd2a6ef` BrineProp — push first).
3. P6.0 maintainer track (printed by `build_index.py`): figures for ~300 runnable models, `TBD` authors in ~80 models,
   4 over-long verification summaries (`CSL-0331`, `CSL-0130`, `CSL-0282`, `CSL-0296`), `CSL-0044` `coolsolve_version`
   format, 3 one-way `related` links (`CSL-0266→0058`, `CSL-0277→0221/0223`).
4. P1.8 (cross-source map) and P1.9 (function backlog) are the only unchecked Phase-1 items; both are de facto mostly
   covered by B-09/B-10/B-16/B-18 — either write the summary card and tick, or drop with a note.
5. Still open from 2026-11-03: CoolSolve `fix/ad-pow-negative-base` review, `CS-GAP-USER-STRING-FUNC`, TrustRegion
   fallback after Newton (`CSL-0217`), the adaptations of `CSL-0326/0312/0155`, borderline pairs `CSL-0226/0295` and
   `CSL-0032/0227`, TESPy `FuelCell` heat sign (report upstream), `CSL-0116` catalogue table (`ZH38K4E-TFD`).
6. Phase 4C research models and Phase 5 (CoolSolve side) unchanged.

### HANDOVER of 2026-11-03 (sessions of 2026-11-02 → 03; history; read the 2026-11-08 handover first)

**State (2026-11-03 12:00).** 302 models (277 verified / 25 blocked / 0 failing), 620 functions; kinds 250 steady / 46 function / 5 dynamic / 1 optimization.
Regression: 314 targets (277 main files + 37 variants), 0 failure. The backlog is exhausted: the only `todo` inventory rows left are `skip` rows.
**Nothing committed** since `326532b`: modified `roadmap.md`, `docs/taxonomy.md`; new `sources/thermo_models/python_refs/` (C-501).
CoolSolve (`~/git/CoolSolve`, `main` @`2dc1367`): only the register `docs/model_library_support.md` is modified (evidence lines, new rows).

**Done** (§8 log rows of 2026-11-02/03):
- B-19 closed: TESPy v0.12 and LaboThapPy branches triaged (C-460/C-461); `CSL-0330` curved-duct/helical-coil HTC (unmerged branch `Basile_Chaudoir`);
  re-checks against upstream fixes: `CSL-0125` (pump similarity, adapted), `CSL-0130` and `CSL-0316` (two-phase density, adapted); `CSL-0327/0328/0326` faithful
  powers restored after the `CS-BUG-PROC-NEG-POW` fix. `CSL-0331` engine cylinder count (C-237; native blocked by new `CS-GAP-HEATING-VALUE`, variant verified).
- **`CSL-0217` runs only with the TrustRegion solver** (`coolsolve.conf: solverPipeline = TrustRegion` + the shipped `.initials`; stated in the README and the
  `.eescode` header). Regression introduced by CoolSolve `b26946d` (Newton used to stop on a NaN derivative and hand over to TrustRegion); bisected `eb797fe` OK.
- B-20 closed: `tools/move_model.py` (C-490), README completeness of 23 models (C-492).
- **Taxonomy v0.3 plan, ready for the maintainer's decision:** one file [docs/taxonomy.md](docs/taxonomy.md) (replaces the proposal, the plan CSV and the
  categories note: rules, tree with counts, the full `taxonomy.json`, the 259-row move table). 12 top categories (3 flat: buildings, renewables, energy_systems),
  57 leaves of 2–7 models, sized for the HTML library and the 2-level CoolSolve GUI menu. `tools/move_model.py --plan docs/taxonomy.md` reads it directly
  (also writes the new `taxonomy.json`). Applied on a scratch copy only: `build_index` 0 errors, regression 314 targets, 0 failure. Judgement calls to confirm
  are listed in the plan (§2): `CSL-0326`, `CSL-0147`, `CSL-0058/0266`, `CSL-0323`, `CSL-0186`, `CSL-0010/0169/0270`.
- B-21 started (independent Python references of the course *thermodynamique appliquée*, notes `~/llm/scripts/csl/b21_pyref.txt`): C-501 merged
  (96 scripts: 20 match, 5 differs — all other statement data, no model bug; `R07E02` vs `CSL-0029` re-checked by the orchestrator: not comparable).
  **Anonymity rule (maintainer, 2026-11-03):** exam scripts are used without any student name ("<folder>/exam script <n>", credit "Thermodynamics
  Laboratory, University of Liège").

**In progress (worker lanes, not merged).**
- C-503 (Exam janv 2020, 146 scripts) — glmfree, task `t266`, lane `~/git/csl-lanes/glmfree`. `C-503.csv` partly written (anonymised so far);
  the free model is rate-limited every few minutes, the supervisor retries.
- C-500 (2022-2023 + Aout 2022) — glm, task `t264`, lane `~/git/csl-lanes/glm`; no output yet. **glm-5.3-flash weekly quota exhausted**, quoted reset
  2026-11-04 15:25 UTC+8 (≈ 08:25 CET): the supervisor resumes it automatically.
- On completion: `oc-orch.py result tN`, `csl.py check LANE`, check that no student name appears in the csv/md, spot-check the `match`/`differs` rows
  against the scripts, then `csl.py merge LANE` and `csl.py tick`. Then C-502 (apply `other-tool` to the `match` rows; C-501 match list:
  `CSL-0044/0225/0003/0048/0214/0283/0053/0282/0186/0184/0236/0059/0004/0015/0054/0061/0063/0056/0045/0058`).
- Stop everything with `python3 ~/llm/scripts/oc-orch.py down` (the lanes keep their files).

**For the maintainer.** (1) ~~Taxonomy v0.3~~ applied 2026-11-03 (not committed): review `git status`, look at the GUI Library menu, commit, and tag the library at the next CoolSolve release (P6.3).
(2) Still open from 2026-11-01: CoolSolve `fix/ad-pow-negative-base` review, `CS-GAP-USER-STRING-FUNC`, the adaptations of `CSL-0326/0312/0155`.
(3) Consider making TrustRegion a fallback after Newton in CoolSolve's default pipeline (`CSL-0217`). (4) Borderline pairs to decide (keep both or merge):
`CSL-0226`/`CSL-0295` (turbojet without/with afterburner) and `CSL-0032`/`CSL-0227` (condensers). (5) TESPy `FuelCell` heat sign (`CSL-0323`) confirmed upstream,
not fixed: report it. **Workers:** only glm-5.3-flash (z.ai) and glm-5.3-flash-free (opencode) are usable; the other free models were unusable
in the benchmark; no Sonnet sub-agents at the maintainer's request (2026-11-02), at most two workers at a time.

### HANDOVER of 2026-11-01 — review of the failing and modified models (history; read the 2026-11-03 handover first)

The 6 failing models and the modified one were reviewed one by one (decision rule of the maintainer: missing feature →
blocked; no convergence even with Try Harder → failing + diagnosis + CoolSolve hints in the README; converges only with
Try Harder → document it; original not right → adapt, mark as adapted, verified). Nothing committed in the library.

| Model | Before → after | Finding |
|---|---|---|
| `CSL-0202` Roots compressor | failing → **verified (adapted)** | The 5 cm inlet orifice cannot pass the fresh-charge flow (choked at 0.463 < 0.505 kg/s): no solution. The author's commented area 0.004601 m² is used; 43/50 stored EES values within 1e-3 (the 7 others: area + non-physical stored throat state). Needs `.initials` (else Try Harder). |
| `CSL-0275` V6 engine | failing → **verified (adapted)** | Exercise-3 branch over-determined by one identity (`MM_mixt = x_f*MM_f + x_a*MM_a`); commented out in the main file, `_coolsolve` variant removed (identical `.sol`). |
| `CSL-0078` brine heat pump | failing → **verified (adapted)** | The import had assigned `P_ev`, `P_cd`, `M_dot_r` (unknowns of the original). Removed; the 76-var block converges from CoolProp-consistent initials (Try Harder from the EES values). First-law error of the original fixed: internal power on `M_dot_s_cp` (leakage recompressed), 124 W balance gap closed. Remaining 2–6 % vs EES = the EES 7.888 R407C model. `_coolsolve` variant removed. |
| `CSL-0319` R22/R407C | modified → **verified** | The 16 % R407C gap is the EES 7.458 R407C model: CoolProp's pseudo-pure R407C and its R32/R125/R134a mixture model agree within 1.5e-4 (refrigerating effect 86.8 vs EES 76.6 kJ/kg). Balances and Carnot limits checked. |
| `CSL-0326` thermosyphon | failing → **verified (adapted)**, 2nd review | 1st review: iteration-0 SingularJacobian = `CS-BUG-PROC-NEG-POW` (fixed on CoolSolve branch **`fix/ad-pow-negative-base`**, commit `b26946d`, not pushed/merged; plus the garbled singular-Jacobian dump) and 11 translation unit/state errors. 2nd review, source physics wrong: Lienhard–Eichhorn **CHF used as an HTC** (two-phase rows pinned at the CHF) → forced convection + Rohsenow (the authors' own constants) capped at the CHF; one cold velocity from the outlet vapour density (oil code) → continuity per row; `nozzle()` violates continuity; per-tube balances with the whole bank flow; ESDU limits are fluxes labelled W. Full model converges (initials from a row-by-row marching; ~10 min per solve, dense AD). Design flags: row 1 at the entrainment limit, heat pipe 5.5 K below water Tc. |
| `CSL-0312` off-design ORC | failing → **verified (adapted)**, 2nd review | 13 errors: source — Amalfi mass flux (whole flow in one channel, ×500), Amalfi vapour conductivity, boiling number, **no CoolProp surface tension for R1233zd(E)** (Kondou 2015 added), friction ×1000, condenser gravity sign, evaporator amplitude 0.15 mm 'to adjust', conductivity with R1234ze(E) constants, expander su2 reset (energy not conserved), γ guard; translation — **trig arguments in radians** (CoolSolve uses degrees: HTC ×1/8), evaporator water-node sign, LMTD guard. Converges (57 iterations from the shipped initials); balances closed; source operating point: expander at 4.5× nominal flow. |
| `CSL-0155` inverter heat pump | failing → **blocked** (`CS-GAP-USER-STRING-FUNC`, new) + verified `_coolsolve` variant, 2nd review | Corrections: frost sign, crankcase heater in the wall balance, **condenser ε-NTU had no physical root** (mean temperature weighted at the 177 °C discharge) → mean condensing temperature as in `CSL-0078`, **fan cubic had a spurious 2nd root** (η 0.99, 926 W) → valid branch. Numeric model converges (decomposition + continuation); native file then stops at user string FUNCTIONs (labels). Air side matches EES (4776/4778 m³/h, fan 92.8/92.9 W). |

**For the maintainer.** (1) Review and merge CoolSolve `fix/ad-pow-negative-base` (worktree in the session scratchpad, branch
in `~/git/CoolSolve`; tests `[neg-pow]`, `[autodiff]`, `[library-gaps]` pass); then close `CS-BUG-PROC-NEG-POW` in the register and
re-check `CSL-0327` (powers written as products because of this bug; `CSL-0326` now uses products too). (2) Decide whether to implement
`CS-GAP-USER-STRING-FUNC` (would unblock `CSL-0155`'s native file) and review the adaptations of `CSL-0326`, `CSL-0312`, `CSL-0155`. (3) EES 7.4–7.8 R407C properties are off near the suction and
near the critical point (`CSL-0078`, `CSL-0319`, `CSL-0260`): compare R407C models against CoolProp, not against old EES runs.
(4) New register rows (CoolSolve working tree, uncommitted): `CS-BUG-GUESS-INFER` (default guesses: T/P/h types recognised only for bare property-call arguments and `X = Property(...)`; K temperatures, CALL arguments, linear relations get 1.0), `CS-BUG-NONFINITE-START` (pipeline keeps iterating on ‖F‖ = inf), root cause added to `CS-BUG-UNIT-VOLUME` (`volume` mapped to density: wrong label **and** wrong guess, ×10⁶ for liquids), fix note on `CS-BUG-PROC-NEG-POW`. (5) Source issues to report upstream (LaboThapPy `f03f7f47`): `nozzle()` critical area without the 0.5787 factor (casing
velocity violates continuity), `cp_H` read from the wrong AbstractState in `equ_syst`, CHF-based `ext_conv_boil`.

### HANDOVER of 2026-10-31 (history)

**State (20:15).** 300 models (270 verified / 23 blocked / 6 failing / 1 modified); kinds 248 steady / 45 function / 5 dynamic / 1 optimization.
Full regression at 20:30 (300 models): 307 targets (271 main files + 36 variants), 0 failure (CoolSolve 0.4.0@9768373, excl. `CSL-0009:coolsolve`).
Nothing committed; the CoolSolve register (`~/git/CoolSolve/docs/model_library_support.md`) is modified (new rows `CS-BUG-PROC-NEG-POW`, `CS-GAP-INDEX-VAR`, evidence lines).

**Done today** (§8 log rows of 2026-10-31): B-15 closed (C-316 → `CSL-0276`, C-341 → variant of `CSL-0072`, C-349 merged into `CSL-0062`, C-350 → `CSL-0310`);
B-16 closed (C-352 triage; `CSL-0312` failing off-design ORC, `CSL-0313` two-stage NH3 heat pump, `CSL-0314` Baumann turbine, `CSL-0315` Cecchinato UA,
`CSL-0316` Idelchik elbows, `CSL-0317` pseudo-critical properties, `CSL-0318` Cordier); B-17 (C-370…C-372: the last 152 `thermo_models` rows triaged with the
novelty rule → only `CSL-0319` R22 chiller + R407C heat pump (modified), `CSL-0320` R12 tank discharge, and variants of `CSL-0202`, `CSL-0158`, `CSL-0007`);
B-18 (C-373: last LaboThapPy/TESPy/ThermoCycle/CSX rows → `CSL-0321` shell-side htc, `CSL-0322` PCHE htc, `CSL-0323` electrolyser + fuel cell (two rows in one
model), `CSL-0324` zeotropic propane/isobutane heat pump, `CSL-0325` CO2 two-phase ejector, `CSL-0327` axial turbine losses, `CSL-0328` radial machine losses,
`CSL-0329` solar ORC (blocked, `CS-GAP-INDEX-VAR`)); reviews C-160 (scripted) and C-139 (taxonomy proposal, below); re-checks C-451/C-452 (`CSL-0158`, `CSL-0131` → verified).
Orchestrator pruning: TSP-033 (exergy one-liner) discarded, TSP-024/025 combined, TM-0376 merged into `CSL-0186`.

**Open queue.** (1) C-447 merged at 20:15 as `CSL-0326` thermosyphon HX, status *failing* (3421 eq., CoolSolve cannot converge it even with the 3-row
companion; correlations checked standalone) — maintainer: keep as failing or drop with `drop_model.py`. Library: 300 models. (2) Taxonomy v0.3 proposal
[docs/taxonomy.md](docs/taxonomy.md) (single plan, revised 2026-11-03: 12 top categories, 57 leaves of 2–7 models) — maintainer decision, then a T-MOVE card. (3) The backlog is exhausted except `skip` rows and C-237
(`LowerHeatingValue(H2)`); next work = re-checks of blocked/failing models after CoolSolve fixes, figures, the maintainer items below.
(4) Free-model benchmark (results in `~/llm/opencode-model-comparison.md`): glm-5.3-flash-free qualified with caveats (4/5); flint rejected (2/5); beam rejected (copied the
reference from another lane); deepseek-v4.1-flash unusable; big-pickle, nemotron-3.5-super-vl, mimo not yet tested (no probe reply on 10-31).

**For the maintainer.** `CSL-0319`: R407C side −16 % vs EES (refrigerating effect 20 °C dew → 77 °C bubble +13 % in CoolProp) — check in EES/REFPROP.
`CSL-0310` vs the nozzle blocks of `CSL-0199/0207/0234` (borderline pair). Source bugs to report upstream: LaboThapPy `stepsmoother` argument order (`CSL-0316`),
`r4**b4` in the radial-turbine passage loss (`CSL-0328`), zigzag PCHE formula (`CSL-0322`), TESPy `FuelCell` heat sign (`CSL-0323`, not checked by the orchestrator).
R245fa viscosity differs by 12 % between CoolProp 8.0.0 and CoolSolve's 8.1.0dev (seen in C-448). `CS-BUG-LOOKUP-WRITE` is closed but lookup writes stay
unsupported (`CSL-0262` blocked): an open gap row may be clearer.

**Workers and incidents.** Supervisor and `opencode serve` stopped at 20:35 (restart: `python3 ~/llm/scripts/oc-orch.py up`). glm-5.3-flash back after the weekly reset; 5-hour windows hit at ≈ 06:20 and ≈ 12:00 and 17:40. Free models answered only intermittently
(quota now looks per model). Claude Sonnet sub-agents worked as the fallback worker in lane `sonnet` (`~/llm/scripts/csl/sonnet_prompt.py`): 20 cards, reliable,
but one deleted `~/git/csl-lanes` with an `rm -rf` on an absolute path (lost: an in-progress glm lane and the `_results` archive) → DELETION RULE in
`base_prompt.txt`, results archive moved to `~/.local/state/opencode-orch/csl-results/`, `bench_c10_prep.sh` reads its reference from git.

### HANDOVER of 2026-10-24 (end of the session of 2026-10-21 → 24; history)

**State.** 280 models (252 verified / 24 blocked / 4 failing), 468 functions. Regression with CoolSolve 0.4.0 (`main` @`9768373`, CoolProp pin `75af7816`):
285 targets (252 main files + 33 variants), 0 failure (excluding the slow `CSL-0009:coolsolve`). The maintainer committed the library as `79c315b` during the session; only this `roadmap.md` is modified afterwards. The CoolSolve register
`docs/model_library_support.md` (new rows, see below) is **modified and uncommitted** in `~/git/CoolSolve`, which is on `main`, pulled and rebuilt; its build dir is `build/`, cmake from a venv:
`python3 -m venv v && v/bin/pip install cmake`, then `PATH=v/bin:$PATH make -j10 coolsolve` in `build/`). The library was fast-forwarded to `origin/main` @`bfc71a9` at the start
of the session (it held the CoolSolve re-checks of 2026-10-18). No worker is running, the supervisor is stopped and `opencode serve` was killed; the heartbeat cron was deleted.

**Done in this session** (log rows in §8; all merged with `csl.py merge`, ticked with `csl.py tick`):
- CoolSolve updated, full regression, T-RECHECK of the 19 blocked/failing models (C-277): none changes status with 0.4.0.
- New source `sources/ext_leads/` (the maintainer's two TESPy notebooks + list of repositories): `CSL-0250` cascade geothermal→DH heat pump (+ ammonia variant), `CSL-0251`
  R245fa HTHP, `CSL-0252` two-stage ORC (KCORC), `CSL-0253` zeotropic/transcritical HTHP (blocked: `CS-GAP-FLUIDS-R1336MZZ`, R365mfc variant), `CSL-0254` DTU recuperated Brayton HTHP.
  4 leads were duplicates of existing models. **Credits rule (maintainer, 2026-10-22):** no model is put on hold for a missing licence — authors from the repository history,
  permanent link with the commit, licence field "No LICENSE file in the original; credited and linked" (never "MIT" for such a source). The authors/licence of the two notebooks of
  `CSL-0250` are credited to the KCORC exercise (F. Witte, A. Steinhauer); the maintainer may want to correct.
- B-15 (ULiège `high`/`medium`): `CSL-0260`…`CSL-0311` (≈ 30 models, see the log) — new registered items: `CS-GAP-FLUIDS-R1336MZZ`, `CS-GAP-HX` (EES `HX` function),
  `CS-BUG-EXTRACT-NAME-CHARS`, extra evidence on `CS-GAP-CHEM-EQUIL`, `CS-GAP-FLUIDS-ALIAS`, `CS-GAP-FLUIDS-NASA-SPECIES`, `CS-GAP-IDEAL-GAS-MODEL`, `CS-BUG-EXTRACT-FMT-BYTE`.
- **Novelty rule** (maintainer, 2026-10-22; §2 and `docs/model_workflow.md` §2): every model must bring something new and specific. Applied: `CSL-0297` (FluidProp ORC), `CSL-0231`, `CSL-0198`, `CSL-0179`
  dropped (tool `~/llm/scripts/csl/drop_model.py`), `CSL-0300` (ideal supercritical Rankine) built then not imported, 15 queued cards merged/discarded by pre-screen
  (`~/llm/scripts/csl/audit.py --lib | --cand TM,…` = equation overlap), 8 LaboThapPy/TESPy rows discarded/merged by the orchestrator (LTP-001/004/008/010, TSP-019/020/028/029).
  Workers must write a README section *Niche* and name the nearest model.

**Open queue (in order).**
1. B-15, 4 cards left (`[ ]` lines of §6): C-316 valve overlap (TM-0242), C-341 brine pump ParamID (TM-0486; check against `CSL-0072`), C-349 Aug-2022 Q6 (TM-0462; same exam example as
   `CSL-0228/0229/0248`: probably `merged`), C-350 isentropic nozzle with critical pressure (TM-0002; check `CSL-0190`/`CSL-0118`). Dispatch: `cd ~/llm/scripts/csl && python3 nextcard.py LANE std`
   (state of dispatched cards: `b15_state.json`; remove an entry to re-dispatch).
2. **C-352 T-PLAN** of the remaining LaboThapPy/TESPy `medium` rows (≈ 15 + 15 after the pre-screen) — notes ready in `~/llm/scripts/csl/b16_plan.txt`; dispatch with
   `csl.py dispatch mimo C-352 "T-PLAN LaboThapPy+TESPy medium → sources/labothappy, sources/tespy" --extra-file b16_plan.txt`; the worker proposes translation cards from C-360 (novelty rule applies).
   Expected keepers: TSP-004 (Baumann wet-expansion), TSP-013/032 (sectioned HX, UA part load), TSP-038/041/045/052 (two-stage NH3 / ground-coupled / screw-map heat pumps),
   TSP-043 (CCPP with district heat), LTP-015/016/021/031 (fin-tube HX, Bell MB, PCM storage, Han plate dp), LTP-049, LTP-057/058/059 (off-design ORC, CO2 cycles).
3. Reviews `C-160` (B-11) and `C-139` (taxonomy at M2: the library has 280 models; propose splits of crowded categories — `fundamentals/processes`, `cycles/engines`, `components/compressors`).
4. Remaining `thermo_models` rows are `low` priority (≈ 150) — apply the novelty pre-screen before any card; most are expected to be duplicates.
5. Figures (maintainer task, `build_index.py` lists the runnable models without figure), authors `TBD`, the borderline pairs below.

**Workers and quotas (read before dispatching).**
- **z.ai `glm-5.3-flash`: WEEKLY limit exhausted, reset 2026-10-28 15:25 (quoted; possibly UTC+8).** Before that every 5-hour window gave ≈ 1–2 h of work (a card = 10–40 min); the supervisor retries by itself.
  Probe: `bash ~/llm/scripts/csl/probe.sh zai-coding-plan/glm-5.3-flash 0`.
- opencode free: only `mimo-v2.6-flash-free` is usable (bunny, muse, ling are gone; **one free worker at a time**). Its allowance is ≈ 1–3 h of work per day, then "Free usage exceeded" for many hours (retried every 10–30 min).
  `opencode serve` must be restarted after an `opencode upgrade`; start everything with `python3 ~/llm/scripts/oc-orch.py up` (supervisor + server), stop with `down` (+ kill the server by PID).
- Free workers can be unreliable on hard cards (they fabricate gaps/verification): review every `check` + `result` (the orchestrator loop of the 2026-10-09 handover below), reproduce every new gap claim with a 3-line file.
- **A Claude orchestrator only acts while a turn is open**: the cron heartbeat did not fire in this app, finished cards waited for hours. Stay inside the turn with `~/llm/scripts/csl/waitfinish.sh 590`
  (returns when a task finishes) and process each result at once.
- A worker stopped by a limit may have left a complete lane: `csl.py check LANE`; if the folder, `.sol` and inventory row are done, `oc-orch.py abort tN`, `csl.py merge LANE`, finish the bookkeeping by hand.

**Borderline pairs left to the maintainer** (same method, other data or level; decision: keep / merge / drop with `drop_model.py`): `CSL-0203`/`0240` (dimensionless-polynomial pumps),
`CSL-0063`/`0064` (moist-air mixing), `CSL-0199`/`0207` (turbo-expander exercise and its identification), `CSL-0157`/`0269` (R717 compressor catalogues), `CSL-0006`/`0263` (fuel-oil boiler),
`CSL-0007`/`0260` (scroll compressor ± reed valve), gas-turbine series `CSL-0200`/`0218`/`0220`/`0293`/`0296`/`0050`, `CSL-0028`/`0292` (room air conditioning, two closures),
`CSL-0185`/`0277` (diesel injection), `CSL-0273`/`0274` (two solutions of the same engine exam).

**Questions for the maintainer.** (1) Authors and licence of `CSL-0250` (credited to F. Witte and A. Steinhauer of the KCORC exercise; the draft notebooks are not in that repository);
the KCORC and DTU repositories have no LICENSE (credited and linked as decided). (2) The new register rows (`CS-GAP-HX`, `CS-GAP-FLUIDS-R1336MZZ`, `CS-BUG-EXTRACT-NAME-CHARS`) are in the CoolSolve
register (uncommitted). (3) Whether Claude sub-agents may be used for the `[hard]` cards while glm is out. (4) The 4 over-long or borderline verification statements were shortened; `CSL-0044` still lacks a commit in `coolsolve_version`.

### State of 2026-10-18 (CoolSolve v0.4 preparation)

- Re-checks of the closed CoolSolve gaps (rounds 3 and 4, CoolSolve 0.3.0@4798e2b) are done: 33 models changed or added
  (log lines of 2026-10-18 in §8). 228 verified, 16 blocked, 3 failing; the native file is now the verified file of
  `CSL-0035`, `CSL-0043`, `CSL-0046`, `CSL-0072`, `CSL-0075`, `CSL-0079`, `CSL-0080`, `CSL-0115`, `CSL-0152`, `CSL-0153`,
  `CSL-0154`, `CSL-0157`, `CSL-0159`, `CSL-0160`, `CSL-0164`, `CSL-0188`, `CSL-0223`, `CSL-0012` (variants deleted).
- New model `CSL-0249` (ammonia-water chiller) needs CoolSolve `feat/nh3h2o` (not merged into `main`, under review:
  CoolSolve `docs/nh3h2o_review.md`).
- Decisions left to the maintainer: `CSL-0075` (`Gamma` 1.4095 from CoolProp's `cv`, 3.3e-04 from the EES `Di_dph`),
  `CSL-0146` (deviation from the Ebsilon table 5.7e-03 since constants below 1000 Pa are no longer clamped, above the
  5e-03 bound of the source test), `CSL-0069` (level 2 kept although it now converges from the default guesses),
  `CSL-0080` (the native default operating point is the stored EES one), `CSL-0044` (`coolsolve_version` without commit).
- The working tree of the library is not committed.

### Where to resume (HISTORICAL handover of 2026-10-09/15 — the orchestrator loop and the lessons below still apply; the current state is the HANDOVER of 2026-10-24 above)

- **State (2026-10-15):** B-01 … B-10 and **B-12 are closed** (review `C-193`
  done). **Open: B-11** — `C-156` (`CSL-0164`) and `C-157` (`CSL-0165`) are done. Next: the review `C-160` and the taxonomy review `C-139`
  (M2, P6.2; the library has 244 models). Done this session (2026-10-12 → 15, workers `space-bunny-free` and
  `glm-5.3-flash`, never more than one free worker at a time): `C-178`…`C-182`, `C-184`…`C-192` (`CSL-0133`…`CSL-0137`,
  `CSL-0139`…`CSL-0147`), `C-140` (`CSL-0148`), `C-146` (`CSL-0154`; native file blocked by `CS-BUG-DUPLICATE-INDEX-EXPR`,
  still reproduced with CoolSolve @3a5d5ce, verified `_coolsolve` variant), `C-193`. Worker notes: `b11_extra.txt` /
  `b12_extra.txt` in `~/llm/scripts/csl/`.
  - **Environment of 2026-10-12/15 (CoolSolve itself was not modified):** CoolSolve rebuilt with CoolProp pinned to
    `75af7816` and pulled to `main` @`3a5d5ce` (has `nDay_`, `CS-BUG-PI-FUNCTION`, `CS-GAP-COLEBROOK`, array ranges,
    `CS-BUG-NO-SOL-DELETE`); cmake comes from a venv (`scratchpad/venv`; the old Anaconda path no longer exists), build
    dir `CoolSolve/build` (old one in `/tmp/claude-1000/build_old_oct5`). Full regression at 12:50 on 2026-10-15: 166
    targets (130 main files + 36 variants), 0 failure, excluding the slow `CSL-0009:coolsolve`. Baselines of `CSL-0113`,
    `CSL-0124` and `CSL-0153:coolsolve` were recomputed (they carried `g#` = 1 in the Kuo function, `CS-BUG-PI-FUNCTION`):
    `CSL-0113` is now 0.8 % from EES instead of 5.6 %, and the "errors of the original" analysis of `CSL-0124`/`CSL-0153` was
    re-run and confirmed (their READMEs updated). `solar_geometry_sun_path.sol` had been deleted by the old binary's
    `--no-sol` bug and was restored from git.
  - **Status and verification (decision D15, §4):** `runs` was merged into `verified`; every model has
    `verification.summary` and `verification.checks` (spec: `docs/taxonomy.md`). The summaries of the 156 models existing on
    2026-10-14 were produced by an evidence-checked pipeline (agents write proposals with verbatim quotes from a dossier of each
    model's own documentation, a script rejects unsupported numbers/names/tags, a second script applies them; scripts and
    dossiers are in the session scratchpad, not in the repository). **Lesson: Haiku agents wrote false verification text
    (e.g. "compared with the EES stored solution" for the `ht` models); Sonnet with the checker was reliable.** The summaries of
    the models added after that date (`CSL-0140`…`CSL-0148`, `CSL-0154`) were written by the workers and spot-checked, not
    pipeline-checked. `build_index.py` only warns about a missing summary or an unknown tag: make it an error when no
    worker is running.
  - **Orchestrator issues met (also in `~/llm/skill-opencode-orchestrator.md`):** (1) after `opencode upgrade` the free
    models were rejected by the running `opencode serve` ("free tier can only be used from within OpenCode") although
    `opencode run` worked: `oc-orch.py down --server` did not stop the old process, `kill <pid>` + `oc-orch.py up` fixed it
    (the probe `probe.sh` goes through the CLI and cannot see this); (2) the free quota of `space-bunny-free` is a daily allowance of ≈ 40 min to 1 h of work (≈ 40 min on 10-14 from 22:03: five cards;
    limited again on 10-13 at 07:07; on 10-15 it was back at 12:51 and limited again shortly after `C-146`), and
    `glm-5.3-flash` has a 5-hour window (`C-191` hit it seven times between ≈ 09:00 and 12:45 on 10-15; quoted reset 19:25,
    which looks like UTC+8, i.e. ≈ 13:25 local — a probe at 12:52 still answered `LIMITED`); (3) on 2026-10-15 the machine thrashed (swap, I/O pressure 89 %): the opencode server stuck in `D` state, the ledger
    locked, `oc-orch.py beat` hung; it recovered by itself; (4) a worker interrupted by a server kill goes `failed`
    ("session idle mid-turn"): `oc-orch.py retry tN`; (5) a worker that hits the glm 5-h limit mid-card may leave a complete
    model in its lane: the orchestrator merged `C-191` (`CSL-0146`) by hand and set the inventory row itself.
  - After that: plan the next batches from the backlog (`thermo_models` medium, LaboThapPy/TESPy medium) with a
    T-PLAN card as C-137/C-138 did (notes `b11_plan.txt`, `b12_plan.txt`).
- **Work stopped by the maintainer on 2026-10-15 (≈ 13:25).** No task is running, the supervisor and the event watchers
  are stopped (`python3 ~/llm/scripts/oc-orch.py up` restarts the supervisor; the opencode server may still run, kill it by
  PID if needed). Partial attempts are archived in `~/git/csl-lanes/_results/`. `C-156` (`CSL-0164`) was
  imported in the working tree on 2026-10-15 (the aborted bunny lane was not used). Next free IDs: `CSL-0249`, card `C-275` (`CSL-0246`/`C-272` done; `CSL-0211` stays unused; `CSL-0247`/`C-273` and `CSL-0248`/`C-274` in flight). CoolSolve binary mtime 00:54, built from `6c1755b` (HEAD). **Nothing is committed** (≈ 200 changed files since the commit of
  2026-10-09: the new models, cross-links, the `verification` field of every model, tools, docs, roadmap).
- **Worker availability:** probe before dispatching with `bash ~/llm/scripts/csl/probe.sh <model> 0` (CLI only: also
  dispatch for real to see whether the server path works). glm: back at ≈ 13:25 local (reset quoted 19:25 UTC+8); free
  models: daily allowance, expect them to work again the next morning; bunny was gated until 16:20 when work stopped.
- **Queue for the next session (in order):** reviews `C-160` (B-11, scripted: build_index, backlog_stats, test_models,
  inventory cross-check, as `C-193`) and `C-139` (taxonomy at M2: propose splits of crowded categories; maintainer decides).
  Then plan the next batches (T-PLAN card) from `thermo_models` medium (≈ 154 candidates) and LaboThapPy/TESPy medium.
  Routing: [hard] → glm-5.3-flash, [std] → the one opencode worker (bunny, else muse) or glm when the free quota is out.
- **Worker models, in order of priority** (details, benchmark and lessons:
  `~/Nextcloud/llm/opencode-model-comparison.md`):
  1. z.ai `glm-5.3-flash` — main worker, given the hardest cards (maintainer, 2026-10-07: **never the full
     `glm-5.3`, only the flash model**);
  2. opencode `space-bunny-free` — best free worker; check its gap claims and its header length.
  **Only one opencode (free) worker at a time (maintainer, 2026-10-07/08): space-bunny or muse-spark** — the free
  quota is shared by all free models of the account. Replacements only: `mimo-v2.6-flash-free`,
  `longcat-2.5-preview-free`, `ling-3.1-flash-free` (qualified by the C-10 benchmark), `muse-spark-1.3`.
  Not to be used: `nemotron-3-ultra-free` (fabricated a model), `nemotron-3.5-lightning-free` (overwrote an
  inventory, false gap), `fledge-alpha-free`, `ling-3.0-flash-fin-free` (unavailable). A new model runs the C-10
  benchmark first (`bench_c10_prep.sh`, scored by `bench_score.py`).
- **Lanes:** the cards run in isolated lanes, one per worker model (`~/git/csl-lanes/<lane>`: a copy of the library
  + a CoolSolve folder of symlinks with a private `docs/`), merged 3-way into the main trees by
  `~/llm/scripts/csl/csl.py merge`. `roadmap.md` and the generated index files are never merged from a lane; stray
  files outside the library folders are ignored; **source inventories are merged row by row** (only the rows a
  worker changed; row deletions and decision resets are ignored and logged). IDs are pre-assigned in the card lines.
  The supervisor is capped at 2 parallel tasks (`oc-orch.py config --max-parallel 2`: glm + one opencode worker).
- **Orchestrator loop per card:** `csl.py check <lane>` (folder, **header lines** — rule ≤ ≈ 20, flagged > 25 —,
  build_index, test_models, files changed) → for ULiège imports `src_check.py TM-xxxx <folder>` (equation overlap
  with the extracted EES source, zip members handled, + `compare_solution.py` summary) → review new register rows
  (`diff` of the lane register with the main one: duplicates are folded into the existing ID, rows without
  valid-EES evidence move to §8, cheap claims are reproduced with a 3-line file) → `csl.py save` → `csl.py merge` →
  `ls models/*/*/*/*.lane-*` (conflicts) → `csl.py tick C-xx "C-xx \`CSL-xxxx\`" "<result>"` → next dispatch.
  Corrections go back to the same worker with `oc-orch.py send <task> "<message>"` (it keeps its context).
  Waiting: `cd ~/llm/scripts/csl && python3 wait_event.py; python3 ../oc-orch.py beat; bash glm_probe.sh 30` in the
  background (never kill it with `pkill -f` on a pattern that matches the calling shell).
- **Pending CoolSolve suggestions** not in the register: §8 *Unverified by a reviewer* of
  `~/git/CoolSolve/docs/model_library_support.md`. Bugs reproduced by the orchestrator in this run (priority for a
  CoolSolve agent): `CS-BUG-PI-FUNCTION` (`pi` = 1 in a body, silent), `CS-BUG-CONVERT-UNIT`
  (`convert('lbm/hr','kg/s')` = 1), `CS-BUG-DUPLICATE-INDEX-EXPR` (`T[i+1]` in DUPLICATE), `CS-BUG-DUPLICATE-VAR-BOUND`
  (DUPLICATE with a variable bound dropped), `CS-BUG-NO-SOL-DELETE`, `CS-BUG-LOOKUP-WRITE`,
  `CS-BUG-IMPLICIT-PROC`, `CS-BUG-NEWTON-CYCLE`. The CoolSolve fix campaign (branch `fix/library-gaps-2`,
  handover in §9 of the CoolSolve register) works through the register; its queue lists the next items.
- **Repository state:** library committed by the maintainer up to `8946967`; later re-check and clean-up edits are
  uncommitted (2026-10-10).
- **CoolSolve:** until `fix/library-gaps-2` is merged, use its build (`~/svn/CoolSolve/build/coolsolve`); the
  library `.sol` baselines and statuses follow that branch.
  Blocked native files list their gaps in `model.json` (`missing_features`). After a CoolSolve release:
  `T-RECHECK` (workflow §6).
- **Regression:** `python3 tools/test_models.py --coolsolve ~/git/CoolSolve/build/coolsolve`
  (absolute path) solves the main file of every runnable model **and every variant that has a `.sol` next to it**;
  `--exclude CSL-0009:coolsolve` (3 min of integration) for a quick run: 150 targets, 0 failure on 2026-10-09.
- **For the maintainer:** `solar/SETP.LIB` (TM-0591, textbook code of *Solar
  Engineering of Thermal Processes*) is `parked` — publication/licence question;
  pipe friction and two-phase pressure drop are not in `ht` but in its companion
  library [`fluids`](https://github.com/CalebBell/fluids) — clone and triage it if
  wanted; authors still `TBD` in a few models; figures to make (`build_index.py` lists
  them); the taxonomy recommendations at M1 (P6.2).
- **Decisions of the C-14 review** (workflow updated): (1) variants get a
  regression baseline from their sibling `.sol` (workflow §6); (2) the
  `$UnitSystem` line of `ees_extract.py` and `CS-GAP-UNITSYSTEM` as an error:
  recommendation in Phase 5; (3) decoded embedded tables can be false
  positives: verify against the EES file (workflow §3, step 1).
  `tools/backlog_stats.py` now reports malformed inventory rows (an unquoted
  comma in a `notes` cell shifts `decision`/`library_id`; nine rows of B-01/B-02
  were repaired).
- **Earlier maintainer items (still open):** authors `TBD` in `CSL-0003`,
  `CSL-0004`, `CSL-0035` (the assistants named in `CSL-0009`/`CSL-0010` come from
  the inventory, not from the files — same course, choose one policy).
- **Open items of the C-38 review (B-03):** (`CSL-0036`, rearranged by its
  worker, was reworked to the original equations after the review, see §8.) `CSL-0034`: whether EES accepts a
  multi-output `PROCEDURE` in function position (`cpbar`) stays an unverified
  suggestion. `CSL-0028`: the EES `volume(AirH2O,…,w=…)` of `humidair2.EES` is
  0.96 % below the ideal-gas value (unexplained, to check in EES). Authors still
  `TBD` for `CSL-0035` too.
- **How the batches were executed:** one card per worker, one worker at a time
  in B-01, then parallel lanes (see *Lanes*; the orchestrator merges, ticks the
  cards and writes §8), by an orchestrating Claude Code session dispatching to
  opencode workers (maintainer's local set-up: skill
  `~/llm/skill-opencode-orchestrator.md`, helpers `~/llm/scripts/csl/`, see their
  README). Review cards were Claude Sonnet agents up to B-04; since B-05 they are
  light scripted reviews by the orchestrator (build_index, test_models,
  backlog_stats, inventory cross-check, spot checks); Claude agents only for an
  obvious problem or an A/B comparison of two workers, and new sources are explored
  by opencode workers (T-TRIAGE cards), not by Claude. A card takes 5–30 min of
  worker time. Any worker (person or agent) can instead take the next card with the
  prompt of §7.

---

## 2. How the work is organised

- **One step = one task card** (one model, one group of near-duplicate
  candidates, one function library…), executed with the procedure of
  [docs/model_workflow.md](docs/model_workflow.md) and closed when its
  *definition of done* is met: model folder + README + `model.json`, index
  rebuilt without errors, regression test passing (runnable models),
  inventory decision recorded, one line in the progress log (§8). **A model
  that cannot run is done too**, as a documented `blocked`, `failing` or `stub`
  model.
- **Cards are grouped in batches** of 5–15 cards, prepared by the manager from
  the inventories (`python3 tools/backlog_stats.py --next <source> 10`) and
  listed in §6. Each batch ends with a review card: run the checks, read the
  diffs, update §1, refine this roadmap, the workflow and the templates. Since
  B-04 (maintainer decision) the review card is a light scripted check by the
  orchestrator (`build_index`, `backlog_stats`, `test_models`, inventory
  decisions, worker final messages); a deep review by a Claude Sonnet agent is
  used only for an obvious problem or to compare two workers on the same card.
- **Per-candidate progress lives in the inventories** (`sources/*/inventory.csv`,
  columns `decision` and `library_id`), not in this file. The roadmap keeps
  phases, batches and decisions; the inventories keep the hundreds of
  candidates. (`sources/thermo_models/sweep.py` preserves these two columns
  when it is re-run.)
- **Workers**: people or agents (agents: Sonnet-class models, at most two in
  parallel, on different categories, one card at a time — §7).
- **Decisions on candidates** follow the decision tree of
  [docs/model_workflow.md §2](docs/model_workflow.md#2-triage-add-merge-replace-or-discard):
  discard what is not a usable model; park what may not be published; add what
  is new; merge parameter variants into the existing model; supersede when the
  candidate is better (same ID); keep different levels of detail as separate,
  linked models.
- **Novelty rule (maintainer, 2026-10-22).** A model enters the library only if it brings something new and specific:
  a different physical system, topology, correlation set, level of detail, fluid behaviour or verification reference.
  A candidate that only changes the *source* of the same physics (e.g. a FluidProp/REFPROP property call where CoolProp
  gives the same cycle), the numerical values of an existing model, or the wording of an exercise is `duplicate`/`merged`/
  `discarded`, not imported. Workers state in the README the *niche* of the model (what the nearest existing models are and
  what this one adds) and in the final message the nearest model compared; the orchestrator rejects cards without it.
  Periodic audits (equation similarity of the library, T-AUDIT cards) drop or merge models that fail the rule.
- **CoolSolve gaps** are reported in the CoolSolve gap register — only with
  evidence that the EES syntax is valid and a minimal reproducer in valid EES —
  and never worked around by rewriting valid EES code in the native file
  (CoolSolve must read native EES); the affected models are `blocked`, ship a
  separate verified runnable variant when a faithful one exists (regression
  tested as `CSL-xxxx:variant`), and are re-checked when CoolSolve closes the
  gap ([workflow §6](docs/model_workflow.md#6-coolsolve-gaps-blocked-models-and-re-checks)).

### Task card format (used in §6)

```
[ ] C-<nn>  <type>  <candidate id(s)>  → <category>/<suggested name>  — <purpose / notes>
```
Types: `T-TRIAGE`, `T-IMPORT`, `T-FUNC`, `T-TRANSLATE`, `T-MERGE`, `T-RECHECK`,
`T-GAP`, `T-TAXO`, `T-TOOL`, `T-REVIEW` (definitions in the workflow document).

---

## 3. Phases

| Phase | Goal | Status |
|---|---|---|
| 0 | Foundations: repository, taxonomy, templates, tooling, EES import methodology, pilot model | ✅ done |
| 1 | Source inventories and triage set-up | 🔄 in progress |
| 2 | Pilot wave B-01: one card per type of case; adjust the workflow (milestone M1 ≈ 15 models) | ✅ done (14 cards, review `C-14` 2026-10-05) |
| 3 | Production waves, source by source and category by category (M2 = 100, M3 = 300 models) | 🔄 in progress (3A: batches B-02, B-03) |
| 4 | Advanced tracks: dynamic, optimisation/identification, research-grade models | ☐ |
| 5 | CoolSolve integration (browser, import of functions, gap closure) | ☐ (CoolSolve side) |
| 6 | Quality, maintenance and releases | ☐ continuous |

### Phase 0 — Foundations ✅

- [x] P0.1 Repository initialised: MIT license (with third-party clause), README, `.gitignore`, folder structure
- [x] P0.2 Taxonomy: `taxonomy.json`, [docs/taxonomy.md](docs/taxonomy.md) — categories, kinds (steady / dynamic / optimisation / function), complexity levels 1–4 with scoring rubric and icons, status codes, permanent IDs, safe re-organisation rules
- [x] P0.3 Templates (`templates/model/`): README, `model.json`, `.eescode` header; `.eescode` style guide
- [x] P0.4 Library tools: `tools/build_index.py` (validation; `library.csv`, `library.json`, `functions.csv`, `CATALOG.md`, `redirects.csv`; next free ID; `retired.csv`), `tools/test_models.py` (regression against committed `.sol`), `tools/backlog_stats.py`
- [x] P0.5 EES import methodology and tools in CoolSolve: `docs/ees_import.md`; `tools/ees_extract.py` (equations cp1252/RTF, European decimal comma, unit settings, guesses, stored solution, lookup and parametric tables — run on all 457 EES files of the ULiège collection); `tools/compare_solution.py` (with EES-unit conversion). Tested on three files: SI model with parametric table, lookup-table model (blocked), K/kPa/kJ model (unit conversion)
- [x] P0.6 CoolSolve support document and gap register: CoolSolve `docs/model_library_support.md` (library browser, function import, gaps and bugs found during the tests)
- [x] P0.7 Pilot model `CSL-0001` refrigeration cycle with a simple compressor model (faithful import verified against the EES parametric table, then corrected; merges the CoolSolve example `compressor_refrigeration_simple`; diagram-ready state arrays)
- [x] P0.8 Maintainer decisions applied (§4): no source files in the library (`original/`, `reference/` removed, enforced by `build_index.py`), licences, exams, manual unit conversion (CoolSolve `docs/ees_import.md` §6), figure step tested in the CoolSolve GUI on `CSL-0001`

### Phase 1 — Inventories and triage set-up 🔄

- [x] P1.1 Sweep of the ULiège collection → `sources/thermo_models/` (552 rows incl. models inside zip archives, 118 duplicate groups, 341 distinct models; origins and licensing per sub-folder)
- [x] P1.2 Sweep of LaboThapPy → `sources/labothappy/` (74 candidates, Apache-2.0)
- [x] P1.3 Sweep of TESPy → `sources/tespy/` (52 candidates, MIT, strong reference results)
- [x] P1.4 Inventory of the CoolSolve examples → `sources/coolsolve_examples/`
- [x] P1.5 Inventories normalised: `decision`/`library_id` columns; `thermo_models` enriched with the decoded unit system, stored solution and embedded tables; student file names redacted (42 exam submissions, `discarded`)
- [x] P1.6 Taxonomy v0.2 from the sweep (instrumentation category, broader descriptions, tags for control and parameter identification, mapping from inventory categories to folders)
- [x] P1.7 Maintainer decisions recorded (§4) and applied to the inventories (`license_status = own` for the whole local collection; exam questions of August 2022 grouped into one example)
- [ ] P1.8 Cross-source map (`T-TRIAGE`): CoolSolve examples ↔ their EES originals (`CoolSolve/misc/EES_ok.zip`) ↔ `thermo_models` groups (e.g. `rankine1` ↔ DG-0106/`TM-0443`, `scroll_compressor` ↔ `TM-0481`, `condenser_3zones` ↔ `TM-0266`, `cpbar` ↔ `TM-0253`) ↔ LaboThapPy/TESPy overlaps (semi-empirical scroll machines, ε-NTU exchangers, heat pumps, ORC)
- [ ] P1.9 Function backlog (`T-FUNC` cards): `cpbar` (TM-0253, CSX-013), `BrineProp`/`BrineProp2` (TM-0479/0480, needed by 7 models), EES library pipe procedures (`Colebrook`), LaboThapPy correlation families (void fraction, plate HX, parabolic-trough losses, R1233zd(E) conductivity), TESPy ε-NTU relations

### Phase 2 — Pilot wave ✅

Run the full workflow once on each type of case (CoolSolve example + EES
original, unit conversion, merge of a family, function library, copied
functions, semi-empirical model, multi-zone model with RAD trigonometry,
dynamic, optimisation, blocked, embedded lookup table, TESPy and LaboThapPy
translations), then adjust the workflow, templates and tools. Batch B-01 in §6.

Outcome (review `C-14`): 14 models (10 verified; 4 blocked, each with a
verified runnable variant); workflow updated with the procedure for blocked
models (runnable variant, regression of variants, evidence required to
register a gap), the check of decoded tables, the style rules (comments, SI
units, EES fluid names) and the inventory rules; `test_models.py` tests the
variants; `backlog_stats.py` validates the inventories; the taxonomy and the
templates are unchanged apart from comment lines.

### Phase 3 — Production waves 🔄

1. **3A CoolSolve examples** — the remaining 43 physical models (12 wave1,
   24 high, 7 medium), each paired with its EES original when it exists:
   batches B-02… of ~10 cards. Fast, builds the core of verified models.
2. **3B ULiège collection**, sub-folder by sub-folder and category by
   category: *thermodynamique appliquée* (2022–23, very well documented),
   Quoilin's ORC/expander models, the model bank reference models,
   *machines et systèmes thermiques* (92 distinct models), the Laborelec
   toolkit, the engine course (MCI) and the KU Leuven exercises. Within a
   sub-folder: wave1 → high → medium; low/skip candidates are only triaged, in
   bulk, by duplicate group (exams included, D4).
3. **3C Function libraries** (P1.9).
4. **3D LaboThapPy** (9 wave1, 8 high) and **3E TESPy** (8 wave1, 8 high)
   translations, using the reference results of the sources for verification.

Milestones trigger a taxonomy review (P6.2): **M1** ≈ 15 models (end of
B-01, done in `C-14`), **M2** = 100, **M3** = 300.

### Phase 4 — Advanced tracks ☐

- **4A Dynamic models** (`kind = dynamic`): `TM-0095`, `TM-0104`, `TM-0413`,
  `TM-0490` (storage tanks, borefield); CoolSolve examples `ice_storage_tank`,
  `engine_weibe_cycle`, `building_rc_network` (blocked by
  `CS-GAP-INTEGRAL-LOOKUP`).
- **4B Optimisation and identification** (`kind = optimization` or tag
  `parameter identification`): `TM-0101` (EES Min/Max), `TM-0268`, `TM-0290`,
  `TM-0293`, `TM-0295` (error minimisation); LaboThapPy PSO sizing scripts
  are out of scope until CoolSolve has an optimiser (`CS-GAP-OPTIM`). Import at
  the optimum found by EES and document the optimisation problem.
- **4C Research-grade models** (level 3–4): `TM-0274` (inverter heat pump,
  560 equations, 57 functions), `TM-0314` (low-temperature ORC with charge),
  `TM-0494` (condensing boiler), CoolSolve `orc_complex`, `orc_solar_complex`;
  provide simplified variants and curated initials.

### Phase 5 — CoolSolve integration ☐ (tracked in the CoolSolve repository)

Integration design (CoolSolve `docs/model_library_support.md` §2): every
CoolSolve build **embeds the library as it is at compile time**
(`CS-FEAT-LIB-EMBED`) and serves it in an **HTML model explorer**
(`CS-FEAT-EXPLORER`); models import the functions and procedures of any
library model or `.eescode` file with `$INCLUDE library:<name>`
(`CS-FEAT-IMPORT`, no `.lib` files). Order: (1) snapshot + minimal explorer,
(2) imports, (3) library regression in CI, CLI, *Export for EES*.

Gaps and bugs to close first for the library: quick wins
`CS-BUG-LOOKUP-PATH`, `CS-BUG-INTERP-DESC`, `CS-DOC-TRIG` (✅ fixed 2026-10-05,
with the B-01 bugs); then the dynamic-model gaps found in B-01 (`CS-GAP-IF5`,
`CS-GAP-INTEGRAL-LIMITS`, `CS-BUG-INTEGRAL-TABLE-SEP`,
`CS-BUG-INTEGRAL-MAXSTEPS`, `CS-BUG-INTEGRAL-FACTOR`; they blocked `CSL-0009`
and `CSL-0010`, freed by the re-check of 2026-10-10); then native EES `INTERPOLATE` (`CS-GAP-INTERP-EES`) and
`$INCLUDE` (`CS-GAP-INCLUDE`; `CSL-0011`), the `$if` directives, `LOOKUP$ROW`
and string-keyed lookup tables (`CS-GAP-IF-DIRECTIVE`, `CS-GAP-LOOKUPROW`,
`CS-BUG-LOOKUP-STRING`; `CSL-0012`), an error on non-default `$UnitSystem`
(`CS-GAP-UNITSYSTEM`; library models carry no `$UnitSystem` line), unquoted unit names (`CS-GAP-CONVERT-UNQUOTED`),
comments in procedure argument lists (`CS-GAP-PROC-COMMENT`). After each
CoolSolve release: `T-RECHECK` of the blocked models; once `$INCLUDE` exists,
replace the copied function blocks of library models by `$INCLUDE` lines
(`T-MERGE` batch).

**Dashboards** (`CS-FEAT-DASHBOARD`):

- [x] The index counts the dashboards, `diagrams.json` and `plots.json` among the embedded files (`EMBED_FILES` of `tools/build_index.py`, 2026-12-26)
- [x] First ten dashboards (list in §1, 2026-12-26)
- [x] Merged into `main` with the dashboard rework of CoolSolve (2026-12-26). A CoolSolve 0.6 built from source embeds this `main` by default and cannot draw the pages: configure it with `-DCOOLSOLVE_LIBRARY_TAG=v0.6`
- [x] 65 more, the hardest first, with a guide and a tool ([docs/dashboards.md](docs/dashboards.md), 2026-12-27)
- [x] 68 more by Sonnet agents, batches B01 to B09 and five function libraries (2026-12-28, §1)
- [ ] The 238 other models that run, batches B10 to B45: [docs/dashboard_run.md](docs/dashboard_run.md), [docs/dashboard_backlog.md](docs/dashboard_backlog.md). The 53 others (52 blocked, `CSL-0116` failing) come after them, once they run
- [ ] Improvements of CoolSolve and corrections of models found on the way (lists in §1)

Library-side contract, already in place: `library.json` carries the snapshot
identity (content hash of exactly the embedded files, model and function
counts) and the function index; function names are unique; figures are at
most 100 kB.

**Recommendations of the B-01 review (`C-14`) for the CoolSolve repository**
(nothing was changed in CoolSolve by the library review):

- `tools/ees_extract.py`: **drop the line that writes a `$UnitSystem`
  directive** (the block "make the EES settings explicit"): the library workflow
  deletes it and no library model carries one. And make `CS-GAP-UNITSYSTEM` an
  **error** (not a warning) for a non-default `$UnitSystem`: a model in
  kPa/kJ/K must not run silently with wrong results.
- `tools/ees_extract.py`, embedded tables: fix the string-keyed lookup decoder
  (`CS-BUG-EXTRACT-LOOKUP-STRING`); report decoded tables as *unverified* when
  their size is not corroborated by the equations; decode the integral or
  parametric table from the plot objects when present (TM-0413: 18 001 rows).
- `CS-FEAT-LIB-TEST` (library regression in CoolSolve CI): apply the rule of
  `tools/test_models.py` — solve the main file of every runnable model **and
  every `*.eescode` that has a sibling `.sol`** (runnable variants of blocked
  models), so that variants stay green until the gap is closed.
- **Pending list — unverified gap suggestions** (reported by workers without
  evidence that the EES syntax is valid; **not** in the register; to check in
  EES, then register with a reproducer in valid EES or drop; workflow §6):
  `CS-GAP-PROC-MULTIOUT` (a multi-output `PROCEDURE` used inside an expression,
  seen in C-10 / `CSL-0011`: CoolSolve answers "cannot be called as a
  function"); `QUALITY()` above the dome (the stored solution of
  `EES_ok/orc_r245fa.EES` holds `x = 100` at a superheated state, CoolSolve
  returns 0; seen in C-19 / `CSL-0019`, needs a minimal EES run).
- **CoolSolve examples to correct** (found while importing; the library models
  follow the EES originals): `examples/refrigeration_compressor.eescode` line 94
  (`V_dot_su_2 = M_dot_1*v_1_2`: `M_dot_1` should be `M_dot_2`, `CSL-0022`);
  `examples/turbocompressor.eescode` (imposes `r_p_i = 1.25` instead of
  `r_p_i = p_2/p_1`, `CSL-0023`); `examples/cooling_coil.eescode` (simplified
  transcription with provisional values, `CSL-0017`).

### Phase 6 — Quality and maintenance (continuous) ☐

- [ ] P6.0 **Maintainer track** (continuous, after each batch): `T-FIGURE` for the runnable models without figure and completion of the `TBD` authors — both lists are printed by `python3 tools/build_index.py`
- [ ] P6.1 Continuous integration (GitHub Actions): `build_index.py --check`, `test_models.py` with the latest CoolSolve release
- [ ] P6.2 Taxonomy reviews at M1, M2, M3 (**M2 review done and applied 2026-11-03: taxonomy v0.3**) (split crowded categories — `compressors`, `refrigeration_heat_pumps` and `fundamentals` already hold 60–90 candidates; bump the taxonomy version)
  - **M1 review (`C-14`, 2026-10-05; 24 models in 15 of the 31 leaf categories): taxonomy v0.2 kept, nothing restructured.** The taxonomy covered every case of B-01/B-02 without a new category. Recommendations for the maintainer, to apply at M2 (the ~40-model rule is not reached yet; models are `compressors` 6, `heat_exchangers` 3, `refrigeration_heat_pumps` 3, each other category 1):
    - **`components/compressors`** (52 distinct candidates, 30 wave1/high/medium; already 6 models) is the first to split: `positive_displacement` (piston 9, scroll 5, screw 5, rotary) and `turbomachines` (centrifugal/axial 16); keep two-point identification as the tag `parameter identification` (3 of the 6 models), not as a category.
    - **`cycles/refrigeration_heat_pumps`** (65): split `heat_pumps` (23 titles) from `refrigeration` (chillers, cabinets); 17 titles mention an evaporator or a condenser: route such models to `components/heat_exchangers` when the component, not the cycle, is the main object (existing rule).
    - **`fundamentals/processes`** (48 candidates in `fundamentals`; a keyword scan finds first-law balances 9, second law/exergy 6, ideal-gas processes 3): split by topic at M2 once the models are in.
    - **`hvac`** (42): the three sub-categories fit (cooling towers 19, coils 15). Make the rule explicit: equipment (coils, air-handling units) → `air_handling`, towers → `cooling_towers`, `psychrometrics` = humid-air states and processes without equipment; `CSL-0016` (moist-air coil, contact factor) is the borderline case — move it to `air_handling` at M2 if the maintainer agrees (`CSL-0017` is there).
    - **Mapping table of `docs/taxonomy.md`**: ideal-gas *cycles* (Brayton, Otto…) go to `cycles/gas_turbines` or `cycles/engines`, not to `fundamentals/processes` (single processes, first and second law) — the table says "cycles of ideal gases in exercises" for `fundamentals`; clarify before B-04 (3 candidates concerned).
    - Empty so far: `heat_transfer` (conduction, convection, radiation — 7 candidates, correlation libraries), `renewables`, `energy_systems` (8 each), `absorption_sorption` (3, blocked by the fluids `CS-GAP-FLUIDS-ABS`): keep, they match the backlog. Facets: no level-4 model yet (expected: Phase 4C); kinds dynamic/optimization/function hold 4 models: the facet works and needs no change.
- [ ] P6.3 Library releases: tag the library before each CoolSolve release (CoolSolve pins `COOLSOLVE_LIBRARY_TAG`; `docs/versions.md` records it, as for CoolProp)
- [ ] P6.4 Quality passes: figures (T-s, P-h diagrams) for level 1–2 models, homogeneous naming, README completeness, English paraphrase of textbook statements
- [ ] P6.5 Tooling backlog: `.lkt` decoder in `ees_extract.py`; unit-conversion assistant (kPa/kJ/K → Pa/J/°C); `move_model.py` (git mv + `previous_paths` + rebuild); README results tables and figures generated from `.sol`; use the 326 Python/CoolProp solutions of *thermodynamique appliquée* as extra verification references

---

## 4. Decisions and open questions

**Done (2026-11-03): taxonomy v0.3** — [docs/taxonomy.md](docs/taxonomy.md), one file (rules, tree with counts, the complete `taxonomy.json`, the move table read by `tools/move_model.py --plan`). Revised 2026-11-03 at the maintainer's request: at most 6–7 models per category, no near-empty ones, two levels as the GUI Library menu; `components` and `cycles` split into `heat_exchangers`, `machines`, `components`, `power_cycles`, `engines`, `refrigeration_heat_pumps`; 259 of 302 models move; applied on a scratch copy: build_index 0 errors, test_models 314 targets 0 failure. First version (C-139, 2026-10-31): split rule ~40 → ~20 models; flat sibling splits of `components/compressors` (positive displacement / turbo), `components/heat_exchangers` (condensers_evaporators), `cycles/refrigeration_heat_pumps` (refrigeration / heat_pumps / high_temperature_heat_pumps), `cycles/engines`, `fundamentals/processes`, `heat_transfer/convection`; ~15 misfiled models; photovoltaics merged into `renewables/solar`. **Applied 2026-11-03** by the maintainer's request (`tools/move_model.py --plan docs/taxonomy.md`: 259 folders moved with `git mv`, 29 links rewritten, `taxonomy.json` v0.3, `redirects.csv` regenerated, `docs/taxonomy.md` §1 and the README tree updated; `build_index.py` 0 errors; regression: see the §8 log row). Not committed yet.

Decisions of the maintainer (2026-10-04), applied in the documents and tools:

| # | Decision |
|---|---|
| D1 | **No source files in the library.** A model folder holds only the CoolSolve files, its README, `model.json` and `figures/`. The source is referenced by its path (with `~` for the home directory), its URL, or its name in an existing library. Extraction data live in a temporary work folder (`work/`, git-ignored), deleted after the inclusion. |
| D2 | **Local collection**: every file comes from the maintainer's laboratory and is published under the library license (MIT). Authors are taken from the files; initials: `SB` = Stéphane Bertagnolio, `VL` = Vincent Lemort; unknown authors are written `TBD` and completed by the maintainer. |
| D3 | **Third-party libraries** (LaboThapPy, TESPy): their permissive licenses allow the translation; the translated models are published under the library license with full credits to the authors of the original model. |
| D4 | **Exams** are published as examples (not as exams). An exam built on an exercise with a few values changed is a `duplicate` of that exercise; an exam split in several question files describing one system becomes one example model. Student answers are excluded. |
| D5 | **Unit systems**: a model written in another unit system is converted **by hand**, equation by equation, to SI-°C-Pa-J (procedure: CoolSolve `docs/ees_import.md` §6). |
| D6 | **Figures**: the maintainer runs every included model in CoolSolve and adds a thermodynamic diagram or a relevant plot to its README (`T-FIGURE`, workflow §7). Workers make the models diagram-ready (state arrays) and leave a placeholder. |
| D7 | **Ideal-gas and humid-air models** get a parametric sweep plot as figure until CoolSolve offers ideal-gas diagrams and a psychrometric chart (`CS-FEAT-DIAGRAM-IDEAL`, `CS-FEAT-PSYCHRO`). |
| D8 | **Inventories are published** in the repository, including `sources/thermo_models/` (they may be deleted later; keeping them in the history is fine). |
| D9 | **Commits are made by the maintainer.** Workers and agents never commit: they leave their changes in the working tree for review. |
| D10 | **`MODULE` and `SUBPROGRAM` are flattened** (2026-10-05). CoolSolve will not implement them in the near future (`CS-GAP-MODULE`, not planned): the equations of each module call are flattened into the main program of the library model, the module's internal variables renamed per call (`<variable>_<tag>`), the mapping logged in the header and README; the flattened file is the main model file (valid EES), status according to its verification (workflow §6). |
| D11 | **Property calls with the (T, H) input pair are rewritten** (2026-10-05). The (T, H) input pair will not be added to CoolProp/CoolSolve (`CS-GAP-PROP-TH`, not planned): such calls are rewritten in the model itself with an equivalent (P, H) call — saturation pressure from T for a known two-phase state, or an auxiliary pressure unknown defined by `h = enthalpy(fluid, T, P)` — each rewrite logged; the rewritten file is the main model file, status according to its verification (workflow §6). |
| D12 | **Unsupported property input pairs, REFPROP calls and NASA calls are rewritten, not registered as CoolSolve gaps** (2026-10-10). D11 is extended to every input pair CoolProp does not support (`(T, h)`, `(s, v)`…), and external REFPROP calls (`CALL EES_REFPROP`) and EES `NASA` procedure calls (`CALL NASA`, rewritten as ideal-gas property calls `MolarMass(X$)*enthalpy(X$,T=T)`) are rewritten as property calls in the model itself, with the same rules (equivalent states, each rewrite logged, the rewritten file is the main model file). Only a fluid or mixture missing from CoolProp is a CoolSolve gap. `CS-GAP-PROP-TH`, `CS-GAP-PROP-SV`, `CS-GAP-REFPROP` and `CS-GAP-NASA` are never listed in `missing_features`; done 2026-10-10 for `CSL-0124`, `CSL-0153` (REFPROP → CoolProp mixture calls, new gap `CS-GAP-FLUIDS-MIXTURE`), `CSL-0116` (`(s, v)`, `(v, u)` calls; all three still blocked by other gaps) and `CSL-0150` (`CALL NASA` → ideal-gas property calls, new gap `CS-GAP-FLUIDS-NASA-SPECIES`; still blocked). |
| D13 | **`$COMMON` is rewritten as input arguments, not implemented** (2026-10-10). CoolSolve does not support `$COMMON` (maintainer decision): a `$COMMON` line in a FUNCTION/PROCEDURE body is an error that names the variables (`CS-BUG-COMMON-PROC`, closed). The model itself passes the shared variables its body uses as input arguments of the routine and in every call (bodies unchanged, valid EES, same results), logged in one line of the README conversion log; the rewritten file is the main model file. Done 2026-10-10 for `CSL-0124` (blocked → verified), `CSL-0153` and `CSL-0080` (still blocked by `CS-GAP-END-PROCEDURE` and `CS-GAP-FLUIDS-C8H18`). |
| D14 | **String arrays are rewritten with a lookup table and `LOOKUP$`, not implemented** (2026-10-10). CoolSolve does not support string arrays (maintainer decision): an element of a string variable (`X$[i]`, assigned or read, in the main program, in a body or in a `DUPLICATE`) is an error with the line number (`CS-GAP-STRING-ARRAY`, closed), and `LOOKUP$('table', row, col)` (the text of a lookup-table cell) is implemented, also as the fluid argument of a property call. The model itself puts the strings in a lookup table `<name>-<table>.csv` (one string per row), keeps the row number and reads the string with `LOOKUP$`, logged in one line of the README conversion log; the rewritten file is the main model file and `CS-GAP-STRING-ARRAY` is never listed in `missing_features`. Done 2026-10-10 for `CSL-0150` (species names, tables `Species14` and `Species4`) and for the BrineProp family `CSL-0079`, `CSL-0072`, `CSL-0078` (unit labels, table `Units`); all four still blocked by other gaps. |
| D15 | **The status `runs` is merged into `verified`; the way a model was checked is described by a `verification` field** (2026-10-14). `verified` now means "runs in CoolSolve and its results were checked"; it is no longer a quality ranking. `model.json` `verification` holds `summary` (1–3 truthful sentences, ≤ 400 characters) and `checks` (tags: `ees-stored-solution`, `ees-parametric-table`, `source-rerun`, `publication`, `other-tool`, `cross-model`, `analytical`, `energy-balance`, `order-of-magnitude`, `regression-only`), shown in the dashboard (detail panel and filter `check=`), independent of the taxonomy. Applied to the 8 former `runs` models and written for every model; `build_index.py` warns about a missing summary, an unknown tag, `regression-only` combined with another tag and a summary > 400 characters (to become errors once all models have it). Spec: [docs/taxonomy.md](docs/taxonomy.md) *The `verification` field*. |

Open questions (from the `C-14` review, for the maintainer):

1. **Authors from the inventory.** `CSL-0009` and `CSL-0010` name the course
   assistants found in the inventory (not in the EES files); `CSL-0003` and
   `CSL-0004` of the same course stay `TBD`. Choose one policy (names only when
   written in the file, or the course teaching staff for all).
2. **Licence of translated models.** `origin.license` holds the library licence
   (MIT) for every model; the original licence of a translation (LaboThapPy:
   Apache-2.0) appears only in the README *Source* row. Add an
   `origin.original_license` field if the library browser should show it.
3. **Taxonomy at M2:** the recommendations of P6.2 (split `compressors` and
   `refrigeration_heat_pumps`, clarify `hvac` and ideal-gas cycles).

---

## 5. Backlog (source inventories)

| Source | Inventory | Summary | Main characteristics |
|---|---|---|---|
| ULiège collection `thermo_models` | [inventory](sources/thermo_models/inventory.csv) | [README](sources/thermo_models/README.md) | 341 distinct models; strong in engines, compressors, refrigeration/heat pumps, fundamentals, HVAC; thin in heat transfer, solar, absorption, storage, buildings. 288 of 540 EES files in SI-C-Pa-J; 230 in decimal-comma format; stored EES values (full or partial solution) in all of them |
| CoolSolve examples | [inventory](sources/coolsolve_examples/inventory.csv) | [README](sources/coolsolve_examples/README.md) | 39 of 45 tested examples solve; 19 have their EES original in `CoolSolve/misc/EES_ok.zip` |
| LaboThapPy | [inventory](sources/labothappy/inventory.csv) | [README](sources/labothappy/README.md) | Components (constant-efficiency, semi-empirical, ε-NTU, moving boundary), correlation libraries, cycles; few reference results |
| TESPy | [inventory](sources/tespy/inventory.csv) | [README](sources/tespy/README.md) | Component equations with doctests, validated plants (CGAM, SEGS vs Ebsilon, sCO2 state table) |
| ThermoCycle | [inventory](sources/thermocycle/inventory.csv) | [README](sources/thermocycle/README.md) | Modelica, 665 files: 441 infrastructure and 123 dynamic models excluded; 7 steady candidates (solar receiver and collector fits, expander/pump maps, flow-boiling and in-cylinder correlations); no stored reference results |
| EES example library `ees_library` | [inventory](sources/ees_library/inventory.csv) | [README](sources/ees_library/README.md) | F-Chart example set shipped with EES (© F-Chart, licence to confirm): 38 import candidates — chemical equilibrium (4 methods), Blasius/von Karman boundary layers, 2-D and transient conduction, supermarket system, gas-spring/piston dynamics, calculators — and 79 discarded feature/animation demos; many advanced Diagram windows (not imported: gap) |

---

## 6. Batches

### B-01 — Pilot wave (Phase 2) ✅


```
[x] C-01  T-IMPORT     CSX-016 + EES_ok/exchangers1.EES   → components/heat_exchangers/counterflow_hx_oil_water        — CoolSolve example + EES original (L1)
[x] C-02  T-IMPORT     TM-0380                            → fundamentals/properties/methane_tank_evaporation           — K/kPa/kJ + decimal comma (tested in ees_import.md, Example 3)
[x] C-03  T-TRIAGE+IMPORT DG-0106 (TM-0443) + CSX-036 + EES_ok/rankine1.EES → cycles/steam_power/rankine_cycle_60mw     — merge of one exercise in several versions/unit systems
[x] C-04  T-FUNC       TM-0253 + CSX-013                → fundamentals/combustion/cpbar_combustion_products          — function library from a .LIB
[x] C-05  T-IMPORT     CSX-004 (+CSX-005, TM-0492)      → components/boilers_burners/boiler_mean_specific_heat       — model using copied library functions (after C-04)
[x] C-06  T-IMPORT     CSX-042 + EES_ok/scroll_compressor.EES + TM-0481 → components/compressors/scroll_compressor_semi_empirical — semi-empirical reference model
[x] C-07  T-IMPORT     CSX-008 + TM-0266 group          → components/heat_exchangers/condenser_three_zones           — level 3, procedures, initials, EES RAD setting
[x] C-08  T-IMPORT     TM-0413                            → components/storage/dhw_tank_dynamic                        — dynamic (INTEGRAL), 761-row time series as reference
[x] C-09  T-IMPORT     TM-0101 (fallback TM-0422)       → components/compressors/…                                    — optimisation (EES Min/Max) imported at the optimum
[x] C-10  T-IMPORT     TM-0150 (DG-0032)               → cycles/gas_turbines/two_shaft_gas_turbine_compressor_map   — blocked case (CS-GAP-INTERP-EES, CS-GAP-INCLUDE), ees_import.md Example 2 — NEXT: two attempts interrupted (usage limit), nothing kept; restart from scratch; CS-BUG-LOOKUP-PATH/INTERP-DESC now fixed
[x] C-11  T-IMPORT     TM-0326                            → buildings/thermal_comfort_pmv_ppd                          — embedded lookup table (74×2)
[x] C-12  T-TRANSLATE  TSP-035                            → cycles/refrigeration_heat_pumps/heat_pump_basic_tespy      — TESPy tutorial, verified against its results
[x] C-13  T-TRANSLATE  LTP-013                            → components/heat_exchangers/hx_constant_pinch               — LaboThapPy component
[x] C-14  T-REVIEW     B-01                                                                                              — update workflow/templates/tools, taxonomy check (M1)
```

### B-02 — CoolSolve examples, first production batch (Phase 3A) ✅

Prepared 2026-10-05 from `python3 tools/backlog_stats.py --next coolsolve_examples 12` (wave1 and high,
steady first). Each card follows the C-01 pattern: the CoolSolve example plus its EES original in
CoolSolve `misc/EES_ok.zip` (when it exists) as the verification reference, and the same exercise looked up in
the `thermo_models` inventory (cross-source map P1.8). IDs are pre-assigned because lanes run in parallel.

```
[x] C-15  T-IMPORT     CSX-038 (+EES original)          → cycles/refrigeration_heat_pumps/…                     — basic R134a refrigeration cycle (L1), link CSL-0001/CSL-0013 — CSL-0015
[x] C-16  T-IMPORT     CSX-021 (+EES original)          → hvac/psychrometrics/…                                  — moist-air cooling coil, contact factor (L1) — CSL-0016
[x] C-17  T-IMPORT     CSX-010 (+EES original)          → hvac/air_handling/…                                    — chilled-water cooling coil, dry and wet regimes (L2) — CSL-0017
[x] C-18  T-IMPORT     CSX-035 (+EES original)          → heat_transfer/pressure_drop/…                          — pipe pressure drop, Colebrook-White (L1; P1.9 Colebrook function) — CSL-0018
[x] C-19  T-IMPORT     CSX-031 (+EES original)          → cycles/organic_rankine/…                               — simple ORC, R245fa, imposed component performance (L3) — CSL-0019
[x] C-20  T-IMPORT     CSX-002 (+EES original)          → components/compressors/…                               — dry air screw compressor with internal leakage (L2) — CSL-0020
[x] C-21  T-IMPORT     CSX-034 (+EES original)          → components/compressors/…                               — piston compressor, parameter identification from two points (L2) — CSL-0021
[x] C-22  T-IMPORT     CSX-041 (+EES original)          → components/compressors/…                               — refrigeration compressor identification from two points (L2) — CSL-0022
[x] C-23  T-IMPORT     CSX-044 (+EES original)          → components/compressors/…                               — centrifugal turbocompressor performance (L2) — CSL-0023
[x] C-24  T-IMPORT     CSX-014 (+EES original)          → cycles/engines/…                                       — single-cylinder engine, Weibe combustion, crank-angle INTEGRAL (L3, dynamic) — CSL-0024
[x] C-25  T-REVIEW     B-02                                                                                      — checks, diffs, §1, workflow/templates; model comparison update
```

### B-03 — CoolSolve examples, second production batch (Phase 3A) ✅

Prepared 2026-10-05 (`backlog_stats.py --next coolsolve_examples 20`): the remaining level 1–3 steady
examples; same notes as B-02. Left for B-04: CSX-023 and CSX-006 (dynamic), CSX-019 (MODULE), CSX-028,
CSX-029, CSX-047 (level 3–4), CSX-046 (LiBr-water).

```
[x] C-26  T-IMPORT     CSX-039 (+EES original)          → cycles/refrigeration_heat_pumps/                    — R22 heat pump cycle, 30 kW (L1) — CSL-0025
[x] C-27  T-IMPORT     CSX-017 (+EES original)          → components/heat_exchangers/                         — crossflow HX, hot gas heating water (L1) — CSL-0026
[x] C-28  T-IMPORT     CSX-018 (+EES original)          → components/heat_exchangers/                         — 1-2 shell-and-tube steam condenser (L1) — CSL-0027
[x] C-29  T-IMPORT     CSX-022 (+EES original)          → hvac/air_handling/                                  — air handling unit, moist-air conditioning (L1) — CSL-0028
[x] C-30  T-IMPORT     CSX-037 (+EES original)          → cycles/steam_power/                                 — steam Rankine cycle with regenerative extraction (L2), link CSL-0004 — CSL-0029
[x] C-31  T-IMPORT     CSX-011 (+EES original)          → hvac/cooling_towers/                                — two-speed cooling tower (L2) — CSL-0030
[x] C-32  T-IMPORT     CSX-015 (+EES original)          → components/heat_exchangers/                         — refrigeration evaporator with moist air, wet regime (L2) — CSL-0031
[x] C-33  T-IMPORT     CSX-009 (+EES original)          → components/heat_exchangers/                         — wet air-cooled condenser, spray evaporative cooling (L2) — CSL-0032
[x] C-34  T-IMPORT     CSX-020 (+EES original)          → cycles/refrigeration_heat_pumps/                    — R22 heat pump with semi-hermetic compressor model (L2) — CSL-0033
[x] C-35  T-IMPORT     CSX-026 (+EES original)          → cycles/engines/                                     — internal combustion engine cycle with cpbar (L2), uses CSL-0005 cpbar — CSL-0034
[x] C-36  T-IMPORT     CSX-045 (+EES original)          → components/compressors/                             — centrifugal compressor with lookup-table map (L2), after C-23 (CSL-0023) — CSL-0035
[x] C-37  T-IMPORT     CSX-030 (+EES original)          → cycles/organic_rankine/                             — ORC with two-stage expander and extraction, R134a (L3) — CSL-0036
[x] C-38  T-REVIEW     B-03                                                                                      — checks, diffs, §1, workflow; plan B-04 (remaining examples: dynamic, L3–L4, absorption)
```

### B-04 — CoolSolve examples, last batch (Phase 3A) ✅

Prepared 2026-10-05: the remaining CoolSolve examples (dynamic, levels 3–4, MODULE, absorption);
same notes as B-02. C-39 is the first application of decision D10 (MODULE flattened).

```
[x] C-39  T-IMPORT     CSX-019 (+EES original)          → components/expanders_turbines/                      — scroll expander semi-empirical model; MODULE → flatten (decision D10, first case) (L3) — CSL-0037
[x] C-40  T-IMPORT     CSX-028 (+EES original)          → cycles/organic_rankine/                             — transcritical/supercritical CO2 power cycle, polynomial correlations (L3) — CSL-0038
[x] C-41  T-IMPORT     CSX-047 (+EES original)          → cycles/refrigeration_heat_pumps/                    — Zorlu geothermal plant, heat pump with PCM storage (L3) — CSL-0039
[x] C-42  T-IMPORT     CSX-029 (+EES original)          → cycles/organic_rankine/                             — complex ORC with procedures and lookup tables (L4; provide curated initials) — CSL-0040
[x] C-43  T-IMPORT     CSX-023 (+EES original)          → components/storage/                                 — ice storage tank discharge with phase change (dynamic, L2) — CSL-0041
[x] C-44  T-IMPORT     CSX-006 (+EES original)          → buildings/                                          — 3R2C building thermal network, weather lookup (dynamic, CS-GAP-INTEGRAL-LOOKUP) (L2) — CSL-0042
[x] C-45  T-IMPORT     CSX-046 (+EES original)          → cycles/absorption_sorption/                         — LiBr-water absorption properties exercise (L2) — CSL-0043
[x] C-46  T-REVIEW     B-04                                                                                      — checks, diffs, §1; close Phase 3A (all CoolSolve examples triaged); plan Phase 3B
```

### B-05 — ULiège collection, *thermodynamique appliquée* (Phase 3B) ✅

Prepared 2026-10-05: the wave1 candidates of the sub-folder plus two high ones (inventory filter:
path `thermodynamique appliquee/…`, representative, `todo`). Most files are in kPa/kJ (hand conversion, D5);
the course's Python/CoolProp solutions are extra verification references (P6.5). Worker notes:
`~/llm/scripts/csl/b05_extra.txt` (maintainer set-up).

```
[x] C-47  T-IMPORT     TM-0378 (DG-0088)                → fundamentals/properties/                            — rigid tank with a liquid-vapour water mixture (L1, kPa) — CSL-0044
[x] C-48  T-IMPORT     TM-0389 (DG-0093)                → fundamentals/processes/                             — steam turbine exergy balance (L1) — CSL-0045
[x] C-49  T-IMPORT     TM-0393 (DG-0095)                → fundamentals/combustion/                            — octane combustion with 400 % theoretical air (L1, kPa) — CSL-0046
[x] C-50  T-IMPORT     TM-0399 (DG-0097)                → fundamentals/properties/                            — non-ideal gas v(P+k/v²)=RT, isothermal work (L1, molar units) — CSL-0047
[x] C-51  T-IMPORT     TM-0382 (DG-0091)                → fundamentals/processes/                             — two R12 tanks connected by a valve (L1, kPa) — CSL-0048
[x] C-52  T-IMPORT     TM-0429 (DG-0102)                → cycles/engines/                                     — air-standard Otto cycle (L2, kPa) — CSL-0049
[x] C-53  T-IMPORT     TM-0441 (DG-0105)                → cycles/gas_turbines/                                — land-based two-shaft gas turbine (L2, kPa), link CSL-0011 — CSL-0050
[x] C-54  T-IMPORT     TM-0442                          → cycles/gas_turbines/                                — ideal turbojet at 260 m/s (L1, kPa) — CSL-0051
[x] C-55  T-IMPORT     TM-0446                          → cycles/gas_turbines/                                — combined gas-steam cycle (L2, kPa) — CSL-0052
[x] C-56  T-IMPORT     TM-0416 (DG-0084)                → cycles/steam_power/                                 — elementary steam power plant (L2, kPa), link CSL-0004 — CSL-0053
[x] C-57  T-IMPORT     TM-0449 (DG-0109)                → cycles/refrigeration_heat_pumps/                    — R410A heat pump with evaporator air side (L2, kPa) — CSL-0054
[x] C-58  T-IMPORT     TM-0451 (DG-0111)                → hvac/psychrometrics/                                — moist air in a room: humidity ratio, dew point (L1, kPa) — CSL-0055
[x] C-59  T-REVIEW     B-05                                                                                      — checks, diffs, §1, unit conversions, use of the Python references; plan B-06
```

### B-06 — *thermodynamique appliquée* (high) and the last CoolSolve examples (Phase 3B/3A) ✅

Prepared 2026-10-05: the high-priority candidates left in *thermodynamique appliquée* (notes as B-05) and
three CoolSolve examples left `todo` by C-46 (notes as B-02; CSX-033 `orc_solar_complex` goes to Phase 4C).

```
[x] C-60  T-IMPORT     TM-0388 (DG-0092)                → fundamentals/processes/                             — hot iron block quenched in a water tank (L1, kPa) — CSL-0056
[x] C-61  T-IMPORT     TM-0390 (DG-0094)                → fundamentals/processes/                             — maximum work from two air tanks at 900 K and 300 K (L1, kPa) — CSL-0057
[x] C-62  T-IMPORT     TM-0395 (DG-0096)                → fundamentals/combustion/                            — diesel engine excess air from exhaust gas analysis (L2, kPa) — CSL-0058
[x] C-63  T-IMPORT     TM-0431 (DG-0103)                → cycles/engines/                                     — ideal Stirling cycle with regenerator, INTEGRAL (L2, kPa) — CSL-0059
[x] C-64  T-IMPORT     TM-0435 (DG-0104)                → cycles/gas_turbines/                                — gas turbine with reheat (L2, kPa) — CSL-0060
[x] C-65  T-IMPORT     TM-0450 (DG-0110)                → cycles/refrigeration_heat_pumps/                    — domestic refrigerator-freezer, R134a (L2, kPa) — CSL-0061
[x] C-66  T-IMPORT     TM-0396                          → hvac/air_handling/                                  — condensate ratio and dry-air flow at a 7 kW cooling coil (L2, kPa) — CSL-0062
[x] C-67  T-IMPORT     TM-0452 (DG-0112)                → hvac/psychrometrics/                                — mixing of room and outdoor air, conditioning process (L1, kPa) — CSL-0063
[x] C-68  T-IMPORT     TM-0453                          → hvac/psychrometrics/                                — mixing with condensation in the mixer (L1, kPa) — CSL-0064
[x] C-69  T-IMPORT     TM-0454                          → hvac/cooling_towers/                                — cooling tower for condenser water (L1, kPa), link CSL-0030 — CSL-0065
[x] C-70  T-IMPORT     TM-0455                          → hvac/psychrometrics/                                — adiabatic saturation and wet-bulb temperature (L1, kPa) — CSL-0066
[x] C-71  T-IMPORT     CSX-025 (+EES original)          → components/compressors/                             — piston compressor with inlet pressure drop and internal leak (L2) — CSL-0067
[x] C-72  T-IMPORT     CSX-040 (+EES original)          → cycles/refrigeration_heat_pumps/                    — scroll compressor heat pump, data consistency check (L2) — CSL-0068
[x] C-73  T-IMPORT     CSX-043 (+EES original)          → components/compressors/                             — centrifugal compressor design and similarity (L2; the example fails to solve: debug) — CSL-0069
[x] C-74  T-REVIEW     B-06                                                                                      — light scripted review (orchestrator)
```

### B-07 — ULiège model data bank (Phase 3B) ✅

Prepared 2026-10-05: the wave1 candidates of `Model data bank` (reference RefSim/ParamID component
models), plus TM-0472 and the BrineProp function library (P1.9). Worker notes: `~/llm/scripts/csl/b07_extra.txt`.

```
[x] C-75  T-IMPORT     TM-0475                          → hvac/air_handling/                                  — adiabatic humidifier, simplified model (L1) — CSL-0070
[x] C-76  T-IMPORT     TM-0251                          → components/pumps_fans/                              — centrifugal fan RefSim model (L1) — CSL-0071
[x] C-77  T-IMPORT     TM-0487                          → components/pumps_fans/                              — centrifugal brine pump RefSim model (L1) — CSL-0072
[x] C-78  T-IMPORT     TM-0472                          → hvac/air_handling/                                  — cooling coil with control, simplified model (L1) — CSL-0073
[x] C-79  T-IMPORT     TM-0471                          → hvac/air_handling/                                  — cooling coil RefSim model, dry and wet regimes (L2), link CSL-0017 — CSL-0074
[x] C-80  T-IMPORT     TM-0255                          → components/instrumentation/                         — ISO 5167 orifice plate flow-rate procedure (L2) — CSL-0075
[x] C-81  T-IMPORT     TM-0489                          → hvac/cooling_towers/                                — direct-contact cooling tower reference model (L2) — CSL-0076
[x] C-82  T-IMPORT     TM-0488                          → cycles/refrigeration_heat_pumps/                    — air-cooled water chiller reference model (L2) — CSL-0077
[x] C-83  T-IMPORT     TM-0495                          → cycles/refrigeration_heat_pumps/                    — brine-to-water heat pump reference model (L2) — CSL-0078
[x] C-84  T-FUNC       TM-0479 (DG-0115)                → fundamentals/properties/                            — BrineProp library: secondary-refrigerant properties (needed by 7 models, P1.9) — CSL-0079
[x] C-85  T-IMPORT     TM-0494                          → components/boilers_burners/                         — condensing boiler reference model, five-step combustion (L3; Phase 4C) — CSL-0080
[x] C-86  T-IMPORT     TM-0490                          → components/heat_exchangers/                         — vertical ground-loop heat exchanger (borefield), dynamic (L3; Phase 4A) — CSL-0081
[x] C-88  T-RECHECK    CSL-0061, CSL-0068 (decision D11)  → (in place)                                          — rewrite the (T, H) property calls with (P, H) in the main file, drop the native/variant split, re-verify
[x] C-87  T-REVIEW     B-07                                                                                      — light scripted review (orchestrator)
```

### B-08 — ThermoCycle translations (Phase 3E-like) ✅

Prepared 2026-10-05 from the ThermoCycle triage (`sources/thermocycle/`, Claude Sonnet): dynamic models and
infrastructure excluded; the five steady-state cards that bring something new. No reference results are stored in the
repository: verification from the papers, a Python/CoolProp re-evaluation and energy balances. Source defects to
correct and document are listed in `sources/thermocycle/README.md` §8. Worker notes: `~/llm/scripts/csl/b08_extra.txt`.

```
[x] C-89  T-TRANSLATE  THC-001  → renewables/solar_thermal/parabolic_trough_receiver_forristal    — steady 1D radial receiver balance (glass, vacuum annulus, wind, sky); verify vs NREL/TP-550-34169, PTR70 heat-loss test, energy-balance closure — CSL-0082
[x] C-90  T-FUNC       THC-002  → renewables/solar_thermal/parabolic_trough_loss_correlations     — Schott PTR70, Sopogy, Soltigua efficiency fits (with LTP-050/LTP-020); verify vs NREL report, datasheets, C-89 — CSL-0083
[x] C-91  T-FUNC       THC-003  → components/expanders_turbines/orc_expander_pump_empirical_maps  — isentropic-efficiency and filling-factor maps (hermetic scroll, open-drive scroll, screw) and pump curves, small ORC demo; verify by Python/CoolProp re-evaluation — CSL-0084
[x] C-92  T-FUNC       THC-004  → heat_transfer/convection/flow_boiling_htc_shah_gungor_cooper    — Shah 1982, Gungor-Winterton, Cooper (after LTP-034/035); verify vs the original papers, Python/CoolProp — CSL-0085  **superseded by C-107** (ht HT-012 is more complete; C-107 adds Shah 1982 / Gungor-Winterton / Cooper from THC-004 if ht lacks them)
[x] C-93  T-FUNC       THC-005  → heat_transfer/convection/in_cylinder_htc_correlations           — Annand, Woschni, Adair, Destoop, Irimescu, Kornhauser (low priority; DTU copyright of the source package to check); verify vs papers, Python — CSL-0086
[x] C-94  T-REVIEW     B-08                                                                                      — light scripted review (orchestrator)
```

### B-09 — Heat-transfer and pressure-drop correlations from `ht` (Caleb Bell) ✅

Maintainer request (2026-10-05): import all the correlations of the Python library
[`ht`](https://github.com/CalebBell/ht) (C. Bell, MIT; local clone `~/git/ht`, commit `85e0ee6`) — convection,
boiling, condensation, heat-exchanger relations, pressure drop… Rules:

- each correlation becomes an EES `FUNCTION` (or `PROCEDURE`), called as an example from the main program of the
  library file where it is implemented (the file solves and is regression-tested);
- correlations that are very similar or describe the same physical process share one `.eescode` file (one card per
  file/family);
- **cite both** the original paper/book of the correlation and the `ht` library (version, module, function) from
  which the equations were taken (comment block of each function, README, `model.json`);
- verification against the `ht` doctests / Python functions.

The exploration of `ht` is itself a worker card (C-95) that writes `sources/ht/` (README + inventory, one row per
family); the translation cards C-96…C-119 come from its result (2026-10-05: 24 families, 222 functions; 23 selectors and 27 table/helper functions excluded). Pipe friction factors and two-phase pressure drop are **not** in `ht` — they live in the companion library [`fluids`](https://github.com/CalebBell/fluids) (not cloned); `ht` only provides the shell-side (HT-017) and air-cooler (HT-013) pressure drops. Worker notes: `~/llm/scripts/csl/b09_triage.txt`,
`~/llm/scripts/csl/b09_extra.txt`.

```
[x] C-95  T-TRIAGE     ht (CalebBell)                     → sources/ht/                                            — list and group the correlations of ht into families (one future .eescode file each); 24 families / 222 functions → C-96…C-119
[x] C-96  T-FUNC       HT-001   → heat_transfer/convection/internal_turbulent_nusselt            — turbulent and turbulent-entry internal Nu (Dittus-Boelter … Bhatti-Shah, Gnielinski) (23 functions, wave1); verify vs ht doctests + Python — CSL-0087
[x] C-97  T-FUNC       HT-002   → heat_transfer/convection/nucleate_boiling_and_chf              — pool nucleate boiling heat flux (9) + critical heat flux (Zuber, Serth-HEDH, HEDH-Montinsky) (12 functions, wave1); verify vs ht doctests + Python — CSL-0088
[x] C-98  T-FUNC       HT-003   → heat_transfer/convection/condensation_film                     — film condensation: Nusselt plate, Boyko-Kruzhilin, Akers-Deans-Crosser, kinetic correction, Cavallini, Shah (6 functions, wave1); verify vs ht doctests + Python — CSL-0089
[x] C-99  T-FUNC       HT-004   → components/heat_exchangers/hx_effectiveness_ntu                — Cmin/Cmax/Cr, NTU↔UA, eps(NTU, Cr) and NTU(eps, Cr) for counterflow, parallel, crossflow, boiler/condenser (8 functions, wave1); verify vs ht doctests + Python — CSL-0090
[x] C-100 T-FUNC       HT-005   → heat_transfer/convection/internal_laminar_and_curved_nu        — laminar (T_wall and q_wall), thermal entry region, rectangular duct, spiral/helical curved ducts (10 functions, high); verify vs ht doctests + Python — CSL-0091
[x] C-101 T-FUNC       HT-006   → heat_transfer/convection/free_conv_cylinders                   — 10 vertical-cylinder + 3 horizontal-cylinder free-convection correlations (13 functions, high); verify vs ht doctests + Python — CSL-0092
[x] C-102 T-FUNC       HT-007   → heat_transfer/convection/free_conv_plates_and_sphere           — Churchill-Chu vertical plate, McAdams/VDI/Rohsenow horizontal plate, Churchill sphere (5 functions, high); verify vs ht doctests + Python — CSL-0093
[x] C-103 T-FUNC       HT-008   → heat_transfer/convection/external_crossflow_cylinder           — single-cylinder crossflow (Zukauskas … Whitaker, Perkins-Leppert) (8 functions, high); verify vs ht doctests + Python — CSL-0094
[x] C-104 T-FUNC       HT-009   → heat_transfer/convection/tube_bank_nusselt                     — tube-bank Nu and row/angle correction factors (Grimison, Zukauskas, ESDU 73031, HEDH) (7 functions, high); verify vs ht doctests + Python — CSL-0095
[x] C-105 T-FUNC       HT-010   → components/heat_exchangers/plate_hx_heat_transfer              — plate HX single-phase Nu (Kumar, Martin, Muley-Manglik, Khan-Khan) + 5 plate two-phase boiling correlations (9 functions, high); verify vs ht doctests + Python — CSL-0096
[x] C-106 T-FUNC       HT-011   → heat_transfer/convection/two_phase_nonboiling_in_tube          — in-tube two-phase non-boiling HTC (Groothuis-Hendal, Martin-Sims, Hughmark, Aggour …) (9 functions, high); verify vs ht doctests + Python — CSL-0097
[x] C-107 T-FUNC       HT-012   → heat_transfer/convection/flow_boiling_in_tubes                 — flow and film boiling in tubes (Lazarek-Black, Li-Wu, Thome, Chen, Liu-Winterton …) (8 functions, high); verify vs ht doctests + Python — CSL-0098 (also covers THC-004, see C-92)
[x] C-108 T-FUNC       HT-013   → heat_transfer/convection/air_cooler_air_side                   — finned-bundle air-side HTC and dP (Briggs-Young, ESDU low/high fin, Ganguli-VDI) + 2 air-cooler noise correlations (8 functions, high); verify vs ht doctests + Python — CSL-0099
[x] C-109 T-FUNC       HT-014   → heat_transfer/convection/free_conv_enclosed_and_jackets        — enclosed plates, critical Rayleigh numbers, helical coils in tanks, vessel jackets (12 functions, medium); verify vs ht doctests + Python — CSL-0100
[x] C-110 T-FUNC       HT-015   → heat_transfer/convection/external_forced_conv_plates           — laminar/turbulent forced convection over a flat plate (4 functions, medium); verify vs ht doctests + Python — CSL-0101
[x] C-111 T-FUNC       HT-016   → components/heat_exchangers/hx_temperature_effectiveness_pntu   — P-NTU temperature effectiveness: TEMA E/G/H/J, plate, air cooler + the inverse NTU(P) relations (15 functions, medium); verify vs ht doctests + Python — CSL-0102
[x] C-112 T-FUNC       HT-017   → heat_transfer/pressure_drop/tube_bank_dp_bell_delaware         — shell-side dP (Kern, Zukauskas) + Bell-Delaware Jc, Jl, Jb, Js, Jr (7 functions, medium); verify vs ht doctests + Python — CSL-0103
[x] C-113 T-FUNC       HT-018   → heat_transfer/convection/supercritical_internal_nu             — near-supercritical internal convection (McAdams, Jackson, Swenson, Kitoh, Petukhov …) (18 functions, medium); verify vs ht doctests + Python — CSL-0104
[x] C-114 T-FUNC       HT-019   → components/heat_exchangers/lmtd_and_f_correction               — LMTD, Fakheri F correction, air-cooler Ft (3 functions, medium); verify vs ht doctests + Python — CSL-0105
[x] C-115 T-FUNC       HT-020   → heat_transfer/conduction/conduction_resistances_and_shapes     — cylindrical/plane-wall resistance, 6 shape factors, R-value conversions (14 functions, medium); verify vs ht doctests + Python — CSL-0106
[x] C-116 T-FUNC       HT-021   → heat_transfer/radiation/radiation_heat_flux                    — blackbody spectral radiance, radiant heat flux with back-radiation, grey transmittance (3 functions, medium); verify vs ht doctests + Python — CSL-0107
[x] C-117 T-FUNC       HT-022   → heat_transfer/convection/packed_bed_nusselt                    — packed-bed forced convection (4 functions, low); verify vs ht doctests + Python — CSL-0108
[x] C-118 T-FUNC       HT-023   → heat_transfer/convection/fin_efficiency_and_wall_factors       — circular-fin efficiency, wall correction factors for Nu and for frictional dP (3 functions, low); verify vs ht doctests + Python — CSL-0109
[x] C-119 T-FUNC       HT-024   → components/heat_exchangers/shell_and_tube_sizing               — tube counts, bundle diameters, TEMA clearances, baffle thickness, unsupported length (13 functions, low); verify vs ht doctests + Python — CSL-0110
[x] C-120 T-REVIEW     B-09                                                                                      — light scripted review (orchestrator)
```








---

### B-10 — New files in the ULiège collection (2026-10-06) ✅

The maintainer added EES files to `~/Nextcloud/thermo_models` (2026-10-06). `sweep.py` now keeps the TM/DG IDs stable
(a path already inventoried keeps its ID, existing rows are kept as they are, new files are appended): 50 new rows
TM-0553…TM-0602 (`procedures EES/` 32, `Steady-state models/` 10, `optim/` 4, `solar/` 4); new files also joined 7
existing rows (new groups DG-0119…DG-0125). The triage card (C-121) decides what is new and worth importing and what is
skipped (duplicates and variants are frequent), and proposes the import cards C-122… (done 2026-10-06: 14 cards C-122…C-135, CSL-0111…0124; details in `sources/thermo_models/README.md` §8). Worker notes:
`~/llm/scripts/csl/b10_triage.txt` (triage), `~/llm/scripts/csl/b10_extra.txt` (import cards).

```
[x] C-121 T-TRIAGE     TM-0553…TM-0602                     → sources/thermo_models/                                 — triage of the 2026-10-06 additions (duplicate / merged / discarded / todo); 22 todo / 18 duplicate / 8 discarded / 1 merged / 1 parked (SETP.LIB, licence) → C-122…C-135
[x] C-122 T-FUNC   TM-0585,TM-0496                          → components/heat_exchangers/plate_hx_correlations        — plate-HX correlations: 10 procedures (bogaerts, han, hsieh, kumar, kuo, martin, muley, thonon, wanniarachchi, yan); verification: TM-0585 stored solution + ht HT-005/HT-010 Python values — CSL-0111
[x] C-123 T-FUNC   TM-0564,TM-0569,TM-0579,TM-0566,TM-0571  → components/heat_exchangers/three_zone_hx_procedures      — 7 procedures (hx_cd, hx_ev, lmtd, single_phase_HX, EV, CD, evaporator2); verification: TM-0564/TM-0569 demo cases (energy balance) + ht HT-004 epsilon-NTU — CSL-0112
[x] C-124 T-IMPORT TM-0563 → components/heat_exchangers/condenser_3_zones_plate_correlations — three-zone plate condenser, Thonon/Kuo, R123+glycol (REFPROP variant TM-0562 described); verification: EES stored solution — CSL-0113
[x] C-125 T-IMPORT TM-0570 (TM-0582 auto-size variant)      → components/heat_exchangers/evaporator_3_zones_plate_correlations — three-zone plate evaporator, Thonon/Hsieh, R245fa+glycol+oil; verification: EES stored solution + TM-0582 parametric table — CSL-0114
[x] C-126 T-IMPORT TM-0575                                  → components/heat_exchangers/hx_fem_evaporator_discretised  — discretised hxfem evaporator, smoothed revision of TM-0275; verification: EES stored solution — CSL-0115
[x] C-127 T-IMPORT TM-0596                                  → cycles/refrigeration_heat_pumps/heat_pump_vitocal_300g  — scroll compressor + two plate HXs (needs CSL-0079 + expander of TM-0597/CSL-0037); verification: EES stored solution — CSL-0116
[x] C-128 T-IMPORT TM-0565                                  → components/expanders_turbines/double_stage_scroll_expander — two-stage hermetic scroll expander (Lemort/Quoilin/Pire correlations, MODULE); verification: EES stored solution — CSL-0117
[x] C-129 T-IMPORT TM-0593                                  → components/valves_nozzles_piping/air_nozzle_ejector      — air ejector, choked primary nozzle + entrainment; verification: EES stored solution — CSL-0118
[x] C-130 T-IMPORT TM-0589                                  → renewables/solar_thermal/solar_geometry_sun_path         — solar geometry (declination, hour angle, altitude, azimuth, sunrise; `nDay_` to check); verification: EES stored solution — CSL-0119
[x] C-131 T-IMPORT TM-0588                                  → components/valves_nozzles_piping/ball_valve_authority   — equivalent opening diameter / valve authority from the ball angle; verification: EES stored solution + Idel'cik p.339 — CSL-0120
[x] C-132 T-FUNC   TM-0574                                  → fundamentals/properties/heat_transfer_fluid_properties     — prop_htf: MEG, Therminol VP-1/66, oil (companion of CSL-0079); verification: HEDH HTF-VP1 sheet values — CSL-0121
[x] C-133 T-FUNC   TM-0558,TM-0559,TM-0587,TM-0581           → components/instrumentation/nozzle_discharge_coefficients  — ASHRAE 41.2/ISO R859 (4 nozzles), ISO 5167 long radius, admission, range checker; verification: ISO 5167 part vs CSL-0075 + ASHRAE 41.2 — CSL-0122
[x] C-134 T-FUNC   TM-0560                                  → components/compressors/copeland_catalogue_correlation   — 3rd-order ARI/Copeland polynomial ZH38K4E-TFD (five 242×2 tables); verification: EES stored solution — CSL-0123  **Then:** CSL-0116 (Vitocal 300-G, C-127) is blocked partly by this missing catalogue table — add its runnable `_coolsolve` variant once the table is in the library.
[x] C-135 T-IMPORT TM-0554                                  → heat_transfer/pressure_drop/plate_hx_pressure_drop_identification — REFPROP mixtures, likely blocked; verification: EES stored solution — CSL-0124
[x] C-136 T-REVIEW     B-10                                                                                      — light scripted review (orchestrator)
```

### B-11 — ULiège collection: remaining wave1/high candidates (Phase 3B) ☐

22 representatives still `todo` at wave1/high (`modeles/` 12, model data bank 4, *machines et systèmes thermiques* 3,
MCI 3). The planning card triages them against the library and proposes the import cards (from C-140), each tagged
[hard] or [std] to route it: [hard] → glm-5.3-flash, [std] → the free worker (one opencode worker at a time,
bunny or muse — maintainer, 2026-10-08). Worker notes: `~/llm/scripts/csl/b11_plan.txt` (plan),
`~/llm/scripts/csl/b11_extra.txt` (imports from the ULiège collection).

```
[x] C-137 T-PLAN       thermo_models wave1/high (22)      → sources/thermo_models/                                 — triage vs the library and 22 rows: 20 todo / 2 merged → 20 cards C-140…C-159 (CSL-0148…0167; 15 [hard])
[x] C-140 T-IMPORT TM-0042 (DG-0006) → cycles/refrigeration_heat_pumps/scroll_volume_ratio_cycle_r134a — [std] scroll built-in volume ratio vs isentropic efficiency and cycle COP (R134a, saturated); verification: EES stored solution (5/30 vars, dup-group copies) — CSL-0148
[x] C-141 T-IMPORT TM-0136 (DG-0029) → cycles/engines/gas_engine_complete_model — [hard] complete gas engine: throttle, carburettor, pressure drop, combustion, recuperator, water circuits (link CSL-0034); verification: EES stored solution (97/98) + external Lookup 1 — CSL-0149
[x] C-142 T-IMPORT TM-0231 → fundamentals/combustion/adiabatic_flame_dissociation — [hard] CH4/fuel-oil adiabatic flame temperature with/without dissociation (built-in Chem_Equil/NASA → blocked expected); verification: EES stored solution (26/28) — CSL-0150
[x] C-143 T-IMPORT TM-0235 → cycles/engines/engine_derating_iso3046 — [hard] engine derating per ISO 3046/1 (ambient P/T); verification: EES stored solution (17/17) — CSL-0151
[x] C-144 T-IMPORT TM-0240 → components/compressors/turbocharger_combustion_products — [hard] turbocharger matching with combustion products (SUBPROGRAM flatten D10, cpbar lib → CSL-0005); verification: EES stored solution (109/111) — CSL-0152
[x] C-145 T-IMPORT TM-0268 (DG-0122) → cycles/organic_rankine/orc_whr_refprop_cost — [hard] WHR ORC, scroll expander, REFPROP mixtures + cost model (CS-GAP-REFPROP → blocked; Thonon/Kuo/prop_htf → CSL-0113/0114/0121); verification: EES stored solution (386/386) — CSL-0153
[x] C-146 T-IMPORT TM-0270 (DG-0059) → energy_systems/economics/investment_npv_payback — [std] NPV and simple payback of energy-saving investments; verification: parametric table1 (23x2) + EES stored solution (297/297) — CSL-0154
[x] C-147 T-IMPORT TM-0274 → cycles/refrigeration_heat_pumps/inverter_air_water_heat_pump — [hard] reversible inverter air-to-water heat pump (Daikin Altherma type), 560 eq, SUBPROGRAM flatten; verification: EES stored solution (226/492) — CSL-0155
[x] C-148 T-IMPORT TM-0277 (DG-0064) → components/compressors/refrigeration_screw_compressor_r22 — [hard] screw compressor reference model in an R22 cycle, full-load/part-load (kPa/kJ → convert); verification: EES stored solution (122/122) — CSL-0156
[x] C-149 T-IMPORT TM-0282 (DG-0066) → components/compressors/reciprocating_catalogue_r717 — [hard] reciprocating compressor from catalogue data: RPM/part-load maps (R717, DUPLICATE ≈399 eq; Copeland kin → CSL-0123); verification: EES stored solution (645/645) — CSL-0157
[x] C-150 T-IMPORT TM-0312 (DG-0073) → heat_transfer/pressure_drop/gas_pipe_insulated_pressure_drop — [hard] gas pipe pressure drop and heat gain: Colebrook, insulation, fittings (companion .LKT); verification: EES stored solution (52/52) — CSL-0158
[x] C-151 T-IMPORT TM-0314 (DG-0124) → cycles/organic_rankine/orc_void_fraction_charge — [hard] low-temperature ORC (R134a) with void-fraction charge of the heat exchangers; verification: EES stored solution (298/299) — CSL-0159
[x] C-152 T-IMPORT TM-0316 (DG-0075) → renewables/photovoltaics/pv_module_single_diode — [hard] PV module single-diode I-V curve (embedded 'PVModules' table; UW F-Chart provenance to clear first); verification: parametric table1 (20x2) + EES stored solution (3276/3284) — CSL-0160
[x] C-153 T-IMPORT TM-0319 (DG-0125) → components/heat_exchangers/plate_hx_thermal_resistances — [hard] single-phase plate HX resistance model (Martin), brine side via Brineprop2 (→ CSL-0111/CSL-0079); verification: EES stored solution (38/38) — CSL-0161
[x] C-154 T-IMPORT TM-0321 (DG-0076) → hvac/air_handling/glycol_runaround_recovery_loop — [hard] air-to-air glycol run-around heat-recovery loop (epsilon-NTU coils, Braun hypothesis, pump); verification: EES stored solution (144/144) — CSL-0162
[x] C-155 T-IMPORT TM-0470 → hvac/air_handling/cooling_coil_paramid — [hard] cooling-coil parameter identification (PARAMID reference; measured-data table 3335x2; → CSL-0074); verification: EES stored solution (79/92) + parametric Table 2 — CSL-0163
[x] C-156 T-IMPORT TM-0474 (DG-0114) → hvac/air_handling/heating_coil_refsim — [std] heating-coil reference simulation model (RefSim; → CSL-0074); verification: EES stored solution (48/48) — CSL-0164
[x] C-157 T-IMPORT TM-0485 → components/pumps_fans/centrifugal_fan_paramid — [std] centrifugal-fan parameter identification (ParamID reference; → CSL-0071); verification: EES stored solution (113/114) — CSL-0165
[x] C-158 T-IMPORT TM-0491 → components/boilers_burners/boiler_modulating_burner_refsim — [hard] boiler with modulating burner (MODULE flatten D10; cpbar → CSL-0005; 11840x2 table); verification: EES stored solution (116/116) + parametric table1 — CSL-0166
[x] C-159 T-IMPORT TM-0499 (DG-0117) → components/compressors/reciprocating_polynomial_r22 — [hard] reciprocating compressor reference in R22 cycle: polynomial modelling (bar/kJ → convert; → CSL-0022); verification: EES stored solution (102/102) — CSL-0167
[x] C-160 T-REVIEW     B-11                                                                                      — light scripted review (orchestrator)
[x] C-139 T-REVIEW     taxonomy at M2 (P6.2)                                                                       — 123 models: propose splits of crowded categories and the taxonomy version bump (maintainer decides)
```

### B-13 — ULiège collection: medium candidates (started 2026-10-15) ☐

Medium `todo` rows, one model at a time, two workers. Cards are written as they are assigned (no separate plan file yet). `$Export` is omitted and is not a blocker (`CS-GAP-EXPORT`, not planned).

```
[x] C-194 T-IMPORT TM-0262 → buildings/radiator_refsim — [std] hot-water radiator reference model (epsilon-NTU, conductance scaled by the temperature difference); verification: EES stored solution (14/14) — CSL-0168
[x] C-195 T-IMPORT TM-0344 → components/compressors/r134a_compressor_minimum_power — [std] Cengel 7-41, isentropic R134a compression, minimum power; verification: EES stored solution (11/11; absolute h and s differ by the reference state) — CSL-0169
[x] C-196 T-IMPORT TM-0483 → components/valves_nozzles_piping/return_duct_simplified — [std] return-duct simplified model (curve-fit pressure drop and heat gain); verification: EES stored solution (20/20) — CSL-0170
[x] C-197 T-IMPORT TM-0339 → cycles/refrigeration_heat_pumps/r134a_condenser_heat_rejection — [std] Cengel 6-54, R134a heat-pump condenser heat rejection and COP; verification: EES stored solution (10/10) — CSL-0171
[x] C-198 T-IMPORT TM-0427 → fundamentals/processes/rigid_tank_two_compartments_water — [std] two equal water compartments in a rigid tank, final equilibrium (kPa/kJ → convert); verification: EES stored solution (11/11) — CSL-0172
[x] C-199 T-IMPORT TM-0410 → components/heat_exchangers/r134a_condenser_water_circuit — [std] R134a condenser rejecting heat to a water circuit (kPa/kJ → convert); verification: EES stored solution (17/17) — CSL-0173
[x] C-200 T-IMPORT TM-0340 → components/expanders_turbines/steam_turbine_isentropic_efficiency — [std] Cengel 7-104, steam turbine with isentropic efficiency; verification: EES stored solution (15/15) — CSL-0174
[x] C-201 T-IMPORT TM-0261 → buildings/cooling_ceiling_simplified — [std] cooling ceiling with thermostatic valve, simplified sizing; verification: EES stored solution (21/21) — CSL-0175
[x] C-202 T-IMPORT TM-0333 → fundamentals/processes/piston_cylinder_water_constant_pressure — [std] Cengel 3-55, piston-cylinder of liquid/vapour water heated at constant pressure; verification: EES stored solution (12/12) — CSL-0176
[x] C-203 T-IMPORT TM-0059 → components/compressors/turbocompressor_similarity_laws — [std] MSTh turbocompressor optimal-regime similarity laws; verification: EES stored solution (13/13) — CSL-0177
[x] C-204 T-IMPORT TM-0241 → cycles/engines/intake_valve_sizing — [std] MCI intake-valve sizing for a square engine; verification: EES stored solution (15/15) — CSL-0178
[x] C-205 T-IMPORT TM-0093 (DG-0020) → hvac/cooling_towers/cooling_tower_counterflow_outlet — [std] MSTh counterflow cooling tower, outlet water temperature; verification: EES stored solution (24/24) — CSL-0179
[x] C-206 T-IMPORT TM-0409 → components/valves_nozzles_piping/aircraft_engine_diffuser — [std] MECA0002 aircraft-engine diffuser (kPa/kJ → convert); verification: EES stored solution (20/20) — CSL-0180
[x] C-207 T-IMPORT TM-0364 → components/compressors/centrifugal_air_compressor_power — [std] THD example 5.14, centrifugal air compressor power (kPa/kJ → convert); verification: EES stored solution (9/9) — CSL-0181
[x] C-208 T-IMPORT TM-0418 (DG-0086) → components/expanders_turbines/geothermal_steam_turbine — [std] geothermal hot water driving a 1000 kW steam turbine (kPa/kJ → convert); verification: EES stored solution (18/18) — CSL-0182
[x] C-209 T-IMPORT TM-0301 (DG-0071) → components/pumps_fans/pump_polynomial_identification — [std] Laborelec pump curve identification from catalogue data (kPa/kJ → convert); verification: EES stored solution (17/17) — CSL-0183
[x] C-210 T-IMPORT TM-0426 (DG-0101) → buildings/heat_pump_house_carnot — [std] house heated and cooled by a Carnot heat pump (kJ → convert); verification: EES stored solution (15/15) — CSL-0184
[x] C-211 T-IMPORT TM-0244 → cycles/engines/diesel_injection_sizing — [std] MCI diesel injection timing and mixture richness; verification: EES stored solution (16/16) — CSL-0185
[x] C-212 T-IMPORT TM-0425 → cycles/refrigeration_heat_pumps/carnot_engine_refrigerator — [std] Carnot engine driving a Carnot refrigerator at −30 °C (kJ → convert); verification: EES stored solution (14/14) — CSL-0186
[x] C-213 T-IMPORT TM-0306 → components/pumps_fans/fan_polynomial_identification — [std] Laborelec fan curve identification from catalogue data (kPa/kJ → convert); verification: EES stored solution (13/13) — CSL-0187
[x] C-214 T-IMPORT TM-0250 → cycles/engines/fuel_co2_per_km — [std] MCI CO2 emissions in g/km from fuel consumption; verification: EES stored solution (6/6) — CSL-0188
[x] C-215 T-IMPORT TM-0423 → components/expanders_turbines/r134a_turbine_power — [std] R134a turbine, 78 % isentropic efficiency, 5 kW (kJ → convert); verification: EES stored solution (24/24) — CSL-0189
[x] C-216 T-IMPORT TM-0411 → components/valves_nozzles_piping/steam_nozzle_exit — [std] steam nozzle at 17 bar and 370 °C (kJ → convert); verification: EES stored solution (21/21) — CSL-0190
[x] C-217 T-IMPORT TM-0348 → cycles/steam_power/steam_reheat_power_plant — [std] Cengel 10-34, steam plant with reheat, net power 80 MW; verification: EES stored solution (37/37) — CSL-0191
[x] C-218 T-IMPORT TM-0354 → cycles/engines/otto_cycle_cengel — [std] Cengel 9-37, air-standard Otto cycle, compression ratio 9.5; verification: EES stored solution (25/25) — CSL-0192
[x] C-219 T-IMPORT TM-0391 → fundamentals/processes/mixing_chamber_exergy — [std] water and steam mixing chamber, exergy destruction (kJ → convert); verification: EES stored solution (31/31) — CSL-0193
[x] C-220 T-IMPORT TM-0353 → hvac/psychrometrics/humid_air_steam_injection — [std] Cengel 14-75, humid air with steam injection; verification: EES stored solution (21/21) — CSL-0194
[x] C-221 T-IMPORT TM-0421 → cycles/steam_power/power_plant_cooling_river — [std] 1 GW steam plant and its cooling river (kJ → convert); verification: EES stored solution (26/26) — CSL-0195
[x] C-222 T-IMPORT TM-0318 → components/valves_nozzles_piping/reference_pipe — [std] Lebrun reference pipe, pressure drop and heat gain; verification: EES stored solution (54/54) — CSL-0196
[x] C-223 T-IMPORT TM-0392 → fundamentals/processes/rigid_tank_compressor_exergy — [std] rigid tank filled by a compressor, reversible work from exergy (kJ → convert); verification: EES stored solution (25/25) — CSL-0197
[x] C-224 T-IMPORT TM-0089 → hvac/cooling_towers/cooling_tower_wetbulb_exchanger — [std] MSTh counterflow tower as a dry exchanger on wet-bulb temperatures; verification: EES stored solution (28/28) — CSL-0198
[x] C-225 T-IMPORT TM-0063 → components/expanders_turbines/turboexpander_laval_wheel — [std] MSTh isentropic nozzle plus Laval wheel; verification: EES stored solution (27/28) — CSL-0199
[x] C-226 T-IMPORT TM-0144 → cycles/gas_turbines/gas_turbine_reduced_quantities — [std] MSTh gas turbine, nominal regime and reduced quantities; verification: EES stored solution (50/51) — CSL-0200
[x] C-227 T-IMPORT TM-0428 → cycles/engines/stirling_cycle_r4bis — [std] ideal Stirling cycle with regenerator (kJ → convert); verification: EES stored solution (36/36) — CSL-0201
[x] C-228 T-IMPORT TM-0036 (DG-0009) → components/compressors/roots_compressor_10l — [std] MSTh 10 L Roots compressor; the 5 cm inlet orifice has no real root (failing, no .sol) — CSL-0202
[x] C-229 T-IMPORT TM-0302 → components/pumps_fans/variable_speed_pump_simulation — [std] Laborelec variable-speed pump from dimensionless polynomials (kPa/kJ → convert); verification: EES stored solution (26/26) — CSL-0203
[x] C-230 T-IMPORT TM-0347 (DG-0078) → cycles/gas_turbines/brayton_cycle_cengel_9_76 — [std] Cengel 9-76, Brayton cycle, 70 MW, pressure ratio 12 (temperatures in K); verification: EES stored solution (25/25) — CSL-0204
[x] C-231 T-IMPORT TM-0307 → components/pumps_fans/vav_fan_simulation — [std] Laborelec variable-speed fan from dimensionless polynomials (kPa/kJ → convert); verification: EES stored solution (20/20) — CSL-0205
[x] C-232 T-IMPORT TM-0243 → cycles/engines/gasoline_double_injection — [std] MCI double fuel injection in a gasoline engine; verification: EES stored solution (20/20) — CSL-0206
[x] C-233 T-IMPORT TM-0064 (DG-0014) → components/expanders_turbines/turboexpander_parameter_identification — [std] MSTh turbo-expander parameter identification from new data; verification: EES stored solution (30/30) — CSL-0207
[x] C-234 T-IMPORT TM-0349 → cycles/steam_power/steam_reheat_power_plant_arrays — [std] Cengel 10-34b, reheat Rankine cycle with state arrays, 80 MW; verification: EES stored solution (74/74) — CSL-0208
[x] C-235 T-IMPORT TM-0351 (DG-0079) → cycles/refrigeration_heat_pumps/r134a_water_cooled_condenser — [std] Cengel 11-11, R134a cycle with a water-cooled condenser; verification: EES stored solution (29/29) — CSL-0209
[x] C-236 T-IMPORT TM-0360 (DG-0081) → fundamentals/processes/piston_cylinder_spring_water — [std] water heated in a piston-cylinder with a spring (kPa/kJ → convert); verification: EES stored solution (40/40) — CSL-0210
[x] C-237 T-IMPORT TM-0236 → cycles/engines/engine_cylinder_count — stopped: CoolSolve rejects LowerHeatingValue(H2); no registered gap, so the model was not shipped and TM-0236 stays todo — no id
[x] C-238 T-IMPORT TM-0447 → cycles/refrigeration_heat_pumps/reverse_brayton_intercooling — [std] air refrigeration cycle with intercooling (kPa/kJ → convert); verification: EES stored solution (49/49) — CSL-0212
[x] C-239 T-IMPORT TM-0415 (DG-0099) → components/compressors/centrifugal_air_compressor_ke — [std] MECA0002 example 5.14, centrifugal compressor power with kinetic energy (kPa → convert, temperatures in K); verification: EES stored solution (10/10) — CSL-0213
[x] C-240 T-IMPORT TM-0400 (DG-0098) → fundamentals/processes/piston_cylinder_stops_air — [std] air in a piston-cylinder with stops (kPa/kJ → convert, temperatures in K); verification: EES stored solution (17/17) — CSL-0214
[x] C-241 T-IMPORT TM-0090 (DG-0022) → hvac/cooling_towers/cooling_tower_half_speed — [std] MSTh cooling tower at nominal and half fan speed; verification: EES stored solution (59/59) — CSL-0215
[x] C-242 T-IMPORT TM-0012 (DG-0004) → cycles/refrigeration_heat_pumps/refrigeration_compressor_r22_r134a — [std] MSTh R1 Ex3, refrigeration compressor with fixed loss and clearance, R22 and R134a; verification: EES stored solution (52/52) — CSL-0216
[x] C-243 T-IMPORT TM-0048 (DG-0011) → components/compressors/compressor_inlet_drop_speed_leakage — [std] MSTh R3 Ex2, compressor with inlet pressure drop and speed-dependent leakage; verification: EES stored solution (51/51) — CSL-0217
[x] C-244 T-IMPORT TM-0142 (DG-0030) → cycles/gas_turbines/gas_turbine_part_load — [std] MSTh R9 Ex1 continued, single-shaft gas turbine at part load; verification: EES stored solution (50/50) — CSL-0218
[x] C-245 T-IMPORT TM-0114 (DG-0026) → components/boilers_burners/boiler_full_load_chamber — [std] MSTh R7 Ex4, boiler full-load model with a combustion chamber and fictitious exchangers; verification: EES stored solution (76/77) — CSL-0219
[x] C-246 T-IMPORT TM-0145 → cycles/gas_turbines/gas_turbine_any_regime — [std] MSTh R9 Ex2, single-shaft gas turbine at any regime from a compressor map; verification: EES stored solution (42/45) — CSL-0220
[x] C-247 T-IMPORT TM-0245 → cycles/engines/supercharged_engine_air_flow — [std] MCI TP6, supercharged engine air flow and compressor; verification: EES stored solution (29/31) — CSL-0221
[x] C-248 T-IMPORT TM-0158 → cycles/refrigeration_heat_pumps/r22_unloaded_cylinders — [std] MSTh, R22 compressor on 4 cylinders and on 2; verification: EES stored solution (101/101) — CSL-0222
[x] C-249 T-IMPORT TM-0246 → cycles/engines/turbocharged_engine_expander — [std] MCI TP6, turbocharged engine with an expander temperature drop; native file blocked by CS-GAP-MOLARMASS-ELEMENT, variant verified (31/34) — CSL-0223
[x] C-250 T-IMPORT TM-0363 (DG-0083) → components/expanders_turbines/steam_turbine_heat_loss — [std] THD example 5.10, steam turbine with heat loss (kPa/kJ → convert); verification: EES stored solution (19/19) — CSL-0224
[x] C-251 T-IMPORT TM-0379 (DG-0089) → fundamentals/processes/co2_tank_ideal_gas — [std] MECA0002 exercise 3.9, CO2 tank mass and ideal-gas error (kPa → convert, temperatures in K); verification: EES stored solution (13/13) — CSL-0225
[x] C-252 T-IMPORT TM-0436 → cycles/gas_turbines/turbojet_component_efficiencies — [std] MECA0002 exercise 5, turbojet with component efficiencies (kPa/kJ → convert); verification: EES stored solution (55/55) — CSL-0226
[x] C-253 T-IMPORT TM-0086 (DG-0019) → hvac/air_handling/evaporative_condenser_effectiveness — [std] MSTh R5 exercise 3, evaporative condenser as a semi-isothermal exchanger (already SI); verification: EES stored solution (13/13) — CSL-0227
[x] C-254 T-IMPORT TM-0457 → cycles/refrigeration_heat_pumps/r113_heat_pump_second_law — [std] August 2022 example, second-law efficiency of an R113 heat pump (pressures already in Pa, temperatures in K); verification: EES stored solution (15/15) — CSL-0228
[x] C-255 T-IMPORT TM-0461 → cycles/organic_rankine/orc_r113_power_to_power_ratio — [std] August 2022 example, ORC turbine power over heat-pump compressor power (pressures already in Pa, temperatures in K); verification: EES stored solution (18/18) — CSL-0229
[x] C-256 T-IMPORT TM-0397 (DG-0082) → fundamentals/processes/rigid_vessel_water_heat_removal — [std] MECA0002 exercise 1, rigid vessel of water cooled at constant volume (kJ → convert, temperatures in K); verification: EES stored solution (13/13) — CSL-0230
[x] C-257 T-IMPORT TM-0060 → components/compressors/turbocompressor_optimal_inlet — [std] MSTh exercise, turbocompressor optimal speed and flow at new inlet conditions (already SI); verification: EES stored solution (13/13) — CSL-0231
[x] C-258 T-IMPORT TM-0100 → hvac/cooling_towers/cooling_tower_water_air_sides — [std] MSTh R6 exercise 1, cooling tower water and air sides (already SI); verification: EES stored solution (28/28) — CSL-0232
[x] C-259 T-IMPORT TM-0174 → energy_systems/cogeneration/cogeneration_monthly_demand — [std] MSTh exercise 2, monthly solar capture and backup heat (already SI); verification: EES stored solution (15/15) — CSL-0233
[x] C-260 T-IMPORT TM-0062 → components/expanders_turbines/turboexpander_ideal_nozzle_laval — [std] MSTh R4 exercise 2, ideal nozzle and Laval wheel (already SI); verification: EES stored solution (28/28) — CSL-0234
[x] C-261 T-IMPORT TM-0068 → components/compressors/turbomachine_optimal_diameter — [std] MSTh R4 exercise 6, optimal diameter and speed from flow and head coefficients (already SI); verification: EES stored solution (17/17) — CSL-0235
[x] C-262 T-IMPORT TM-0373 → cycles/steam_power/power_plant_river_carnot — [std] exercise 6.22, 1 GW plant cooled by river water, Carnot efficiency (already SI); verification: EES stored solution (13/13) — CSL-0236
[x] C-263 T-IMPORT TM-0345 → fundamentals/processes/air_isentropic_compression_cp — [std] Cengel 7-75, isentropic air compression, constant cp versus property functions (already SI); verification: EES stored solution (13/13) — CSL-0237
[x] C-264 T-IMPORT TM-0332 → fundamentals/properties/r134a_two_states — [std] Cengel 3-31, R134a properties at three states (already SI); verification: EES stored solution (13/13) — CSL-0238
[x] C-265 T-IMPORT TM-0372 → buildings/heat_pump_house_seasonal_power — [std] exercise 6.21, heat-pump power for a house in winter and summer (already SI); verification: EES stored solution (15/15) — CSL-0239
[x] C-266 T-IMPORT TM-0305 → components/pumps_fans/sihi_pump_simulation — [std] Laborelec 2002 SIHI pump, similarity polynomials (kPa on the inlet pressure only); verification: EES stored solution (14/14) — CSL-0240
[x] C-267 T-IMPORT TM-0327 → fundamentals/processes/helium_balloon_buoyancy — [std] Cengel 1-101, helium balloon buoyancy and acceleration (already SI); verification: EES stored solution (10/10) — CSL-0241
[x] C-268 T-IMPORT TM-0330 → fundamentals/processes/hydroelectric_head_power — [std] Cengel 2-123, hydroelectric power from flow, head and turbine efficiency (kPa unit system, no pressure in the window); verification: EES stored solution (11/11) — CSL-0242
[x] C-269 T-IMPORT TM-0342 → fundamentals/processes/water_tank_entropy_change — [std] Cengel 7-34, entropy change of water in an insulated rigid tank (already SI); verification: EES stored solution (16/16) — CSL-0243
[x] C-270 T-IMPORT TM-0238 → cycles/engines/engine_dynamometer_test — [std] MCI TP3 Ex5, dynamometer power, friction and brake mean effective pressure (already SI); verification: EES stored solution (16/16) — CSL-0244
[x] C-271 T-IMPORT TM-0287 → components/compressors/grasso_screw_rpm_efficiencies — [std] Laborelec 2002 Grasso screw, isentropic efficiency versus rpm (kJ unit system, no energy in the window); verification: EES stored solution (12/12) — CSL-0245
[x] C-272 T-IMPORT TM-0338 → cycles/refrigeration_heat_pumps/heat_pump_room_cop — [std] Cengel 6-44, heat-pump power from COP for a room (kPa unit system, no pressure in the window); verification: EES stored solution (8/8) — CSL-0246
[x] C-273 T-IMPORT TM-0336 → fundamentals/processes/water_stream_adiabatic_mixing — [std] Cengel 5-75, adiabatic mixing of two water streams (pressure already in pascals); verification: EES stored solution (10/10) — CSL-0247
[x] C-274 T-IMPORT TM-0458 → cycles/organic_rankine/orc_r113_turbine_outlet_temperature — [std] August 2022 Q2 as an example, R113 turbine outlet temperature (kelvin unit system, enthalpy drop already in J/kg); verification: EES stored solution (11/11) — CSL-0248
```

### B-12 — LaboThapPy and TESPy: wave1/high translations (Phases 3D/3E) ☐

≈ 16 LaboThapPy and 15 TESPy candidates at wave1/high (pilots: C-12, C-13). The planning card triages them against
the library (overlaps with ULiège models, `ht` and ThermoCycle are frequent) and proposes the translation cards (from
C-170), tagged [hard]/[std]. Worker notes: `~/llm/scripts/csl/b12_plan.txt` (plan), `~/llm/scripts/csl/b12_extra.txt` (translation cards). Dependencies: C-185 after C-180 (Stodola cone law), C-191 after C-184 (combustion chamber), C-192 uses CSL-0121.

```
[x] C-138 T-PLAN       LaboThapPy + TESPy wave1/high      → sources/labothappy/, sources/tespy/                   — triage vs the library and 31 rows: 24 todo / 7 merged → 23 cards C-170…C-192 (CSL-0125…0147)
[x] C-170 T-TRANSLATE LTP-009 → components/pumps_fans/pump_curve_similarity — [std] pump from manufacturer curves + affinity laws, NPSH, 3 modes; verification: examples/pump/pump_curve_similarity_example.py re-run in a throw-away venv (Q~N, H~N^2 exact) — CSL-0125
[x] C-171 T-TRANSLATE LTP-011 → components/heat_exchangers/hx_constant_effectiveness — [std] enthalpy-based constant-effectiveness HX (recuperator/IHX/gas cooler); verification: hex_csteff_example.py + eta=1 cold-inlet self-check — CSL-0126
[x] C-172 T-TRANSLATE LTP-012 → components/heat_exchangers/hx_constant_effectiveness_discretised — [hard] pinch-limited discretised HX (sCO2 recuperator); verification: hex_csteff_disc_example.py (n_disc 100/Pinch 10 K, 20/0), min_i dT = Pinch — CSL-0127
[x] C-173 T-TRANSLATE LTP-014 → components/heat_exchangers/hx_eps_ntu_plate_pipe — [std] UA from plate/pipe geometry, wall+fouling, Gnielinski; verification: TESPy test_labothappy_reference Q=3961.9 W, 295.54/296.98 K — CSL-0128
[x] C-174 T-TRANSLATE LTP-020 → renewables/solar_thermal/parabolic_trough_collector_discretised — [std] absorber marching over DUPLICATE cells with the Soponova map; verification: collector example (1-50 cells, 10 collectors) vs CSL-0083 — CSL-0129
[x] C-175 T-FUNC LTP-028 → heat_transfer/pressure_drop/pipe_pressure_drop_correlations — [std] 6 friction factors + Friedel/MSH/Choi dP, acceleration, gravity; verification: original papers (Churchill 1977, Friedel 1979, MSH 1986) — CSL-0130
[x] C-176 T-FUNC LTP-033 → heat_transfer/convection/void_fraction_correlations — [std] 13 void-fraction models; verification: void_fraction_example.py re-run in a venv + original papers/ACHP — CSL-0131
[x] C-177 T-FUNC LTP-048 → fundamentals/properties/r1233zd_thermal_conductivity — [std] R1233zd(E) conductivity (CoolProp has none); verification: Perkins & Huber 2017 coefficients (same source as the EES data) — CSL-0132
[x] C-178 T-TRANSLATE LTP-055 → cycles/refrigeration_heat_pumps/heat_pump_propane_pinch — [std] propane pinch-based HP (IHX case = CSL-0039, cross-check only); verification: fpi_HeatPump_example.py (p_low/p_high, COP) + exact pinch — CSL-0133
[x] C-179 T-TRANSLATE LTP-056 → cycles/organic_rankine/orc_preheated_recuperated_cyclopentane — [std] preheated+recuperated ORC, Zorlu site (correct the preheater-source bug); verification: fpi_orc_example.py re-run + CSL-0039 states — CSL-0134
[x] C-180 T-TRANSLATE TSP-003 → components/expanders_turbines/turbine_stodola_offdesign — [std] Stodola cone law + efficiency characteristic; verification: doctest P=-10 452 574 W, x=0.914; test_Turbine 28.8 t/h → 88.6 bar, eta 0.898 — CSL-0135
[x] C-181 T-TRANSLATE TSP-006 → components/compressors/polynomial_compressor_en12900 — [std] EN12900 10-coeff. eta_is/eta_v polynomials + dissipation; verification: test_polynomial_compressor.py catalogue tables, Bitzer map; cross-check CSL-0123 — CSL-0136
[x] C-182 T-TRANSLATE TSP-008,TSP-009 → components/heat_exchangers/hx_lmtd_ua — [std] UA/smoothed-LMTD HX with ttd+pinch specs (Condenser as _condenser variant); verification: test_HeatExchanger/test_Condenser doctests — CSL-0137
[x] C-183 T-TRANSLATE TSP-014 → components/heat_exchangers/hx_moving_boundary_bell — [hard] Bell 2015 moving boundary (zone UA, area constraint); verification: bell2015_five_cases.json Q 452-4582 W (0.1 %/0.5 K) — CSL-0138
[x] C-184 T-TRANSLATE TSP-022 → fundamentals/combustion/combustion_chamber — [std] fuel/air stoichiometry, lambda, flue-gas species; verification: test_combustion.py + cgam-ebsilon-results.csv — CSL-0139
[x] C-185 T-TRANSLATE TSP-034 → cycles/steam_power/rankine_cycle_part_load — [std] Rankine + cooling water + motor/generator + part load (needs C-180); verification: rankine.py re-run 13.21/0.224/33.69 MW, eta 38.6 %, x 0.866 — CSL-0140
[x] C-186 T-TRANSLATE TSP-036 → cycles/gas_turbines/gas_turbine_open_cycle — [std] open Brayton with combustion chamber + generator; verification: gas_turbine.py re-run in a venv, blocks vs the CGAM reference — CSL-0141
[x] C-187 T-TRANSLATE TSP-037 → energy_systems/district_heating/district_heating_loop — [std] DH loop: consumer, feed pump, pipes with dP and heat loss; verification: district_heating.py re-run + loop energy balance — CSL-0142
[x] C-188 T-TRANSLATE TSP-040 → cycles/steam_power/rankine_cycle_two_extractions — [std] HP/MP/LP plant, two closed FWHs, drains (sweep replaces pymoo); verification: optimization_example.py re-run + balances — CSL-0143
[x] C-189 T-TRANSLATE TSP-042 → cycles/gas_turbines/sco2_recompression_brayton — [hard] sCO2 recompression, 2 sectioned recuperators; verification: Penkuhn & Tsatsaronis 2018 table (st.1 35 C/75 bar, st.4 600 C/250 bar) — CSL-0144
[x] C-190 T-TRANSLATE TSP-044 → cycles/refrigeration_heat_pumps/refrigeration_co2_transcritical_booster — [std] CO2 booster supermarket cycle; verification: co2_cycle.ipynb re-run (13/26/32/57.3 bar, 25/75 kW) — CSL-0145
[x] C-191 T-TRANSLATE TSP-050 → energy_systems/cogeneration/cgam_cogeneration — [std] CGAM cogeneration benchmark (needs C-184); verification: cgam-ebsilon-results.csv, comp 29.66 / turb 59.66 MW < 0.5 % — CSL-0146
[x] C-192 T-TRANSLATE TSP-051 → cycles/steam_power/segs_solar_power_plant — [hard] SEGS 7-stage plant, 5 FWHs, cooling tower (needs CSL-0121); verification: Ebsilon 31.769 MW, T(c79) 296.254 C — CSL-0147
[x] C-193 T-REVIEW     B-12                                                                                      — light scripted review (orchestrator)
```

### B-14 — New inputs of 2026-10-21, re-check on CoolSolve `main`, resumed B-13 (Phase 3) ✅

Session of 2026-10-21 (orchestrator: Claude Code; workers: `glm-5.3-flash` and one opencode free worker at a time —
`mimo-v2.6-flash-free`, the only qualified free model still in the opencode catalogue: bunny, muse and ling are gone or
return server errors; nothing is committed). The maintainer added two TESPy notebooks and a list of repositories at the
root of `~/Nextcloud/thermo_models/`; they form the new source `sources/ext_leads/` (ids `LDS-nnn`). Worker notes:
`~/llm/scripts/csl/b14_extra.txt`.

```
[x] C-275 T-TRANSLATE LDS-001,LDS-002 → cycles/refrigeration_heat_pumps/cascade_heat_pump_geothermal_dh — [hard] cascade (LT/HT) heat pump, geothermal water to district heating, sectioned HX with imposed pinch; main file = variant 2 (series IHX, R1233zd(E)), variant file = variant 4 (ammonia, desuperheaters); verification: notebooks re-run in a venv — CSL-0250
[x] C-276 T-TRIAGE     LDS-003…LDS-010 → sources/ext_leads/ — [std] triage the repository leads of the maintainer's list against the library (SEGS/sCO2 probably duplicates), refine the rows, propose cards
[x] C-277 T-RECHECK    all blocked/failing models on CoolSolve main @9768373 — orchestrator, scripted (workflow §6)
[x] C-278 T-TRANSLATE LDS-009 → cycles/refrigeration_heat_pumps/high_temp_heat_pump_r245fa — [std] simple R245fa high-temperature heat pump (T_ev 80 °C / T_cd 145 °C), recomputed water-side profiles with pinch check; own code (Quoilin, MIT); verification: re-run `nghp/simple HTHP model.py` in a venv — CSL-0251
[x] C-279 T-TRANSLATE LDS-005 → cycles/organic_rankine/orc_double_stage_kirchstockach — [hard] two-stage (HT+LT) series ORC on geothermal brine, air-cooled condensers, design point (KCORC summer school, F. Witte and A. Steinhauer; no LICENSE file in the repository: published with credit and a link to the original, maintainer decision 2026-10-22); verification: `complete_ORC.ipynb` re-run + Heberle et al. 2015 Table 3 — CSL-0252
[x] C-280 T-TRANSLATE LDS-010 → cycles/refrigeration_heat_pumps/high_temp_heat_pump_zeotropic_transcritical — [hard] advanced HTHP, zeotropic mixtures and transcritical cycles (R1336mzz(Z); REFPROP replaced by CoolProp, decision D12); own code (MIT); verification: re-run `nghp/advanced HTHP model.py` — CSL-0253
[x] C-281 T-TRANSLATE LDS-008 → cycles/refrigeration_heat_pumps/recuperated_brayton_hthp — [hard] air recuperated Brayton HTHP, steady design point (S. Grandin, DTU, https://github.com/SamueleGrandinDTU/recuperated_Brayton_HTHP, work in progress; no LICENSE: published with credit and a link to the original, maintainer decision 2026-10-22) — CSL-0254
```

### B-15 — ULiège collection: remaining high and medium candidates (Phase 3B) 🔄 (4 cards left)

The 52 remaining `high`/`medium` representatives of `thermo_models` (inventory of 2026-10-21; `TM-0236` excluded: C-237 stopped on
`LowerHeatingValue(H2)`). Cards are generated from the inventory rows (title, category guess, stored-solution count), ordered high first, then by
category; the worker chooses the folder name (`<name>`: English snake_case, ≤ 5 words, see `docs/taxonomy.md`) and refines the category if the
equations say otherwise. A card whose equations are the same as an existing library model ends as `duplicate`/`merged` with no model folder (its
pre-assigned ID stays unused). Routing: [hard] → `glm-5.3-flash`, [std] → the one opencode free worker (or glm when the free quota is out).
Worker notes: `~/llm/scripts/csl/b11_extra.txt` (imports from the ULiège collection) + `b15_extra.txt`.

```
[x] C-300 T-IMPORT TM-0482 (DG-0116) → components/compressors/<name> — [hard] Scroll compressor with discharge (reed) valve reference model; verification: EES stored solution (1225/1227) — CSL-0260
[x] C-301 T-IMPORT TM-0172 → energy_systems/cogeneration/<name> — [hard] Gas engine with Rankine bottoming cycle (MSTh R12 Ex8, SB); verification: EES stored solution (99/103) — CSL-0261, removed 2026-12-28 (ill-posed)
[x] C-302 T-IMPORT TM-0271 (DG-0062) → energy_systems/cogeneration/<name> — [std] Economic evaluation of investment with NPV/IRR procedures (version SB080108/SQ080206); verification: EES stored solution (478/478) — CSL-0262
[x] C-303 T-IMPORT TM-0108 (DG-0025) → components/boilers_burners/<name> — [std] Fuel-oil boiler: combustion stoichiometry, flue gas heat exchange and efficiency (MSTh R7 Ex1-3); verification: EES stored solution (50/51) — CSL-0263
[x] C-304 T-IMPORT TM-0230 → components/boilers_burners/<name> — [std] Temperature and pressure effects on dissociation (MCI TP1 Ex2); verification: EES stored solution (5/10) — CSL-0264
[x] C-305 T-IMPORT TM-0493 → components/boilers_burners/<name> — [std] Classical fuel-oil boiler parameter-identification model from nominal point; verification: EES stored solution (66/66) — CSL-0265
[x] C-306 T-IMPORT TM-0538 → components/boilers_burners/<name> — [std] Gasoline (CH1.95) engine exhaust analysis: air excess and useful power (2010 R11 E2); verification: EES stored solution (54/54) — CSL-0266
[x] C-307 T-IMPORT TM-0035 → components/compressors/<name> — [std] Scroll compressor in a refrigeration cycle, R134a (MSTh R2 Ex3, SB solution); verification: EES stored solution (1/27) — CSL-0267
[x] C-308 T-IMPORT TM-0283 → components/compressors/<name> — [std] Best exponent m for a family of reciprocating compressors; verification: EES stored solution (1856/1856) — CSL-0268
[x] C-309 T-IMPORT TM-0284 (DG-0067) → components/compressors/<name> — [std] Screw compressor model from catalogue data (Grasso C-52/N-5/S-51 at 2490 rpm, R717); verification: EES stored solution (701/701) — CSL-0269
[x] C-310 T-IMPORT TM-0516 → components/compressors/<name> — [std] Air compression from 70 C and 2 bar: single stage (60% isentropic efficiency) vs multi-stage with intercooling; verification: EES stored solution (54/54) — CSL-0270
[x] C-311 T-IMPORT TM-0128 (DG-0027) → cycles/engines/<name> — [std] 4-stroke gas engine (5 L): full-power operating point model (MSTh 2005-11-14 Ex1-4); verification: EES stored solution (69/69) — CSL-0271
[x] C-312 T-IMPORT TM-0133 (DG-0028) → cycles/engines/<name> — [std] Gas engine model (MSTh R8 Ex1-4, SB solutions); verification: EES stored solution (31/76) — CSL-0272
[x] C-313 T-IMPORT TM-0223 → cycles/engines/<name> — [std] Engine exam solution: data coherence (swept volume, piston speed, shaft power) and derating (resolution RD); verification: EES stored solution (72/72) — CSL-0273
[x] C-314 T-IMPORT TM-0224 → cycles/engines/<name> — [hard] Scania DI09/DI16 marine diesel engines: full data-handbook analysis (exam solution, NGEN); verification: EES stored solution (79/79) — CSL-0274
[x] C-315 T-IMPORT TM-0239 (DG-0058) → cycles/engines/<name> — [std] V6 four-stroke engine: displacement, piston speed, power, efficiencies and crank-angle quantities (MCI TP3 Ex1-3); verification: EES stored solution (45/45) — CSL-0275
[x] C-316 T-IMPORT TM-0242 → cycles/engines/<name> — [std] Valve overlap from crank-angle valve timing (MCI TP5 Ex2); verification: EES stored solution (14/14) — CSL-0276
[x] C-317 T-IMPORT TM-0247 → cycles/engines/<name> — [std] Fuel injection in an atmospheric compression-ignition engine (MCI TP6 Ex3, Pulkrabek 5-9/5-10); verification: EES stored solution (21/21) — CSL-0277
[x] C-318 T-IMPORT TM-0248 → cycles/engines/<name> — [std] Vehicle exhaust emissions from fuel flow and gas fractions (MCI TP7 Ex1); verification: EES stored solution (45/45) — CSL-0278
[x] C-319 T-IMPORT TM-0249 → cycles/engines/<name> — [std] Engine efficiencies from bore, stroke and AFR (MCI TP7 Ex2); verification: EES stored solution (20/20) — CSL-0279, removed 2026-12-28 (ill-posed)
[x] C-320 T-IMPORT TM-0530 (DG-0118) → cycles/engines/<name> — [std] Air-standard Otto/Diesel cycle exercises (2010 R08 E1-E4); verification: EES stored solution (36/36) — CSL-0280
[x] C-321 T-IMPORT TM-0539 → cycles/engines/<name> — [std] Diesel engine excess air and useful power from exhaust analysis (2010 R11 E3); verification: EES stored solution (56/56) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0058: diesel excess air from the exhaust analysis: same method as CSL-0058/CSL-0266 (46 % of its lines in CSL-0266), other engine data
[x] C-322 T-IMPORT TM-0366 (DG-0085) → components/expanders_turbines/<name> — [std] Steam turbine driving a nitrogen compressor (exercise 5.54); verification: EES stored solution (23/23) — CSL-0282
[x] C-323 T-IMPORT TM-0401 (DG-0080) → fundamentals/processes/<name> — [std] Helium bottle pushing liquid oxygen at constant pressure in a rocket: work and tank volume; verification: EES stored solution (18/18) — CSL-0283
[x] C-324 T-IMPORT TM-0464 → fundamentals/processes/<name> — [std] Aug 2022 exam Q8: exergy variations in heat-pump components; verification: EES stored solution (22/22) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0228: Aug 2022 exam Q8 (exergy in the heat-pump components): the August 2022 exam is one example (maintainer decision 2026-10-04), 41 % of the lines are in CSL-0228
[x] C-325 T-IMPORT TM-0515 → fundamentals/processes/<name> — [std] Argon compression in a piston-cylinder: polytropic/isothermal/adiabatic work; verification: EES stored solution (42/42) — CSL-0285
[x] C-326 T-IMPORT TM-0295 (DG-0070) → components/heat_exchangers/<name> — [std] Fluid cooler (indirect contact tower) identification and simulation; verification: EES stored solution (48/48) — CSL-0286
[x] C-327 T-IMPORT TM-0162 (DG-0034) → hvac/psychrometrics/<name> — [std] Cooling tower revision exercises with variable air flow (JL 2005-12-23, series 04-06); verification: EES stored solution (42/47) — CSL-0287
[x] C-328 T-IMPORT TM-0293 (DG-0069) → hvac/psychrometrics/<name> — [std] Direct-contact cooling tower model: identification from experimental data; verification: EES stored solution (51/51) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0076: identification of the same direct-contact tower: 53 % of its equation lines are in CSL-0076, same physics (CSL-0290 adds the catalogue)
[x] C-329 T-IMPORT TM-0294 → hvac/psychrometrics/<name> — [std] Direct-contact cooling tower simulation model; verification: EES stored solution (75/75) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0076: simulation of the same direct-contact tower: 67 % of its equation lines are in CSL-0076
[x] C-330 T-IMPORT TM-0297 → hvac/psychrometrics/<name> — [hard] Direct-contact cooling tower with Diagram Window: catalogue parameters, nominal values and checks; verification: EES stored solution (60/60) — CSL-0290
[x] C-331 T-IMPORT TM-0534 → hvac/psychrometrics/<name> — [std] Mixing of extracted room air with outdoor air and conditioning (2010 R10 E2); verification: EES stored solution (30/50) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0063: room/outdoor air mixing: 54 % of its equation lines are in CSL-0063 (same adiabatic mixing, other numbers)
[x] C-332 T-IMPORT TM-0535 → hvac/psychrometrics/<name> — [std] Air conditioning of a room at 25 C: volumetric flow, cooling-dehumidifying coil and humidifier (2010 R10 E3); verification: EES stored solution (35/35) — CSL-0292
[x] C-333 T-IMPORT TM-0146 → cycles/gas_turbines/<name> — [std] Two-shaft gas turbine from compressor and expander data (MSTh R9 Ex3, SB); verification: EES stored solution (41/42) — CSL-0293
[x] C-334 T-IMPORT TM-0171 → cycles/gas_turbines/<name> — [std] Brayton cycle with and without chiller on inlet air (MSTh R12 Ex7, SB); verification: EES stored solution (78/78) — CSL-0294
[x] C-335 T-IMPORT TM-0437 → cycles/gas_turbines/<name> — [std] Turbojet with afterburner: influence of afterburner temperature on thrust (exercise 6); verification: EES stored solution (60/60) — CSL-0295
[x] C-336 T-IMPORT TM-0518 → cycles/gas_turbines/<name> — [std] Gas turbine plant: compressor, combustion chamber and turbine cycle on air; verification: EES stored solution (45/45) — CSL-0296
[x] C-337 T-IMPORT TM-0323 → cycles/steam_power/<name> — [hard] Simple ORC with FluidProp mixture working fluid (benzene-toluene); verification: EES stored solution (122/122) — dropped 2026-10-22 (maintainer housekeeping): same simple-ORC physics as CSL-0019, only the fluid-property provider differs; folder, back-links and the gap row removed, TM-0323 `discarded`; `CSL-0297` stays unused
[x] C-338 T-IMPORT TM-0463 → cycles/steam_power/<name> — [std] Aug 2022 exam Q7: relative variation of specific heat cp; verification: EES stored solution (8/8) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0248: Aug 2022 exam Q7: 8-line sub-question of the same exam example (CSL-0228/0229/0248)
[x] C-339 T-IMPORT TM-0465 → cycles/steam_power/<name> — [std] Aug 2022 exam Q9: sensible heat ratio at the ORC evaporator; verification: EES stored solution (9/9) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0248: Aug 2022 exam Q9: 9-line sub-question of the same exam example (CSL-0228/0229/0248)
[x] C-340 T-IMPORT TM-0517 → cycles/steam_power/<name> — [std] Steam turbine power plant (Rankine cycle) with turbine analysis; verification: EES stored solution (31/31) — CSL-0300
[x] C-341 T-IMPORT TM-0486 → components/pumps_fans/<name> — [std] Centrifugal brine pump and network parameter-identification model; verification: EES stored solution (100/100) — CSL-0301
[x] C-342 T-IMPORT TM-0290 (DG-0068) → cycles/refrigeration_heat_pumps/<name> — [std] Evaporative condenser model: identification of resistances from catalogue data (R717); verification: EES stored solution (66/66) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0303: identification of the same R717 evaporative condenser: 77 % of its equation lines are in CSL-0303 (simulation), same physics and catalogue
[x] C-343 T-IMPORT TM-0300 → cycles/refrigeration_heat_pumps/<name> — [hard] Evaporative condenser simulation model with Diagram Window (R717/air); verification: EES stored solution (67/67) — CSL-0303
[x] C-344 T-IMPORT TM-0419 (DG-0087) → cycles/refrigeration_heat_pumps/<name> — [std] Freon-12 refrigeration cycle: heat lost by compressor, condenser and gained in evaporator (exercise 5.60); verification: EES stored solution (22/22) — not imported (novelty pre-screen of 2026-10-24): discarded, textbook R12 cycle with heat losses, same physics as the library refrigeration cycles
[x] C-345 T-IMPORT TM-0424 (DG-0100) → cycles/refrigeration_heat_pumps/<name> — [std] Inventor's claim for a refrigeration unit: check against the Carnot cycle; verification: EES stored solution (5/5) — not imported (novelty pre-screen of 2026-10-22): discarded: 5-line check of an inventor claim against the Carnot cycle: trivial, nothing specific
[x] C-346 T-IMPORT TM-0456 → cycles/refrigeration_heat_pumps/<name> — [std] Aug 2022 exam Q10: compressor isentropic efficiency of the heat pump (R113); verification: EES stored solution (12/12) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0229: Aug 2022 exam Q10: 50 % of its lines are in CSL-0228/CSL-0229, same exam example
[x] C-347 T-IMPORT TM-0459 → cycles/refrigeration_heat_pumps/<name> — [std] Aug 2022 exam Q3: glycol-water flow rate in the heat pump condenser (83% effectiveness); verification: EES stored solution (18/18) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0228: Aug 2022 exam Q3: 18-line sub-question of the same exam example
[x] C-348 T-IMPORT TM-0460 → cycles/refrigeration_heat_pumps/<name> — [std] Aug 2022 exam Q4: total COP of the combined ORC/heat-pump system (R113); verification: EES stored solution (12/12) — not imported (novelty pre-screen of 2026-10-22): merged into CSL-0229: Aug 2022 exam Q4: 12-line sub-question of the same exam example
[x] C-349 T-IMPORT TM-0462 → cycles/refrigeration_heat_pumps/<name> — [std] Aug 2022 exam Q6: thermal losses of a heat pump with humid outdoor air (R113); verification: EES stored solution (32/32) — merged into CSL-0062 (same condensation calculation); CSL-0309 unused
[x] C-350 T-IMPORT TM-0002 → components/valves_nozzles_piping/<name> — [std] Isentropic nozzle model with critical pressure (MSTh R1); verification: EES stored solution (4/16) — CSL-0310
[x] C-351 T-IMPORT TM-0484 → components/valves_nozzles_piping/<name> — [hard] Return duct parameter-identification model (parametric study and curve fits); verification: EES stored solution (107/107) — CSL-0311
```

### B-16 — LaboThapPy and TESPy: `medium` candidates after the novelty pre-screen (Phase 3D/3E) 🔄

```
[x] C-352 T-PLAN LaboThapPy + TESPy medium (≈ 30 rows todo) → sources/labothappy/, sources/tespy/ — [std] novelty triage against the library (notes `~/llm/scripts/csl/b16_plan.txt`), then translation cards from C-360
[x] C-360 T-TRANSLATE LTP-057 → cycles/organic_rankine/orc_offdesign_scroll_expander — [hard] first off-design ORC (semi-empirical scroll expander + moving-boundary plate HX); verify: re-run LaboThapPy machine/examples/ORC/fpi_orc_example.py — CSL-0312
[x] C-361 T-TRANSLATE TSP-052 → cycles/refrigeration_heat_pumps/heat_pump_nh3_two_stage_flooded — [hard] two-stage NH3 heat pump with flooded evaporator (drum + circulation pump), Ebsilon COP matrix; verify: re-run tespy tests/test_models/test_heat_pump_model.py — CSL-0313
[x] C-362 T-TRANSLATE TSP-004 → components/expanders_turbines/steam_turbine_baumann — [std] wet-expansion Baumann efficiency correction (CSL-0135 is dry-only); verify: TESPy SteamTurbine doctest + test_SteamTurbine — CSL-0314
[x] C-363 T-FUNC TSP-032 → components/heat_exchangers/ua_cecchinato_partload — [std] Cecchinato (2010) UA part-load scaling law; verify: TESPy UA_char tests + paper values — CSL-0315
[x] C-364 T-FUNC LTP-029 → heat_transfer/pressure_drop/local_losses_idelchik_elbows — [std] Idelchik single/two-phase local-loss coefficients of bends; verify: re-run correlations/pressure_drop/local_losses/curved_elbow.py — CSL-0316
[x] C-365 T-FUNC LTP-049 → fundamentals/properties/pseudo_critical_properties — [std] pseudo-critical temperature and pseudo-boiling bounds of supercritical fluids (utility for CSL-0144); verify: re-run correlations/properties/supercritical.py — CSL-0317
[x] C-366 T-FUNC LTP-053 → components/pumps_fans/cordier_specific_speed — [std] Cordier specific-speed line and 0D efficiency pre-design; verify: re-run correlations/turbomachinery/correlations_0D.py — CSL-0318
```

### B-17 — ULiège collection: novelty triage of the last `low`/`medium` rows (Phase 3B) 🔄

The 152 remaining `todo` rows of `thermo_models` (150 `low`, `TM-0430`, `TM-0473`; `TM-0236` stays with C-237), triaged in three chunks against the
library with the novelty rule; equation-overlap pre-screen in `~/llm/scripts/csl/b17_audit.txt` (`audit.py --cand`). Notes: `~/llm/scripts/csl/b17_plan.txt`.
The proposed import cards are numbered from C-380 (chunk 1), C-400 (chunk 2) and C-420 (chunk 3).

```
[x] C-370 T-PLAN thermo_models todo rows TM-0001 … TM-0121 (51 rows) → sources/thermo_models/ — [std] novelty triage, import cards from C-380
[x] C-371 T-PLAN thermo_models todo rows TM-0125 … TM-0337 (51 rows) → sources/thermo_models/ — [std] novelty triage, import cards from C-400
[x] C-372 T-PLAN thermo_models todo rows TM-0341 … TM-0529 (50 rows) → sources/thermo_models/ — [std] novelty triage, import cards from C-420
[x] C-380 T-MERGE TM-0034 → CSL-0202 (cycles/…, failing) — [std] runnable no-inlet-drop version of the exercise (EES stored solution 34/34) as a verified variant of the failing CSL-0202; TM-0037 same exercise — CSL-0202
[x] C-400 T-IMPORT TM-0157 → cycles/refrigeration_heat_pumps/<name> — [std] R22 chiller (900 kW) whose condenser heat is upgraded 20→80 °C by an R407C heat pump, global COP and part-load factors (ELF/CLF); new vs CSL-0033/CSL-0001 (no heat-pump stage); TM-0153/0155/0156 are subsets (cite them); verification: EES stored solution (74/74) — CSL-0319
[x] C-401 T-MERGE TM-0309 → CSL-0158 — [std] liquid-line R717 variant (same fittings and pipe-data procedures, flashing check instead of condensation check), variant file + .sol in CSL-0158 — CSL-0158
[x] C-402 T-MERGE TM-0278 → CSL-0007 — [std] 66-row R22 test table of the scroll compressor as an experimental comparison section/variant of CSL-0007 — CSL-0007
[x] C-420 T-IMPORT TM-0369 → fundamentals/processes/<name> — [std] R12 tank discharge with heat supply and nozzle kinetic energy: unsteady uniform-state first law (CSL-0048 has mass/volume balances only); kPa/kJ converted by hand; verification: EES stored solution (21/21) — CSL-0320
```

### B-18 — Last `low` rows of LaboThapPy, TESPy, ThermoCycle and the CoolSolve examples (Phase 3D/3E) 🔄

Novelty triage of the 42 remaining `low`/`medium` rows (notes `~/llm/scripts/csl/b18_plan.txt`); the proposed cards are numbered from C-440.

```
[x] C-373 T-PLAN LaboThapPy (26 low) + TESPy (13 low) + ThermoCycle (2) + CSX-033 → sources/*/ — [std] novelty triage, translation cards from C-440
[x] C-441 T-FUNC LTP-037 → heat_transfer/convection/shell_side_htc — [std] Kern / Donohue / Bell-Delaware shell-side heat transfer with J-corrections (CSL-0103 has the pressure drop only); verify: Python re-run + a Kern worked example recomputed — CSL-0321
[x] C-442 T-FUNC LTP-040 → heat_transfer/convection/pche_htc — [std] printed-circuit HX channel Nusselt correlations (straight/zigzag/wavy/airfoil, sCO2) (CSL-0104 is a vertical-pipe Nu); verify: Python re-run — CSL-0322
[x] C-443 T-TRANSLATE TSP-024 + TSP-025 → fundamentals/processes/h2_electrolyzer_fuel_cell — [std] ONE model: water electrolyser and H2/O2 fuel cell (species flows, LHV/HHV efficiency, heat output), both directions in one file (nearest CSL-0139); verify: TESPy test_reactors / test_FuelCell re-run — CSL-0323
[x] C-445 T-TRANSLATE TSP-049 → cycles/refrigeration_heat_pumps/zeotropic_hp_propane_isobutane — [hard] glide matching with a propane/isobutane composition sweep; check overlap with CSL-0253 first (zeotropic HTHP, blocked) — merge as a variant there if the physics is the same; verify: notebook cells re-run (CoolProp mixture backend) — CSL-0324
[x] C-446 T-TRANSLATE LTP-006 → components/valves_nozzles_piping/ejector_two_phase_co2 — [hard] two-phase HEM-choked CO2 ejector (Liu & Groll) (CSL-0118 is an ideal-gas air ejector); verify: example re-run after fixing the source's void_fraction import (in a copy) — CSL-0325
[x] C-447 T-TRANSLATE LTP-017 → components/heat_exchangers/thermosyphon_hx — [hard] thermosyphon tube-bank exchanger with ESDU operating limits (nearest CSL-0099); verify: hex_thermosyphon_example.py re-run — CSL-0326
[x] C-448 T-FUNC LTP-051 → components/expanders_turbines/axial_turbine_loss_models — [hard] Aungier / Balje-Binsley / Kacker-Okapuu axial-turbine loss models (CSL-0135 is Stodola only); verify: Python re-run (no in-repo references) — CSL-0327
[x] C-449 T-FUNC LTP-052 → components/compressors/radial_machine_loss_models — [hard] radial compressor/turbine rotor and stator loss models (CSL-0318 is 0D sizing only); verify: Python re-run — CSL-0328
[x] C-450 T-IMPORT CSX-033 → renewables/solar_thermal/orc_solar_complex — [hard] solar ORC with discretised heat exchangers (MODULE flattening, decision D10) (nearest CSL-0040); verify: CoolSolve solve + energy balances (no stored .sol) — CSL-0329
[x] C-451 T-RECHECK CSL-0158 → heat_transfer/pressure_drop/gas_pipe_insulated_pressure_drop — [std] re-check the native file on CoolSolve 0.4.0@9768373: Colebrook, SP[1..5] array arguments, pi in procedures and accented identifiers seem to work now (C-401); update missing_features/status, simplify the gas `_coolsolve` variant — CSL-0158
[x] C-452 T-RECHECK CSL-0262 + CSL-0131 — [std] both list a gap the register marks closed (CS-BUG-LOOKUP-WRITE, CS-BUG-IMPLICIT-PROC): re-run the native files on 0.4.0@9768373, update status/missing_features, delete variants that only worked around closed gaps — CSL-0262
```

### B-19 — New upstream inputs: TESPy v0.12 and LaboThapPy branches (Phase 1, P1.2/P1.3 refresh) ✅

The Python sources are pinned (TESPy `19425523`, LaboThapPy `f03f7f47`); TESPy `dev` is now 166 commits ahead (v0.12.0, new `equilibrium_separator`,
changes to electrolyser/fuel cell, steam turbine, pump, turbocompressor, characteristic limits) and three LaboThapPy branches carry newer work (`Elise`
updated 2026-11-02, `Basile_Chaudoir`, `Titouan_Janod`). Triage with the novelty rule + impact on the models already translated. Notes:
`~/llm/scripts/csl/b19_triage.txt`. Proposed cards from C-470 (TESPy) and C-480 (LaboThapPy).

```
[x] C-460 T-TRIAGE TESPy 19425523 → origin/dev (v0.12) → sources/tespy/ — [std] new candidates + impact on CSL-0013, 0313, 0314, 0315, 0323, 0324 and the other TESPy translations; cards from C-470
[x] C-461 T-TRIAGE LaboThapPy branches Elise / Basile_Chaudoir / Titouan_Janod (since f03f7f47) → sources/labothappy/ — [std] new candidates (unmerged branch work: note the branch and commit) + impact; cards from C-480
[x] C-480 T-FUNC LTP-078 → heat_transfer/convection/curved_duct_htc — [std] helical/spiral-coil and rectangular-duct HTC (Ito critical Re and curvature factors, Shah-London laminar polynomial + Gnielinski), branch origin/Basile_Chaudoir (unmerged: cite branch + commit); nearest CSL-0095/CSL-0111/CSL-0321; verify: Python re-run of the functions from a clone of the branch — CSL-0330
[x] C-481 T-RECHECK CSL-0125 → components/pumps_fans/pump_curve_similarity — [std] the pinned source evaluates efficiency (and NPSH_r) at the actual flow instead of the similar point V_dot*N_rated/N; upstream origin/Elise 8514bf89 corrects it: check the physics (affinity laws), adapt the model if the pinned source is wrong (mark as adapted, keep the pinned-source result as a documented comparison); verify: branch example re-run — CSL-0125
[x] C-482 T-RECHECK CSL-0130 → heat_transfer/pressure_drop/… — [std] upstream two_phase.py viscosity/surface-tension fallback fix (origin/Elise ff52f643) and pipe call scheme m_dot→G: does any translated value change? adapt only for a real fix — CSL-0130
[x] C-483 T-RECHECK CSL-0316 → heat_transfer/pressure_drop/local_losses_idelchik_elbows — [std] same two-phase density error as CSL-0130 (fixed upstream on origin/Elise 9364dfc6, see C-482): adapt the homogeneous two-phase bend density to αρv+(1−α)ρl as CSL-0130, keep the pinned-source result as a documented comparison — CSL-0316
[x] C-484 T-RECHECK CSL-0327 + CSL-0328 + CSL-0326 — [std] CS-BUG-PROC-NEG-POW is fixed (CoolSolve 07bf9dc, in the 0.4.0 build of 2026-11-01) and closed: restore the faithful `x^n` powers that were written as products only to dodge the bug, re-run, confirm identical .sol, drop the workaround notes — CSL-0327
```

### B-20 — Tooling for the taxonomy move (Phase 6, P6.5) ✅

```
[x] C-490 T-TOOL tools/move_model.py — [std] move/rename models by ID (single move or a plan CSV `id,new_path[,new_name]`), dry-run report, `git mv` when tracked, `previous_paths`, rewrite of links in other models' READMEs/model.json, new categories declared in taxonomy.json, rebuild + checks; tested by a round trip only — the v0.3 taxonomy is NOT applied (maintainer decision pending)
[x] C-491 T-PLAN docs/taxonomy_v0.3_plan.csv — [std] translate docs/taxonomy_v0.3_proposal.md into the move plan of tools/move_model.py (id,new_category) + the taxonomy.json entries to declare (titles/descriptions drafted) + a dry-run report appended to the proposal; NOT applied
[x] C-492 T-QUALITY README completeness (P6.4) — [std] 23 READMEs miss template sections (Problem statement, Model, How to run, Results, Limitations, Related…): rename non-standard headings or add short sections from content already in the folder (README, model.json, .eescode header, .sol) — no new facts, no new verification claims
```

### B-21 — Independent Python references for *thermodynamique appliquée* (Phase 6, P6.5) 🔄

The course MECA0002 ships teacher solution scripts in Python (CoolProp + `fsolve`) beside the EES files: independent references for the ≈ 63
library models of the course. Each card maps the scripts of its folders to library models, re-runs them and compares with the committed `.sol`;
it writes only `sources/thermo_models/python_refs/<card>.csv/.md`, and the orchestrator applies the `other-tool` verification entries after review.
Exam scripts are used anonymised (no student name anywhere; credit "Thermodynamics Laboratory, University of Liège", maintainer 2026-11-03); exam questions
follow the repetition exercises, so most are expected to be duplicates of models already in the library. Notes: `~/llm/scripts/csl/b21_pyref.txt`.

```
[x] C-500 T-VERIFY python refs 2022-2023/ (78 scripts) + Aout 2022/code_base* → sources/thermo_models/python_refs/C-500 — [std] map, re-run, compare with the .sol; no model edits — done 2026-11-08: 26 match (28 models) / 6 differs (4 statement variants + 2 script-side property-reference errors) / 3 no-model / 10 not-comparable / 36 duplicate-of / 1 not-runnable; C-501 verdicts of CSL-0210 and CSL-0230 upgraded to match
[x] C-501 T-VERIFY python refs 2017-2018/ + 2018-2019/ + Exam passés/ + Exam janv 2021/ (≈ 96 scripts) → sources/thermo_models/python_refs/C-501 — [std] same as C-500
[x] C-503 T-VERIFY python refs Exam janv 2020/ (146 scripts: student submissions + `_corr` corrected versions, two sessions) → sources/thermo_models/python_refs/C-503 — [std] anonymised; identify the distinct exam questions first, map them to repetition exercises/library models (duplicates expected), compare only the corrected (`_corr`) versions that agree with each other; no import unless clearly new — done 2026-11-08: one randomised tri-generation question set (ThAp_R12E01 family): 74 duplicate-of / 60 no-model (assembled system) / 12 not-runnable; lane CSV (glmfree) reviewed, spot-checked and adopted; no entries, no cards
[x] C-502 T-QUALITY apply C-500/C-501/C-503 — [std] add `other-tool` to verification.checks and a Verification paragraph for the `match` rows; `differs` rows diagnosed one by one (adapt only for a real model bug) — done 2026-11-08: 28 models (C-501's 20 + CSL-0210/0230/0182/0055/0065/0228/0229/0248); every `differs` is a statement variant or a script-side error, no model bug found
```

### B-22 — EES example library `ees_library` + `ees_examples` (new sources) ✅ high/medium rows done 2026-11-22 (C-510 licence confirmation still with the maintainer)

Source swept and triaged 2026-11-11 (see [sources/ees_library/README.md](sources/ees_library/README.md),
review table §4). The 38 `todo` rows are grouped below into cards; **nothing is imported before
the maintainer reviews the table** (mark rows keep / drop / merge-with-CSL). **Licence largely
resolved after the triage: F-Chart's official [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
repo publishes the same examples under MIT** (113 of the 121 local files have a counterpart
there), so imports can be published under MIT with credit — maintainer to confirm. Diagram-window
models import with the standard note that the diagram is not imported (new register gap
`CS-GAP-DIAGRAM-WINDOW`, card C-518). The MIT repo also holds **366 files absent from the local
folder** (Nellis & Klein heat-transfer textbook examples, ACHP absorption book examples, statics,
ice properties) — swept by card C-519, which is the first recommendation of the domain-expansion
exploration (B-23).

```
[ ] C-510 T-DECISION  maintainer review of sources/ees_library/README.md §4 — licence (MIT mirror confirmed; confirm publication) + row-by-row keep/merge/drop; outcome recorded in inventory.csv decision/library_id columns
[x] C-511 T-IMPORT    EEL-029 ChemEq + EEL-069 LaGrange + EEL-030 ChemEq_converge + EEL-068 janaf + EEL-077 min_G + EEL-015/057 flame-T exercises → fundamentals/combustion/… — four-method chemical-equilibrium set (octane + 120 % air); native blocked by CS-GAP-FLUIDS-NASA-SPECIES (and Min/Max for EEL-077/094/099): ship as documented + runnable variants once species data exist; verification: EES stored solutions + textbook Kp values  — 2026-11-21: EEL-029/069/030/077 → CSL-0366 (verified, CoolSolve 0.5); EEL-068 janaf and EEL-015/057 flame-T exercises closed 2026-11-22: EEL-015 → CSL-0376, EEL-068 → CSL-0366 _adiabatic, EEL-057 and EEX-055 duplicates
[x] C-512 T-IMPORT    EEL-025 Blasius (CSL-0336) + EEL-121 von Karman (CSL-0338, 2026-11-12) → heat_transfer/external_convection/… — ODE boundary layers (integral + shooting); verification: f''(0)=0.33206, White 2005 values
[x] C-513 T-IMPORT    EEL-009 2-D Conduction (CSL-0341) + EEL-117 Transient Conduction Plane Wall (CSL-0340) → heat_transfer/conduction_radiation/… — 2-D steady field (arrays) and 1-D transient (series vs numerical); verification: energy balance + analytic limits
[x] C-514 T-IMPORT    EEL-106 spring (done 2026-11-14 → CSL-0342) + EEL-058 gas spring (done 2026-11-12 → CSL-0339) → fundamentals/piston_cylinders/… — damped piston dynamics (helium/spring, ball on gas column); animation outputs dropped (diagram gap); verification: final-state energy balance + period estimate
[x] C-515 T-IMPORT    EEL-110 Supermkt → refrigeration_heat_pumps/refrigeration_systems/supermarket_cooling_bypass — CAE 1993 system model; credit the paper; verification: paper tables / EES stored solution — CSL-0337 (2026-11-12)
[–] C-516 T-IMPORT    EEL-092 psych + EEL-091 Property_Calculator + EEL-105 sonic_v + EEL-104 Solid-Liquid_Props → fundamentals/property_libraries + fundamentals/properties — calculators as function libraries; string-$IF (CS-GAP-IF-NO-CONSTANT) and solid props (new gap) expected to block natives: _coolsolve variants  — 2026-11-22: deferred: EEL-104 by CS-GAP-SOLID-PROPS + CS-GAP-VOLEXPCOEF, EEL-107 by CS-GAP-COMPLEX + CS-GAP-FLUIDS-STEAM-NBS, EEL-091/092 calculators (not system models, decision 2026-11-12); EEL-105 discarded
[x] C-517 T-TRIAGE    the 20 low rows (duplicate-likely of existing CSL models): EEL-014/024/034/036/049/059/063/080/083/095/096/097/099/101/108/115 + EEL-026 capvst + EEL-076 Maxpower + EEL-094 Rankine — decide merge/duplicate/import one by one against the CSL models named in the README table; import only what adds value (Maxpower: second_law optimisation showcase)  — done 2026-11-14 and 2026-11-22 (EEX-349, EEL-076 duplicate CSL-0350; EEL-099 decided in C-523); EEL-034 left todo (CS-GAP-INTERP2D)
[x] C-518 T-GAP-REPORT propose register rows: CS-GAP-DIAGRAM-WINDOW (diagram windows not imported — policy + per-model note), CS-GAP-COMPLEX ($Complex mode, EEL-107), CS-GAP-VECTOR2D ($Vector2D vector algebra, the ees-examples Statics files), solid-property functions k_/rho_/c_/… (EEL-104, links to CoolSolve docs/solid_phase_properties.md design study); evidence from the triage  — done: CS-GAP-DIAGRAM-WINDOW, CS-GAP-COMPLEX, CS-GAP-VECTOR2D (commit 629ad63 of the CoolSolve register), CS-GAP-SOLID-PROPS and CS-GAP-VOLEXPCOEF (2026-11-22, branch library/register-2026-11)
[x] C-519 T-TRIAGE    sweep + triage the 366 repo-only files of EES-Community/ees-examples (MIT) → sources/ees_examples/ — 299 Case_Study (Nellis & Klein heat-transfer textbook set + ACHP absorption book set), 29 uncategorized real models, Properties 2 (ice!), Statics 2 ($Vector2D), 34 further feature/plot demos; 331 distinct by name (≈35 intra-repo duplicate variants); verification reference and companion tables come from ees-examples-raw.zip (280 .eez binary originals with stored solutions + book/chapter provenance paths), extract with tools/ees_extract.py; statements paraphrased (© Cambridge/CRC/McGraw-Hill)  — high/medium rows done 2026-11-22 (CSL-0366…0391; 16 rows deferred by CS-GAP-EES-PROC-LIBRARIES, EEX-465 by CS-GAP-PARAMETRIC); the 268 low rows stay backlog
[x] C-522 T-RECHECK   CoolSolve 0.5 re-baseline: 356 targets re-solved, 199 .sol regenerated, COOLPROP_BASELINE 8eb3b778; CSL-0225 and CSL-0283 docs rewritten (ideal gases now exactly ideal) — 2026-11-21
[x] C-523 T-RECHECK   quality wording after CS-GAP-QUALITY-DOME closed (0 → ±100 outside the dome) in 10 READMEs: CSL-0019/0036/0054/0134/0159/0172/0208/0210/0238 + hx_fem_evaporator_discretised  — done 2026-11-22
```

### B-23 — Domain expansion: sources and domains beyond thermodynamics 🔄 open

Open exploration (maintainer, 2026-11-11): *anything that requires a solver is a good idea,
even better if it involves substance properties — material strength, chemical reactions are
examples*. Working notes and lead inventories: [sources/domain_expansion/README.md](sources/domain_expansion/README.md).
Each accepted lead becomes a `sources/<name>/inventory.csv` (same columns) and import cards
in a new batch.

```
[x] C-520 T-EXPLORE   first instalment of sources/domain_expansion/README.md — done 2026-11-11: domain map (EES ecosystem beyond thermo, chemical reactions/ChE, material strength/mechanics, propulsion/compressible flow, screened-out domains), 10-candidate summary table with licences and first steps; key findings: the MIT ees-examples repo (331 unseen files → C-519), NASA-species gap as the unlock of three domains, authored-models policy question. Maintainer picks the leads.
[ ] C-521+ T-TRIAGE   one card per accepted lead: sweep + inventory + triage (pattern of sources/tespy or sources/ees_library)
```



### G-1 — Greenhouse models from the Greenhouses Modelica library (T-TRANSLATE, new source) ✅

Prepared 2026-11-09 at the maintainer's request: the [Greenhouses Modelica library](https://github.com/QueraltAltes/Greenhouses-Library)
of Q. Altes-Buch (ULiège; BSD-3; clone at `~/git/Greenhouses-Library`, commit `89ae0e8`) is translated flat, per m2 of floor, from its
components and its example `Greenhouse_2` (Venlo tomato greenhouse, Brussels TMY). Boundary conditions: directly in the file (steady
design point) or in lookup tables (six days of 10–15 Dec TMY weather + set-points, + a weather-compensated heating schedule for the
pipe model). New subcategory `buildings/greenhouses` (taxonomy v0.3 note below); no CoolSolve gaps were met.

```
[x] G-1a  T-TRANSLATE  Greenhouse_2.mo (climate, steady)   → buildings/greenhouses/greenhouse_steady_state        — night design point; verified vs scipy fsolve re-implementation (28 quantities, max 3.6e-5) — CSL-0333
[x] G-1b  T-TRANSLATE  Greenhouse_2.mo (climate, dynamic)  → buildings/greenhouses/greenhouse_climate_dynamic     — 10 states, weather/set-point lookup; verified vs independent RK4 (≤ 0.0073 K, 0.6 Pa) — CSL-0334
[x] G-1c  T-TRANSLATE  HeatingPipe.mo + Greenhouse_2.mo    → buildings/greenhouses/greenhouse_heating_pipe_dynamic — 5-cell finite-volume pipe rail, heating schedule in the table; verified vs independent RK4 (≤ 0.004 K pipes) — CSL-0335
```

Taxonomy: `buildings` now holds 9 models (6 direct + `greenhouses` 3): the GUI menu takes direct models and subcategories together
(`LibraryStore::menu`); a future split of the 6 direct ones (e.g. `buildings/zone_models`) is left to the maintainer.
Numeric notes for future re-runs: the shipped dynamic files are RK4 at the step in `INTEGRAL` (120 s / 60 s).
Without that step RK4 is above the air/cover stability limit and diverges; BDF (`integralMethod`, tolerances
1e-4 / 1e-6) does not need the step and stays within 0.03 K (the models' Solving time). Case-insensitive EES names bit twice (`c_cov`/`C_cov`, `C_w` wind coefficient vs water
capacitance).

### B-24 — Abedini et al. (2023): high-temperature heat pumps on pure fluids, zeotropic mixtures and transcritical cycles (T-TRANSLATE, new source `upheat_hthp`)

Added by the maintainer on 2026-12-02: `~/Nextcloud/thermo_models/zetropic_HTHP_ahmed_github` (copy of the authors' GitHub
repository, Upheat-INES WP1 "VHT-HP system" comparison framework; no git metadata, no LICENSE) with the publication
H. Abedini, E. Vieren, T. Demeester, W. Beyne, S. Lecompte, S. Quoilin, A. Arteconi, *A comprehensive analysis of binary
mixtures as working fluid in high temperature heat pumps*, Energy Conversion and Management 277 (2023) 116652,
doi:10.1016/j.enconman.2022.116652 (ORBi hdl.handle.net/2268/298552). Inventory [sources/upheat_hthp](sources/upheat_hthp/README.md)
(ids `UHP-nnn`, 8 rows). The maintainer asked for three typical models — one zeotropic, one transcritical, one single-fluid —
with a duplicate check (replacement of an existing model not required) and for a demonstration of CoolSolve on advanced
HTHPs rather than literal faithfulness; CoolSolve was rebuilt from `main` for the new CoolProp mixture capabilities.

```
[x] C-524  T-TRIAGE     upheat_hthp (8 rows)              → sources/upheat_hthp/                      — 3 added, 1 duplicate (distillation case = other streams of CSL-0463), 1 merged (R1336mzz(Z)+IHX = variant of CSL-0465), 2 discarded (cyclobutene is not a CoolProp fluid; screening tools), 1 todo (double-stage cycle with flash tank, not in the paper)
[x] C-525  T-TRANSLATE  UHP-001                           → refrigeration_heat_pumps/high_temperature/hthp_zeotropic_hot_water — zeotropic toluene/ethanol 0.67 with internal heat exchanger at the pinch-limited design point (hot water 140-200 C from 110 C waste water): the 5 K pinch is found by a search on the composite T-h profiles (20 nodes, kink candidates, golden-section refinement) inside the loop and closes the two pressures; COP 3.885 vs 3.89 (Table 7); variant without IHX (3.578 vs 3.57, Table 6); verified vs publication + source re-run (max rel diff 5.2e-10) — CSL-0464
[x] C-526  T-TRANSLATE  UHP-002, UHP-006                  → refrigeration_heat_pumps/high_temperature/hthp_transcritical_steam_drying — transcritical R1234ze(Z) (gas cooler 71 bar > 35.3 bar, outlet from T_crit), superheated-steam sink 116-197 C, condensing-steam source (flow a result), interior pinch found by the search: COP 3.885 vs 3.88 (Table 4); variant R1336mzz(Z) with IHX for hot water (35.3 bar, 3.346 vs 3.36, Table 7); verified vs publication + source re-run (2.7e-13) — CSL-0465
[x] C-527  T-TRANSLATE  UHP-003                           → refrigeration_heat_pumps/high_temperature/hthp_water_hot_water — water (R718) at 0.63/12.2 bar for 200 C hot water, pinch imposed at the dew point / evaporator inlet (pure fluid between single-phase streams) so that the pressures are solved; composite-profile search kept as a check: COP 3.0985 vs 3.10 (Table 6); variant methanol (3.259 vs 3.28); verified vs publication + source re-run (1.8e-9) — CSL-0463
```

Duplicate check (novelty rule): nearest models `CSL-0251` (own R245fa notebook, imposed duty), `CSL-0253` (own script,
R1336mzz(Z), imposed pressures, blocked), `CSL-0324` (TESPy propane/isobutane, imposed pinch, low temperature). None is
replaced: the new models bring the process integration, the transcritical gas cooler, the HTHP mixtures and a publication
as reference; whether `CSL-0251` is still needed is left to the maintainer. Not translatable: cyclobutene (best SSD fluid),
water/ammonia and water/toluene (CoolProp cannot initialise them). Paper inconsistencies documented in the READMEs: the
water compressor outlet (232 C printed, 557 C computed), the R1234ze(Z)+IHX row (infeasible with the source code itself).
CoolSolve notes of the session (for the register's pending list, no gap): a search-based pinch inside the implicit loop
gives Newton an inconsistent Jacobian far from the solution (`MIN`/`IF` switching between nodes and kinks) — pure-fluid
models impose the pinch at kink/end and keep the search downstream, mixture/transcritical models keep the search in the
loop (converges in 8–34 iterations from the paper's point, except ethanol/p-xylene); `enableEquationScaling = true` divides
the iteration count by 5–10 on these blocks; `tolerance = 1e-6` needed (residual floor of the search 1e-7); `pi` is a
built-in constant (`r_p` used). **CoolProp pin:** the new `.sol` baselines were produced with CoolProp 4e195377 (8.1.0),
`COOLPROP_BASELINE` of `tools/test_models.py` is still 8eb3b778: the full regression with the rebuilt binary reports the
warning (property-library differences, not model regressions); re-baseline per workflow §6 when the pin is made deliberate.

## 7. Dispatching a batch to agents

Prompt for a worker agent (one card per agent; several agents in parallel only
on cards that touch different categories, inventories and pre-assigned IDs, as
in B-02). Kept equal in content to the helper prompt of the maintainer's local
set-up (`~/llm/scripts/csl/base_prompt.txt`); refined during B-01:

```
You are a worker of the CoolSolve Library (~/git/CoolSolve_Library). The CoolSolve repository is ../CoolSolve
(its build, tools, sources and examples).
Read docs/model_workflow.md (procedure + definition of done), docs/taxonomy.md,
the existing model models/cycles/refrigeration_heat_pumps/refrigeration_cycle_simple_compressor/
(as an example of a finished model), and ../CoolSolve/docs/ees_import.md.
Execute this task card of roadmap.md §6:
  <card line from roadmap §6>
<card-specific notes: where the sources are, which group to triage, expected outcome>
Rules:
- Use the CoolSolve build ../CoolSolve/build/coolsolve and the CoolSolve tools
  ../CoolSolve/tools/ees_extract.py and compare_solution.py. The ULiège source collection is ~/Nextcloud/thermo_models
  (reference it as ~/Nextcloud/thermo_models/... in the model files).
- Do not modify other models, the taxonomy, roadmap.md or the CoolSolve sources. Report a CoolSolve gap or bug
  in ../CoolSolve/docs/model_library_support.md only with a minimal reproducer; first read the register and do not
  re-report registered gaps (reference their IDs instead).
- Never copy source files into the library (reference them by ~/ path, URL or library name); work in
  work/<name>/ and delete that folder at the end. Convert other unit systems by hand (ees_import.md §6).
- Edit inventory CSV rows minimally (only the decision/library_id cells of your rows; keep the file format
  byte-identical otherwise). Never run git checkout/reset/stash or revert files you did not create.
- Never copy student names or personal data. Do not commit (git). Do not ask questions: take the most
  reasonable decision, document it in the model README, and mention it in your final message.
- A model that cannot run is still done, as a documented blocked/failing/stub model.
- (T, H) property input pair (decision D11): rewrite such calls with an equivalent (P, H) call in the model itself
  (workflow §6) and log each rewrite.
- MODULE/SUBPROGRAM (decision D10): flatten their equations into the main program, renaming the module's internal
  variables per call (`<variable>_<tag>`), and log the mapping (workflow §6).
- Runnable variant: the rule "never rewrite valid EES code to work around a CoolSolve gap" applies to the native
  file only. When the native file is blocked and a faithful runnable transcription is possible, ship it as a separate
  documented variant `<name>_coolsolve.eescode` (+ .sol) verified against the EES reference, as models CSL-0009/CSL-0010.
- Never call CoolSolve-only syntax "valid EES". A new gap or bug may be registered only with evidence that the EES
  syntax/behaviour is valid (an EES manual/doc reference or an existing EES file that uses it) and a minimal reproducer;
  without such evidence, describe it in your final message as "unverified suggestion" and do not register it.
- model.json `missing_features` lists every registered gap ID that blocks the native file (those of the card included).
  In the inventory, also write a one-line reason in the `notes` cell of every row you decide on.
- Keep the explanatory comment at the top of the .eescode file short (about 10-20 lines); the details go in the
  README.md (maintainer, 2026-10-07).
- Comments must not invent physical meaning: paraphrase the original's own comments or write "as in the original";
  give dimensional quantities their SI unit (never `[-]`).
- EES fluid names: chemical formulas (CO2, N2, O2, H2O, Air) are IDEAL-GAS substances (enthalpy includes the
  formation enthalpy); real fluids use names (R744/CarbonDioxide, Nitrogen, Water, R134a, AirH2O for humid air).
  A CoolProp fluid in a Python source (e.g. 'CO2') therefore becomes the EES real-fluid name (R744) in a translation.
- A runnable variant changes only what the gap forces, keeps the variable names, and logs every change. Any claim
  "EES/CoolSolve cannot / does X" needs a minimal run or a file reference. For a blocked native file with lookup
  tables, ship its tables as EES expects them and separate companion tables for the variant, with agreeing defaults.
- Register rows: follow the column count of the register section you write in; reproducers in valid EES; tool bugs
  (ees_extract.py, compare_solution.py) also go in the register. Quote tolerances exactly as compare_solution.py prints.
- Time budget: aim to finish within about 25 minutes; prefer a documented, verified smaller result to an exhaustive one.
- Bookkeeping you must do: set the `decision` and `library_id` columns of the candidate rows in
  sources/*/inventory.csv; run `python3 tools/build_index.py` (0 errors) and
  `python3 tools/test_models.py <ID> --coolsolve ../CoolSolve/build/coolsolve` (must pass for runnable models).
Final message (short): model ID, folder, status, one-line log entry for roadmap §8, gaps reported (IDs),
suggested CoolSolve corrections, decisions taken / open questions.
```

The manager then checks the folder (README, `model.json`, `.eescode`, `.sol`,
variants), runs `python3 tools/build_index.py`,
`python3 tools/backlog_stats.py` (inventory rows well-formed: a `notes` cell with
a comma must be quoted) and
`python3 tools/test_models.py <ID> --coolsolve ../CoolSolve/build/coolsolve`
(variants of the model are tested too, as `<ID>:variant`), ticks the card in §6
and adds the log line in §8.

---

## 8. Progress log

| Date | Step | Result |
|---|---|---|
| 2026-10-04 | Phase 0 | Repository, taxonomy, templates, tools, EES import methodology and tools (CoolSolve), gap register created |
| 2026-10-04 | `CSL-0001` | Added *refrigeration_cycle_simple_compressor* — verified (faithful import vs EES ≤ 1.4 %), original corrected (superheated suction state); CoolSolve example `compressor_refrigeration_simple` merged |
| 2026-10-04 | P1.1–P1.6 | Inventories of the four sources (725 candidates), enrichment and sanitisation of `thermo_models`, taxonomy v0.2 |
| 2026-10-04 | P0.8, P1.7 | Maintainer decisions D1–D6 applied: source files and extraction data removed from `CSL-0001` and forbidden by `build_index.py`; licences set to `own`; exam rules; manual unit-conversion procedure; figure step tested on `CSL-0001` (P-h diagram of the R22 cycle with the state arrays, PNG export) |
| 2026-10-04 | C-01 `CSL-0002` | Added *counterflow_hx_oil_water* — verified vs the EES stored solution of `EES_ok/exchangers1.EES` (20/20 variables ≤ 0.03 %); CoolSolve example CSX-016 merged |
| 2026-10-04 | C-02 `CSL-0003` | Added *methane_tank_evaporation* — hand-converted from K/kPa/kJ and decimal comma, verified vs EES stored solution (≤ 3e-5 relative) |
| 2026-10-04 | C-03 `CSL-0004` | Added *rankine_cycle_60mw* — verified vs EES stored solution (40/40 ≤ 2e-5, hand kPa/kJ→Pa/J conversion); DG-0106 merged (TM-0519/TM-0547 duplicates, CSX-036 superseded); new gap CS-GAP-MULTILINE-COMMENT |
| 2026-10-04 | C-04 `CSL-0005` | Added *cpbar_combustion_products* — function library kept in native EES, **blocked**: matches EES ≤ 0.24 % only with workarounds; gaps CS-BUG-IF-IGNORED, CS-BUG-MOLARMASS, CS-BUG-SINGLE-INPUT-PAIR, CS-GAP-FORMATION-ENTHALPY, CS-GAP-UNITSYSTEM-FUNC reported |
| 2026-10-05 | C-05 `CSL-0006` | Added *boiler_mean_specific_heat* — **blocked** by the CSL-0005 bugs (CS-BUG-IF-IGNORED/MOLARMASS/SINGLE-INPUT-PAIR); `cpbar` copied from CSL-0005; physics verified vs EES TM-0492 (57/57 ≤ 0.1 %); CSX-005 merged as the on/off variant |
| 2026-10-05 | C-06 `CSL-0007` | Added *scroll_compressor_semi_empirical* — verified vs EES stored solution; CSX-042 and its EES original merged as converted variant, TM-0481 added |
| 2026-10-05 | C-07 `CSL-0008` | Added *condenser_three_zones* — level 3, verified vs EES stored solutions of the 3 originals (duties ≤ 0.23 %; RAD setting without trig: no conversion); DG-0060 merged (TM-0264/65 variants, TM-0258/59/60 duplicates), CSX-008 superseded; curated `.initials` required and shipped |
| 2026-10-05 | C-08 `CSL-0009` | Added *dhw_tank_dynamic* (first dynamic model, level 1) — native file **blocked** (CS-GAP-IF5, CS-GAP-INTEGRAL-LIMITS); runnable variant verified against the EES integral table recovered from the plot objects (18 001 points, ≤ 6.1e-5); new gaps CS-GAP-IF5, CS-GAP-INTEGRAL-LIMITS; bugs CS-BUG-INTEGRAL-TABLE-SEP, CS-BUG-INTEGRAL-MAXSTEPS reported |
| 2026-10-05 | C-09 `CSL-0010` | Added *two_stage_steam_compressor_intercooling* (optimisation, imported at the EES optimum) — native file **blocked**, transcription verified vs EES; bug CS-BUG-INTEGRAL-FACTOR reported |
| 2026-10-05 | T-RECHECK `CSL-0005`, `CSL-0006` | CoolSolve branch `fix/library-gaps` merged in CoolSolve main (CS-BUG-IF-IGNORED, CS-BUG-MOLARMASS, CS-BUG-SINGLE-INPUT-PAIR, CS-GAP-UNITSYSTEM-FUNC, CS-GAP-FORMATION-ENTHALPY, CS-GAP-MULTILINE-COMMENT, CS-BUG-LOOKUP-PATH, CS-BUG-INTERP-DESC, CS-DOC-TRIG fixed) — both models now **verified**; library regression 8/8 OK |
| 2026-10-05 | Convention | No `$UnitSystem` directive in library models (CoolSolve has a single unit system): removed from all `.eescode` files and the header template; workflow §3/§8/§9 updated; regression 8/8 OK |
| 2026-10-05 | C-10 `CSL-0011` | Added *two_shaft_gas_turbine_compressor_map* — native file **blocked** (CS-GAP-INTERP-EES, CS-GAP-INCLUDE); runnable `_coolsolve` (nominal) and `_ambient` (TM-0151) variants verified vs the EES stored solutions (≤ 1.6e-3, enthalpy reference offsets aside); DG-0032 triaged (TM-0151 merged as variant, TM-0149/0175/0176/0177 duplicates). Worker space-bunny, chosen over a muse-spark attempt after review; unverified gap suggestion CS-GAP-PROC-MULTIOUT kept out of the register (to check in EES) |
| 2026-10-05 | C-12 `CSL-0013` | Added *heat_pump_basic_tespy* (TESPy tutorial, MIT, F. Witte) — verified vs TESPy run at commit 19425523 (base case, 3 specification variants, 3×11-point COP sweeps ≤ 6e-9); worker muse-spark |
| 2026-10-05 | C-13 `CSL-0014` | Added *hx_constant_pinch* (LaboThapPy HexCstPinch condenser branch, Apache-2.0, B. Chaudoir, E. Neven, T. Janod) — verified vs the LaboThapPy COND_CO2 example (P_sat 0.33 %, pinch exact; Q 2.8 % traced to a bicubic-table artifact of the original); worker muse-spark (a first version wrongly reported CoolSolve `CO2` = ideal gas as a bug: EES-compatible, corrected to R744) |
| 2026-10-05 | C-15 `CSL-0015` | Added *refrigeration_cycle_basic_r134a* — verified vs EES_ok/refrigeration1.EES stored solution (derived results ≤ 0.013 %); CSX-038 merged (identical equations), TM-0448/0531/0549 duplicates; worker muse-spark |
| 2026-10-05 | C-16 `CSL-0016` | Added *moist_air_cooling_coil_contact_factor* (V. Lemort, 2005) — verified vs EES_ok/humidair1.EES stored solution (25/25; energies ≤ 0.43 %, humidity ratios +0.5 % CoolProp vs EES psychrometrics); CSX-021 imported; worker muse-spark |
| 2026-10-05 | C-17 `CSL-0017` | Added *chilled_water_cooling_coil* — verified vs the EES original TM-0077 (60/60 stored values, design results ≤ 0.07 %); CSX-010 (simplified transcription) and TM-0077 imported, TM-0075/76/80/82 duplicates; curated `.initials`; worker muse-spark |
| 2026-10-05 | C-18 `CSL-0018` | Added *pipe_pressure_drop_colebrook* (n-pentane, Colebrook-White) — verified vs EES_ok stored solution (ΔP ≤ 0.5 %, viscosity/Re ≤ 5.7 % EES vs CoolProp transport properties); CSX-035 merged, TM-0315 added; worker muse-spark |
| 2026-10-05 | C-19 `CSL-0019` | Added *orc_simple_r245fa* (S. Quoilin, screening ORC with recuperator) — verified vs EES_ok/orc_r245fa.EES stored solution (W_net −0.10 %, η −0.27 %; residuals ≤ 2.1 % from R245fa EES vs CoolProp properties); curated `.initials`; CSX-031 imported, CSX-032/TM-0324 merged (air-source, no-recuperator variant), TM-0322 duplicate; worker muse-spark |
| 2026-10-05 | C-20 `CSL-0020` | Added *dry_air_screw_compressor_leakage* — verified vs the EES original TM-0039 stored values and the TM-0032 full solution (derived results ≤ 0.15 %); CSX-002/CSX-003 merged, TM-0039 added, TM-0032 merged (variant), TM-0023–27/33/38/40/41 duplicates; worker muse-spark |
| 2026-10-05 | C-21 `CSL-0021` | Added *piston_compressor_identification* — verified vs the EES original TM-0015 stored solution (predictions ≤ 0.27 %, identified parameters ≤ 1.0 %, EES ideal-gas vs CoolProp air); CSX-034 merged, TM-0015 added, TM-0003/04/07/08/09 duplicates; worker muse-spark |
| 2026-10-05 | C-11 `CSL-0012` | Added *thermal_comfort_pmv_ppd* (Fanger PMV/PPD, level 2) — native file **blocked** (CS-GAP-IF-DIRECTIVE, CS-GAP-LOOKUPROW, CS-BUG-LOOKUP-STRING) with string-keyed tables `activite` 7×2 and `veture` 6×2 recovered by hand (the extractor’s 74×2 is spurious, CS-BUG-EXTRACT-LOOKUP-STRING); runnable `_coolsolve` variant verified vs the EES stored solution (46/57 ≤ 1e-3, 51/57 ≤ 0.5 %; the stored panel mixes two runs); DG-0061 triaged (TM-0263 duplicate); CS-BUG-HINT-FAHRENHEIT also registered. Worker muse-spark, chosen over a space-bunny attempt after review |
| 2026-10-05 | C-22 `CSL-0022` | Added *refrigeration_compressor_identification* (R22, 4 parameters from 2 points) — verified vs the EES original TM-0016 (77/86 ≤ 0.1 %, predictions ≤ 0.08 %); CSX-041 merged — the CoolSolve example derives from the typo’d variant TM-0017 (`M_dot_1` in `V_dot_su_2`, fix suggested); TM-0005/06/10/11/14/17 duplicates; worker muse-spark |
| 2026-10-05 | C-24 `CSL-0024` | Added *single_cylinder_engine_weibe* (dynamic, crank-angle INTEGRAL, level 3) — status **runs**: no EES original exists; reproduces the CoolSolve example solution (75/75) and its regression value; CSX-014 imported; new register row CS-DOC-SQUARE-INTEGRAL (`-d` analysis reports INTEGRAL models as non-square); worker space-bunny |
| 2026-10-05 | C-23 `CSL-0023` | Added *centrifugal_turbocompressor_performance* — verified vs the EES original DG-0013 (TM-0056 imported, TM-0055 stored solution: derived results ≤ 0.02 %); curated `.initials`; CSX-044 merged, TM-0052/54/55 duplicates; worker muse-spark |
| 2026-10-05 | C-26 `CSL-0025` | Added *heat_pump_cycle_r22_30kw* (groundwater-source R22 heat pump) — verified vs EES_ok/refrigeration2.EES stored solution (≤ 0.27 %, COP 0.05 %); CSX-039 imported; worker muse-spark |
| 2026-10-05 | C-27 `CSL-0026` | Added *crossflow_hx_hot_gas_water* — verified vs EES_ok/exchangers2.EES stored solution (28/29 ≤ 1e-3, wall temperature 0.10 %); the original’s non-physical wall block kept faithfully and documented; curated `.initials`; CSX-017 merged; worker muse-spark |
| 2026-10-05 | C-14 review B-01 | Review of CSL-0002…0014: workflow/templates updated (blocked models and variants, evidence for gaps, decoded-table false positives, style, inventory rules); `test_models.py` tests variants as `CSL-x:variant` (30 targets OK); `backlog_stats.py` validates the inventories (9 malformed rows repaired); M1 taxonomy kept, splits recommended at M2 (P6.2); Phase 5 recommendations for CoolSolve (`$UnitSystem` line, table decoder); reviewer Claude Sonnet |
| 2026-10-05 | C-28 `CSL-0027` | Added *shell_and_tube_steam_condenser* (1-2 shell-and-tube, V. Lemort and S. Quoilin) — verified vs EES_ok/exchangers3.EES stored solution (energy results ≤ 0.1 %; sizing 0.76 % from EES vs CoolProp water conductivity); CSX-018 imported; worker muse-spark |
| 2026-10-05 | C-37 `CSL-0036` | Added *orc_extraction_r134a* (R134a ORC, two-stage expander and 13 % extraction, level 3) — verified vs EES_ok/orc_extraction.EES stored solution (derived results ≤ 0.2 %; h/u/s ≤ 0.09 % after removing the constant reference offset); CSX-030 imported; new tool bug CS-BUG-EXTRACT-NUL (trailing NUL byte in extracted RTF equations, confirmed); worker space-bunny |
| 2026-10-05 | C-29 `CSL-0028` | Added *air_handling_unit_moist_air* (V. Lemort, repetition 10) — native file **blocked** by new gap CS-GAP-PSYCHRO-SAT (`TEMPERATURE(AirH2O,P,w,R=1)`, used by the EES original); runnable `_coolsolve` variant (one-line `dewpoint` change, curated `.initials`) verified vs EES_ok/humidair2.EES (per-kg-dry-air ≤ 0.5 %, duties ≤ 1.2 %); CSX-022 imported; worker muse-spark |
| 2026-10-05 | C-30 `CSL-0029` | Added *rankine_cycle_regenerative_extraction* (25 bar extraction, η = 29.85 %) — verified vs EES_ok/rankine2.EES stored solution (44/44 ≤ 1e-3); CSX-037 imported (the example solves a 14-bar case under a 25-bar header, documented), DG-0107 duplicates; worker muse-spark |
| 2026-10-05 | C-25 review B-02 | Review of CSL-0015…0024: 0 equation errors, regression 34/34; fixed `coolsolve_version`, `related` links, authors, README claims (CSL-0024, CSL-0019); CSX-002/034/035/038/041/044 recorded `added` (C-01 pattern), TM-0082 `merged`; workflow/template refined and new build_index warnings (prose `related`, one-way links, `coolsolve_version` format); reviewer Claude Sonnet |
| 2026-10-05 | C-35 `CSL-0034` | Added *gas_engine_full_power_cpbar* — verified vs the EES original TM-0127 stored solution (69 common variables, 3 differ at rtol 1e-3: fuel cp 0.94 % EES ideal-gas CH4 vs CoolProp, entropy reference offset); `cpbar` copied from CSL-0005 and called with `CALL` (the original calls it in function position, see the CS-GAP-PROC-MULTIOUT suggestion); CSX-026 and TM-0127 imported, TM-0131 duplicate; worker space-bunny |
| 2026-10-05 | C-31 `CSL-0030` | Added *two_speed_cooling_tower* — verified vs the EES original TM-0094 stored solution (54/54 ≤ 1e-3, max 7.1e-4 EES vs CoolProp AirH2O); default run at the original’s set point (the example CSX-011 fixes it at 25 °C); TM-0094 added, TM-0088 duplicate; worker glm-5.3-flash |
| 2026-10-05 | C-32 `CSL-0031` | Added *refrigeration_evaporator_wet_coil* (S. Bertagnolio) — verified vs the EES original TM-0078 stored solution (22 common variables, only h_1/h_3 differ by the constant R134a reference offset); CSX-015 and TM-0078 imported; worker space-bunny |
| 2026-10-05 | C-33 `CSL-0032` | Added *wet_air_cooled_condenser* (spray evaporative cooling) — verified vs the EES original TM-0079 stored solution (15/15 ≤ 1e-3, max 7.4e-4); CSX-009 and TM-0079 imported (identical equations); worker glm-5.3-flash |
| 2026-10-05 | C-36 `CSL-0035` | Added *centrifugal_compressor_lookup_map* — native file **blocked** (CS-GAP-INTERP-EES); runnable `_coolsolve` variant verified vs the EES original TM-0061 (w_s 9.6e-4; map table recovered from the exercise statement, the `.lkt` being lost); new gap CS-GAP-INTERP-EXTRAP (EES extrapolates INTERPOLATE linearly, CoolSolve clamps silently); CSX-045 and TM-0061 imported; worker glm-5.3-flash |
| 2026-10-05 | C-34 `CSL-0033` | Added *heat_pump_r22_semihermetic_compressor* (S. Bertagnolio, repetition 10) — verified vs the EES original TM-0154 stored solution (55 common variables, max 6.6e-3 on T_ev from EES 7.458 vs CoolProp R22 and water cp); curated `.initials`; CSX-020 and TM-0154 imported; worker space-bunny |
| 2026-10-05 | C-39 `CSL-0037` | Added *scroll_expander_semi_empirical* (level 3) — first application of decision D10: the EES `MODULE expander` flattened into the main program; verified vs the EES solution report of EES_ok/expander_module (inputs exact, 4 outputs ≤ 1.9e-2, R123 EES vs CoolProp); curated `.initials` and solver settings; CSX-019 imported, TM-0272 merged, TM-0273 duplicate; new tool bug CS-BUG-EXTRACT-STALE (stored variable records can be stale); worker glm-5.3-flash |
| 2026-10-05 | C-40 `CSL-0038` | Added *orc_co2_polynomial_maps* (transcritical CO2 power cycle, level 3) — status **runs**: no EES original exists; curated from the CoolSolve example and checked against its stored solution (140/140 ≤ 1e-3); CSX-028 imported; worker space-bunny |
| 2026-10-05 | C-41 `CSL-0039` | Added *high_temp_heat_pump_pcm_storage* (Zorlu geothermal plant, heat pump with PCM storage, level 3) — status **runs**: no EES original exists; checked against the CoolSolve example stored solution (114/114, max 1.9e-10); CSX-047 imported; worker glm-5.3-flash |
| 2026-10-05 | C-42 `CSL-0040` | Added *orc_biomass_chp* (biomass-boiler ORC on R123 with 5 scroll expanders, level 4) — **blocked** (CS-GAP-IF-DIRECTIVE, CS-GAP-LKT, new CS-GAP-NAME-SYMBOL for names such as `C%`); MODULEs `expander`/`evaporator` and SUBPROGRAM `biomass_burner` flattened (D10); no runnable variant yet (recipe documented); CSX-029 imported; worker space-bunny |
| 2026-10-05 | C-43 `CSL-0041` | Added *ice_storage_tank_discharge_phase_change* (dynamic, level 2) — native file **blocked** (CS-GAP-IF5, CS-GAP-INTEGRAL-LIMITS, CS-BUG-INTEGRAL-TABLE-SEP, CS-BUG-INTEGRAL-MAXSTEPS and two new bugs: CS-BUG-WATER-NEAR-FREEZING, CS-BUG-INTEGRAL-TABLE-CASE); runnable `_coolsolve` variant verified vs the TM-0095 stored solution (18/19 ≤ 6.4e-8) and a closed-form check; TM-0104 and CSX-023 imported, TM-0092/95/123 duplicates; worker glm-5.3-flash |
| 2026-10-05 | C-45 `CSL-0043` | Added *libr_water_absorption_chiller* (LiBr-water chiller with solution heat exchanger, level 2) — **blocked** (CS-GAP-FLUIDS-ABS); no runnable variant (no LiBr property correlation available in CoolSolve); the TM-0167 stored solution (30/30) kept as re-check reference; CSX-046 and TM-0167 imported, 8 rows merged, TM-0170 duplicate; worker glm-5.3-flash |
| 2026-10-05 | C-44 `CSL-0042` | Added *building_rc_network_3r2c* (3R2C building thermal network with weather lookup, dynamic, level 2) — native file **blocked** (CS-GAP-INTEGRAL-LOOKUP); no EES original exists; runnable `_coolsolve` variant verified against an independent RK4 integration (max 0.008 K) and the weather table; CSX-006 imported; worker space-bunny |
| 2026-10-05 | C-47 `CSL-0044` | Added *rigid_tank_water_mixture* — hand-converted from kPa/kJ, verified vs the EES stored solution of TM-0378 (12/12 ≤ 1e-3) and the course’s CoolProp solution; DG-0088 triaged (TM-0383/0540 duplicates, TM-0506 merged); worker glm-5.3-flash |
| 2026-10-05 | C-48 `CSL-0045` | Added *steam_turbine_exergy_balance* — hand-converted, verified vs the EES stored solution of TM-0389 (20/20, max 4.1e-10); DG-0093 triaged; worker space-bunny |
| 2026-10-05 | C-38 review B-03 | Review of CSL-0025…0036: regression 47/47, 11 of 12 models faithful to the EES original; CSL-0036 rearranged on a wrong “over-determined” diagnosis (rework requested); CSL-0034 comments and tolerances corrected; register rows CS-GAP-PSYCHRO-SAT, CS-GAP-INTERP-EXTRAP, CS-BUG-EXTRACT-NUL confirmed and completed; CSX-017 added, TM-0090/91 back to todo, version strings and back-links fixed; workflow updated; reviewer Claude Sonnet |
| 2026-10-05 | Rework `CSL-0036` | Original equations of orc_extraction.EES restored (W_dot_exp = 5000, epsilon_s_pp = 0.5, three Q_dot_hex statements; the worker’s rearranged specification reverted after review C-38); verified vs the EES stored solution (132 variables; max 2.62e-3 after reference-state offsets and quality sentinels); `.initials` required; README and model.json rewritten; Claude Sonnet |
| 2026-10-05 | C-50 `CSL-0047` | Added *nonideal_gas_isothermal_work* (v(P+k/v²)=RT, molar units) — native file **blocked** (CS-GAP-INTEGRAL-LIMITS, CS-BUG-INTEGRAL-FACTOR); runnable `_coolsolve` variant verified vs the EES stored solution of TM-0399 (12/12, max 9.0e-8, EES trapezoidal rule vs RK4); TM-0405 duplicate; worker space-bunny |
| 2026-10-05 | C-51 `CSL-0048` | Added *two_tanks_connected_valve_r12* — hand-converted, verified vs the EES stored solution of TM-0382 (27 common variables, max 1.97e-2 on a quality difference from the R12 saturated vapour volume, CoolProp +1.06 % vs EES; with the EES volumes 2.1e-10); new gap CS-GAP-UNIT-SUBEXPR (unit annotation on a sub-expression, 35 collection files); DG-0091 triaged; worker space-bunny |
| 2026-10-05 | C-46 review B-04 (light) | Scripted checks by the orchestrator: build_index 47 models 0 errors, backlog_stats clean, regression 49/49 targets OK (CSL-0009:coolsolve skipped); Phase 3A: 43 of 47 CoolSolve examples triaged, the 4 left (CSX-025, CSX-033, CSX-040, CSX-043: distinct exercises, reasons in notes) go to B-06; deep review stopped by maintainer decision (Sonnet reviews only for obvious problems or worker comparisons) |
| 2026-10-05 | C-52 `CSL-0049` | Added *otto_cycle_air_standard* — hand-converted from kPa/K/kJ, verified vs an independent Python/CoolProp re-implementation (42 variables, max 2.1e-11) and the meaningful part of the EES stored solution (18 values ≤ 1.5e-5); DG-0102 triaged; worker space-bunny |
| 2026-10-05 | C-49 `CSL-0046` | Added *octane_combustion_400pct_air* — native file **blocked** by new gap CS-GAP-FLUIDS-C8H18 (octane and heavier ideal-gas substances missing); runnable `_coolsolve` variant verified vs the EES stored solution of TM-0393; DG-0095 triaged; worker glm-5.3-flash (interrupted 2 h by the z.ai quota) |
| 2026-10-05 | C-53 `CSL-0050` | Added *gas_turbine_two_shaft_intercooled_regenerative* (land-based two-shaft gas turbine) — hand-converted, verified vs the EES stored solution of TM-0441; new gap CS-GAP-UNIT-NAMEDARG (unit annotation on a named argument of a property call, 19 collection files); DG-0105 triaged; worker space-bunny |
| 2026-10-05 | C-54 `CSL-0051` | Added *turbojet_ideal_260ms* (ideal turbojet, repetition 6) — hand-converted, verified vs the EES stored solution of TM-0442; worker glm-5.3-flash |
| 2026-10-05 | C-56 `CSL-0053` | Added *steam_power_plant_elementary* (pump, boiler, turbine, condenser) — hand-converted, verified vs the EES stored solution of TM-0416 (74 variables, max 7.9e-6); DG-0084 triaged; worker glm-5.3-flash |
| 2026-10-05 | C-55 `CSL-0052` | Added *combined_gas_steam_cycle* (Brayton topping and Rankine bottoming cycle) — hand-converted from K/kPa/kJ, verified vs the EES stored solution of TM-0446 (27/36 ≤ 7.4e-6; the 9 others are air h/s reference offsets whose differences agree to 4.9e-6); worker space-bunny |
| 2026-10-05 | C-57 `CSL-0054` | Added *heat_pump_r410a_air_evaporator* — hand-converted, verified vs the EES stored solution of TM-0449 and the course’s CoolProp solution; new gap CS-GAP-QUALITY-DOME (EES QUALITY returns 100/−100 outside the dome, CoolSolve 0; confirms the C-19 suggestion); DG-0109 triaged; worker glm-5.3-flash |
| 2026-10-05 | C-58 `CSL-0055` | Added *moist_air_room_psychrometrics* — hand-converted, verified vs the EES stored solution of TM-0451 and the course’s Python solution; new tool bug CS-BUG-COMPARE-UNIT-CASE (compare_solution.py misses lower-case EES unit names); DG-0111 triaged; worker space-bunny |
| 2026-10-05 | C-59 review B-05 (light) | Scripted checks: build_index 55 models 0 errors, backlog_stats clean, regression 57/57 targets OK (CSL-0009:coolsolve skipped). B-05 (12 cards, glm-5.3-flash and space-bunny): 9 verified, 3 blocked with verified variants; new register rows CS-GAP-FLUIDS-C8H18, CS-GAP-UNIT-SUBEXPR, CS-GAP-UNIT-NAMEDARG, CS-GAP-QUALITY-DOME, CS-BUG-COMPARE-UNIT-CASE |
| 2026-10-05 | C-60 `CSL-0056` | Added *iron_block_quench_water_tank* — hand-converted, verified vs the EES stored solution of TM-0388; DG-0092 triaged; the compare_solution.py unit-case bug it found duplicated CS-BUG-COMPARE-UNIT-CASE (merged into that row); worker glm-5.3-flash |
| 2026-10-05 | C-61 `CSL-0057` | Added *two_tanks_max_work_air* (maximum work from two air tanks) — status **runs**: hand-converted from K/kJ (absolute temperatures kept in the logarithms), checked against the closed-form solution; DG-0094 triaged; worker space-bunny |
| 2026-10-05 | C-62 `CSL-0058` | Added *diesel_engine_excess_air_exhaust_analysis* — native file **blocked** by new gap CS-GAP-FLUIDS-ALIAS (EES real-fluid name `CarbonMonoxide` unknown to CoolSolve); runnable `_coolsolve` variant (ideal-gas `CO`, only enthalpy differences enter) verified vs the EES stored solution of TM-0395; TM-0394 merged; worker glm-5.3-flash (first version had substituted `CO` in the native file: corrected after orchestrator check) |
| 2026-10-05 | C-63 `CSL-0059` | Added *stirling_cycle_ideal_regenerator* — native file **blocked** by new gap CS-GAP-INTEGRAL-MULTIVAR (several INTEGRAL calls with different integration variables in one model); runnable `_coolsolve` variant verified vs the EES stored solution of TM-0431; DG-0103 triaged; worker space-bunny |
| 2026-10-05 | C-64 `CSL-0060` | Added *gas_turbine_reheat* — hand-converted, verified vs the EES stored solution of TM-0435; DG-0104 triaged (3 variants merged); worker glm-5.3-flash |
| 2026-10-05 | C-66 `CSL-0062` | Added *cooling_coil_condensate_ratio* (7 kW cooling coil, revision question) — hand-converted, verified vs the EES stored solution of TM-0396; worker glm-5.3-flash |
| 2026-10-05 | C-65 `CSL-0061` | Added *refrigerator_freezer_r134a* (domestic refrigerator-freezer) — native file **blocked** by new gap CS-GAP-PROP-TH (property calls with the (T, H) input pair); runnable `_coolsolve` variant verified vs the EES stored solution of TM-0450; DG-0110 triaged; worker space-bunny |
| 2026-10-05 | C-67 `CSL-0063` | Added *moist_air_adiabatic_mixing* (room and outdoor air, conditioning) — hand-converted, verified vs the EES stored solution of TM-0452; TM-0552 duplicate; worker glm-5.3-flash |
| 2026-10-05 | C-68 `CSL-0064` | Added *psychrometric_mixer_condensation* (mixing of room and outdoor air with condensation) — hand-converted, verified vs the EES stored solution of TM-0453; worker space-bunny |
| 2026-10-05 | C-69 `CSL-0065` | Added *cooling_tower_condenser_water* — hand-converted, verified vs the EES stored solution of TM-0454; TM-0536 merged; worker glm-5.3-flash |
| 2026-10-05 | C-70 `CSL-0066` | Added *adiabatic_saturation_wet_bulb* — hand-converted, verified vs the EES stored solution of TM-0455 (max 5.2e-3 on the humidity ratio, EES vs CoolProp humid air); worker space-bunny |
| 2026-10-05 | C-72 `CSL-0068` | Added *heat_pump_scroll_compressor_data_check* (R407C scroll compressor data consistency) — native file **blocked** (CS-GAP-PROP-TH); runnable `_coolsolve` variant verified vs the EES solution report of EES_ok; CSX-040 imported; worker space-bunny |
| 2026-10-05 | C-71 `CSL-0067` | Added *piston_compressor_suction_drop_leakage* — status **runs** (curated CoolSolve example CSX-025, checked against its stored solution); worker glm-5.3-flash |
| 2026-10-05 | C-73 `CSL-0069` | Added *centrifugal_compressor_design_similarity* (air design and methane similarity variant) — verified vs the EES stored solutions; CSX-043 imported (the example’s solve failure resolved); worker space-bunny |
| 2026-10-05 | C-74 review B-06 (light) | Scripted checks: build_index 69 models 0 errors, backlog_stats clean, regression 72/72 targets OK (CSL-0009:coolsolve skipped). B-06 (14 cards, glm-5.3-flash and space-bunny): 9 verified, 2 runs, 3 blocked with verified variants (new gaps CS-GAP-FLUIDS-ALIAS, CS-GAP-INTEGRAL-MULTIVAR, CS-GAP-PROP-TH); one worker substitution (CarbonMonoxide → CO in a native file) caught and corrected; the CoolSolve examples are now all triaged except CSX-033 (Phase 4C) |
| 2026-10-05 | C-75 `CSL-0070` | Added *adiabatic_humidifier_simplified* (model data bank) — verified vs the EES stored solution of TM-0475 (max 4.4e-3, humid-air properties); new tool bug CS-BUG-EXTRACT-FMT-BYTE (ees_extract.py drops EES 7.x variable records); worker glm-5.3-flash |
| 2026-10-05 | C-76 `CSL-0071` | Added *centrifugal_fan_reference_model* (model data bank RefSim) — verified vs the EES stored solution of TM-0251 (max 1.2e-2 on the moist-air cp); worker space-bunny |
| 2026-10-05 | C-88 `CSL-0061`, `CSL-0068` | Decision D11 applied: the (T, H) property calls rewritten with (P, H) in the main files (CSL-0061: saturation pressure of state 4; CSL-0068: auxiliary pressure unknown, the R407C glide forbids the saturation pressure), `_coolsolve` variants deleted; both **verified** (max 7.5e-4 and 3.6e-3); worker space-bunny |
| 2026-10-05 | C-78 `CSL-0073` | Added *cooling_coil_with_control_simplified* (model data bank) — native file **blocked** (CS-GAP-IF5); runnable `_coolsolve` variant (5-argument IF → 3-argument) verified vs the EES stored solution of TM-0472 (max 2.7e-2 on the latent duty, a small difference of two large terms); worker space-bunny |
| 2026-10-05 | C-77 `CSL-0072` | Added *centrifugal_brine_pump_refsim* (model data bank) — native file **blocked** by its copy of the ULiège `Brineprop.lib` (new gaps CS-GAP-ELSEIF-CHAIN, CS-GAP-UPPERCASE, CS-GAP-CALL-EXPR-OUT, CS-GAP-STRING-ARRAY, CS-GAP-LOOKUP-PROC); runnable `_coolsolve` variant verified vs the EES stored solution of TM-0487; worker glm-5.3-flash |
| 2026-10-05 | C-79 `CSL-0074` | Added *cooling_coil_refsim* (model data bank cooling-coil reference model, dry and wet regimes) — native file **blocked** (new gaps CS-GAP-NAME-PIPE for names such as `K|star`, CS-GAP-IFSTR for the string conditional `IF$`); runnable `_coolsolve` variant verified vs the EES stored solution of TM-0471; worker space-bunny |
| 2026-10-05 | C-81 `CSL-0076` | Added *cooling_tower_direct_contact_refsim* (model data bank) — verified vs the EES stored solution of TM-0489 (max 4.5e-3, humid-air properties); new bug CS-BUG-MULTILINE-COMMENT-START (a comment opened by a `"` at the end of a line); worker space-bunny |
| 2026-10-05 | C-80 `CSL-0075` | Added *iso5167_orifice_plate_flow_rate* (model data bank) — native file **blocked** (new rows CS-GAP-ISIDEALGAS, CS-BUG-HUMIDAIR-PROPS — humid-air density silently 1E4 kg/m³ —, CS-BUG-STRING-CASE); runnable `_coolsolve` variant verified vs the EES stored solution of TM-0255; worker glm-5.3-flash |
| 2026-10-05 | C-82 `CSL-0077` | Added *aircooled_chiller_refsim* (model data bank air-cooled water chiller) — verified vs the EES printed solution of TM-0488 (max 6.2e-3); worker space-bunny |
| 2026-10-05 | C-84 `CSL-0079` | Added *brineprop_secondary_refrigerants* (BrineProp secondary-refrigerant property functions) — native file blocked, verified `_coolsolve` variant (max 4.8e-10); back-links to the refsim pump and cooling coil; worker space-bunny |
| 2026-10-05 | C-95 `sources/ht/` | Triage of `ht` 1.2.0 @ 85e0ee6 (MIT): 272 public functions → 222 to translate in 24 families HT-001…HT-024 (cards C-96…C-119, CSL-0087…0110); pipe/two-phase dP is in `fluids`, not `ht`; C-92 (THC-004) folded into C-107; worker space-bunny (7 min) |
| 2026-10-05 | C-83 `CSL-0078` | Added *brine_to_water_heat_pump_refsim* (model data bank) — native file blocked (ELSEIF chain, BrineProp gaps), verified `_coolsolve` variant vs the EES stored solution (derived results 0.4–3.3 %: R407C property differences, h/s reference offsets); new gap CS-GAP-PROP-SV (property calls with (s,v)); GLM-flash attempt lost at the z.ai weekly limit; worker space-bunny (28 min) |
| 2026-10-06 | C-86 `CSL-0081` | Added *vertical_ghes_refsim* (borefield, dynamic L3, model data bank) — blocked, no runnable variant (dynamic); new gaps CS-GAP-INTEGRALVALUE and CS-GAP-GOTO (GOTO + numeric labels in procedures); worker space-bunny (18 min) |
| 2026-10-06 | C-121 `sources/thermo_models/` | Triage of the 50 new files TM-0553…TM-0602 (2026-10-06 upload; sweep.py made ID-stable): 22 todo, 18 duplicate, 8 discarded, 1 merged, 1 parked (SETP.LIB, textbook code: licence question); 14 import cards C-122…C-135 (CSL-0111…0124); worker space-bunny (18 min) |
| 2026-10-06 | C-89 `CSL-0082` | Added *parabolic_trough_receiver_forristal* (ThermoCycle THC-001, Forristall NREL/TP-550-34169) — native file runs, verified vs an independent NumPy re-implementation (2.4e-9) and vs NREL/TP-550-45633 measured heat loss (40 vs 43 W/m), energy-balance closure −0.68 % (source area mismatch, documented); new bug CS-BUG-TINY-VALUE (values below ~1e-16 stored as 0); worker space-bunny (24 min) |
| 2026-10-06 | C-131 `CSL-0120` | Added *ball_valve_authority* (TM-0588, equivalent opening diameter of a ball valve, L1) — native file runs; d_eq matches the EES stored solution (other stored values are procedure locals of another call; mm→m), checked by the orchestrator; probation card of worker nemotron-3.5-lightning (40 min, 1 retry) |
| 2026-10-06 | C-85 `CSL-0080` | Added *condensing_boiler_refsim* (model data bank, L3) — native file blocked by CS-BUG-COMMON-PROC ($COMMON variables of a procedure read as 0) and C8H18; verified `_coolsolve` variant vs the EES stored solution; two invalid gap rows (REDUNDANT-EQ, IMPLICIT-CALL) rejected by the orchestrator and removed; nemotron-3-ultra attempt aborted; worker space-bunny (rework, 1 h 46) |
| 2026-10-06 | C-96 `CSL-0087` | Added *internal_turbulent_nusselt* (ht HT-001: 23 FUNCTIONs, turbulent and entry-region internal Nu) — verified vs the ht 1.2.0 doctests and Python (52 outputs, max 3.2e-13); dual citation (original paper + ht module/version) in each function; pattern for the B-09 cards; worker space-bunny (10 min) |
| 2026-10-06 | C-91 `CSL-0084` | Added *orc_expander_pump_empirical_maps* (ThermoCycle THC-003: 11 isentropic-efficiency / filling-factor polynomials of hermetic and open-drive scroll expanders and pumps) — verified vs an independent Python re-evaluation from the .mo sources + CoolProp (62/62, max 9.7e-11); first real card of worker mimo-v2.6-flash (22 min) |
| 2026-10-06 | C-97 `CSL-0088` | Added *nucleate_boiling_and_chf* (ht HT-002: 12 pool nucleate boiling and critical-heat-flux correlations) — verified vs ht 1.2.0 (32 outputs, 0 differ); worker space-bunny (14 min) |
| 2026-10-06 | C-93 `CSL-0086` | Added *in_cylinder_htc_correlations* (ThermoCycle THC-005: 7 in-cylinder heat-transfer correlations — Annand, Woschni, Adair, Destoop, Irimescu, Kornhauser…) — verified vs an independent Python re-implementation from the .mo files (66/66, max 7.1e-12); worker mimo-v2.6-flash (19 min) |
| 2026-10-06 | C-98 `CSL-0089` | Added *condensation_film* (ht HT-003: 6 film-condensation FUNCTIONs — Nusselt, Boyko-Kruzhilin, Akers-Deans-Crosser, Cavallini-Smith-Zecchin, Shah…) — verified vs ht 1.2.0 (max 2.0e-12); new bug CS-BUG-PI-FUNCTION (pi evaluates to 1 inside a FUNCTION/PROCEDURE body; reproduced by the orchestrator; library scan: only CSL-0081, already blocked, uses pi in a body); worker space-bunny (12 min) |
| 2026-10-06 | C-99 `CSL-0090` | Added *hx_effectiveness_ntu* (ht HT-004: 17 FUNCTIONs — effectiveness-NTU and inverse relations for counterflow, parallel, crossflow, boiler/condenser) — verified vs ht 1.2.0 (50 outputs, 0 differ); worker space-bunny (19 min) |
| 2026-10-06 | C-101 `CSL-0092` | Added *free_conv_cylinders* (ht HT-006: 13 free-convection correlations, vertical and horizontal cylinders) — verified vs ht 1.2.0 (42 values, max 2.8e-13); worker space-bunny (10 min) |
| 2026-10-06 | C-102 `CSL-0093` | Added *free_conv_plates_and_sphere* (ht HT-007: 5 free-convection correlations, plates and sphere) — verified vs ht 1.2.0 (26 values, max 3.4e-13); worker space-bunny (11 min) |
| 2026-10-06 | C-103 `CSL-0094` | Added *external_crossflow_cylinder* (ht HT-008: 8 single-cylinder crossflow Nusselt correlations) — verified vs ht 1.2.0 (max 1.9e-13); worker space-bunny (12 min) |
| 2026-10-06 | C-104 `CSL-0095` | Added *tube_bank_nusselt* (ht HT-009: 6 of 7 tube-bank Nu correlations and row/angle corrections) — verified vs ht 1.2.0 (20 values, max 2.8e-12); Nu_Grimison_tube_bank not translated (ht uses a spline fit of digitised tables; table lookups inside a FUNCTION: CS-GAP-LOOKUP-PROC), documented; worker space-bunny (11 min) |
| 2026-10-06 | C-105 `CSL-0096` | Added *plate_hx_heat_transfer* (ht HT-010: plate-HX single-phase Nu and plate two-phase boiling correlations) — verified vs ht 1.2.0 (24/24, max 3.6e-12); worker space-bunny (21 min) |
| 2026-10-06 | C-106 `CSL-0097` | Added *two_phase_nonboiling_in_tube* (ht HT-011: in-tube two-phase non-boiling HTC correlations) — verified vs ht 1.2.0 (37 values, max 4.0e-12); worker space-bunny (12 min) |
| 2026-10-06 | C-107 `CSL-0098` | Added *flow_boiling_in_tubes* (ht HT-012 flow and film boiling in tubes + THC-004 correlations missing from ht; THC-004 merged, so C-92 is closed) — verified vs ht 1.2.0 (37 values, max 4.2e-12); worker space-bunny (29 min) |
| 2026-10-06 | C-108 `CSL-0099` | Added *air_cooler_air_side* (ht HT-013: 8 finned-bundle air-side HTC / pressure-drop / noise correlations + 3 helpers) — verified vs ht 1.2.0 doctests and Python; worker space-bunny (22 min) |
| 2026-10-06 | C-109 `CSL-0100` | Added *free_conv_enclosed_and_jackets* (ht HT-014: enclosed plates, critical Ra, tank coils, vessel jackets) — verified vs ht 1.2.0 (33 values, max 8.8e-13); worker space-bunny (22 min) |
| 2026-10-06 | C-110 `CSL-0101` | Added *external_forced_conv_plates* (ht HT-015: 4 flat-plate forced-convection correlations) — verified vs ht 1.2.0 (13/13, max 2.5e-13); worker space-bunny (6 min) |
| 2026-10-06 | C-111 `CSL-0102` | Added *hx_temperature_effectiveness_pntu* (ht HT-016: 15 P-NTU / TEMA temperature-effectiveness functions and inverse NTU(P)) — verified vs ht 1.2.0 (81/81); three unverified CoolSolve suggestions in the README (ELSEIF silently wrong, recursive FUNCTION crash, function unreliable with variable arguments); worker space-bunny (31 min) |
| 2026-10-06 | C-112 `CSL-0103` | Added *tube_bank_dp_bell_delaware* (ht HT-017: shell-side ΔP Kern, Zukauskas + Bell-Delaware Jc/Jl/Jb/Js/Jr; one ht B-spline reproduced exactly, Jl/Jb in the HEDH closed forms, bivariate digitised splines documented as not translated) — verified vs ht 1.2.0 (23/23); worker space-bunny (15 min) |
| 2026-10-06 | C-113 `CSL-0104` | Added *supercritical_internal_nu* (ht HT-018: 18 near-supercritical internal-convection correlations) — verified vs ht 1.2.0 (71/71); worker space-bunny (15 min) |
| 2026-10-06 | C-90 `CSL-0083` | Added *parabolic_trough_loss_correlations* (ThermoCycle THC-002: Schott PTR70, Sopogy, Soltigua receiver/collector loss fits) — verified vs an independent Python re-evaluation from the .mo sources (34/34) and the published values; worker longcat-2.5-preview (stopped by the free-usage limit before its final report; result checked and merged by the orchestrator) |
| 2026-10-06 | C-87 review B-07 | Light scripted review (orchestrator): build_index 103 models / 245 functions / 0 errors; test_models 105 targets (81 main files + 24 variants), 0 failure (CSL-0009:coolsolve excluded); inventories cross-checked against the library (every model has its added row, after repairing the ht/thermocycle rows reset by workers); invalid gap rows of C-85 rejected; B-07 closed |
| 2026-10-06 | C-94 review B-08 | Light scripted review (orchestrator): same checks as C-87; B-08 closed (C-89…C-91, C-93 added; C-92 folded into C-107); every translation verified against an independent Python re-implementation of the Modelica sources |
| 2026-10-06 | handover | Work interrupted by the maintainer (all usable free opencode quotas exhausted; GLM weekly limit until 2026-10-07). Free-model benchmark (C-10 re-run): mimo-v2.6-flash, longcat-2.5-preview, ling-3.1-flash qualified; nemotron-3-ultra, nemotron-3.5-lightning rejected; fledge-alpha, ling-3.0-flash-fin unavailable. Repairs: `sweep.py` made ID-stable (+50 rows TM-0553…0602); `ht`/ThermoCycle inventory decisions reset by workers restored (22 rows) and `csl.py merge` now merges inventories row by row; thermo_models inventory restored after a worker rewrote it (C-131). CoolSolve pending suggestions moved to §8 of the register. 103 models, 245 functions, regression 105/105 |
| 2026-10-07 | C-130 `CSL-0119` | Added *solar_geometry_sun_path* (TM-0589, solar angles, L1) — native file blocked by CS-GAP-NDAY (new: EES date function nDay_, evidence: stored n = 338) and CS-GAP-IF-DIRECTIVE; verified `_coolsolve` variant (22/22 vs the EES stored solution, orchestrator src_check: 18/18 source equations); worker muse-spark (9 min) |
| 2026-10-07 | C-124 `CSL-0113` | Added *condenser_3_zones_plate_correlations* (TM-0563, three-zone plate condenser, Thonon/Kuo, R123 + glycol) — native file runs; vs the EES stored solution 17 common variables, 5 outputs within 5.6 % (R123 superheated-region properties of EES 8 vs CoolProp, CoolProp checked against published tables); orchestrator src_check: 163/164 source equations (+ D5 unit tag, + logged state arrays); worker glm-5.3-flash (11 min) |
| 2026-10-07 | C-114 `CSL-0105` | Added *lmtd_and_f_correction* (ht HT-019: LMTD, Fakheri F correction, air-cooler Ft) — verified vs ht 1.2.0 (16/16, max 5.4e-14); worker muse-spark (8 min) |
| 2026-10-07 | C-123 `CSL-0112` | Added *three_zone_hx_procedures* (TM-0564/0569/0579/0566/0571: hx_cd, hx_ev, lmtd, single_phase_HX, EV, CD, evaporator2) — runs; vs the stored solutions max 8.4e-2, explained in the README (status runs); new bug CS-BUG-LOOKUP-WRITE (writing a lookup cell counted as an equation in the main program, silently dropped in a procedure; evidence: EES X9.249 source); worker space-bunny (23 min) |
| 2026-10-07 | C-116 `CSL-0107` | Added *radiation_heat_flux* (ht HT-021: blackbody spectral radiance, radiant heat flux, grey transmittance) — verified vs ht 1.2.0 (8/8, max 7.1e-14); worker muse-spark (5 min) |
| 2026-10-07 | C-100 `CSL-0091` | Added *internal_laminar_and_curved_nu* (ht HT-005: laminar, thermal entry region, rectangular duct, spiral/helical curved ducts) — verified vs ht 1.2.0 (max 3.2e-13); worker longcat-2.5-preview (28 min) |
| 2026-10-07 | C-127 `CSL-0116` | Added *heat_pump_vitocal_300g* (TM-0596, Viessmann Vitocal 300-G brine/water heat pump: Copeland scroll compressor + two plate HXs, L3) — blocked: missing catalogue table and 9 gap IDs, 3 new and evidenced (CS-GAP-INCOMPRESSIBLE: EES glycol/brine libraries with concentration; CS-GAP-GE-ARROW: `=>`; CS-GAP-REPEAT-UNTIL-BARE); no variant yet (revisit after C-134, Copeland catalogue); worker glm-5.3-flash (24 min) |
| 2026-10-07 | C-128 `CSL-0117` | Added *double_stage_scroll_expander* (TM-0565, two-stage hermetic scroll expander, Lemort/Quoilin/Pire, L3) — MODULE flattened per D10 (`_mod` suffix); vs the EES stored solution 46/51 variables matched after the renaming, max 3.1e-2 on derivative diagnostics (explained), the 2 unmatched swept volumes are unsolved EES guesses (= 1); orchestrator check; worker glm-5.3-flash (21 min) |
| 2026-10-07 | C-117 `CSL-0108` | Added *packed_bed_nusselt* (ht HT-022: Gnielinski, Wakao-Kagei, Achenbach, KTA packed-bed correlations) — verified vs ht 1.2.0 (10 values, max 1.4e-12); worker muse-spark (stopped by the opencode free limit before its final report; checked and merged by the orchestrator) |
| 2026-10-07 | C-129 `CSL-0118` | Added *air_nozzle_ejector* (TM-0593, air ejector with choked primary nozzle, L3) — native file blocked (CS-GAP-CALL-WARNING, new CS-GAP-AIR-ENTHALPY-REF: EES references ideal-gas Air enthalpy to 0 at 0 K, ratios of absolute enthalpies are reference-dependent); verified `_coolsolve` variant (offset-corrected ratio equations; remaining differences = reference offsets and stale stored cells, provenance audited on orchestrator request: stored run at FF = 0.1); 59/59 source equations; an earlier nemotron-lightning attempt was rejected; worker glm-5.3-flash (29 min) |
| 2026-10-07 | C-126 `CSL-0115` | Added *hx_fem_evaporator_discretised* (TM-0575, discretised hx-fem evaporator, smoothed revision of TM-0275 → duplicate) — native file blocked (writes a profile to a lookup table inside a PROCEDURE: CS-BUG-LOOKUP-WRITE; the worker's duplicate row CS-GAP-LOOKUP-WRITE folded into it by the orchestrator); verified `_coolsolve` variant (max 2.2e-3 vs the EES stored solution); worker glm-5.3-flash (20 min) |
| 2026-10-07 | C-135 `CSL-0124` | Added *plate_hx_pressure_drop_identification* (TM-0554, optim/, Thonon/Kuo/Hsieh pressure-drop identification) — native file blocked by the new CS-GAP-REFPROP (CALL EES_REFPROP with the R245fa + R134a mixture); `_coolsolve` variant faithful at the stored run (mixture fraction 1 = pure R245fa, the original's commented pure-fluid calls): 29/34 variables agree, 3 q-dependent stored cells shown stale; worker glm-5.3-flash (29 min) |
| 2026-10-07 | C-134 `CSL-0123` | Added *copeland_catalogue_correlation* (TM-0560, ARI/Copeland 3rd-order polynomial ZH38K4E-TFD, tables recovered from the EES binary) — native file blocked by the new CS-BUG-LOOKUP-COL-ARG (lookup with a column name inside a FUNCTION silently returns column 1); verified `_coolsolve` variant; new CS-BUG-CONVERT-UNIT (convert('lbm/hr','kg/s') = 1, silent; reproduced by the orchestrator); CSL-0116 re-checked: stays blocked (catalogue vintage differs from TM-0596's, no faithful variant); worker glm-5.3-flash (45 min) |
| 2026-10-07 | C-125 `CSL-0114` | Added *evaporator_3_zones_plate_correlations* (TM-0570, three-zone plate evaporator, Thonon/Hsieh; TM-0582 autosize as `_autosize` variant) — runs; native file = 164/164 source equations (+ logged state points), variant = 154/154 of TM-0582 (orchestrator src_check; a first review compared the wrong file — src_check fixed); 4 of 19 stored values differ, explained in the README; worker glm-5.3-flash (21 min) |
| 2026-10-07 | C-122 `CSL-0111` | Added *plate_hx_correlations* (TM-0585 + TM-0496: 10 plate-HX procedures — Bogaerts, Han, Hsieh, Kumar, Kuo, Martin, Muley, Thonon, Wanniarachchi, Yan) — verified vs the EES stored solutions and ht; new bug CS-BUG-HASH-IDENT (identifier with # silently dropped inside a procedure body; evidence TM-0585/TM-0496, EES X9.721); worker glm-5.3-flash (23 min) |
| 2026-10-07 | C-132 `CSL-0121` | Added *heat_transfer_fluid_properties* (TM-0574, prop_htf: MEG, Therminol VP-1/66, oil; companion of CSL-0079) — verified vs the EES stored solution (6/6, max 1.9e-10); the HEDH data-sheet cross-check is pending (host unreachable); worker glm-5.3-flash (11 min) |
| 2026-10-07 | C-133 `CSL-0122` | Added *nozzle_discharge_coefficients* (TM-0558/0559/0587/0581: ASHRAE 41.2 / ISO R859 nozzles, ISO 5167 long-radius nozzle, admission, range checker) — verified; new gap CS-GAP-SUM-INDEXED (indexed SUM(x[i], i=1, N); ees_vs_coolsolve.csv lists SUM as supported, only the variadic form is); worker glm-5.3-flash (68 min) |
| 2026-10-07 | C-136 review B-10 | Light scripted review (orchestrator): build_index 120 models / 317 functions / 0 errors; test_models 122 targets (92 main files + 30 variants), 0 failure (CSL-0009:coolsolve excluded); inventories cross-checked (HT-022 row of CSL-0108 set, worker stopped by the quota); every import of the batch checked with src_check (equation overlap with the EES source); B-10 closed: 14 cards, 9 new CoolSolve bugs/gaps registered with evidence, 2 worker claims corrected (C-125 review error on my side, C-126 duplicate gap folded) |
| 2026-10-08 | C-115 `CSL-0106` | Added *conduction_resistances_and_shapes* (ht HT-020: cylindrical and plane-wall resistance, 6 shape factors, R-value conversions) — verified vs ht 1.2.0 (50/50, max 8.0e-11); worker glm-5.3-flash (24 min) |
| 2026-10-08 | C-118 `CSL-0109` | Added *fin_efficiency_and_wall_factors* (ht HT-023: circular-fin efficiency, wall correction factors for Nu and frictional dP) — verified vs ht 1.2.0 (26 values, max 4.0e-12); worker glm-5.3-flash (18 min) |
| 2026-10-08 | C-119 `CSL-0110` | Added *shell_and_tube_sizing* (ht HT-024: 13 tube-count, bundle-diameter, TEMA clearance, baffle and unsupported-length functions) — verified vs ht 1.2.0 (43 values, max 2.4e-13); worker glm-5.3-flash (24 min) |
| 2026-10-08 | C-120 review B-09 | Light scripted review (orchestrator): all 24 ht families translated (CSL-0087…0110, 347 functions in the library); each file cites ht 1.2.0 and the original references and has a verification table vs ht; build_index 123 models / 347 functions / 0 errors; test_models 125 targets (95 main files + 30 variants), 0 failure; inventories consistent; B-09 closed |
| 2026-10-08 | C-138 plan B-12 | Planning of B-12 (LaboThapPy + TESPy wave1/high, 31 rows): 7 merged into existing models (ht, ThermoCycle, CSL-0007, scroll expanders), 24 to translate in 23 cards C-170…C-192 (CSL-0125…0147, 3 [hard]); worker space-bunny (12 min) |
| 2026-10-08 | C-137 plan B-11 | Planning of B-11 (thermo_models wave1/high, 22 rows): 2 merged, 20 import cards C-140…C-159 (CSL-0148…0167, 15 [hard]: engines, REFPROP ORC, MODULE/SUBPROGRAM flattening, catalogue maps, PV tables, parameter identification); worker glm-5.3-flash (15 min) |
| 2026-10-08 | C-170 `CSL-0125` | Added *pump_curve_similarity* (LaboThapPy LTP-009: pump from manufacturer curves + affinity laws, NPSH, 3 modes as main file + 2 variants) — verified vs the LaboThapPy re-run (max 1.1e-9); headers 17–21 lines; worker space-bunny (14 min) |
| 2026-10-08 | C-171 `CSL-0126` | Added *hx_constant_effectiveness* (LaboThapPy LTP-011: enthalpy-based constant-effectiveness HX — recuperator, IHX, gas cooler) — verified vs the LaboThapPy example (max 2.3e-7); worker space-bunny (10 min) |
| 2026-10-08 | C-141 `CSL-0149` | Added *gas_engine_complete_model* (TM-0136, complete gas engine: throttle, carburettor, pressure drop, combustion, recuperator) — native file blocked (CS-GAP-INTERP-EES; cpbar kept in the source function form, see register §8 CS-GAP-PROC-MULTIOUT); verified `_coolsolve` variant (97 variables vs EES, 6 explained, max 9.4e-3); lookup table recovered from TM-0137; headers shortened to 20 lines on review; worker glm-5.3-flash (26 min) |
| 2026-10-08 | C-173 `CSL-0128` | Added *hx_eps_ntu_plate_pipe* (LaboThapPy LTP-014 HexeNTU: eps-NTU with UA from plate/pipe geometry, wall + fouling, Gnielinski) — verified vs the LaboThapPy component (max 1.8e-6) and within the TESPy test tolerances; worker space-bunny (15 min) |
| 2026-10-08 | C-174 `CSL-0129` | Added *parabolic_trough_collector_discretised* (LaboThapPy LTP-020: absorber enthalpy march over discretised cells with the Soponova map) — verified vs the LaboThapPy example; loop unrolled because of CS-BUG-DUPLICATE-INDEX-EXPR (new, P1: index arithmetic T[i+1] in DUPLICATE not evaluated; reproduced and registered by the orchestrator); header trimmed to 20 lines on review; worker space-bunny (23 min) |
| 2026-10-08 | C-142 `CSL-0150` | Added *adiabatic_flame_dissociation* (TM-0231, MCI TP: CH4 / fuel-oil adiabatic flame temperature with and without dissociation) — blocked, no runnable variant (14-species Gibbs equilibrium); new gaps CS-GAP-CHEM-EQUIL (EES built-in chemical-equilibrium procedure) and CS-GAP-NASA (EES NASA species procedure), evidence: the EES 10.589 source; worker glm-5.3-flash (≈ 25 min active, z.ai 5-hour window in between) |
| 2026-10-08 | C-143 `CSL-0151` | Added *engine_derating_iso3046* (TM-0235, MCI TP: engine derating per ISO 3046/1) — native file blocked (CS-GAP-IF-DIRECTIVE, new CS-GAP-ACCENTED-IDENT: accented letters in variable names, frequent in the French ULiège files); verified `_coolsolve` variant (14/14, max 3.9e-6); header trimmed on review; worker glm-5.3-flash (20 min) |
| 2026-10-08 | C-144 `CSL-0152` | Added *turbocharger_combustion_products* (TM-0240, MCI TP4: turbocharger matching with combustion products, SUBPROGRAM flattened per D10, cpbar → CSL-0005) — native file blocked; verified `_coolsolve` variant; new CS-GAP-MOLARMASS-ELEMENT (molarmass of element symbols C, H) and CS-BUG-EXTRACT-DECIMAL-RANGE (ees_extract.py rewrites the range comma of SUM/DUPLICATE as a decimal point); worker glm-5.3-flash (39 min) |
| 2026-10-08 | C-145 `CSL-0153` | Added *orc_whr_refprop_cost* (TM-0268, waste-heat-recovery ORC with scroll expander, REFPROP mixture + cost model) — native file blocked (CS-GAP-REFPROP, CS-GAP-IF5, new CS-GAP-END-PROCEDURE); runnable `_coolsolve` variant built on review (29 EES_REFPROP blocks → CoolProp R245fa, faithful at the stored run MM_fraction = 1), verified vs the EES stored solution (eta_cycle 7.1e-4; max 0.25 explained); worker glm-5.3-flash (44 min) |
| 2026-10-08 | C-147 `CSL-0155` | Added *inverter_air_water_heat_pump* (TM-0274, reversible inverter air-to-water heat pump, L4, ≈ 490 variables; heating branch flattened per D10) — native file blocked (CS-GAP-IF5, new CS-GAP-ENTHALPY-FUSION); `_coolsolve` variant solves 180/181 blocks, the coupled wet/dry block fails (Unknown fluid '' — register §8), no .sol; the EES stored solution is partly self-inconsistent (documented); worker glm-5.3-flash |
| 2026-10-08 | C-148 `CSL-0156` | Added *refrigeration_screw_compressor_r22* (TM-0277, screw compressor reference model in an R22 cycle, full/part load; TM-0276 merged) — native file runs (kPa/kJ → SI by hand, D5; +273 → +273.15 logged); verified vs the EES 6.395 stored solution: Δh agree within 0.24 %, other variables max 1.3e-2 (R22 property backend), absolute h/s carry the reference offset; worker glm-5.3-flash (27 min) |
| 2026-10-08 | C-149 `CSL-0157` | Added *reciprocating_catalogue_r717* (TM-0282, LABORELEC 2002: reciprocating ammonia compressor from catalogue data, RPM and part-load maps) — native file blocked (new CS-GAP-LOOKUP-NONAME: nameless LOOKUP(row, col) on the default table; new CS-BUG-DUPLICATE-VAR-BOUND: DUPLICATE with a variable bound is dropped — reproduced by the orchestrator); verified `_coolsolve` variant; worker glm-5.3-flash (36 min) |
| 2026-10-08 | C-150 `CSL-0158` | Added *gas_pipe_insulated_pressure_drop* (TM-0312: gas pipe pressure drop and heat gain — Colebrook, insulation) — native file blocked; verified `_coolsolve` variant; 5 new register rows with valid-EES evidence (CS-GAP-COLEBROOK, CS-GAP-STRINGPOS, CS-GAP-ARRAY-ARG, CS-BUG-IMPLICIT-PROC, CS-BUG-LOOKUP-COLNAME); a duplicate pi row folded into CS-BUG-PI-FUNCTION by the orchestrator; worker glm-5.3-flash (71 min) |
| 2026-10-08 | C-151 `CSL-0159` | Added *orc_void_fraction_charge* (TM-0314, low-temperature R134a ORC with the void-fraction refrigerant charge of the heat exchangers, L4) — native file blocked (existing CS-BUG-HUMIDAIR-PROPS); verified `_coolsolve` variant (charge M_charge 8.6e-5 vs EES); worker glm-5.3-flash (22 min) |
| 2026-10-08 | C-152 `CSL-0160` | Added *pv_module_single_diode* (TM-0316, PV module single-diode I-V curve, embedded PVModules table hand-decoded from the EES binary; UW F-Chart properties) — native file blocked (existing gaps, evidence added to CS-GAP-END-PROCEDURE); verified `_coolsolve` variant; worker glm-5.3-flash (24 min) |
| 2026-10-08 | C-153 `CSL-0161` | Added *plate_hx_thermal_resistances* (TM-0319, single-phase plate HX resistance model, Martin; brine side through BrineProp) — native file blocked (CS-GAP-IF-DIRECTIVE, CS-BUG-HASH-IDENT, CS-GAP-CALL-EXPR-OUT, CS-GAP-INCLUDE: existing IDs); `_coolsolve` variant for the stored run (fluid$ = 'Water') verified vs the EES stored solution; worker glm-5.3-flash (13 min) |
| 2026-10-08 | C-154 `CSL-0162` | Added *glycol_runaround_recovery_loop* (TM-0321, air-to-air glycol run-around heat-recovery loop, epsilon-NTU coils) — native file blocked (4 existing gap IDs); the variant does not converge: new CS-BUG-NEWTON-CYCLE (long equation cycle with solution values over many orders of magnitude stalls with every solver strategy, 30-link reproducer); verified pointwise (the EES stored point satisfies all 65 block equations), no .sol; worker glm-5.3-flash |
| 2026-10-09 | C-155 `CSL-0163` | Added *cooling_coil_paramid* (TM-0470, cooling-coil parameter identification, model data bank ParamID with a 3335×2 measured-data table; → CSL-0016/CSL-0074 family) — native file blocked (3 existing gaps; evidence added to CS-BUG-EXTRACT-FMT-BYTE); verified `_coolsolve` variant (max 1.05e-2 vs EES); worker glm-5.3-flash (31 min) |
| 2026-10-09 | C-158 `CSL-0166` | Added *boiler_modulating_burner_refsim* (TM-0491, model data bank: boiler with modulating burner, MODULE flattened per D10, cpbar → CSL-0005) — native file blocked; verified `_coolsolve` variant; new CS-BUG-STRING-CALL-OUT (string set only as a CALL output cannot be passed on) and CS-BUG-EXTRACT-TABLE-FP (ees_extract.py decodes a phantom parametric table); evidence appended to 4 rows; variant header trimmed on review; worker glm-5.3-flash (35 min) |
| 2026-10-09 | C-159 `CSL-0167` | Added *reciprocating_polynomial_r22* (TM-0499, model data bank: reciprocating compressor reference in an R22 cycle, polynomial modelling) — native file runs, verified vs the EES stored solution (max 1.8 %, explained); worker glm-5.3-flash (18 min) |
| 2026-10-09 | C-172 `CSL-0127` | Added *hx_constant_effectiveness_discretised* (LaboThapPy LTP-012: pinch-limited discretised constant-effectiveness HX, sCO2 recuperator; gas-cooler case as `_gascooler` variant, L4) — verified vs the LaboThapPy example re-run (deviations explained: the original's 1 % effectiveness steps, bisection tolerance, property backend ~0.02 %); worker glm-5.3-flash (46 min) |
| 2026-10-09 | C-183 `CSL-0138` | Added *hx_moving_boundary_bell* (TESPy TSP-014: Bell 2015 moving-boundary heat exchanger, zone UA with area constraint) — verified vs the Bell 2015 oracle of TESPy (5 cases, re-run in a venv: 7 tests pass); the worker was stopped by the z.ai weekly limit before its final report — result re-run (exact .sol match), inventory row set and merged by the orchestrator; worker glm-5.3-flash |
| 2026-10-09 | C-175 `CSL-0130` | Added *pipe_pressure_drop_correlations* (LaboThapPy LTP-028: 22 FUNCTIONs — 6 friction factors, Friedel / Müller-Steinhagen-Heck / Choi two-phase dP, acceleration and gravity terms) — verified vs the LaboThapPy re-run (0 differ, max 1.0e-12); header trimmed on review; worker space-bunny |
| 2026-10-09 | C-176 `CSL-0131` | Added *void_fraction_correlations* (LaboThapPy LTP-033: 13 void-fraction models) — native file blocked by CS-BUG-IMPLICIT-PROC (evidence appended); verified `_coolsolve` variant vs the LaboThapPy example re-run (130 values, 0 differ, max 2.2e-5); worker space-bunny (29 min) |
| 2026-10-09 | C-177 `CSL-0132` | Added *r1233zd_thermal_conductivity* (LaboThapPy LTP-048: Perkins & Huber R1233zd(E) thermal conductivity, 2 FUNCTIONs) — verified (8/8); note: the CoolSolve build's bundled fluid data now include this conductivity (released CoolProp does not), documented; header trimmed on review; worker space-bunny (25 min) |
| 2026-10-09 | handover | Work paused by the maintainer (opencode free quota exhausted since 11:00; glm-5.3-flash weekly limit until 2026-10-14). Since 2026-10-08: B-11 planned (C-137) and its 16 [hard] cards imported by glm-5.3-flash; B-12 planned (C-138) and 9 cards translated (C-170…C-177, C-183). Orchestrator reproduced and registered CS-BUG-DUPLICATE-INDEX-EXPR, CS-BUG-DUPLICATE-VAR-BOUND, CS-BUG-CONVERT-UNIT; duplicate register rows folded; header-length rule enforced by csl.py check. 148 models, 432 functions, regression 150/150 |
| 2026-10-10 | T-RECHECK `CS-GAP-IF5` | CoolSolve `fix/library-gaps-2` @59b2862 (5-argument `IF`, unit-annotated literal arguments): 11 models listed. `CSL-0073` blocked → **verified** (native file solves, identical to the former variant on all 34 variables, max 2.71e-02 vs EES as before; variant removed, native `.sol` added). `CSL-0155` blocked → **failing**: the native file parses and evaluates every IF but the 151-variable block 106 does not converge, even from a CoolProp-consistent hand-built initial point (residual 1.2e6 → 1e4, then stalls); the stored EES R410A enthalpies/entropies are in EES's reference state (h offset 142 244.6 J/kg), 118 of the 151 variables are not stored; its variant (IF rewrite `IF(A=B,…)` fails by itself with *Unknown fluid*, cause of register §8 C-147) removed. Other 9 models (`CSL-0009`, `0041`, `0074`, `0075`, `0080`, `0081`, `0153`, `0162`, `0166`) stay blocked by their other gaps (the first error no longer comes from IF5); README, `missing_features` and history updated; variants kept. Regression: all targets OK except the 7 baseline failures |
| 2026-10-10 | CoolSolve `fix/library-gaps-2` #1b/#1c | CoolSolve no longer drops unparsable code silently (arguments, indices, CALL outputs, body lines, trailing text: commits `6c36a30`, `8238a94`). Found by the new errors: `CSL-0103` had six `!` comment lines in `FUNCTION dP_Kern` (not an EES comment form) — rewritten as `//` comments, results unchanged (regression OK). Blocked native files now stop on explicit errors of known gaps (CALL-EXPR-OUT, NAME-SYMBOL, ACCENTED-IDENT, GOTO, END-PROCEDURE); `CSL-0153` and `CSL-0074` also need `CS-GAP-CALL-EXPR-OUT` (to add at its re-check) |
| 2026-10-10 | T-RECHECK `CS-GAP-IF-DIRECTIVE`, `CS-BUG-STRING-CASE` | CoolSolve `fix/library-gaps-2` @9423934 (`$IF/$IFNOT/$ELSE/$ENDIF` resolved while parsing; string comparisons case-insensitive): 11 models listed (`CSL-0012`, `0040`, `0075`, `0081`, `0116`, `0119`, `0150`, `0151`, `0161`, `0162`, `0166`); **none freed**, all stay blocked, the native file now stopping on another gap (first error: `CSL-0012` LOOKUPROW, `0119` NDAY, `0151` ACCENTED-IDENT, `0161` HASH-IDENT, `0081` GOTO, `0116` GE-ARROW, `0150` not square (CHEM-EQUIL/NASA), `0162` CALL-EXPR-OUT, `0075` SingularJacobian, HUMIDAIR-PROPS). New narrower gap `CS-GAP-IF-NO-CONSTANT` (string with no compile-time constant: Diagram-window strings of `CSL-0040`, `regime$` produced by a CALL in `CSL-0166`) added to those two models. Checks in scratch copies: `CSL-0075` with the two humid-air property rewrites solves identical to its variant (case-insensitive match proved), `CSL-0151` with ASCII names and `CSL-0161` with `Nu_f` solve identical to their variants, `CSL-0119` with `nDay_` replaced likewise, `CSL-0040` resolved `$IF` agrees with the hand-resolved count (363/392 + 9 strings). `CS-GAP-CALL-EXPR-OUT` added to `CSL-0074` and `CSL-0153` (found by CoolSolve commit `6c36a30`). No variant removed (the `$IF` part of the workaround of `CSL-0012`, `0151`, `0161`, `0162` is no longer needed, noted in their README; `CSL-0166` still needs its by-hand branch choice, `CSL-0119` and `CSL-0075` keep their other changes). Regression: all targets OK except the baseline failures (`CSL-0153:coolsolve` among the touched ones); `build_index.py` 0 errors |
| 2026-10-10 | T-RECHECK `CS-BUG-INTEGRAL-FACTOR`, `CS-GAP-INTEGRAL-LIMITS`, `CS-BUG-INTEGRAL-MAXSTEPS`, `CS-BUG-INTEGRAL-TABLE-SEP`, `CS-BUG-INTEGRAL-TABLE-CASE` | CoolSolve `fix/library-gaps-2` @4cd0ca5 (a factor in front of `INTEGRAL`, symbolic limits and step, step count honoured and no silent truncation, `$IntegralTable` separators and case): 6 models listed. `CSL-0009`, `CSL-0010`, `CSL-0047` blocked → **verified**: the native files solve and equal the former variants on all common variables (12 digits; `CSL-0009` 18 000 steps in 1 min 31 s without its `coolsolve.conf`, scalars and 18 001-row trajectory equal; `CSL-0010` 525 steps, `CS-GAP-OPTIM` kept in `missing_features` for information, workflow §6), and agree with their EES references as the variants did (`CSL-0047` 9.0e-08, `CSL-0010` 4.5e-06 — the 4.2e-06 quoted at import was the second largest, `CSL-0009` 6.1e-05 re-decoded from the EES plot objects: EES uses a trapezoidal rule, CoolSolve RK4 gives the exact integral); the three `_coolsolve` variants, their `.sol` and the `coolsolve.conf` of `CSL-0009` removed, native `.sol` added. `CSL-0041` stays blocked by `CS-BUG-WATER-NEAR-FREEZING` alone (the native file marches over the 6000 steps, then the final verification fails on `INTENERGY` at 273.14 K; with the three Water calls replaced by constants in a scratch copy it agrees with the variant); variant kept. `CSL-0059` stays blocked by `CS-GAP-INTEGRAL-MULTIVAR` and the new `CS-GAP-INTEGRAL-DECREASING` (`w_12_bis` integrates from `v[1]` to `v[2] < v[1]`); variant kept. `CSL-0081` stays blocked by `CS-GAP-GOTO` and `CS-GAP-INTEGRALVALUE` (the three `INTEGRAL` items no longer trigger on the same forms in a scratch model). Catch-up: native-file header comments that still cited `CS-GAP-IF5` / `CS-GAP-IF-DIRECTIVE` as blocking updated in 10 models (comments only). Counts: verified 102, blocked 38 (32 with a verified variant). Regression of the 16 touched models (12 targets: 3 main files, 9 variants): all OK except `CSL-0153:coolsolve` (baseline failure); `build_index.py` 0 errors |
| 2026-10-10 | T-RECHECK `CS-GAP-LOOKUP-PROC`, `CS-GAP-INTEGRAL-LOOKUP`, `CS-BUG-LOOKUP-COL-ARG` | CoolSolve `fix/library-gaps-2` @d5d6b37 (lookup functions inside FUNCTION/PROCEDURE bodies and `INTEGRAL` models, string expression as the column argument; `CS-BUG-LOOKUP-COLNAME` part b fixed, `CS-GAP-INTEGRAL-BASE-CALL` registered): 8 models listed. `CSL-0042` blocked → **verified**: the native file (INTERPOLATE inside the INTEGRAL model) solves in 8 s, equals the former variant on all 56 variables (max 5.1e-12) and the 13 columns of the 1001-row trajectory, and agrees with an independent RK4 (h = 15 s) to 9.8e-5 relative on `T_in` (0.0028 K) — no EES reference exists, so the status rests on that independent integration as for other verified models without EES file; variant (`.eescode`, `.sol`, 2 CSV) removed, native `.sol` added. `CSL-0123` blocked → **runs** (not verified): the native file now equals its variant on all 13 variables (`M_dot` 5.397e-4 kg/s, was 1.42) and gives the same `compare_solution.py` table against the EES stored solution (property states within tolerances, catalogue outputs 3-4x off because the stored run used a lost table version, as `CSL-0112`/`CSL-0114`/`CSL-0067`); variant and its 5 table copies removed, native `.sol` replaced. `CSL-0072`, `0078`, `0079`, `0116`, `0158`, `0160` stay blocked (the first error is still the parse error of their other gaps: ELSEIF-CHAIN, UPPERCASE, STRING-ARRAY, CALL-EXPR-OUT, GE-ARROW, REPEAT-UNTIL-BARE, NAME-PIPE, ACCENTED-IDENT, ARRAY-ARG, END-PROCEDURE), variants kept, `CS-GAP-LOOKUP-PROC` removed from their `missing_features`; scratch copies of `CSL-0079`, `0072`, `0078` with the other gaps worked around reproduce the variant brine properties (4.8e-10, 2.1e-10 on 35 variables, 1.1e-10). Findings: (1) `CSL-0078` is not square (164 equations / 161 unknowns) because the import assigns `P_ev`, `P_cd` and `M_dot_r` — unknowns in the EES original (never assigned in the equations window, guess different from value) — which makes the evaporator, condenser and swept-volume relations redundant; commented out, the scratch copy is square (161/161) but its 76-variable block does not converge (not changed); (2) `CSL-0158`: the shipped native `pipedata` CSV has headers without the commas/inch marks of the EES column names, so `pipe$='ø88.9 Steel, Seamless'` would not be found; a quoted header with a comma now resolves in the frozen binary (and in the v0.3.0 baseline), so `CS-BUG-LOOKUP-COLNAME` part (a) did not reproduce (register entry possibly stale; the ID stays listed); (3) `lookup(…) = …` writes inside a procedure are silently dropped (`CS-BUG-LOOKUP-WRITE`, `CSL-0116`'s `hx_evv`). Other models that cite `CS-GAP-LOOKUP-PROC` as the reason of a design choice without listing it (`CSL-0162` flattening of `BRINEPROP`, the `ht` function libraries that skip table functions) are left unchanged. Counts: verified 103, runs 8, blocked 36 (30 with a variant). Regression of the 8 touched models: all OK except `CSL-0158:coolsolve` (baseline failure); `build_index.py` 0 errors |
| 2026-10-10 | T-RECHECK `CS-GAP-CALL-EXPR-OUT`, `CS-BUG-STRING-CALL-OUT` | CoolSolve `fix/library-gaps-2` @57b22d3 (an expression as `CALL` output, e.g. `:c_p_pump/1000`, becomes an auxiliary variable `__out<k>_<procedure>_L<line>` plus an equation; a string produced by a `CALL` can be passed to another `CALL`): 8 models listed (`CSL-0072`, `0074`, `0078`, `0153`, `0161`, `0162`, `0163` for the first ID, `CSL-0166` for the second); **none freed**, all stay blocked, both IDs removed from their `missing_features`, variants kept, no status change. First error of the native files now: `CSL-0072` and `0078` the `ELSE IF` chains of `BRINEPROP` (ELSEIF-CHAIN, UPPERCASE, STRING-ARRAY), `CSL-0074` and `0163` the `K|star` names (NAME-PIPE; then INCLUDE, and IFSTR for `0074`), `CSL-0153` `End procedure` (END-PROCEDURE), then `EES_REFPROP` (REFPROP), `CSL-0161` `Nu#_f` (HASH-IDENT), `CSL-0162` **parses completely** (146 equations, square) and stops at *Unknown procedure: BRINEPROP* (INCLUDE), then the 61-variable block (NEWTON-CYCLE), `CSL-0166` the four `$if regime$` (IF-NO-CONSTANT). Scratch-copy evidence (frozen binary): `CSL-0072` with the other gaps worked around and the native `:c_p_pump/1000` solves (`c_p_pump` = 3852.099956, EES 3852.099981) and agrees with its variant on 34 variables to 2.1e-10; `CSL-0074`/`0163` with `K|star` renamed are square (80 / 85 equations) and stop at the unknown `BRINEPROP`; `CSL-0153` with `End procedure` written `End` is square (447 equations, was 293/331 while the expression outputs were dropped) and stops at `EES_REFPROP`; `CSL-0161` Water branch solves with `Nu_f` renamed, its EG branch parses the expression outputs but is not square (the second `BRINEPROP2` call writes `k_w`, the plate-conductivity input, as in the original) and `BRINEPROP2` is unknown; `CSL-0162` with `BRINEPROP` supplied: the 61-variable block gives *SingularJacobian* (NEWTON-CYCLE, as its variant); `CSL-0078` native `:cp_glw/1000` accepted, the 76-variable block still does not converge; `CSL-0166` with the four `$if` resolved by hand to `ON\OFF` the native file, `CALL WRITERESULTS` included, solves (132 equations, `regime$ = 'ON\OFF'`, `Write_Results$ = 'OK'`) and agrees with the variant `.sol` on 128 variables to 1.2e-11. Variant workarounds no longer forced (noted in the variant headers and READMEs, code unchanged): `c_p_pump_kJ` split of `CSL-0072`, `cp_glw = Funkt_cp` of `CSL-0078`, the unit factors absorbed in the stored brine values of `CSL-0163` (their replacement stays forced by INCLUDE), the expression-output equations of `CSL-0162`, the removal of `CALL WRITERESULTS` and the IF5 rewrite of `CSL-0166` (its by-hand `$if` choice stays forced). Three new open register rows found by the fix (no library model listed): `CS-GAP-CALL-OUT-OMITTED`, `CS-BUG-STRING-ALIAS`, `CS-BUG-DUPLICATE-CALL-BLOCK`. Counts: verified 103, runs 8, blocked 36 (30 with a variant); register recounted from `fix/library-gaps-2` @cddb730: 93 open (56 gaps, 35 bugs, 2 doc issues; the earlier 94 counted one bug too many), 28 closed (11 gaps, 16 bugs, 1 doc issue). Regression of the 8 touched models: all OK except `CSL-0153:coolsolve` (baseline failure); `build_index.py` 0 errors |
| 2026-10-10 | T-RECHECK `CS-GAP-NAME-SYMBOL`, `CS-GAP-NAME-PIPE`, `CS-GAP-ACCENTED-IDENT`, `CS-BUG-HASH-IDENT` | CoolSolve `fix/library-gaps-2` @6f10211 + the uncommitted identifier-character fix (`%`, `|`, Latin-1 letters, `°`, `#` in names): 10 models listed. `CSL-0151` and `CSL-0161` blocked → **verified**: the native files solve and equal the former variants (22 variables identical; 37 variables, max 8.4e-13), same agreement with the EES stored solution as before (max 3.5e-5 on `p_w_s_x`; 2.03e-2 on `Pr_f`, EES water conductivity); variants removed, native `.sol` added. `CSL-0111` (verified): original `Nu#_f` restored in `martin`, `.sol` unchanged (39 variables identical). The other 7 stay **blocked**, the IDs removed from `missing_features`, variants kept (their `Kstar`, `C_pc`/`H_pc`, `Q_dot_2_pc` and ASCII renamings are no longer forced): `CSL-0040` → `CS-GAP-IF-NO-CONSTANT` (with the nine strings set: 372 equations, 401 unknowns), `CSL-0074`/`0163` square (80 / 85 equations), stop at *Unknown procedure: BRINEPROP* (`CS-GAP-INCLUDE`; `0074` also `IF$`), `CSL-0080` *Unknown fluid: 'C4H10'* (then `COILWET`, `CS-BUG-COMMON-PROC`), `CSL-0116` `=>` line 541 (`CS-GAP-GE-ARROW`), `CSL-0150` 65 equations / 68 unknowns (76 / 80 with the `'Oil'` branch), `CSL-0152` 219 / 240, `CSL-0158` `SP[1..5]` (`CS-GAP-ARRAY-ARG`). To do (maintainer): the native `CSL-0150` file renamed `T_réf` → `T_ref` at import and could get its name back. Counts: verified 105, runs 8, blocked 34 (28 with a variant); register recounted: 89 open (53 gaps, 34 bugs, 2 doc issues), 32 closed (14 gaps, 17 bugs, 1 doc issue). Regression 151 targets (113 main files + 38 variants), only the 7 known baseline failures; `build_index.py` 0 errors |
| 2026-10-10 | Index and dashboard | `tools/build_index.py` now writes `library.json` (lists instead of `;`-joined strings, + the CoolSolve gap descriptions read from the CoolSolve register) and the self-contained dashboard `library.html` (template `tools/library_dashboard.html`: sortable/filterable models, functions and gaps, details and README links); `library.csv`, `functions.csv` and `CATALOG.md` removed (redundant) |
| 2026-10-10 | T-RECHECK `CS-BUG-COMMON-PROC` (decision D13) | CoolSolve `fix/library-gaps-2` @20b59a6 + the uncommitted `$COMMON` error (a `$COMMON` line in a FUNCTION/PROCEDURE body is rejected with an error naming the variables, the routine and the rewrite; the three models pass the shared variables as input arguments): 3 models listed. `CSL-0124` blocked → **verified**: the native file solves (6 iterations) and equals the former variant on all 36 common variables (max 3e-13); agreement with the EES stored solution as before (29 of 34 variables; `alpha_tp_cd`, `DELTAp_tp`, `h_tp_ev` carry the two errors of the original, `h` 0.5 %, `DELTAp_ev` 1.9 %); variant removed, native `.sol` added, README values refreshed to the pinned CoolProp. `CSL-0153` (5 procedures) and `CSL-0080` (`COILWET`): `$COMMON` replaced by arguments, **still blocked** (first errors: `End procedure`, `Unknown fluid 'C4H10'`), variants kept with their `.sol` unchanged; `CSL-0153` README results refreshed to the pinned `.sol` (`A_cd` 8.89 m², `SIC` 3 288 €/kW). Open: `CSL-0153` next error after `End procedure`: *String variable not found: fluidev$* (dead block of `hx_cd`, not registered); `CSL-0080` the body of `COILWET` uses a local before assigning it and is not iterated (scratch run: `Q_dot_coil_wet` 1.1 W instead of 12 176 W; register §8). Library docs: workflow decision D13 |
| 2026-10-10 | Decision D12 extended to `CALL NASA`, `CSL-0150` | CoolSolve `fix/library-gaps-2` (`CS-GAP-NASA` is not a gap, guard tests `[library-gaps][nasa]`): `CSL-0150` rewritten, every `CALL NASA(Prod$[i],T:…,H,…)` of both `$IF DISSOCIATION$` branches replaced by `H_ref[i]`/`H[i] = MolarMass(Prod$[i])*enthalpy(Prod$[i],T=…)` [J/kmol] at the °C temperatures (the `×1000` and `T_ref_K` removed). `missing_features`: `CS-GAP-NASA` → `CS-GAP-FLUIDS-NASA-SPECIES` (OH, H, O, N, NO, NO2: no CoolSolve or CoolProp fluid), plus `CS-GAP-STRING-ARRAY` (found: a string-array element `Prod$[i]` is not accepted as a fluid name, `Prod$[1]='N2'` is stored as the number 0); still **blocked**, no variant. Scratch copy, CH4, `DISSOCIATION$ = 'NO'` (string array and indexed sum written out there only): `T_adiab` 1788.2 °C against 1788.5 °C of an independent JANAF hand balance. Library docs: workflow decision D12, roadmap D12 row |
| 2026-10-10 | Decision D14: string arrays, `CSL-0150`, `CSL-0079`, `CSL-0072`, `CSL-0078` | CoolSolve `fix/library-gaps-2` @f319f0c + the uncommitted string-array error and `LOOKUP$` (an element of a string variable is an error with the line number; `LOOKUP$('table', row, col)` returns the text of a cell; a string expression is accepted as the fluid of a property call; frozen binary; regression of the 151 targets unchanged, 0 failure before the library edits): `CSL-0150` `Prod$[i]` (both `$IF DISSOCIATION$` branches) replaced by the lookup tables `adiabatic_flame_dissociation-Species14.csv` (14 equilibrium species, order of `x[i]`) and `-Species4.csv` (CO2, H2O, O2, N2) and `LOOKUP$(…, i, 1)` in the `DUPLICATE` loops; the BrineProp family (`CSL-0079`, `CSL-0072`, `CSL-0078` native files) `UO$=U$[Pro]` replaced by the table `<name>-Units.csv` (5 unit labels in the order of `Freeze` … `DynVisc`) and `UO$=LOOKUP$('Units',Pro,1)`; `CS-GAP-STRING-ARRAY` removed from the four `missing_features`, README, headers and `history` updated (the three `_coolsolve` variants never carried the array: headers say so, code and `.sol` unchanged). **All four stay blocked** (`CSL-0150`: as shipped 50 equations / 53 unknowns instead of 64 / 67, CHEM-EQUIL, NASA-SPECIES, SUM-INDEXED; the BrineProp natives: first error the `ELSE IF` chains, `CS-GAP-ELSEIF-CHAIN`, `CS-GAP-UPPERCASE`; no string-array error in any of them). Scratch-copy evidence: `CSL-0150` CH4, `DISSOCIATION$ = 'NO'` (indexed sum written out, `DUPLICATE` bound `Nprod` replaced by 4 because of the silent `CS-BUG-DUPLICATE-VAR-BOUND`, species from `Species4` with `LOOKUP$`): `T_adiab` 1788.16 °C, `H_react` −78 601 kJ/kmol, unchanged; `CSL-0079` native with the ladders and `Uppercase$` worked around (`UO$` read from `Units`) reproduces its variant on the 18 common variables to 4.8e-10. Counts unchanged (status), register open 99 / closed 35. Library docs: workflow decision D14, roadmap D14 row |
| 2026-10-11 | T-RECHECK `CS-GAP-CALL-WARNING` | CoolSolve `fix/library-gaps-2` @47bb416 + the uncommitted `CALL WARNING` build (`CALL WARNING('message xxxE4', value)` in functions and procedures: a warning diagnostic `W001` with the line of the call, reported once per distinct text from one more evaluation of each converged block at its solution, not per Newton iterate; the value placeholder is shared with `CALL ERROR`; `$Warnings` is ignored; `CALL NOTE` is not EES): `CSL-0118` blocked → **verified**: the native file solves (38 iterations, shipped `coolsolve.conf` and `.initials`) and its 71 variables equal those of the former `_coolsolve` variant (removed; `.sol` baseline of the native file added); the run reports the `FF` = 0.1 range warning and a spurious `D_in_ex_noz` = 0.02 boundary warning (a CoolSolve round-off of the explicit solve, 0.02 + 1.7e-17, noted in the README; not registered). `CSL-0122`: the ID is removed from `missing_features` (still `CS-GAP-SUM-INDEXED`), README and comments updated, code unchanged; `CSL-0075` and `CSL-0117`: README (and the comments of the `CSL-0075` variant) no longer cite the gap as open, `CSL-0075` stays blocked by `CS-GAP-ISIDEALGAS` and `CS-BUG-HUMIDAIR-PROPS`. Regression 151 targets (115 main files + 36 variants), 0 failure; counts verified/runs/blocked/failing 107 / 8 / 32 / 1, register open 96 / closed 37 |
| 2026-10-12 | T-RECHECK `CS-GAP-NDAY` | CoolSolve `fix/library-gaps-3` @36cdbcf (built-in `nDay_`): `CSL-0119` native file verified (t = 24 identical to the former variant, which agreed with EES to 1.6e-6); variant deleted, native `.sol` written (t = 0). |
| 2026-10-12 | Body check (`CS-BUG-IMPLICIT-PROC`, `CS-BUG-LOCAL-UNASSIGNED`, `CS-GAP-STRING-LOCAL-UNSET`) | CoolSolve `fix/library-gaps-3` @3130543 rejects implicit statements, reads of unset locals and unassigned outputs in FUNCTION/PROCEDURE bodies; library regression 151 targets, 1 failure (`CSL-0024`, a real error). Corrected: `CSL-0024` (`PROCEDURE weibe` takes `a_weibe`, `n_weibe` as inputs, solution identical 75/75), `CSL-0153` native (dead `fluidev$` block of `hx_cd` removed; still blocked by `CS-GAP-END-PROCEDURE`). |
| 2026-10-13 | C-178 `CSL-0133` | heat_pump_propane_pinch (cycles/refrigeration_heat_pumps): propane pinch HP translated from LaboThapPy, verified vs a re-run of fpi_HeatPump_example.py (54 vars, max rel. diff 3e-5, pinch exact); bunny |
| 2026-10-13 | C-179 `CSL-0134` | orc_preheated_recuperated_cyclopentane (organic_rankine): LaboThapPy Zorlu ORC (pinch evaporator/condenser, recuperator + preheater), verified vs fpi_orc_example.py re-run; bunny |
| 2026-10-13 | C-180 `CSL-0135` | turbine_stodola_offdesign (expanders_turbines): Stodola cone law + efficiency characteristic from TESPy, verified vs doctest re-run (3.7e-5); bunny |
| 2026-10-13 | C-181 `CSL-0136` | polynomial_compressor_en12900 (compressors): EN12900 10-coefficient polynomial compressor from TESPy, verified vs TESPy (max 8.7e-9); bunny |
| 2026-10-13 | C-182 `CSL-0137` | hx_lmtd_ua (heat_exchangers): TESPy UA/smoothed-LMTD HX with ttd/pinch specs + Condenser variant, verified vs doctests; bunny |
| 2026-10-13 | C-184 `CSL-0139` | combustion_chamber (combustion): TESPy fuel/air stoichiometry, lambda, flue-gas species, LHV energy balance, verified vs TESPy re-run; bunny |
| 2026-10-14 | C-185 `CSL-0140` | rankine_cycle_part_load (steam_power): TESPy Rankine with cooling water, generator/motor and Stodola part load, verified vs TESPy re-run (2.9e-12); bunny |
| 2026-10-14 | C-186 `CSL-0141` | gas_turbine_open_cycle (gas_turbines): TESPy open Brayton with combustion chamber and generator, verified vs TESPy re-run (max 2.1e-3); bunny |
| 2026-10-14 | C-189 `CSL-0144` | sco2_recompression_brayton (gas_turbines): TESPy sCO2 recompression cycle, verified vs TESPy run (0 differ) and Penkuhn & Tsatsaronis 2018 table; glm |
| 2026-10-14 | C-187 `CSL-0142` | district_heating_loop (district_heating): TESPy DH loop with consumer, feed pump and pipes, verified vs TESPy re-run (3.7e-3) + energy balance; bunny |
| 2026-10-14 | C-192 `CSL-0147` | segs_solar_power_plant (steam_power): TESPy SEGS 7-stage plant, verified vs TESPy re-run and Ebsilon net power (+4.2e-4); glm |
| 2026-10-15 | C-188 `CSL-0143` | rankine_cycle_two_extractions (steam_power): TESPy HP/MP/LP plant with two closed FWHs, verified vs TESPy re-run (<=1.3e-9; cooling water 2e-3 explained); glm |
| 2026-10-15 | C-190 `CSL-0145` | refrigeration_co2_transcritical_booster (refrigeration_heat_pumps): TESPy CO2 booster cycle, verified vs TESPy notebook re-run (<=6e-11); glm |
| 2026-10-15 | C-191 `CSL-0146` | cgam_cogeneration (cogeneration): TESPy CGAM benchmark, verified vs TESPy re-run and Ebsilon table (max 4.7e-3); glm (merged by the orchestrator after the glm 5-h limit; inventory row set by hand) |
| 2026-10-15 | C-193 B-12 review | B-12 closed (2026-10-15): 16 models CSL-0125…0147 all present, build_index 0 errors, inventory cross-check clean (every model has an added/merged row), test_models 166 targets 0 failure; open: none of B-12 (C-178…C-192 done). Lessons: free-model server restart after opencode upgrade; Haiku fabricated verification text -> evidence-checked pipeline (D15) |
| 2026-10-15 | C-140 `CSL-0148` | scroll_volume_ratio_cycle_r134a (refrigeration_heat_pumps): scroll built-in volume ratio cycle R134a, EES stored solution (3/5 own vars + 17/30 in the duplicate copy, <1e-3); bunny |
| 2026-10-15 | C-146 `CSL-0154` | investment_npv_payback (economics): NPV/payback of energy-saving investments; native file blocked by CS-BUG-DUPLICATE-INDEX-EXPR (still reproduced with CoolSolve @3a5d5ce), runnable variant verified vs EES stored solution (176/176); bunny |
| 2026-10-15 | C-156 `CSL-0164` | Added *heating_coil_refsim* (TM-0474, model bank: hot-water heating coil, epsilon-NTU) — native file blocked by CS-BUG-HUMIDAIR-PROPS (Density(AirH2O) = 1E4); verified `_coolsolve` variant (43 common variables, max 4.11e-03 on the humidity ratio, CoolProp vs EES); Diagram-window inputs restored from the stored solution (nominal water flow 4 m³/h, the equation-window string says 3.7) |
| 2026-10-15 | C-157 `CSL-0165` | Added *centrifugal_fan_paramid* (TM-0485, model bank: four-point identification of a centrifugal fan, companion of CSL-0071) — verified against the EES stored solution (113 common, max 4.84e-02 on DELTAP_stat3, a 2.4 Pa remainder after a 3.16e-04 humid-air volume difference). The original `$Export` lines are omitted: CoolSolve will not implement `$Export` (CS-GAP-EXPORT, not planned, not a blocker) |
| 2026-10-15 | C-194 `CSL-0168` | Added *radiator_refsim* (TM-0262, model bank: hot-water radiator, epsilon-NTU) — verified against the EES stored solution (14 common, max 2.25e-10); Diagram-window inputs restored from the stored solution |
| 2026-10-15 | C-195 `CSL-0169` | Added *r134a_compressor_minimum_power* (TM-0344, Cengel 7-41) — verified; power 9705.33 W vs stored 9705.28 W (5.34e-06). The four variables above rtol 0.001 are absolute h and s (R134a reference state; entropy offset 4.58e-01). Diagram state arrays added |
| 2026-10-15 | C-197 `CSL-0171` | Added *r134a_condenser_heat_rejection* (TM-0339, Cengel 6-54) — verified; heat rejection 3163.02 W vs 3163.52 W and COP 2.63585 vs 2.63626 (both 1.56e-04). The two variables above rtol 0.001 are absolute enthalpies (R134a reference state, max 6.08e-01). Decimal comma converted. CoolSolve 0.3.0@b3c0d78 |
| 2026-10-15 | C-196 `CSL-0170` | Added *return_duct_simplified* (TM-0483, model bank) — verified against the EES stored solution (25 common, max 1.69e-10). Diagram-window inputs restored. Names containing `\` kept. The stored negative leakage needs the shipped initials; default guesses find the other root of `abs` |
| 2026-10-15 | C-198 `CSL-0172` | Added *rigid_tank_two_compartments_water* (TM-0427, MECA0002 R4 exercise 7) — verified with compare_solution.py --ees-units (kPa/kJ converted). DELTAS 491.644 J/K vs 491.640 J/K. The one variable above rtol is x1 (EES −100, CoolSolve 0, CS-GAP-QUALITY-DOME); it feeds no equation |
| 2026-10-15 | C-199 `CSL-0173` | Added *r134a_condenser_water_circuit* (TM-0410, MECA0002 R3 exercise 11) — verified with --ees-units. Heat rates and water flow match. The 9.99e-01 maximum is cp_eau: the stored unit string KJ/(kg-C) was not scaled by the comparator (model value 4184 J/(kg·K)). Enthalpies share a +148166 J/kg R134a offset. T_sat differs by 0.020 °C |
| 2026-10-15 | C-201 `CSL-0175` | Added *cooling_ceiling_simplified* (TM-0261, model bank) — verified against the EES stored solution (21 common, max 2.67e-10). Linked with CSL-0168. coolsolve_version corrected to the built commit 0.3.0@b3c0d78 |
| 2026-10-15 | C-200 `CSL-0174` | Added *steam_turbine_isentropic_efficiency* (TM-0340, Cengel 7-104) — verified; 15 common, 0 above rtol 0.001, max 3.36e-04 on s_1. Power 3054187 W vs 3053365 W (2.69e-04). CoolSolve 0.3.0@96e4c95 |
| 2026-10-15 | C-203 `CSL-0177` | Added *turbocompressor_similarity_laws* (TM-0059, MSTh) — verified; 13 common, 0 above rtol 0.001, max 6.02e-04 on cste_1 from the Air specific volume. Linked with CSL-0069 and CSL-0023. Author left TBD (ULiège MSTh) |
| 2026-10-15 | C-202 `CSL-0176` | Added *piston_cylinder_water_constant_pressure* (TM-0333, Cengel 3-55) — verified; 12 common, 0 above rtol 0.001, max 2.20e-04 on T_init (170.406 °C vs 170.444 °C). The source file does not evaluate the boundary work |
| 2026-10-15 | C-205 `CSL-0179` | Added *cooling_tower_counterflow_outlet* (TM-0093, MSTh) — verified; 24 common, 0 above rtol 0.001, max 6.52e-04 on c_p_f. Outlet water 25.555 °C, heat rate 1.977 MW. Linked with CSL-0030 and CSL-0076. Needs the shipped initials (singular Jacobian without them) |
| 2026-10-15 | C-204 `CSL-0178` | Added *intake_valve_sizing* (TM-0241, MCI TP5) — verified; 15 common, 0 above rtol 0.001, max 9.78e-04 on gamma (Air cp/cv). Bore 0.09624 m. Temperature-only SOUNDSPEED rewritten as SOUNDSPEED(Air, T, P=101325). Author TBD (ULiège MCI) |
| 2026-10-15 | C-206 `CSL-0180` | Added *aircraft_engine_diffuser* (TM-0409, MECA0002 R3 exercise 10) — verified with --ees-units. Exit velocity 0 m/s, T_out 29.932 °C, mass flow 78.772 kg/s. The two variables above rtol are h_in and h_out (constant +126061 J/kg, Air_ha reference). Equation window T_in is 10 °C; the statement text says 108 °C |
| 2026-10-15 | C-207 `CSL-0181` | Added *centrifugal_air_compressor_power* (TM-0364, THD example 5.14) — verified with --ees-units. Power 2.813 MW vs 2.810 MW (9.58e-04). The two variables above rtol are h_in and h_out (Air reference, about +126 kJ/kg). Kinetic energy no longer divided by 1000. Author TBD (ULiège THD) |
| 2026-10-15 | C-208 `CSL-0182` | Added *geothermal_steam_turbine* (TM-0418, MECA0002 R3 exercise 8) — verified with --ees-units; 17 common, 0 above rtol 0.001, max 4.74e-05 on the steam flow (2.54194 kg/s vs 2.54182 kg/s). Power is the given 1000 kW |
| 2026-10-15 | C-209 `CSL-0183` | Added *pump_polynomial_identification* (TM-0301, Laborelec) — verified with --ees-units. Three variables differ by 1.33e-03 (head and power coefficients): the stored values use density 999.541 kg/m³ while stored rho is 998.233 kg/m³. Linked with CSL-0125. Author TBD (Laborelec toolkit) |
| 2026-10-15 | C-210 `CSL-0184` | Added *heat_pump_house_carnot* (TM-0426, MECA0002 R4 exercise 6) — verified with --ees-units. Winter COP 14.6575, heat 13333 W and power 909.7 W match. The five summer stored values are unsolved EES guesses; the equation window gives an outdoor limit of 45.170 °C, COP 14.782 and 13447 W. Author S. Quoilin |
| 2026-10-15 | C-211 `CSL-0185` | Added *diesel_injection_sizing* (TM-0244, MCI TP5 exercise 4) — verified, already SI. 15 common variables, 0 above rtol 0.001, max 3.24e-04 on air density (CoolProp vs EES). Linked with CSL-0178. Author TBD (ULiège MCI) |
| 2026-10-15 | C-212 `CSL-0186` | Added *carnot_engine_refrigerator* (TM-0425, MECA0002 R4 exercise 5) — verified with --ees-units. 10 common variables, 0 above rtol 0.001, max 4.90e-11 on the efficiency (0.359294). COP 4.0525 and heat ratio 0.686795 match. Four stored heats and powers are the guess 1 and have no equation. Linked with CSL-0184. Author S. Quoilin |
| 2026-10-15 | C-213 `CSL-0187` | Added *fan_polynomial_identification* (TM-0306, Laborelec) — verified with --ees-units. 13 common variables, 0 above rtol 0.001, max 2.46e-10 on the power coefficient. Pressure rise 1800 Pa, shaft power 7200 W. The stored motor power is the EES infinity marker; the model uses 7200/0.93 W. Linked with CSL-0183. Author TBD (Laborelec toolkit) |
| 2026-10-15 | C-214 `CSL-0188` | Added *fuel_co2_per_km* (TM-0250, MCI TP7 exercise 3) — native file blocked by CS-GAP-MOLARMASS-ELEMENT (`MolarMass(C)` and `MolarMass(H)`). The variant uses 12.0107 and 1.00794 kg/kmol and matches the stored solution: 6 common variables, 0 above rtol 0.001, max 4.54e-06 on the CO2 molar mass. At 5 L/100 km, CO2 is 131.770 g/km. Linked with CSL-0185. Author TBD (ULiège MCI) |
| 2026-10-15 | C-215 `CSL-0189` | Added *r134a_turbine_power* (TM-0423, MECA0002 R4 exercise 3) — verified with --ees-units. 24 common variables, 8 above rtol, max 4.65e-01 on s_in_cp: the R134a enthalpy and entropy reference (about +148170 J/kg and +795.7 J/kg·K). Power is −5000 W on both sides; mass flow 0.231233 kg/s against 0.231286 kg/s. Linked with CSL-0174. Author S. Quoilin |
| 2026-10-15 | C-216 `CSL-0190` | Added *steam_nozzle_exit* (TM-0411, MECA0002 R3 exercise 1) — verified with --ees-units. 21 common variables, 0 above rtol 0.001, max 4.01e-10 on the inlet velocity (42.759 m/s). Exit temperature 349.710 °C. The exit velocity 274 m/s is an input. Water enthalpies have no reference offset. Author S. Quoilin |
| 2026-10-15 | C-218 `CSL-0192` | Added *otto_cycle_cengel* (TM-0354, Cengel 9-37) — verified, already SI. 23 common variables, 11 above rtol, max 6.58e-03 on the specific work: CoolProp cp of Air at 35 °C is 1006.70 J/kg·K against EES 1005.13. Efficiency 0.59487 against 0.59337. No enthalpy is computed. Needs the shipped initials. Linked with CSL-0049. Author S. Quoilin |
| 2026-10-15 | C-217 `CSL-0191` | Added *steam_reheat_power_plant* (TM-0348, Cengel 10-34) — verified, already SI. 37 common variables, 1 above rtol: T_6 is 88.084 °C against 87.973 °C (1.26e-03), from the steam properties. Net power 80 MW, efficiency 0.3405, steam flow 62.65 kg/s. Author TBD (KU Leuven thermo) |
| 2026-10-15 | C-220 `CSL-0194` | Added *humid_air_steam_injection* (TM-0353, Cengel 14-75) — verified, already SI. 21 common variables, 10 above rtol, max 6.07e-03 on inlet density and dry-air flow (CoolProp versus EES humid air). Inlet humidity ratio 0.005345 against 0.005323 kg/kg. The heater outlet is 19.531 °C against 19.537 °C. density(AirH2O) is 1.236 kg/m³, so the old silent 1E4 return does not apply. Author S. Quoilin |
| 2026-10-15 | C-219 `CSL-0193` | Added *mixing_chamber_exergy* (TM-0391, MECA0002 R10 exercise 4) — verified with --ees-units. Steam flow 0.174113 kg/s and exergy destruction 81.328 kW match. The printed maximum 9.99e-01 is h_0 stored as lowercase kj, which the comparator does not scale; water enthalpies agree after ×1000. Air_ha enthalpy is +126061 J/kg and cancels in the balance. Author S. Quoilin |
| 2026-10-15 | C-221 `CSL-0195` | Added *power_plant_cooling_river* (TM-0421, MECA0002 R4 exercise 1) — verified with --ees-units. 18 common variables, 0 above rtol 0.001, max 1.64e-05 on the saturation temperature (45.806 °C). Net power 1 GW, condenser heat 2.265 GW, river flow 80 m³/s, temperature rise 6.767 K. The cold-source temperature is set equal to T_F2, which the file marks as identical and does not assign. Author S. Quoilin |
| 2026-10-15 | C-222 `CSL-0196` | Added *reference_pipe* (TM-0318, Lebrun JL080103) — verified, already SI. 54 common variables, 4 above rtol, max 1.54e-03 on the water specific heat (4202.42 against 4195.96 J/kg·K). Pressure drop 23440 Pa, heat gain 474.3 W and outlet temperature 6.118 °C stay within tolerance. Author Jean Lebrun |
| 2026-10-15 | C-224 `CSL-0198` | Added *cooling_tower_wetbulb_exchanger* (TM-0089, MSTh R6 exercise 1) — verified, already SI. 28 common variables, 0 above rtol 0.001, max 6.52e-04 on the fictitious-fluid specific heat. Outlet water 25.555 °C, heat rate 1.977 MW, air flow 60 kg/s. Needs the shipped initials. Linked with CSL-0179. Author TBD (ULiège MSTh) |
| 2026-10-15 | C-223 `CSL-0197` | Added *rigid_tank_compressor_exergy* (TM-0392, MECA0002 R10 exercise 5) — verified with --ees-units. Reversible work 461293 kJ and final pressure 1 MPa match. The printed maximum 9.99e-01 is energies stored as kj or KJ, which the comparator does not scale, and temperatures kept at 300 K. Air_ha enthalpy is +126062 J/kg and cancels in the work. Linked with CSL-0193. Author S. Quoilin |
| 2026-10-15 | C-225 `CSL-0199` | Added *turboexpander_laval_wheel* (TM-0063, MSTh R4 exercise 1) — verified, already SI. Throat choked at 528282 Pa. Wheel power 106631 W against 106362 W. The printed maximum 2.75e-01 is the Air entropy reference (−1814 J/kg·K). The speed 20000 rpm is the Diagram-window input. Author TBD (ULiège MSTh) |
| 2026-10-15 | C-226 `CSL-0200` | Added *gas_turbine_reduced_quantities* (TM-0144, MSTh R9 exercise 1) — verified, already SI. Reduced flow and speed match. Shaft power 2.652 MW against 2.728 MW: expander work agrees and the compressor work is 0.52% high, so the net moves by 2.78%. Methane cp is 2220.6 against 2241.7 J/kg·K. Air enthalpy is +125.9 kJ/kg. Level 2 after the teaching-exercise adjustment (score 6). Diagram speed 50000 rpm restored. Author TBD (ULiège MSTh) |
| 2026-10-15 | C-227 `CSL-0201` | Added *stirling_cycle_r4bis* (TM-0428, MECA0002 R4bis exercise 5) — verified with --ees-units. Net work 644321 J/kg and regenerator efficiency 0.765907 match the Carnot value 1 − 298/1273. The printed maximum 9.99e-01 is cv stored with a blank unit string. Temperatures stay in kelvin. Linked with CSL-0059. Author S. Quoilin |
| 2026-10-15 | C-228 `CSL-0202` | Added *roots_compressor_10l* (TM-0036, MSTh R2 exercise 2 bis) — failing, no solution file. The equation window is square. The 5 cm inlet orifice chokes near 0.463 kg/s and the fresh-charge flow is 0.505 kg/s. The stored throat pressure is negative, so the EES point is not a solution either. Author TBD (ULiège MSTh) |
| 2026-10-15 | C-229 `CSL-0203` | Added *variable_speed_pump_simulation* (TM-0302, Laborelec 2002) — verified with --ees-units. 26 common variables, 0 above rtol, max 2.55e-05 on the electrical power. Head 25.077 m and speed 1928 rev/min match. The density residual is CoolProp water, 998.207 against 998.233 kg/m³. Linked with CSL-0183. Author TBD (Laborelec toolkit) |
| 2026-10-15 | C-230 `CSL-0204` | Added *brayton_cycle_cengel_9_76* (TM-0347, Cengel 9-76) — verified, already SI, temperatures kept in kelvin. Net power stays 70 MW. The printed maximum 8.28e-03 is the net specific work and the mass flow, from CoolProp cp(Air) at 26.85 °C (1006.37 against 1004.71 J/kg·K). Efficiency 0.1995 against 0.2005. No enthalpy call. Author S. Quoilin |
| 2026-10-15 | C-231 `CSL-0205` | Added *vav_fan_simulation* (TM-0307, Laborelec 2002) — verified with --ees-units. 20 common variables, 0 above rtol, max 4.03e-10 on psi_f. Pressure rise 847.6 Pa, shaft power 7453 W and speed 900 rev/min match. Linked with CSL-0187. Author TBD (Laborelec toolkit) |
| 2026-10-15 | C-232 `CSL-0206` | Added *gasoline_double_injection* (TM-0243, MCI TP5 exercise 3) — verified, already SI. 20 common variables, 0 above rtol, max 3.24e-04 on the air density at 25 °C. Volumetric efficiency 0.98 matches. The fuel masses follow that density and are not in the stored solution. No enthalpy call. Author TBD (ULiège MCI) |
| 2026-10-15 | C-233 `CSL-0207` | Added *turboexpander_parameter_identification* (TM-0064, MSTh R4 exercise 2 continued) — verified, already SI. Throat area 0.008831 m² and wheel diameter 0.7182 m match. Shaft power 4.371 MW against 4.379 MW. The printed maximum 2.80e-01 is the Air entropy reference (−1814 J/kg·K). Needs the shipped initials. Author TBD (ULiège MSTh) |
| 2026-10-15 | C-234 `CSL-0208` | Added *steam_reheat_power_plant_arrays* (TM-0349, Cengel 10-34b) — verified, already SI. Net power 80 MW, efficiency 0.3405, steam flow 62.65 kg/s. The printed maximum 1.0 is x_8, the EES superheated quality sentinel (100) against CoolSolve 0; it feeds no equation. Linked with CSL-0191. Author S. Quoilin |
| 2026-10-15 | C-235 `CSL-0209` | Added *r134a_water_cooled_condenser* (TM-0351, Cengel 11-11) — verified, already SI. COP 2.15050, condenser heat 8366 W and cooling-water flow 0.25 kg/s match. The printed maximum 6.63e-01 is the R134a entropy reference. Author S. Quoilin |
| 2026-10-15 | C-236 `CSL-0210` | Added *piston_cylinder_spring_water* (TM-0360, Cengel 4.21) — verified with --ees-units. Boundary work −258050 J and final pressure 7 MPa match. Final temperature 352.36 °C against 352.67 °C. The printed maximum 1.0 is x_4, the EES superheated quality sentinel; kN/m is not scaled. Author TBD (ULiège THD) |
| 2026-10-15 | C-237 | *engine_cylinder_count* (TM-0236) was not shipped. CoolSolve rejects `LowerHeatingValue(H2)` (`Unknown or unsupported function: LowerHeatingValue with 1 arguments`). That function is not in the gap register, so no gap id was created and the inventory row stays `todo`. |
| 2026-10-15 | C-238 `CSL-0212` | Added *reverse_brayton_intercooling* (TM-0447, THD10 R9 exercise 3) — verified with --ees-units. COP 1.4668 against 1.4700. The printed maximum 3.21e-01 is the Air entropy reference. The enthalpy offset is about +126 kJ/kg and moves the heat and the works by about 18 to 25 J/kg. Author S. Quoilin |
| 2026-10-15 | C-239 `CSL-0213` | Added *centrifugal_air_compressor_ke* (TM-0415, MECA0002 example 5.14) — verified with --ees-units. Power 2.813 MW against 2.811 MW. The printed maximum 9.10e-01 is kelvin kept while the comparator rewrites K to °C. Air enthalpy is about +126 kJ/kg. Not linked to CSL-0181. Author S. Quoilin |
| 2026-10-15 | C-240 `CSL-0214` | Added *piston_cylinder_stops_air* (TM-0400, MECA0002) — verified with --ees-units. Temperature at the stops 386.734 K against 386.575 K. The printed maximum 9.99e-01 is iso_v in K/Pa against a stored K/kPA unit. p_2 differs by 1.27e-03 (CoolProp Air, Z=0.9987). No enthalpy. Author S. Quoilin |
| 2026-10-15 | C-241 `CSL-0215` | Added *cooling_tower_half_speed* (TM-0090, MSTh R6 Ex2) — verified, already SI. Nominal outlet water 25.555 °C and half-speed 29.400 °C. The mix is closed with the stored theta = 0, so the mean fan power is 1875 W. The stored setpoint 35 °C equals the water inlet and does not solve that mix (printed max 1.60e-01 on T_w_ex_set). Author TBD (ULiège MSTh) |
| 2026-10-15 | C-242 `CSL-0216` | Added *refrigeration_compressor_r22_r134a* (TM-0012, MSTh R1 Ex3) — verified, already SI. COP 3.934 (R22) and 3.709 (R134a). The printed maximum 5.95e-01 is the R134a enthalpy reference. R22 has no constant offset. Propane was not added. Author Vincent Lemort |
| 2026-10-15 | C-244 `CSL-0218` | Added *gas_turbine_part_load* (TM-0142, MSTh R9 Ex1 continued) — verified, already SI. The window left T_1 free; the stored 30 °C is the added equation. Shaft power 896 kW against 898 kW. The printed maximum 0.318 is the Air entropy offset on s_1. Level 2. Author TBD (ULiège MSTh) |
| 2026-10-15 | C-243 `CSL-0217` | Added *compressor_inlet_drop_speed_leakage* (TM-0048, MSTh R3 Ex2) — verified, already SI. The window left rpm free; the stored 6000 rpm is the added equation. Shaft power 340.2 kW against 340.0 kW. The printed maximum 0.336 is the Air enthalpy offset on h_thr. Needs TrustRegion. Author Stéphane Bertagnolio |
| 2026-10-15 | C-245 `CSL-0219` | Added *boiler_full_load_chamber* (TM-0114, MSTh R7 Ex4) — verified, already SI. Useful heat 25.75 kW against 25.77 kW. Water outlets agree within 0.03 °C. The printed maximum 0.001402 is NTU_wenv_off, from cp(Water). Level 3. Author Stéphane Bertagnolio |
| 2026-10-15 | C-246 `CSL-0220` | Added *gas_turbine_any_regime* (TM-0145, MSTh R9 Ex2) — verified, already SI. The native INTERPOLATE form solves on the 3-row compressor map. Shaft power 328.1 kW against 328.4 kW. The printed maximum 9.41e-03 is q_2, the same ratio as cp(CH4). Level 2. Author Stéphane Bertagnolio |
| 2026-10-15 | C-247 `CSL-0221` | Added *supercharged_engine_air_flow* (TM-0245, MCI TP6) — verified, already SI. Air flow 0.2551 kg/s against 0.2550 kg/s. Compressor outlet 83.88 °C against 83.91 °C. The printed maximum 0.319 is the Air entropy offset on s_su_cp. epsilon_v stays 1.58. Author P. Ngendakumana |
| 2026-10-15 | C-248 `CSL-0222` | Added *r22_unloaded_cylinders* (TM-0158, MSTh) — verified, already SI. Full-load cooling 56.44 kW and COP 3.308; half-displacement cooling 35.37 kW and COP 3.463. The printed maximum 1.66e-03 is t_ev, an R22 property residual. R22 has no constant enthalpy offset. Level 2. Author TBD (ULiège MSTh) |
| 2026-10-15 | C-249 `CSL-0223` | Added *turbocharged_engine_expander* (TM-0246, MCI TP6). Native file blocked by CS-GAP-MOLARMASS-ELEMENT. The variant uses 12.0107 and 1.00794 kg/kmol and is verified: air flow 0.2851 kg/s and expander power 13.384 kW match the stored solution. Author P. Ngendakumana |
| 2026-10-15 | C-250 `CSL-0224` | Added *steam_turbine_heat_loss* (TM-0363, THD example 5.10) — verified with --ees-units. Power −657.5 kW against −655.6 kW. The printed maximum 2.85e-03 follows from water enthalpy residuals of +1094 and −154 J/kg. Author TBD (ULiège THD) |
| 2026-10-15 | C-251 `CSL-0225` | Added *co2_tank_ideal_gas* (TM-0379, MECA0002 exercise 3.9) — verified with --ees-units. Real-gas mass 7.591 kg matches the stored 7.592 kg. `volume(CO2)` returns that same real specific volume, so the percentage error is 0 against the stored −9.49 %. The gas-constant volume matches the stored ideal-gas volume. Quality is 0 against the stored 100 (outside the dome). `T` stays 308.15 K; the tool rewrites it to 35 °C. Author S. Quoilin |
| 2026-10-15 | C-252 `CSL-0226` | Added *turbojet_component_efficiencies* (TM-0436, MECA0002 exercise 5) — verified with --ees-units. The commented pressure ratio 12 is not an equation; the stored ratio 20 closes the window. Specific thrust 796.921 m/s matches. The printed maximum 1.17 is the kelvin values kept in the model while the tool rewrites unit K to °C. Author S. Quoilin |
| 2026-10-15 | C-253 `CSL-0227` | Added *evaporative_condenser_effectiveness* (TM-0086, MSTh R5 exercise 3) — verified, already SI. Effectiveness 0.4125 and exchange coefficient 1768 W/K match the stored solution. The largest relative difference is 2.74e-04 on the air capacity rate. Author Stéphane Bertagnolio |
| 2026-10-15 | C-255 `CSL-0229` | Added *orc_r113_power_to_power_ratio* (TM-0461, August 2022 example) — verified with --ees-units. Turbine electrical power 18.740 kW matches. Compressor power 9.437 kW against 9.478 kW, and the ratio is 1.986 against 1.977. The printed maximum 9.15e-01 is T2 kept in kelvin while the tool rewrites it to °C. Author S. Quoilin |
| 2026-10-15 | C-254 `CSL-0228` | Added *r113_heat_pump_second_law* (TM-0457, August 2022 example) — verified with --ees-units. Real COP 3.336 against 3.325, Carnot COP 5.797 against 5.819, second-law efficiency 57.54 % against 57.15 %. The printed maximum 9.15e-01 is T1 kept in kelvin while the tool rewrites it to °C. Author S. Quoilin |
| 2026-10-15 | C-257 `CSL-0231` | Added *turbocompressor_optimal_inlet* (TM-0060, MSTh exercise 5 continued) — verified, already SI. Optimal speed 10102 rpm and suction flow 0.5612 m³/s match the stored solution. The largest relative difference is 5.06e-05 on the volume flow, from the Air specific volume. Author TBD (ULiège MSTh) |
| 2026-10-15 | C-256 `CSL-0230` | Added *rigid_vessel_water_heat_removal* (TM-0397, MECA0002 exercise 1) — verified with --ees-units. Heat removed is −155.6 kJ. Mass 0.09343 kg and final quality 0.00502 match. The equation window stores 10 °C, not the −10 °C of the statement. The printed maximum 9.65e-01 is T_f kept in kelvin while the tool rewrites it to °C. Author S. Quoilin |
| 2026-10-15 | C-258 `CSL-0232` | Added *cooling_tower_water_air_sides* (TM-0100, MSTh R6 exercise 1) — verified, already SI. Heat rate 1.973 MW against 1.974 MW. Water outlet 25.558 °C against 25.561 °C. The printed maximum 1.38e-03 is the capacity ratio, from the water and moist-air specific heats. The block needs the stored guesses. Author Stéphane Bertagnolio |
| 2026-10-15 | C-259 `CSL-0233` | Added *cogeneration_monthly_demand* (TM-0174, MSTh exercise 2) — verified, already SI. November backup 183.019 kWh, December backup 205.519 kWh and annual demand 2865.478 kWh match the stored solution. Author TBD (ULiège MSTh) |
| 2026-10-15 | C-261 `CSL-0235` | Added *turbomachine_optimal_diameter* (TM-0068, MSTh R4 exercise 6) — verified, already SI. Optimal diameter 0.1412 m and 47996 rpm match the stored solution. The printed maximum 3.19e-01 is the air entropy offset. Author Stéphane Bertagnolio |
| 2026-10-15 | C-260 `CSL-0234` | Added *turboexpander_ideal_nozzle_laval* (TM-0062, MSTh R4 exercise 2) — verified, already SI. The equation window is 1 MPa and 5 MW. The stored solution is an earlier point at 0.9 MPa and 4.35 MW, so the mass flow is 10.26 kg/s against 9.24 kg/s. The Laval efficiency matches. The printed maximum 2.85e-01 is the air entropy offset. Author TBD (ULiège MSTh) |
| 2026-10-16 | C-262 `CSL-0236` | Added *power_plant_river_carnot* (TM-0373, exercise 6.22) — verified, already SI. Efficiency 0.6125, condenser heat 632.6 MW and river temperature rise 1.889 °C match the stored solution. The largest relative difference is 3.63e-04 on the condensation temperature. Author Stéphane Bertagnolio |
| 2026-10-16 | C-263 `CSL-0237` | Added *air_isentropic_compression_cp* (TM-0345, Cengel 7-75) — verified, already SI. Constant-cp work 169.0 kJ/kg matches. The property-function work is 169.1 kJ/kg against 169.6 kJ/kg. Exit temperature 252.0 °C against 252.6 °C. The printed maximum 3.78e-01 is the air internal-energy offset. The temperature-only internal-energy call passes the inlet pressure. Author TBD (KU Leuven) |
| 2026-10-16 | C-264 `CSL-0238` | Added *r134a_two_states* (TM-0332, Cengel 3-31) — verified, already SI. Specific volume and the two-phase pressure match. Quality at the first state is 0 against the stored −100, outside the dome, and that value feeds no equation. Saturation temperature −12.71 °C against −12.73 °C. Author S. Quoilin |
| 2026-10-16 | C-265 `CSL-0239` | Added *heat_pump_house_seasonal_power* (TM-0372, exercise 6.21) — verified, already SI. Winter power 909.7 W and COP 14.66 match. The summer outdoor temperature is 45.17 °C with the stored guesses; the other root is 4.83 °C. Author Stéphane Bertagnolio |
| 2026-10-16 | C-267 `CSL-0241` | Added *helium_balloon_buoyancy* (TM-0327, Cengel 1-101) — verified, already SI. Buoyancy 5958 N, total mass 226.8 kg and acceleration 16.47 m/s² match. Gravity stays 9.81; the built-in `g#` line stays a comment. Author S. Quoilin |
| 2026-10-16 | C-266 `CSL-0240` | Added *sihi_pump_simulation* (TM-0305) — verified. Inlet pressure 101.3 kPa becomes 101300 Pa. The pressure rise stays 1.127e6 Pa and the shaft power stays 11853 W; both stored units were blank. Flow is the stored 0.00508 m³/s. Suction density differs by 2.54e-05. Author Felipe Trebilcock |
| 2026-10-16 | C-268 `CSL-0242` | Added *hydroelectric_head_power* (TM-0330, Cengel 2-123) — verified. Mass flow 100000 kg/s matches. Turbine power 94.14 MW against 94.15 MW; the difference is `g#` = 9.80665 against the stored 9.807. No number was scaled. Author S. Quoilin |
| 2026-10-16 | C-269 `CSL-0243` | Added *water_tank_entropy_change* (TM-0342, Cengel 7-34) — verified, already SI. Saturation temperature 99.61 °C against 99.63 °C. Entropy change 8096 J/K against 8098 J/K, equal to m*(s_2−s_1). The enthalpy and internal-energy offsets are Water property residuals. Author S. Quoilin |
| 2026-10-16 | C-270 `CSL-0244` | Added *engine_dynamometer_test* (TM-0238, TP3 exercise 5) — verified, already SI. Shaft power −75.70 kW, friction power −16.62 kW, bmep 9.46 bar and torque 180.7 N·m match. Bore and stroke stay out of the equation window. Authors P. Ngendakumana and R. Dickes |
| 2026-10-16 | C-271 `CSL-0245` | Added *grasso_screw_rpm_efficiencies* (TM-0287) — verified. Pressure ratio 5.4 is the stored value; the braced guess 1 stays a comment. The four 1500 rpm efficiencies match. No number was scaled. Author Felipe Trebilcock |
| 2026-10-16 | C-272 `CSL-0246` | Added *heat_pump_room_cop* (TM-0338, Cengel 6-44) — verified. Heating rate 7680 W and power 3072 W match the closed form. No number was scaled. Author S. Quoilin |
| 2026-10-15 | C-160 partial | Library regression on CoolSolve 0.3.0@c11a18d: 170 targets (132 main files, 38 variants), 0 failures. `CSL-0162:coolsolve` (*glycol_runaround_recovery_loop*) has no `.sol` and was not tested. Inventory cross-check of B-11 (`CSL-0148`…`0167`) clean. |
| 2026-10-18 | T-RECHECK `CSL-0079` | CS-GAP-ELSEIF-CHAIN + CS-GAP-UPPERCASE closed in CoolSolve `a77efaa`: native file solves unchanged (289 iter., warnings P008 for the surplus ENDIFs of `Brineprop.lib`) — now **verified** on the native file vs the glycol-loop EES reference (3 common, 0 differ, max 4.77e-10); native `.sol` baseline, `_coolsolve` variant and its tables deleted (native = variant to 4.8e-10); worker opencode (GLM) |
| 2026-10-18 | T-RECHECK `CSL-0072` | Same gaps closed: native file solves unchanged (82 iter.) — now **verified** vs the EES stored solution (32 common, 0 differ, max 2.75e-07 `P_dynam_periph_pump`, table-coefficient rounding; `DELTAP_pump`/`W_dot_shaft_pump` 6.4e-08); native `.sol` baseline, `_coolsolve` variant and its tables deleted (native = variant to 2.1e-10); worker opencode (GLM) |
| 2026-10-18 | T-RECHECK `CSL-0078` | Gaps closed: the native `BRINEPROP` runs (hybrid vs variant 1.1e-10 on `cp_glw`) and `missing_features` is empty, but the native file stays over-determined as the original stands (164 eq. / 161 unknowns; `P_ev`/`P_cd`/`M_dot_r` inputs; without them square but the 76-variable block 42 fails, MaxIterations) — status **failing**, variant kept; worker opencode (GLM) |
| 2026-10-18 | `CSL-0249` | Added *nh3h2o_absorption_chiller* — single-effect NH3-H2O absorption chiller with rectifier, solution and refrigerant heat exchangers on the new EES fluid `NH3H2O` (CoolSolve `feat/nh3h2o`, IAPWS G4-01): verified by the closure of the whole-cycle energy balance (2e-11 W on 22 kW) and plausibility (COP 0.45, circulation ratio 6.3); no reference solution; 14 state points as arrays; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0035` | CS-GAP-INTERP-EES, CS-GAP-INTERP-EXTRAP closed: the native file solves and reproduces the EES stored solution at r_p = 6 — **verified** on the native file; runnable variant and its table deleted, native `.sol` baseline; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0157` | CS-GAP-LOOKUP-NONAME, CS-BUG-DUPLICATE-VAR-BOUND closed: the native file solves and equals its variant in all 399 variables (1e-12) — **verified** on the native file; variant and its table deleted, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0154` | CS-BUG-DUPLICATE-INDEX-EXPR closed: the native file solves and equals its variant in all 176 variables — **verified** on the native file; variant deleted, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0153` | CS-GAP-END-PROCEDURE closed: the native file solves and equals its variant in all 362 variables — **verified** on the native file; variant deleted, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0012` | CS-GAP-LOOKUPROW (+ CS-BUG-LOOKUP-STRING) closed: the native file (`$if`, `LOOKUP$ROW`, string-keyed tables) solves and equals its numeric variant in all 57 common variables — **verified** on the native file; variant and its tables deleted, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0122`, `CSL-0129`, `CSL-0127` | CS-GAP-SUM-INDEXED, CS-BUG-DUPLICATE-INDEX-EXPR closed: `CSL-0122` and `CSL-0129` now write the faithful indexed `SUM` and the `DUPLICATE h[i+1] = …` march of the source (results unchanged); `missing_features` emptied for the three; `CSL-0144` and `CSL-0127` README notes cleaned; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0160` | CS-GAP-END-PROCEDURE, CS-GAP-CONVERT-UNQUOTED, CS-GAP-LOOKUPROW closed: the native file solves and equals its numeric-key variant (2.5e-06) — **verified** on the native file (EES stored solution 333 variables, parametric table 300/300); variant and its table deleted, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0188`, `CSL-0223` | CS-GAP-MOLARMASS-ELEMENT closed: the native files solve (0 and 4 iterations) and equal their variants exactly — **verified** on the native files; variants, guess files and `.sol` deleted, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0115` | CS-GAP-REPEAT-UNTIL-BARE closed: the native file solves (6 iterations) and equals its variant in all 32 variables; its 7 `Lookup('tprofile',i,k) = …` writes are reported (P009) and not executed (diagnostic output only) — **verified** on the native file (the 2-point state array of the variant moved into it); variant deleted, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0046` | CS-GAP-FLUIDS-C8H18 closed: the native file solves and equals its variant to 8.8e-06 (`molarmass(C8H18)` 114.229 vs 114.23, `TAF` identical) — **verified** on the native file; variant deleted, guess file renamed, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0069` | CS-BUG-NEWTON1D-DIVERGE closed: both files (air, methane) now converge from the default guesses (44, 48 iterations; 4 with the guess files, kept); solutions unchanged; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0152` | CS-GAP-SUM-INDEXED, CS-GAP-MOLARMASS-ELEMENT, CS-GAP-INCOMPRESSIBLE closed: the native file solves (63 iterations, needs its guess file: the intercooler block of 10 variables fails from the default guesses) and equals its variant in all 221 variables — **verified** on the native file; variant deleted, guess file renamed, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0075` | CS-GAP-ISIDEALGAS, CS-BUG-HUMIDAIR-PROPS closed: the native file solves (9 iterations with the guess file) — **verified**: `Di_dph` 0.01702254 vs the EES stored 0.01702816 (3.3e-04); `Gamma` 1.4095 (CoolProp humid-air `cv`) vs the variant's 1.3863 and the ≈1.398 of the EES mixture rules; variant deleted, guess file renamed, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0159` | CS-BUG-HUMIDAIR-PROPS closed: the native file solves (31 iterations with its guess file); `rho_sf_cd` 1.19067 vs EES 1.1903, closer to the EES stored solution than the variant (max 8.0e-03 vs 1.2e-02; `M_charge` 5.6e-04) — **verified** on the native file; variant, its guess file and `.sol` deleted, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0080` | CS-GAP-FLUIDS-C8H18 closed (`C4H10`): the native file solves (28 iterations, `coolsolve.conf`, guess file) at the operating point of the stored EES solution (moved into the native file; the control-panel full-load values do not converge in the cooling-coil block, documented) and equals its variant; `h_C4H10` 2.8e-03 from EES — **verified** on the native file; variant, its guess file and `.sol` deleted, native `.sol`; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0043` | CS-GAP-FLUIDS-ABS (ASHRAE `X_LIBR`/`H_LIBR`) closed: the native file solves (59 iterations) and matches the EES stored solution (30/30 variables, max 5.6e-04) — now **verified**; native `.sol` baseline; worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0123` | The original `until i>9` and `convert(lbm/hr,kg/s)` restored (CS-GAP-REPEAT-UNTIL-BARE, CS-BUG-CONVERT-UNIT closed); solution unchanged (1.7e-12); worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0116`, `CSL-0011`, `CSL-0149`, `CSL-0081`, `CSL-0150` | Still blocked, `missing_features` cut to the open IDs: `CSL-0116` → `CS-GAP-INCLUDE` (BRINEPROP2; the catalogue table is missing from the collection, not a gap); `CSL-0011`, `CSL-0149` → `CS-GAP-INCLUDE` (the `_coolsolve` variants now keep the native `INTERPOLATE` call form and are valid EES); `CSL-0081` → `CS-GAP-INTEGRALVALUE` (the GOTO ladders parse); `CSL-0150` → `CS-GAP-CHEM-EQUIL`, `CS-GAP-FLUIDS-NASA-SPECIES` (the no-dissociation case runs unchanged with `DISSOCIATION$ = 'NO'`); worker: Claude |
| 2026-10-18 | Re-baseline `CSL-0008` (3 files), `CSL-0146` | CS-BUG-INPUT-CLAMP closed: constants below 1000 Pa are no longer clamped. `CSL-0008`: `specheat(cf$,T=..,P=1)` is evaluated at the 1 Pa of the source (≤ 5e-05 change). `CSL-0146`: the CO2 partial pressures in the air (30–300 Pa) are evaluated at their true values — `T2` 611.48 → 611.60 K, `W_comp` 29.740 → 29.764 MW; the maximum deviation from the Ebsilon table moves from 4.7e-03 to 5.7e-03 (`ds[6]-ds[4]`), above the 5e-03 bound of the source test; against a TESPy re-run (2026-10-19) the maximum is 2.9e-03 (2.0e-03 before); worker: Claude |
| 2026-10-18 | T-RECHECK `CSL-0164` | CS-BUG-HUMIDAIR-PROPS closed (`Density(AirH2O)` = 1/`Vda`): the native file solves (11 iterations with its guess file) and equals its variant in all 43 variables (6e-11) — **verified** on the native file; variant and its `.sol` deleted, guess file renamed, native `.sol`; worker: Claude |
| 2026-10-21 | T-RECHECK 19 blocked/failing models on CoolSolve 0.4.0 (main @9768373, CoolProp 75af7816) | Library pulled to `bfc71a9` (the re-checks of 2026-10-18 were already in origin/main). Native files of the 16 blocked + 3 failing models re-run on scratch copies: none changes status (same open gaps, see `missing_features`; `CSL-0041` fails on CS-BUG-WATER-NEAR-FREEZING). Full regression: 251 targets (228 main files + 23 variants), 0 failure (excluding `CSL-0009:coolsolve`); worker: orchestrator |
| 2026-10-21 | T-TRIAGE LDS-003…LDS-010 (`sources/ext_leads`) | Worker `mimo-v2.6-flash-free` (24 min): 4 duplicates (LDS-003 → `CSL-0147`, LDS-004 → `CSL-0144`, LDS-006 → TSP-043, LDS-007 = source exercise of LDS-001/002), 4 kept todo (LDS-005 two-stage ORC, LDS-008 DTU Brayton HTHP, LDS-009/010 own NextGenerationHeatPumps); rows refined; cards C-278…C-281; licence flags: KCORC and DTU repositories ship no LICENSE |
| 2026-10-21 | T-TRANSLATE LDS-001, LDS-002 → `CSL-0250` cascade_heat_pump_geothermal_dh | Added cascade LT/HT heat pump, geothermal water to district heating (main file R1233zd(E) + series IHX; variant file ammonia + desuperheaters): both verified against headless TESPy 0.11.3 re-runs of the two notebooks (28/30 variables, max 3.2e-06); pinch imposed at the boundary where the minimum occurs and checked (`PPTD_MIN_*` = 5 K); nested-MIN closing form of CSL-0133 does not converge in this 77-variable block (documented); authors and licence of the notebooks TBD (maintainer); worker: glm-5.3-flash (30 min) |
| 2026-10-21 | T-TRANSLATE LDS-009 → `CSL-0251` high_temp_heat_pump_r245fa | Added the simple R245fa HTHP (80/145 °C, recomputed 10-node water profiles, pinch check; own code, MIT) — verified vs a re-run of `simple HTHP model.py` (127 values, max 2.3e-09; a counterflow-anchoring error of the first draft was caught by the comparison); worker: mimo-v2.6-flash-free (31 min) |
| 2026-10-22 | T-TRANSLATE LDS-010 → `CSL-0253` high_temp_heat_pump_zeotropic_transcritical | Added the advanced HTHP (R1336mzz(Z), transcritical default with CoolProp): native file blocked by new gap `CS-GAP-FLUIDS-R1336MZZ` (registry omission, reproduced by the orchestrator), verified R365mfc `_coolsolve` variant vs a re-run of `advanced HTHP model.py` (max 7.9e-08); worker: glm-5.3-flash (limited 4 times, 276 min wall) |
| 2026-10-22 | T-IMPORT TM-0271 → `CSL-0262` energy_systems/economics/investment_npv_irr | Added NPV/IRR investment evaluation (level 1; native file blocked by registered CS-BUG-EXTRACT-TABLE-FP/CS-BUG-LOOKUP-WRITE, verified `_coolsolve` variant 17/17 vs EES, max 4.5e-10); folder moved to `economics` next to CSL-0154; worker: mimo (47 min) |
| 2026-10-22 | T-TRANSLATE LDS-005 → `CSL-0252` orc_double_stage_kirchstockach | Added the two-stage (HT+LT) Kirchstockach-type ORC on geothermal brine (KCORC, Witte/Steinhauer; credited and linked, no LICENSE in the original): verified vs the notebook re-run (27 quantities, 1.9e-8) and Heberle et al. 2015 Table 3 (+3.0 % gross power, the notebook's own deviation); worker: glm-5.3-flash (21 min) |
| 2026-10-22 | T-IMPORT TM-0108 → `CSL-0263` boilers_burners/fuel_oil_boiler_onoff_setpoint | Added MSTh R7 Ex3 fuel-oil boiler with ON/OFF envelope and set-point; verified vs the EES stored solution (50 variables, max 7.8e-4 on η); equations differ from CSL-0006/0219; worker: mimo (27 min) |
| 2026-10-22 | T-TRANSLATE LDS-008 → `CSL-0254` recuperated_brayton_hthp | Added the air recuperated Brayton HTHP design point (S. Grandin, DTU; no LICENSE: credited and linked to commit fbc50b4), plus the Benvenuti validation-case variant; verified vs a TESPy re-run (≤ 0.09 %); TES-integrated and intercooled layouts not translated (documented); worker: glm-5.3-flash (17 min) |
| 2026-10-22 | T-IMPORT TM-0230 → `CSL-0264` combustion/temperature_pressure_effects_dissociation | Added MCI TP1 Ex2 dissociation vs T and P as a documented blocked model (`CS-GAP-CHEM-EQUIL`, no variant possible); stored solution 5/10 unreachable (last row of the T sweep); worker: mimo (24 min) |
| 2026-10-22 | T-IMPORT TM-0493 → `CSL-0265` boilers_burners/boiler_param_identification | Added the fuel-oil boiler parameter-identification model (ParamID, from the nominal point); verified vs the EES stored solution (66 variables, max 1.8e-3 on `t_g_ex`, the cpbar/CoolProp difference); not a duplicate of CSL-0006/0263; worker: mimo (15 min) |
| 2026-10-22 | T-IMPORT TM-0538 → `CSL-0266` combustion/gasoline_engine_excess_air_exhaust_analysis | Added the gasoline engine exhaust analysis (THD10 R11 E2): native file blocked by registered `CS-GAP-FLUIDS-ALIAS`, verified `_coolsolve` variant vs EES (54/54, offsets ≤ 2.7e-3); not a duplicate of CSL-0058 (different equations); worker: mimo (12 min) |
| 2026-10-22 | T-IMPORT TM-0035 → merged into `CSL-0148` | Scroll compressor in a refrigeration cycle (MSTh R2 Ex3, SB): same model as CSL-0148 with another volume ratio (3 vs 5); native file checked against its two decoded parametric tables (0 differ, max 5.8e-4); no folder, `CSL-0267` unused; worker: mimo (17 min) |
| 2026-10-22 | T-IMPORT TM-0482 → `CSL-0260` compressors/scroll_compressor_reed_valve | Added the scroll compressor with discharge reed valve (R407C reference model, V. Lemort; 114 equations): verified vs the EES stored solution (121 variables; derived results within 1e-3…5e-2, R407C mixture property differences; CoolProp (T,x)/(U,V) limits worked around with logged rewrites); the glm window was exhausted in the back-link phase, orchestrator merged the lane and finished the README back-links; worker: glm-5.3-flash (70 min) |
| 2026-10-22 | T-IMPORT TM-0283 → `CSL-0268` compressors/reciprocating_compressor_exponent_m | Added the best polytropic exponent m for a family of reciprocating compressors (Laborelec 2002, F. Trebilcock): 1855 equations from one DUPLICATE, verified vs the EES stored solution (1855/1855, max 2.5e-10); default lookup table hand-decoded; worker: mimo (14 min) |
| 2026-10-22 | T-IMPORT TM-0284 → `CSL-0269` compressors/grasso_screw_catalogue_r717 | Added the Grasso screw compressor catalogue model (R717, 681 equations, Laborelec 2002); verified vs the EES stored solution (all 512 derived results within 9.5e-4; 144 absolute h/s differ by the reference-state offset); lookup table hand-decoded; TM-0285/0286 are parameter variants (to merge in a later cleanup); worker: mimo (20 min) |
| 2026-10-22 | T-IMPORT TM-0516 → `CSL-0270` compressors/air_compressor_staging_comparison | Added the single-stage vs two-stage air compression comparison (THD10 R05 E2, kPa/kJ converted); verified vs the EES stored solution (45 variables, max 2.1e-3 on the intermediate temperature; absolute h/s offsets excluded); the original has no intercooling heat rejection (documented); worker: mimo (19 min) |
| 2026-10-22 | T-IMPORT TM-0128 → merged into `CSL-0034` | 4-stroke gas engine full-power point (MSTh 2005): parameter variant of CSL-0034 (same 69-equation system; calibration point vs throttled stand-by); no folder, `CSL-0271` unused; worker: mimo (11 min) |
| 2026-10-22 | T-IMPORT TM-0133 → `CSL-0272` engines/gas_engine_identified_nominal_point | Added the 5 L gas engine at its nominal point from identified characteristics (MSTh R8 Ex2): native blocked by registered `CS-GAP-INCLUDE`, verified `_coolsolve` variant vs EES stored solutions (31/31; 72 common, 11 differ by property offsets); a commented-out ambient temperature of the source restored (74/73 → 89/89 equations); worker: mimo (43 min) |
| 2026-10-22 | T-IMPORT TM-0223 → `CSL-0273` engines/engine_data_coherence_derating | Added the MCI engine exam solution on data coherence and derating (teacher solution R. Dickes, published as an example); verified vs the EES stored solution (72 variables; only the 5 absolute air h/s differ by the reference-state offset; max 9.8e-4); worker: mimo (16 min) |
| 2026-10-22 | T-IMPORT TM-0239 → `CSL-0275` engines/square_v6_engine_exercise | Added the V6 four-stroke engine exercise (MCI TP3 Ex1-3): native file failing (the default branch is over-determined by one redundant identity, 46/45), `_coolsolve` variant dropping only that equation verified vs the EES stored solution (31 variables, max 8.3e-4); worker: mimo (31 min) |
| 2026-10-22 | T-IMPORT TM-0172 → `CSL-0261` cogeneration/gas_engine_rankine_bottoming | Added the gas engine with a Rankine bottoming cycle (MSTh R12 Ex8, SB; 127 equations); verified vs the EES stored solution (99 variables, 94 within 9.7e-4, 5 absolute air/species reference offsets); worker: glm-5.3-flash (3 h wall with limits) |
| 2026-10-22 | T-IMPORT TM-0224 → `CSL-0274` engines/scania_marine_diesel_handbook | Added the Scania DI09/DI16 marine diesel handbook analysis (MCI exam, NGEN solution; separate from CSL-0273); verified vs the EES stored solution (74 variables; air h/s offsets, derived ≤ 2.2e-3); a unit slip of the original (25 knots used as km/s, g/km ×3600 too small) corrected and logged; worker: glm-5.3-flash (17 min) |
| 2026-10-22 | T-IMPORT TM-0297, TM-0298 → `CSL-0290` cooling_towers/direct_contact_tower_catalogue | Added the Laborelec 2002 direct-contact cooling tower with the B.A.C. catalogue (hand-decoded lookup table) and check procedures; verified vs the EES stored solution (56 variables, max 4.0e-3 from EES-vs-CoolProp humid air, as CSL-0076); default run = stored operating point; worker: glm-5.3-flash (25 min) |
| 2026-10-22 | C-337 `CSL-0297` dropped | The ORC with a FluidProp benzene–toluene mixture (glm, 24 min) was imported as a blocked model, then **dropped** on the maintainer's decision: it brings nothing beyond `CSL-0019` since all properties come from CoolProp (inventory `discarded`, model folder and the register row `CS-GAP-PROP-MIX-CRIT` removed; observation kept here: CoolProp's mixture quality flash fails above ≈ 3.0 MPa for benzene/toluene 50/50) — rule **novelty** (§2) added |
| 2026-10-22 | T-IMPORT TM-0300, TM-0299 → `CSL-0303` refrigeration_heat_pumps/evaporative_condenser_catalogue | Added the Laborelec 2002 evaporative condenser (R717/air, BAC VXC catalogue, 14 columns hand-decoded, active column pinned by the stored solution); verified vs the EES stored solution (67 variables; 6 ammonia reference offsets, 15 humid-air differences, max 4.3e-3); needs its `.initials`; worker: glm-5.3-flash (22 min) |
| 2026-10-22 | T-IMPORT TM-0484 → `CSL-0311` valves_nozzles_piping/return_duct_paramid | Added the reference return-duct model behind CSL-0170's curve fits (Colebrook Δp, leakage, ε-NTU heat gain); verified vs the EES stored solution (114 variables, max 7.3e-3 from EES-vs-CoolProp humid-air viscosity); 18 Diagram-window inputs restored as equations; tool bug `CS-BUG-EXTRACT-NAME-CHARS` registered (ees_extract skips records with \\ % | # in the name); worker: glm-5.3-flash (22 min) |
| 2026-10-22 | Housekeeping (novelty rule, maintainer) | `CSL-0297` dropped (see C-337). Equation-overlap audit of the library (`~/llm/scripts/csl/audit.py --lib`, function bodies excluded) and pre-screen of the queue (`audit.py --cand`): dropped `CSL-0231` (continuation of `CSL-0177`, same 13 equations), `CSL-0198` (all 28 lines inside `CSL-0215`) and `CSL-0179` (all 24 lines inside `CSL-0030`) — folders, links and `related` entries removed, their `thermo_models` rows `merged` (tool `drop_model.py`); 12 queued B-15 cards not imported (merged into existing models or discarded: Aug 2022 sub-questions, direct-contact tower identification/simulation, evaporative-condenser identification, room-air mixing, diesel exhaust analysis, trivial Carnot check); 9 missing back-links added; 4 over-long verification summaries shortened. **Borderline pairs left to the maintainer** (same method, other data or level): `CSL-0203`/`CSL-0240` (dimensionless-polynomial pumps), `CSL-0063`/`CSL-0064` (moist-air mixing with/without condensation), `CSL-0199`/`CSL-0207` (turbo-expander exercise and its identification), `CSL-0157`/`CSL-0269` (R717 compressor catalogues), `CSL-0006`/`CSL-0263` (fuel-oil boiler: CoolSolve example vs MSTh exercise), `CSL-0007`/`CSL-0260` (scroll compressor with and without reed valve), gas-turbine series `CSL-0200`/`CSL-0218`/`CSL-0220` |
| 2026-10-22 | T-IMPORT TM-0247 → `CSL-0277` engines/fuel_injection_ci_engine | Added the CI-engine fuel injection and injector sizing exercise (MCI TP6 Ex3, Pulkrabek 5-9/5-10); not a duplicate of CSL-0185 (C12H26 stoichiometry plus injector block); verified vs the EES stored solution (21/21, max 3.2e-4); worker: glm-5.3-flash (finished unnoticed for 14 h: the session was idle) |
| 2026-10-23 | T-IMPORT TM-0248 → `CSL-0278` engines/vehicle_exhaust_emissions | Added the vehicle exhaust emission indices (CO/NO2/HC from λ and wet-gas fractions, MCI TP7 Ex1; niche: inverse of the exhaust-analysis models): native blocked by registered `CS-GAP-FLUIDS-NASA-SPECIES` (molarmass(NO2)), verified variant 30/30 (max 3.1e-5); 9 records dropped by the extractor recovered by hand (CS-BUG-EXTRACT-FMT-BYTE); worker: glm-5.3-flash |
| 2026-10-23 | T-IMPORT TM-0249 → `CSL-0279` engines/engine_bsfc_bore_stroke_afr | Added engine efficiencies and BSFC from bore, stroke and AFR (MCI TP7 Ex2; niche vs CSL-0221 in the README); verified vs the EES stored solution (20/20, max 3.1e-4); worker: glm-5.3-flash (9 min) |
| 2026-10-23 | T-IMPORT TM-0530 → `CSL-0280` engines/diesel_cycle_air_standard | Added the air-standard Diesel cycle (THD10 R08 2010 ex. 4; the Diesel counterpart of the Otto models CSL-0049/0192); verified vs the EES stored solution (35/35, max 3.3e-3 from EES-vs-CoolProp cp/cv); needs its `.initials`; worker: mimo (30 min) |
| 2026-10-23 | T-IMPORT TM-0366 → `CSL-0282` expanders_turbines/steam_turbine_n2_compressor | Added the steam turbine driving a nitrogen compressor (exercise 5.54; two coupled fluids plus the quantified perfect-gas error; nearest CSL-0189/0224 in the README); verified vs the EES stored solution (22/22, max 3.3e-3 EES-vs-CoolProp steam h); DG-0085: TM-0358 and TM-0417 duplicates; worker: glm-5.3-flash (16 min) |
| 2026-10-23 | T-IMPORT TM-0515 → `CSL-0285` processes/argon_piston_compression | Added the argon piston-cylinder compression (polytropic/isothermal/adiabatic work; niche vs CSL-0237/0270 in the README: three reversible paths plus first-law heat checks on a monatomic gas); verified vs the EES stored solution (38 variables, max 5.6e-3: 273 vs 273.15 K display values and EES-ideal vs CoolProp-real cp); worker: glm-5.3-flash (17 min) |
| 2026-10-23 | T-IMPORT TM-0401 → `CSL-0283` processes/helium_bottle_lox_displacement | Added the helium bottle pushing liquid oxygen at constant pressure (work and tank volume; niche vs CSL-0241/0176 in the README); verified vs the EES stored solution of TM-0359 (part a exact 4.9e-11; the 6.3e-2 on the helium specific volume is the registered `CS-GAP-IDEAL-GAS-MODEL` difference); TM-0407/TM-0359 duplicates; worker: mimo (41 min) |
| 2026-10-24 | T-IMPORT TM-0295 → `CSL-0286` heat_exchangers/indirect_contact_tower_identification | Added the Laborelec indirect-contact tower (fluid cooler) identification with its VXI-70-3 catalogue hand-decoded; native blocked by new gap `CS-GAP-HX` (EES built-in HX function, reproduced by the orchestrator), verified `_coolsolve` variant vs the EES stored solution (40 variables; ≤ 4.2e-3 except the amplified error ratios 8e-2); nearest CSL-0290 (adds the indirect-contact topology); worker: glm-5.3-flash (257 min with limits) |
| 2026-10-24 | T-IMPORT TM-0162 → `CSL-0287` cooling_towers/cooling_tower_chiller_variable_airflow | Added the tower of a chiller plant with variable air flow (Lebrun revision exercise 2005-12-23: tower, fan laws and chiller COP coupled, plant COP vs air flow; niche added by the orchestrator); verified vs the EES stored solution (42/42, max 3.8e-4); the mimo task ended `failed` (too many limit resumes) after delivering the complete folder; worker: mimo |
| 2026-10-24 | T-IMPORT TM-0146 → `CSL-0293` gas_turbines/two_shaft_gas_turbine_expander_map | Added the two-shaft gas turbine from compressor and expander data (MSTh R9 Ex3; niche vs CSL-0011/0220: expander map vs pressure ratio, shaft-1 balance, power turbine at fixed reduced flow); verified vs the EES stored solution (41/42, max 1.2e-2 from the CH4 cp gap); needs its `.initials`; worker: mimo (14 min) |
| 2026-10-24 | T-IMPORT TM-0535 → `CSL-0292` air_handling/room_air_conditioning_coil_reheat | Added the room air-conditioning coil with reheat (THD10 R10 E3: saturated-off-coil closure with condensate enthalpy; the 2005 version CSL-0028 uses the contact-factor closure, 11 % equation overlap — borderline for the maintainer); native blocked by registered `CS-GAP-PSYCHRO-SAT`, verified `dewpoint()` variant vs the EES stored solution (35 variables, max 5.4e-3); worker: glm-5.3-flash (30 min) |
| 2026-10-24 | T-IMPORT TM-0437 → `CSL-0295` gas_turbines/turbojet_afterburner | Added the turbojet with afterburner (MECA0002 ex. 6; niche vs CSL-0226: afterburner topology plus polytropic efficiencies, thrust study vs afterburner temperature); verified vs the EES stored solution (45 variables, the 11 differences are the exact 273.15 K offsets, the rest ≤ 7.6e-9); worker: glm-5.3-flash (13 min) |
| 2026-10-24 | T-IMPORT TM-0518 → `CSL-0296` gas_turbines/regenerative_two_shaft_gas_turbine | Added the regenerative two-shaft gas turbine (THD10 R05 ex. 4): the minimal machine without intercooler or reheat, a simpler level of CSL-0050 (borderline, listed for the maintainer); verified vs the EES stored solution (42 variables; absolute air h/s offsets only, 25 derived ≤ 9.3e-4); worker: glm-5.3-flash (11 min) |
| 2026-10-24 | T-IMPORT TM-0171 → `CSL-0294` gas_turbines/gas_turbine_inlet_air_chiller | Added the Brayton cycle with an R134a chiller on the inlet air (MSTh R12 Ex7, SB); verified vs the EES stored solution (78 common variables; the flagged ones are R134a h/s offsets and cp backend differences ≤ 8.8e-3, the rest ≤ 1e-3); the lane was complete when the free quota ran out (task aborted, merged by the orchestrator); worker: mimo |
| 2026-10-24 | T-IMPORT TM-0517 → not imported (novelty rule) | Ideal supercritical Rankine cycle (25 MPa / 700 °C, ideal turbine and pump): the worker built a verified level-1 model (EES 29/29, max 9.4e-4) but it is the same physics as CSL-0191/CSL-0004 with other numbers → `merged` into CSL-0191, lane result discarded (`CSL-0300` unused); worker: glm-5.3-flash |
| 2026-10-31 | C-316 `CSL-0276` | valve_overlap_timing imported, verified (EES 14/14 exact), glm 7 min |
| 2026-10-31 | C-341 merged → `CSL-0072` | TM-0486 merged into CSL-0072 as verified ParamID variant (EES 88/88); CSL-0301 unused; glm 14 min |
| 2026-10-31 | C-349 merged → `CSL-0062` | TM-0462 merged into CSL-0062 (same condensation calculation, same course); CSL-0309 unused; glm 6 min |
| 2026-10-31 | C-350 `CSL-0310` | isentropic_nozzle_critical imported, verified (EES stored 5/16 + guesses, max 4.3e-03 from the air model; choked run sonic); borderline with the nozzle blocks of CSL-0199/0207/0234 (standalone component kept); glm 14 min |
| 2026-10-31 | C-352 T-PLAN | 32 LaboThapPy/TESPy medium rows triaged: 7 todo → C-360…C-366, 18 merged, 3 duplicate, 4 discarded (glm 23 min) |
| 2026-10-31 | C-362 `CSL-0314` | steam_turbine_baumann translated (TESPy SteamTurbine, Baumann wet-expansion rule), verified vs TESPy re-run: 44 variables over 7 cases, max 1.7e-09; docstring P = −7 009 682 W reproduced (Claude Sonnet sub-agent, 5 min) |
| 2026-10-31 | C-363 `CSL-0315` | ua_cecchinato_partload (function library: Cecchinato UA part-load law, series resistance, sectioned LMTD) verified vs TESPy doctest + MovingBoundary tests re-run (26 variables, max 1.35e-05); paper values not checked (Claude Sonnet sub-agent, 8 min) |
| 2026-10-31 | C-364 `CSL-0316` | local_losses_idelchik_elbows (14 functions) verified vs LaboThapPy re-run (95 values, max 4.4e-13); two source bugs documented (stepsmoother argument order, two-phase density) with a mode switch; handbook values not checked (Claude Sonnet sub-agent, 7 min) |
| 2026-10-31 | C-365 `CSL-0317` | pseudo_critical_properties (cp-max T_pc search, Banuti pseudo-boiling bounds, Yang CO2 polynomial) verified vs LaboThapPy re-run (36 values, max 9.5e-08); papers not checked (Claude Sonnet sub-agent, 5 min) |
| 2026-10-31 | C-366 `CSL-0318` | cordier_specific_speed (Cordier line, 0D pump/turbine/compressor pre-design efficiency) verified vs LaboThapPy re-run (112 values, max 4.3e-09); source inconsistencies documented (Claude Sonnet sub-agent, 10 min) |
| 2026-10-31 | C-361 `CSL-0313` | heat_pump_nh3_two_stage_flooded (two-stage NH3, flooded evaporator with drum + circulation pump, design + off-design) verified vs TESPy re-run (157 variables, max 4e-07; 20/20 matrix points COP ≤ 2e-09) and Ebsilon COP matrix (−5.6 … +6.3 %, test bound 7 %) (Claude Sonnet sub-agent, 14 min) |
| 2026-10-31 | C-370 T-PLAN | 51 rows: 23 duplicate, 27 merged, 1 discarded, 0 todo (no new model); suggestion: runnable variant of CSL-0202 from TM-0034 → C-380 (Claude Sonnet sub-agent, 5 min) |
| 2026-10-31 | C-371 T-PLAN | 51 rows: 23 duplicate, 15 merged, 12 discarded, 1 todo → C-400 (TM-0157 R22 chiller + R407C heat-pump heat recovery); T-MERGE suggestions C-401/C-402 (Claude Sonnet sub-agent, 4 min) |
| 2026-10-31 | C-372 T-PLAN | 50 rows: 24 duplicate, 16 merged, 8 discarded, 2 todo → C-420 (TM-0369 R12 tank discharge with energy balance); TM-0376 (Carnot ice-maker) merged into CSL-0186 by the orchestrator (only new element: EES Ice substance); 4 T-MERGE suggestions in the inventory notes (Claude Sonnet sub-agent, 4 min) |
| 2026-10-31 | C-400 `CSL-0319` | r22_chiller_r407c_heat_pump imported as runs (modified): R22 chiller within 0.84 % of the EES stored solution; R407C heat-pump side −16 % on power (refrigerating effect 20 °C dew → 77 °C bubble +13 % in CoolProp vs EES; not the PRESSURE(T,x) rewrite, not CLF) — to check in EES/REFPROP (maintainer) (Claude Sonnet sub-agent, 2 rounds) |
| 2026-10-31 | C-420 `CSL-0320` | r12_tank_discharge_heat_supply imported, verified (EES 21 vars: Q within 2.4e-03, equations exact to 2e-10 with EES properties; h/u reference offset and the known 1.06 % R12 vapour-volume difference of CSL-0048) (Claude Sonnet sub-agent, 3 min) |
| 2026-10-31 | C-380 → `CSL-0202` | TM-0034 added as runnable no-inlet-drop variant of CSL-0202 (34/34 vs EES stored after the constant Air h/s reference shift, max 3.2e-04); native file still failing (block 16) (Claude Sonnet sub-agent, 3 min) |
| 2026-10-31 | C-401 → `CSL-0158` | TM-0309 liquid-line variant (flashing check) added to CSL-0158: native blocked (CS-GAP-STRINGPOS, CS-GAP-PROP-HQ), runnable _coolsolve verified (48 vars, 8 differ: h reference offset, f 2.8e-03); the stored run is R134a/copper, fitting counts not stored (reconstructed to reproduce DpF); main-file missing_features look stale → re-check (Claude Sonnet sub-agent) |
| 2026-10-31 | C-402 → `CSL-0007` | TM-0278 test campaign added to CSL-0007 as variant (28-row R22 table decoded by hand from the EES binary; 28/28 points solved; vs measurements: mass flow 1.4 % / power 0.95 % mean abs error, discharge T 1.6 K; EES stored row 28 reproduced) (Claude Sonnet sub-agent, 8 min) |
| 2026-10-31 | C-160 T-REVIEW | scripted review on 2026-10-31 (library 290 models): build_index 0 errors, backlog_stats no malformed row, regression 299 targets (262 main + 37 variants) 0 failure with CoolSolve 0.4.0@9768373 (excluding CSL-0009:coolsolve), every model has its added inventory row except CSL-0249 (written for the library, no source) |
| 2026-10-31 | C-360 `CSL-0312` | orc_offdesign_scroll_expander translated (LaboThapPy off-design ORC: Lemort scroll expander, pump similarity, two plate HX zone-wise MB with the source's utilisation closure; 231 eq.): FAILING — faithful model, LM reduces the residual 2.2e5 → 25 but exceeds a practical iteration budget (solver robustness, 134-eq. block); expander + pump verified vs source re-run (≤ 6e-06); source cycle example crashes at f03f7f47 (glm, 3 rounds, ≈ 3 h) |
| 2026-10-31 | C-373 T-PLAN | 42 rows: 11 todo, 10 merged, 9 duplicate, 12 discarded (glm 18 min); orchestrator pruning: TSP-033 exergy function discarded (one-line formula, inline in many models), TSP-024 + TSP-025 combined in one card → 9 cards C-441…C-450 |
| 2026-10-31 | C-446 `CSL-0325` | ejector_two_phase_co2 translated (LaboThapPy EjectorCstEff, Liu & Groll HEM): verified vs source re-run (33 vars, max 4.5e-04); finding: the source's motive-nozzle root find lands on a branch jump (h_mb = h_f), kept faithfully and documented (glm 42 min) |
| 2026-10-31 | C-441 `CSL-0321` | shell_side_htc (Kern, Donohue, Bell-Delaware shell-side h, 22 functions) verified vs LaboThapPy re-run (47 values, max 3.5e-13); J factors equal CSL-0103's; 3 source slips documented with a method switch (Claude Sonnet sub-agent, 7 min) |
| 2026-10-31 | C-442 `CSL-0322` | pche_htc (semicircular Dh, Lee zigzag bending-angle fits, straight-channel branches as CSL-0128) verified vs LaboThapPy re-run (31 values, max 4e-13); the source's PCHE_conv zigzag fit is non-physical (h ≈ 1e13) → h_PCHE_zigzag returns -1; wavy/airfoil absent in the source (Claude Sonnet sub-agent) |
| 2026-10-31 | C-443 `CSL-0323` | h2_electrolyzer_fuel_cell (water electrolyser + H2/O2 fuel cell + round trip in one model) verified vs TESPy re-run (90 values, max 1.7e-09); worker reports a sign error in the TESPy FuelCell energy balance (heat 641.5 vs 241.5 kW), corrected in the model — not checked by the orchestrator, to report upstream (Claude Sonnet sub-agent, 9 min) |
| 2026-10-31 | C-448 `CSL-0327` | axial_turbine_loss_models (Aungier complete, Balje-Binsley, Kacker-Okapuu) verified vs LaboThapPy re-run (52 values, max 4e-13); 4 source defects guarded (-1); new CoolSolve bug CS-BUG-PROC-NEG-POW reproduced by the orchestrator (Claude Sonnet sub-agent, 16 min) |
| 2026-10-31 | C-449 `CSL-0328` | radial_machine_loss_models (centrifugal compressor rotor/stator, radial turbine nozzle/rotor losses) verified vs LaboThapPy re-run (18 demo values 5e-12, 680 random values 9e-10); 2 source defects documented (r4**b4 read as r4*b4; missing D_h of stator friction added as input) (Claude Sonnet sub-agent, 9 min) |
| 2026-10-31 | C-450 `CSL-0329` | orc_solar_complex imported (CoolSolve example CSX-033 = EES_ok original): native blocked by new CS-GAP-INDEX-VAR (array index set by an equation; reproduced by the orchestrator, confirms the §8 item of 2026-10-15); runnable variant verified vs EES stored solution (M_dot 2.8e-03, W_net 4.3e-03, eta 1.5e-03, Q_col 2.7e-03; 302/927 variables beyond 1e-3, R245fa-property driven, max 0.125 on DELTAp_hf_ev) — second attempt (Claude Sonnet sub-agent) |
| 2026-10-31 | C-445 `CSL-0324` | zeotropic_hp_propane_isobutane (real propane/isobutane mixtures, 50-section HX profiles with internal pinch, composition sweep; kept apart from CSL-0253 which is pure-fluid) verified vs TESPy CoolProp-HEOS re-run (max 1.8e-09 at 4 compositions; thermopack notebook values within 0.95 % COP); EES-language Tmix_ph inversion for speed (13.7 min → 7 s); note: a string value in .initials overrides the model's fluid$ (unverified) (Claude Sonnet sub-agent) |
| 2026-10-31 | C-139 T-REVIEW | taxonomy v0.3 proposal for 299 models written to docs/taxonomy_v0.3_proposal.md (6 splits, ~15 misfiled models, PV merged into solar, split rule ~20); not applied, maintainer decides (Claude Sonnet sub-agent) |
| 2026-10-31 | C-451 `CSL-0158` | T-RECHECK: blocked → verified; COLEBROOK, ARRAY-ARG, PI-FUNCTION, IMPLICIT-PROC closed on 0.4.0; StringPos rewritten per the register decision of 2026-10-12; native gas file vs EES stored 44/48 within 6.2e-04; gas _coolsolve variant deleted; liquid-line native still blocked by CS-GAP-PROP-HQ (Claude Sonnet sub-agent, 5 min) |
| 2026-10-31 | C-452 → `CSL-0262`, `CSL-0131` | T-RECHECK: CSL-0131 blocked → verified (Hughmark implicit body rewritten as explicit bisection, as the source's Brent solve; 130 values vs LaboThapPy re-run, max 2.2e-05; variant deleted); CSL-0262 stays blocked (lookup cell writes remain unsupported by decision — the closed CS-BUG-LOOKUP-WRITE only added a warning; suggestion: an open CS-GAP-LOOKUP-WRITE row) (Claude Sonnet sub-agent, 4 min) |
| 2026-10-31 | C-447 `CSL-0326` | thermosyphon_hx translated (LaboThapPy HexThermosyphon: 61-row bank, ESDU limits, 3421 eq. + 3-row companion): FAILING — CoolSolve does not converge the coupled CALL-in-DUPLICATE system (also after the CS-BUG-PROC-NEG-POW rewrite and full inlining); correlations checked standalone, source example values in the README; candidate for the maintainer (keep as failing or drop) (glm, 2 rounds) |
| 2026-11-01 | Review `CSL-0202` | failing → verified (adapted): the 5 cm inlet orifice chokes below the fresh-charge flow (no solution); author's commented area 0.004601 m² used; 43/50 stored EES values within 1e-3 (max 9.65e-4), the 7 others are the area and the non-physical stored throat state; .sol added (Claude Code) |
| 2026-11-01 | Review `CSL-0275` | failing → verified (adapted): redundant identity of exercise 3 commented out in the main file, `_coolsolve` variant removed (identical .sol); "EES drops redundant equations" claim corrected (Claude Code) |
| 2026-11-01 | Review `CSL-0078` | failing → verified (adapted): import-added assignments of P_ev, P_cd, M_dot_r removed; internal power on the swept flow (first-law gap of 124 W in the original, also in EES); converges from CoolProp-consistent .initials (Try Harder from the EES values); vs EES 7.888 COP −2.2 %, W +5.6 % (power fix + EES R407C cp −10 %); `_coolsolve` variant and its tables removed (Claude Code) |
| 2026-11-01 | Review `CSL-0319` | modified → verified: R407C gap traced to EES 7.458 (CoolProp pseudo-pure and R32/R125/R134a mixture model agree within 1.5e-4; EES refrigerating effect −12 %); balances and Carnot limits checked (Claude Code) |
| 2026-11-01 | Review `CSL-0326` | stays failing: iteration-0 SingularJacobian = CS-BUG-PROC-NEG-POW, root cause (AD of x^y, x<0) fixed on CoolSolve branch `fix/ad-pow-negative-base` (b26946d, with the garbled singular-Jacobian dump fix and tests); translation unit errors corrected; single-phase rows match an instrumented LaboThapPy re-run within 0.6 %; two-phase rows degenerate (CHF used as operating flux) (Claude Code) |
| 2026-11-01 | Review `CSL-0312` | stays failing: LMTD guard bug corrected; LM stalls at a local minimum (2.2e5 → 6.2e3, damping saturated), Try Harder > 20 min; no cycle reference; maintainer may drop (Claude Code) |
| 2026-11-01 | Review `CSL-0155` | stays failing: Try Harder residual 369 (main) / 0.37 (fix branch); frost latent-heat sign corrected (first law); forcing the wet regime does not converge either; hints in README (Claude Code) |
| 2026-11-01 | 2nd review `CSL-0326` | failing → verified (adapted): CHF-as-HTC boiling replaced by forced convection + Rohsenow capped at the CHF, continuity velocities, nozzle, marching row states, operating-limit units (fluxes) and explicit FUNCTION; full model (4597 eq., 3599-var block) converges from initials of a row-by-row marching; balances 1.4e-6 W; = marching to 1.7e-6 (Claude Code) |
| 2026-11-01 | 2nd review `CSL-0312` | failing → verified (adapted): 13 source/translation errors corrected (Amalfi G/k/Bo, R1233zd(E) surface tension missing in CoolProp → Kondou 2015, friction ×1000, amplitude, conductivity constants, expander su2, trig in radians, water-node sign …); converges in 57 iterations; balances ≤ 2e-8 W (Claude Code) |
| 2026-11-01 | 2nd review `CSL-0155` | failing → blocked (new `CS-GAP-USER-STRING-FUNC`) + verified `_coolsolve` variant: frost sign, heater balance, condenser driving temperature (no physical root before), fan-curve spurious root; air side = EES stored (Claude Code) |
| 2026-11-02 | C-460 T-TRIAGE | TESPy 19425523 → dev (v0.12, 166 commits): mostly API/deprecations; no doctest reference value of a translated component changed → no re-check; CSL-0323 FuelCell heat sign error confirmed upstream (not fixed); 2 new rows: TSP-053 EquilibriumSeparator (merged into CSL-0313 by the orchestrator, novelty), TSP-054 McAdams viscosity (merged → CSL-0130) (glm 7 min) |
| 2026-11-02 | C-461 T-TRIAGE | LaboThapPy branches since f03f7f47 (Elise 19, Basile_Chaudoir 62 commits, Titouan_Janod): 8 new rows LTP-075…082 (1 todo: LTP-078 curved-duct/helical-coil HTC → C-480; 3 merged, 3 duplicate, 1 discarded); impact: CSL-0125 pump similarity (efficiency at the similar point, Elise 8514bf89) and CSL-0130 two-phase property fallback fix → re-checks C-481/C-482; CSL-0111/0131 refactors only (no card) (glm-5.3-flash-free 10 min) |
| 2026-11-02 | C-480 `CSL-0330` | curved_duct_htc (helical/spiral-coil and rectangular-duct HTC: Ito, Schmidt, Facão-Oliveira, Di Piazza-Ciofalo, Shah-London + Gnielinski; 7 functions) from the unmerged LaboThapPy branch Basile_Chaudoir@98b78ebd, verified vs Python re-run (13 values, 2.9e-13); 2 source errors fixed and documented (curvature ratio Dh/2*R typo, Gnielinski tuple misuse) (glm 17 min) |
| 2026-11-02 | C-482 → `CSL-0130` | T-RECHECK vs LaboThapPy origin/Elise 9364dfc6: real fix of compute_two_phase_density (in-situ αρv+(1−α)ρl instead of 1/(α/ρv+(1−α)/ρl)) → model adapted (1 equation, 12 demo values change, pinned-source result kept as comparison), verified vs branch recomputation (40 values, 7.9e-12); pipe_DP call scheme already as pinned (glm 11 min) |
| 2026-11-02 | C-483 → `CSL-0316` | T-RECHECK: two-phase bend density adapted to the upstream fix (as CSL-0130): 3 of 95 values change (rho_mix_C +10.8 %, dP_C −9.8 %), verified vs branch recomputation (3.2e-13); still verified (adapted) (glm 7 min) |
| 2026-11-02 | C-490 T-TOOL | tools/move_model.py (single move or plan CSV, dry run, git mv / plain move, renames, previous_paths, link rewrites, --declare-new, rebuild): tested by dry run + byte-identical round trip; documented in docs/taxonomy.md §6 and README (glm 13 min) |
| 2026-11-02 | C-491 T-PLAN | docs/taxonomy_v0.3_plan.csv (110 moves, all IDs checked), docs/taxonomy_v0.3_categories.md (11 new keys, solar rename, version bump text), dry run appended to the proposal (6 files / 16 link rewrites); nothing applied; CSL-0326 → condensers_evaporators and the `solar` key to confirm (glm 6 min) |
| 2026-11-02 | C-237 `CSL-0331` | engine_cylinder_count imported (TM-0236, MCI TP2 Ex3: cylinder count solved with CEIL, H2 combustion with O2 + recirculated water): native blocked by new CS-GAP-HEATING-VALUE (LowerHeatingValue(H2), reproduced by the orchestrator), runnable variant with the LHV from formation enthalpies (+0.012 % vs EES) verified vs EES stored solution (43 vars, max 1.2e-04); kPa/kJ/K converted by hand (glm 11 min, re-dispatch) |
| 2026-11-02 | C-484 → `CSL-0327`, `CSL-0328`, `CSL-0326` | T-RECHECK after the CS-BUG-PROC-NEG-POW fix (CoolSolve 07bf9dc): faithful x^n powers restored (products kept only where the source writes them or SQRT(0) needs a guard), .sol identical (byte-identical; CSL-0326 main within 6.5e-10); CSL-0155 wording updated (glm, 2 rounds) |
| 2026-11-02 | CSL-0217 solver pipeline | regression found with CoolSolve 2dc1367 (and the build of 2026-11-01): CSL-0217 failed (MaxIterations, block of 27) since b26946d (CS-BUG-PROC-NEG-POW fix — Newton used to stop on a NaN derivative and TrustRegion found the root); bisected eb797fe OK / b26946d fail; fix: coolsolve.conf solverPipeline = TrustRegion (11 iterations, .sol unchanged with the three builds) (orchestrator) |
| 2026-11-03 | README completeness | done (glm t263): missing template sections added/renamed in the 23 READMEs from in-folder material; orchestrator fixed one false log line (CSL-0120 comments are still French); build_index 0 errors |
| 2026-11-03 | T-RECHECK CSL-0125 | done (glmfree t256): mode_MN adapted to upstream Elise 8514bf89 (eta at the similar flow, NPSH_r x N^2), default point and the three .sol unchanged, verified 4.8e-10 against the fixed source; CS-GAP-INTERP-EXTRAP evidence added |
| 2026-11-03 | T-VERIFY python refs | done (glmfree t265): 96 scripts re-run (CoolProp 8.0.0) -> 20 match, 5 differs (other statement data), 16 not-comparable, 26 duplicate-of, 17 not-runnable, 12 no-model; no model bug; R07E02 vs CSL-0029 re-checked by the orchestrator (other pressures and eta definition); exam scripts anonymised |
| 2026-11-03 | T-MOVE taxonomy v0.3 | done: `move_model.py --plan docs/taxonomy.md` (259 folders `git mv`, 29 links in 12 files, `taxonomy.json` v0.3, `redirects.csv`), `docs/taxonomy.md` §1 and README tree updated; `build_index.py` 0 errors; `test_models.py` 314 targets (277 main + 37 variants), 0 failure (CoolSolve 0.4.0, CoolProp 75af7816). Not committed |
| 2026-11-05 | T-FUNC TM-0480 → CSL-0079, BrineProp consolidation | done (Claude Opus 5.5, maintainer request: one library, simple and correct): `CSL-0079` rewritten as one SI function `BrineProperty` (tables `BrineSolutions`, `BrineCoefficients`) with `BRINEPROP` and the new `BRINEPROP2` as wrappers keeping the EES signatures and units; verified against the `CSL-0116` stored solution (6 values, ≤ 3.6e-10) and the glycol-loop one (3, ≤ 4.77e-10), same values as the EES procedures; surplus `ENDIF`s (P008 in every includer) gone; `CSL-0072` (2 files) and `CSL-0078` include it instead of their copies (6 + 3 table files removed); `CSL-0161` includes it (EG branch corrected `k_w` → `k_f_w`, runnable); `CSL-0116` includes it and goes `blocked` → `failing` (missing catalogue table `ZH38K4E-TFD`); CoolSolve `CS-GAP-CONVERT-MILLI` (`milliPa`) for the EES text of `Brineprop2.LIB` |
| 2026-11-08 | Review + regression | session review: maintainer commits `d846501`…`fd2a6ef` (taxonomy v0.3, `CSL-0332` HX function, `$INCLUDE` re-checks, BrineProp) taken in — 303 models (284 verified / 18 blocked / 1 failing `CSL-0116`), 623 functions; full regression 320 targets (284 main + 36 variants), 0 failure (CoolSolve `main` @9c8a3a4, CoolProp 8eb3b778); `build_index` 0 errors, `backlog_stats` clean; stuck worker tasks t264/t266 aborted |
| 2026-11-08 | C-500 | T-VERIFY python refs 2022-2023/ + Aout 2022 (82 scripts, CoolProp 8.0.0): 26 match (28 models, `C-500.csv/.md`) / 6 differs (Otto+Diesel statement data, 14-bar-extraction Rankine vs `CSL-0029`, first-law turbine; two script-side CoolProp-vs-JANAF reference errors — `CSL-0046` matches the textbook 962 K, the script is 48 K low) / 3 no-model / 10 not-comparable / 36 duplicate-of / 1 NumPy-2 not-runnable; **C-501 upgrades: `CSL-0210` (−258.05 kJ) and `CSL-0230` (−155.56 kJ) now match**; `code_base Q_COP` anonymised ("exam script COP") |
| 2026-11-08 | C-503 | T-VERIFY python refs Exam janv 2020 (146 scripts): one randomised tri-generation question set (`ThAp_R12E01` family) — 74 duplicate-of their `_corr` / 60 no-model (assembled system, no library counterpart, as C-501) / 12 not-runnable; glmfree lane CSV reviewed, 3 scripts re-run as spot-checks, adopted with a new `C-503.md`; fully anonymised; no entries, no import cards |
| 2026-11-08 | C-502 | `other-tool` verification check + reference line + README *Verification* paragraph applied to the 28 matched models (C-501's 20 + `CSL-0210`, `CSL-0230`, `CSL-0182`, `CSL-0055`, `CSL-0065`, `CSL-0228`, `CSL-0229`, `CSL-0248`); no `differs` row indicted a model; `build_index` 0 errors. **B-21 closed** |
| 2026-11-09 | G-1a `CSL-0333` | Added *greenhouse_steady_state* — T-TRANSLATE from the Greenhouses Modelica library (Q. Altes-Buch, BSD-3): night design point of a Venlo greenhouse, all correlations flat per m²; verified vs an independent scipy fsolve re-implementation (28 quantities, max rel 3.6e-5); new subcategory `buildings/greenhouses` (taxonomy.json children added) |
| 2026-11-09 | G-1b `CSL-0334` | Added *greenhouse_climate_dynamic* — 10-state climate model (air/canopy/cover/floor/5 soil/moisture), weather + set-points from an hourly lookup table (Brussels TMY 10–15 Dec of the source library), P-controlled pipe heating and vents; verified vs independent RK4 (h=30 s): temperatures ≤ 0.0073 K, VP ≤ 0.6 Pa over 145 rows; fixed step 120 s (automatic step unstable) |
| 2026-11-09 | G-1c `CSL-0335` | Added *greenhouse_heating_pipe_dynamic* — same climate core + 5-cell finite-volume pipe rail (eq. 28 of the paper) with weather-compensated T_su/ṁ schedule in the lookup table; verified vs independent RK4: pipe cells ≤ 0.004 K, T_air ≤ 0.045 K; fixed step 60 s (moisture-state accuracy) |
| 2026-11-10 | review `CSL-0333`–`CSL-0335` | Floor balance was missing −q_rad_flr_cov (long-wave to the cover). Corrected in the three models, re-solved, re-checked (scipy for the steady point, max rel 1.1e-11; RK4 for the two trajectories). README result ranges rewritten from the new hourly tables. |
| 2026-11-11 | C-520/B-22 prep | New source `sources/ees_library` (maintainer's `~/Nextcloud/thermo_models/EES_library/`, the F-Chart EES example set): all 122 EES files read and triaged (`inventory.csv`/`curation.csv`/`make_inventory.py` + README review table) — 38 `todo` (5 high / 13 medium / 20 low), 79 feature/animation demos discarded, 4 duplicates, 1 merged companion; four new gaps surfaced for the register (diagram windows, `$Complex`, `$Vector2D`, EES solid-property functions). Licence largely resolved: F-Chart's official EES-Community/ees-examples repo is **MIT** and matches 113 of the 121 files; it also holds 366 unseen files (331 distinct: Nellis & Klein heat-transfer set, ACHP absorption set, statics, ice properties) plus `ees-examples-raw.zip` (280 `.eez` binary originals = stored solutions, tables, provenance) → card C-519. Batch B-22 proposed, awaiting the maintainer's table review. Domain-expansion exploration (B-23) first instalment written in `sources/domain_expansion/README.md`. Nothing committed. |
| 2026-11-12 | C-512 `CSL-0336` | Added *blasius_flat_plate* (EEL-025, dynamic): native file blocked by new `CS-GAP-NAME-PRIME` (EES derivative names use a backtick; CoolSolve rejects `` ` `` and `'`; reproducer re-run by the orchestrator); runnable variant verified vs the EES stored solution (16 common variables, 4 differ at rtol 0.001, max 2.91e-03 on air viscosity; `w` at η=5 within 1.92e-4). Worker minimax (t268); orchestrator re-ran compare_solution, fixed the native file (apostrophes restored to the source backticks) and the CSL-0101 back-link wording. von Karman (EEL-121) still open on this card. |
| 2026-11-12 | C-515 `CSL-0337` | Added *supermarket_cooling_bypass* (EEL-110, Klein & Al-Habdan, CAEE 1993): English units converted by hand; native file blocked by `CS-GAP-PSYCHRO-SAT`; runnable variant verified by the orchestrator against the stored solution (T[3] 1.2e-3, Q_C 1.9e-3, Q_H 1.0e-3; humidity ratios ≤ 0.45 %; enthalpies offset by a near-constant ~17.8 kJ/kg dry air). Not the R744 booster `CSL-0145`. Worker glm (t267); headers shortened on review. |
| 2026-11-12 | C-512 `CSL-0338` | Added *von_karman_viscous_pump* (EEL-121, dynamic, level 3). Native file blocked by `CS-GAP-NAME-PRIME` and new `CS-BUG-UNARY-POW` (CoolSolve reads `-x^2` as `(-x)^2`; reproducer `x=3`, `y=-x^2` gives 9, re-run by the orchestrator). Variant writes `-(g^2)`. Compared with the EES stored solution: 11 common variables, only `Obj` differs (stored objective is stale: it is not `|f|+|g|` of the stored f and g). Wall slopes 0.51023 and −0.61593. Worker minimax (t270, 98 min); headers shortened on review. Card C-512 closed. |
| 2026-11-12 | C-513 `CSL-0340` | Added *transient_conduction_plane_wall* (EEL-117). Radians converted by hand. Native file blocked by `CS-BUG-UNARY-POW` (`-zeta^2` in the series); variant writes `-(zeta^2*Fo)`. 69 stored variables agree (0 differ at rtol 0.001, max 6.3e-7). New `CS-BUG-ERF-WARNING`: `erfc` computes correctly (erfc(1)=0.1573) but warns "Unknown function". Worker minimax (t271, 7 min). EEL-009 still open. |
| 2026-11-12 | C-513 `CSL-0341` | Added *conduction_2d_square_plate* (EEL-009). Native file blocked by `CS-GAP-INDEX-VAR` (`T[N+1,j]`); variant writes the indices 26 and 25. 730 stored temperatures agree (0 differ at rtol 0.001). Worker minimax (t272, 8 min). Card C-513 closed. |
| 2026-11-12 | C-514 `CSL-0339` | Added *gas_spring_oscillator* (EEL-058, helium, verified). Units converted by hand (kPa, K, cm). Inputs missing from the equations window (`L_o` = 5 cm, `k_friction` = 0.01, `G$` = Helium) restored from the stored solution. 18 common variables, 0 differ at rtol 0.001, max 5.78e-05 on `c_v`. The stored EES run stops at 2.57 s. GLM was aborted after 2.5 h on the z.ai quota; minimax (t273, 16 min). Orchestrator removed related links to the boundary-layer models. EEL-106 still open. |
| 2026-11-14 | C-517 `CSL-0343` | Added *lumped_capacitance_cooling* (EEL-049, dynamic, level 1). Native file blocked by new `CS-GAP-INTEGRAL-2ARG` (two-argument table-based `INTEGRAL(f, t)`; reproducer re-run). Variant uses explicit limits. 12 stored variables, 2 differ (T 4.8e-3, dTdt 6.7e-3); `T_exact` agrees to 1e-12. Worker minimax (t275). Orchestrator moved the inventory reason out of the authors cell and dropped the gas-spring back-link. |
| 2026-11-14 | C-514 `CSL-0342` | Added *spring_piston_helium_dynamic* (EEL-106, helium, verified). Units converted by hand (kPa, K, kN·s/m). Not the steady water exercise `CSL-0210`. Re-solved at the stored stop time 0.721 s: 722 table rows, worst relative difference 0.49% on `x` and 0.80% on `P`; early times within 0.1%. The stored EES table stops at 0.721 s while `time_final` is 1 s. Animation objects dropped, no new gap. Worker glm (t274, 11 min). Orchestrator renamed the spring constant in the force balance from `k` to `K`. Card closed. |
| 2026-11-14 | C-517 triage | Equation diff only, no new model. EEL-080 duplicate of `CSL-0130` (Churchill formula confirmed in `f_Churchill`). EEL-095 duplicate of `CSL-0001`. Merged, not imported: EEL-059 → `CSL-0204`, EEL-063 → `CSL-0002`, EEL-083 → `CSL-0310`, EEL-096 → `CSL-0001`, EEL-108 → `CSL-0191`. EEL-115 left todo (isenthalpic R134a throttle, no valve counterpart). Worker minimax (t276, 6 min). |
| 2026-11-14 | C-517 triage | Second batch, no new model. Merged, not imported: EEL-036 → `CSL-0101` (the laminar flat-plate Nusselt number is already there), EEL-097 → `CSL-0143`, EEL-101 → `CSL-0162`. EEL-024 left todo (band fraction absent from `CSL-0107`). EEL-014 put back to todo: the worker showed an ideal generator and no rectifier, which is a simpler cycle than `CSL-0249`, not the same model. Worker minimax (t278, 3 min). |
| 2026-11-14 | C-517 `CSL-0344` | Added *r134a_heat_pump_effectiveness* (EEL-026, steady, level 2, verified). Evaporator and condenser are effectiveness-capacitance exchangers, so the cycle temperatures float with outdoor air. kPa/kJ converted by hand. After the R134a reference-state shift (+148.1 kJ/kg, +0.796 kJ/kg-K), the only difference above 0.001 is `T[1]` at 1.28e-3. Worker glm (t277, 9 min). |
| 2026-11-14 | C-517 `CSL-0345` | Added *r134a_isenthalpic_throttle* (EEL-115, steady, level 1). Stagnation enthalpy and equal-area continuity; not the metering valves or the isentropic nozzle. The stored EES run is R1234yf at 1000/100 kPa and is the variant; the main file is the file's default fluid R134a with the same equations. Energy balance closes. Outlet temperature differs by 1.45 K (EES R1234yf tables vs CoolProp). Worker minimax (t279, 5 min). |
| 2026-11-14 | C-517 `CSL-0346` | Added *blackbody_band_fraction* (EEL-024, steady, level 1, verified). Planck integral between 0.3 and 0.7 µm at 5000 K. 7 common variables, 0 differ; `f_1_2` agrees to 4.9e-6. Diagram inputs copied into the equations. Related to `CSL-0107`. Worker glm (t280, 9 min). |
| 2026-11-14 | C-517 triage | EEL-034 left todo. It is a refrigeration compressor map on `INTERPOLATE2D` (evaporating and condensing temperature), with no equation in common with the centrifugal air map `CSL-0035`. Still blocked by `CS-GAP-INTERP2D`. Worker glm (t282). EEL-105 discarded: `sonic_v.ees` says the built-in SoundSpeed replaces the function, and CoolSolve rejects the zero-argument `UnitSystem()` call. |
| 2026-11-14 | C-517 `CSL-0347` | Added *nh3h2o_absorption_ideal* (EEL-014, steady, level 2). Ideal generator, no rectifier, pump work neglected. External NH3H2O procedure replaced by built-in calls. Compositions within 2.4%, COP 2.8% (0.322 vs 0.331), condenser heat 9.0%; absolute enthalpies are a different reference state. Energy balance closes. Related to `CSL-0249`. MiniMax was aborted on the rate limit; worker glm (t283, 16 min). |
| 2026-11-14 | C-518 gaps | Registered `CS-GAP-DIAGRAM-WINDOW`, `CS-GAP-COMPLEX` and `CS-GAP-VECTOR2D`. Reproducers re-run: `$Complex` and `$Vector2D` are ignored and the names become ordinary unknowns. No solid-property row: `solid-liquid_props.ees` is covered by `CS-BUG-INCOMP-SOLIDS` and the incompressible-fluid gaps. Worker glm (t284, 4 min). |
| 2026-11-14 | C-519 triage | Inventory of `ees-examples/uncategorized` only (51 files, `EEX-001`–`EEX-051`). 15 discarded, 10 duplicate, 26 todo. The worker had marked seven textbook exercises duplicate of a library model that is a different system; those were put back to todo (conveyor belt, ammonia freezer, acetylene flame, two-heater Rankine, CD nozzle, crossflow performance). Nothing imported. Worker glm (t286, 8 min). |
| 2026-11-14 | C-519 triage | First 40 `Case_Study` files, `EEX-052`–`EEX-091` (`2-d_conduction.ees` through `ex4_11.ees`). 5 discarded, 6 duplicate (the files already imported as `CSL-0336`, `CSL-0341`, `CSL-0343`, `CSL-0344`, `CSL-0345`, `CSL-0347`), 29 todo. The open rows include double-effect and GAX absorption cycles. Nothing imported. Worker glm (t287, 9 min). |
| 2026-11-14 | C-519 triage | Next 40 `Case_Study` files, `EEX-092`–`EEX-131`, ending at `example_10.5-2`. 38 todo, 2 marked duplicate and put back to todo: the nitrogen liquefier exchanger is not `CSL-0002`, and the solar UV band is an application of `CSL-0346`, not the same run. Open rows include a LiBr heat transformer. Nothing imported. Worker glm (t288, 11 min). |
| 2026-11-14 | C-519 triage | Next 40 `Case_Study` files, `EEX-132`–`EEX-171` (`example_10.5-3` through `example_2.10`). 40 todo, nothing discarded or duplicate. The slice is radiation networks, gas mixtures, psychrometrics, combustion, chemical equilibrium, nozzles, and cryogenic conduction. Nothing imported. Worker glm (t289, 7 min). |
| 2026-11-14 | C-519 triage | Next 40 `Case_Study` files, `EEX-172`–`EEX-211` (`example_2.11` through `example_4.1`). 40 todo. Fins, composite walls, tanks, and cryogenic conduction. Two extra copies of the radiant window stay open rather than discarded. Nothing imported. Worker glm (t291, 9 min). |
| 2026-11-14 | C-519 triage | Next 40 `Case_Study` files, `EEX-212`–`EEX-251` (`example_4.2` through `example_6.6-1`). 38 todo, 2 duplicate: the rigid-tank water entropy change is `CSL-0243` (`EEX-249`), and the steam-turbine isentropic efficiency is `CSL-0174` (`EEX-251`). Nothing imported. Worker glm (t292, 9 min). |
| 2026-11-14 | C-519 triage | Next 40 `Case_Study` files, `EEX-252`–`EEX-291` (`example_6.6-2` through `example_8.2-1`). 40 todo. A blackbody call at 20 K was marked duplicate of `CSL-0346` and put back to todo: it calls `BlackBody()`, it does not integrate Planck's law. Nothing imported. Worker glm (t293, 8 min). |
| 2026-11-14 | C-519 triage | Next 40 `Case_Study` files, `EEX-292`–`EEX-331` (`example_8.2` through `example_9.7`). 40 todo, nothing discarded or duplicate. Nothing imported. Worker glm (t294, 10 min). |
| 2026-11-14 | C-519 triage | Last named `Case_Study` window, `EEX-332`–`EEX-367` (`example_9.9` through `tungsten.ees`). 26 todo, 6 discarded (guess, plot, curve-fit, shooting-method, and interpolation demos, plus a byte-identical gas-spring copy), 4 duplicate: `gas_spring.ees` and `spring.ees_2.ees` are `CSL-0339`, `spring.ees` is `CSL-0342`, `supermkt.ees` is `CSL-0337`. Eighteen files between `ex9_6.ees` and `example_10.1-1.ees` were skipped by the earlier 40-file window. Nothing imported. Worker glm (t296, 11 min). |
| 2026-11-14 | C-519 triage | The 18 skipped `Case_Study` files, `EEX-368`–`EEX-385` (`example_1-2` through `example_10-7`). 18 todo. `Case_Study` is now fully inventoried. Nothing imported. Worker glm (t297, 6 min). |
| 2026-11-14 | C-519 triage | `Diagram_Window`, `Directives`, and `Plots`, `EEX-386`–`EEX-433`. 9 todo, 37 discarded (GUI, plot, and directive demos with no physical system), 2 duplicate of the isenthalpic throttle `CSL-0345` (`diagrmw.ees`, `plot_in_diagram.ees`). The open rows include a gas turbine, a counterflow exchanger, and a 2-D conduction series. Nothing imported. Worker glm (t298, 8 min). |
| 2026-11-14 | C-519 triage | Remaining feature folders, `EEX-434`–`EEX-479`. 8 todo, 34 discarded, 4 duplicate: the plane-wall series is `CSL-0340`, the Churchill function is `CSL-0130`, the cooling sphere is `CSL-0343`, and the methane flame-temperature sweep is the complete-combustion branch of `CSL-0150`. Every plain-text `.ees` file in the clone is now inventoried. Nothing imported. Worker glm (t300, 8 min). |
| 2026-11-14 | C-519 triage | Matched all 280 `.eez` members of `ees-examples-raw.zip` to inventory rows by folder and filename. `companion_files` holds the zip path and `stored_solution` is `yes` on those rows. No ambiguous names and no member left over. The worker's rewrite duplicated 18 ids; the match was rebuilt from the merged inventory before merging. Nothing imported. Worker glm (t301, 2 min). |
| 2026-11-14 | C-519 `CSL-0348` | Added *fuel_element_sphere* (EEX-011, steady, level 3, blocked). 50-node spherical fuel element with exponential generation, cladding, and convection. Native file blocked by `CS-GAP-NAME-PRIME`, new `CS-GAP-LINE-CONTINUATION` (`&`), and `CS-GAP-INDEX-VAR` (`T[N]`). The variant renames the backtick symbols, joins the continued lines, and writes the fixed index 50. Stored temperatures are stale (all 1). The grid and resistances: 60 common, 0 differ, worst 3.6e-10. Energy balance closes to 2.2e-5. Worker glm (t302, 18 min); merged after the quota reset slipped to 22:33. |
| 2026-11-15 | C-519 `CSL-0349` | Added *circular_fin_transient* (EEX-448, dynamic, level 2, blocked). 11-node circular fin, 0.5 W at the base, convection to air at 20 °C, 50 s. Native file blocked by `CS-GAP-INTEGRAL-DUPLICATE` and `CS-GAP-INDEX-VAR`. The variant writes the 11 integrals one by one and uses `T[11]`. No stored solution. Energy balance closes to 3.4e-13 J. Weak links to the steady fin-efficiency library and the plane-wall series were removed. Worker minimax (t307, 15 min). |
| 2026-11-15 | C-519 EEX-023 | Left the air-heater tube as todo. The example calls `PipeFlow_N` and `PipeFlow_n_Local`; those procedure bodies are not in the examples clone, so the correlation was not guessed. No model. Worker glm (t309, 3 min). |
| 2026-11-15 | C-519 `CSL-0350` | Added *curzon_ahlborn_max_power* (EEX-036, steady, level 2, verified). Endoreversible Carnot engine at the Lagrange optimum, with conductances converted from kW/K to W/K. Efficiency matches `1 - sqrt(T_L/T_H)` to 3.3e-11 absolute, and the energy balance is 0. Re-solved: 17 equations satisfied, max residual 2.7e-8. No Min/Max search. Worker glm (t310, 9 min). |
| 2026-11-15 | C-519 `CSL-0351` | Added *butane_tank_blowdown* (EEX-021, dynamic, level 1, verified). Rigid tank of n-butane emptied as saturated liquid over 20 min. `Phase$(T,v)` rewritten as `Phase$(P,h)` of the same state. Re-solved and compared with the stored solution: 20 common, 3 differ. `P` and `P_1` differ by 1.7e-3 and 1.8e-3 (equation of state). `P_kPa` is the kPa-to-Pa scale of the comparison tool. Worker glm (t311, 10 min). |
| 2026-11-15 | C-519 `CSL-0352` | Added *nh3h2o_absorption_two_stage* (EEX-077, steady, level 3, blocked). Two-stage ammonia-water absorption cycle with condensate precooling. Native file blocked by new `CS-BUG-PROP-QLIMIT` (a quality unknown at the saturation limit stops the solve; the reduced reproducer fails the same way). The variant changes only the two state-25 calls to the enthalpy pair. COP 0.479 versus 0.496. The dilute mass fraction `x[19]` is 0.0097 versus 0.021, so the status stays blocked. Whole-cycle balance closes to 1.6e-6 W. Worker glm (t312, 25 min). |
| 2026-11-15 | C-519 `CSL-0353` | Added *bent_beam_actuator* (EEX-019, dynamic, level 3, blocked). Six-node Joule-heated bent beam, 25 ms. Native file blocked by `CS-GAP-INTEGRAL-DUPLICATE`, `CS-GAP-LINE-CONTINUATION` and `CS-GAP-INDEX-VAR`. The variant writes the six integrals, joins the continued lines and uses index 6. Temperatures converted from kelvin to °C. Compared with the stored solution: 64 common, 5 differ, all five the nodal rates at 9.07e-3. Temperatures and the apex displacement agree. Worker glm (t313, 15 min). |
| 2026-11-15 | C-519 `CSL-0354` | Added *nh3h2o_absorption_recirculation* (EEX-112, steady, level 3, verified). Single-stage ammonia-water cycle with absorber recirculation and a condensate precooler. The native file solves. COP 0.465 versus 0.467. The poor-solution mass fraction is 0.174 versus 0.180. Heat rates within 1.1 percent. Absolute enthalpies differ by the reference state. `J/g-K` specific heats are a comparison-tool scale, registered as `CS-BUG-COMPARE-JGK`. Worker glm (t314, 10 min). |
| 2026-11-15 | C-519 | EEX-081, the conventional GAX cycle, was left todo. Two long solves of the transcribed file returned no solution. Removing the duplicate `Q[6]=Quality` line left 124 equations and 125 unknowns. No model folder. Worker glm (t315, 44 min). |
| 2026-11-15 | C-519 `CSL-0355` | Added *nitrogen_van_der_waals* (EEX-113, steady, level 1, verified). Nitrogen at P_r = 1.2 and T_r = 1.2. The van der Waals residual on the shipped solution is 2e-13. The stored EES solution is a stale run at P_r = 40; a copy at that pressure matched it with 12 common variables and 0 differences. Temperatures are in °C. Worker glm (t316, 7 min). |
| 2026-11-15 | C-519 `CSL-0356` | Added *ideal_gas_tank_blowdown* (EEX-020, steady, level 1, verified). Adiabatic ideal-gas tank from 100 psi and 20 °C to 14.7 psi. Final temperature −103.647 °C. Compared with the stored solution: 7 common variables, 0 differ. The largest difference is 1.51e-05 on the gas constant. Worker glm (t317, aborted at the quota gate after the files were complete). |
| 2026-11-15 | C-519 `CSL-0357` | Added *earth_effective_temperature* (EEX-012, steady, level 1, verified). Sun-Earth-space radiation network. Effective temperature 6.29 °C. Compared with the stored solution: 19 common variables, 0 differ. The Fahrenheit output was dropped. Worker glm (t318, 7 min). |
| 2026-11-15 | C-519 `CSL-0358` | Added *coated_sensor_oscillating* (EEX-017, steady, level 1, verified). Coated lumped sensor at the stored time of 10 s. Sensor temperature 323.138 °C. Compared with the stored solution: 24 common variables, 0 differ. Trig arguments converted from radians to degrees. Worker glm (t319, 7 min). |
| 2026-11-15 | C-519 | EEX-321, the NO2 diffusion tubes, was left todo. CoolSolve has no `D_12_gas`. No diffusivity was invented and no model folder was created. Worker glm (t320, 3 min). |
| 2026-11-15 | C-519 | EEX-313, the air-water diffusivity, was left todo. CoolSolve has no `ek_LJ` or `Sigma_LJ`. No Lennard-Jones parameters were invented and no model folder was created. Worker glm (t321, 3 min). |
| 2026-11-15 | C-519 `CSL-0359` | Added *effectiveness_limited_max_power* (EEX-302, steady, level 1, verified). Maximum power of an engine limited by boiler and condenser effectiveness. The commented toluene Rankine cycle was left out. Compared with the stored solution: 25 common variables, 0 differ. `CSL-0350` now links to it. Worker glm (t322, 11 min). |
| 2026-11-15 | C-519 `CSL-0360` | Added *nh3h2o_absorption_precooler* (EEX-109, steady, level 3, verified). Single-stage ammonia-water cycle with a condensate precooler. COP 0.493 versus 0.502. The poor-solution mass fraction is 0.286 versus 0.296. The 5.5 percent glide difference is 0.021 K. Worker glm (t323, 9 min). |
| 2026-11-15 | C-519 `CSL-0361` | Added *nh3h2o_absorption_rectifier_heat* (EEX-111, steady, level 3, verified). Rectifier heat is recovered into the rich solution. COP 0.410 versus 0.415. The poor-solution mass fraction is 0.174 versus 0.180. Worker glm (t324, 7 min). |
| 2026-11-15 | C-519 `CSL-0362` | Added *nh3h2o_evaporator_glide* (EEX-107, steady, level 1, verified). Three ammonia-water equilibrium states. Glide 75.1 °C versus 77.5 °C. Desorber pressure differs by 4.3 percent. The shift is the property backend. Worker glm (t325, 6 min). |
| 2026-11-15 | C-519 `CSL-0363` | Added *nh3h2o_absorption_rectifier* (EEX-108, steady, level 3, verified). Base single-stage cycle with a rectifier. COP 0.438 versus 0.447. Rectifier heat 43.3 kW versus 51.4 kW. The poor-solution mass fraction is 0.286 versus 0.296. Worker glm (t326, 11 min). |
| 2026-11-15 | C-519 `CSL-0364` | Added *nh3h2o_absorption_precooler_ua* (EEX-110, steady, level 3, verified). The precooler cycle with UA models on the four corners. COP 0.488 versus 0.495. The poor-solution mass fraction is 0.285 versus 0.294. `LMTD_F` computes and warns that the name is unknown. Worker glm (t327, 11 min). |
| 2026-11-15 | C-519 `CSL-0365` | Added *sackur_tetrode_entropy* (EEX-160, steady, level 1, verified). Helium at 26.85 °C and 1 atm. The Sackur-Tetrode value matches the formula to 3e-13 and the database entropy to 1e-6. The stored solution is a stale 1000 K run; a copy at that point matched. Worker glm (t328, aborted at the quota gate after the files were complete). |
| 2026-11-16 | T-RECHECK `CSL-0150` | *adiabatic_flame_dissociation* verified with CoolSolve 0.4.0@9990291 (branch `feat/equation-scaling`: `CALL CHEM_EQUIL`, NASA-Glenn species, option `enableEquationScaling`): `T = T_adiab` passed to `CHEM_EQUIL` (units of the model), new `coolsolve.conf` with `enableEquationScaling = true` (the flame block of 45 unknowns stalls without it), native `.sol`; shipped case 1776.08 °C; the EES stored run is the fuel oil at e = 0 and 1 atm (its CH4 records are stale): T_adiab 2412.01 K vs 2417.129 K (−0.21 %), ntot −0.02 % (the README's former "inconsistent ntot" caveat is that run's per-kg value); README explains the author's fuel-oil puzzle (the LHV branch omits the dissociation energy). Depends on CoolSolve `feat/equation-scaling` being merged: with `main` the key is unknown and the flame block fails. `test_models.py CSL-0150` OK; `build_index` 0 errors. Uncommitted, for the maintainer |
| 2026-11-17 | T-RECHECK CoolSolve 0.5 | The 27 blocked models were checked against the gaps closed in 0.5. Three native files now solve and are **verified**: `CSL-0264` *temperature_pressure_effects_dissociation* (`CS-GAP-CHEM-EQUIL`; EES point at 3000 K, `x_NO2` 9.41e-02, NASA-Glenn vs JANAF), `CSL-0278` *vehicle_exhaust_emissions* (`CS-GAP-FLUIDS-NASA-SPECIES`; `molarmass(NO2)`, max 3.13e-05, variant removed), `CSL-0331` *engine_cylinder_count* (`CS-GAP-HEATING-VALUE`; `LowerHeatingValue(H2)`, max 1.21e-04 excluding the blank-units `r` row, variant removed). The other 24 stay blocked on gaps that 0.5 did not close. CoolSolve 0.5.0@793f378. |
| 2026-11-21 | C-519 `CSL-0367` | Added *liquid_oxygen_dewar_resistances* (EEX-372, Nellis & Klein ex. 1.2-1, steady, level 1, blocked). Spherical LOx Dewar: convection, liner conduction, contact, insulation and linearised radiation resistances, plus the boil-off rate. Native file blocked by `CS-GAP-NAME-PRIME` and `CS-GAP-LINE-CONTINUATION`; the variant compared with the stored solution: 22 trusted records, 0 differ (4 stale stored records documented). Figure: heat leak versus insulation thickness. Worker mimo (t330, 11 min). |
| 2026-11-21 | C-511 `CSL-0366` | Added *chemical_equilibrium_octane_methods* (EEL-029 added; EEL-069, EEL-030, EEL-077 merged; steady, level 2, verified). Octane + 120 % air at 1850 K and 1 bar, six species, by the law of mass action (main) and Lagrange multipliers (variant): they agree to 1.16e-7. Main file against the stored solution of `ChemEq.EES`: 28 common, 4 differ, max 2.16e-3 on y_CO (NASA-Glenn vs EES species data). The original `lagrange.ees` pairs the O2 and N2 Gibbs energies with the wrong element rows (its stored y_CO disagrees with `ChemEq.EES`); fixed in the variant. Cross-check with `CALL CHEM_EQUIL` (14 species): the six species within 0.6 %. `ChemEq_converge` (convergence demo) and `min_G` (`CS-GAP-OPTIM`) are documented in the README only. Worker glm (t329, 43 min). |
| 2026-11-21 | C-519 `CSL-0368` | Added *libr_double_effect_parallel_flow* (EEX-071, Herold, Radermacher & Klein ch. 7, steady, level 3, blocked). Double-effect parallel-flow LiBr-water chiller with UA external and effectiveness internal exchangers. Native file blocked by `CS-GAP-LIBR-PK` (LiBrSSC library). The variant uses the ASHRAE `H_LIBR`/`P_LIBR`/`T_LIBR` routines, the flash as balances and `INCOMP::LiBr` density: 165 common variables with the stored solution, COP within 0.98 %, heat rates within 1.8 %, concentrations within 0.6 %, max 4.9e-2 on solution enthalpies (property formulation). Worker glm (t332, 15 min). |
| 2026-11-21 | T-RECHECK CoolSolve 0.5 baselines (C-522) | Full regression with CoolSolve 0.5.0@b90fef3 (CoolProp 8eb3b778): 101 of 356 targets deviated, all explained (90 `CS-GAP-IDEAL-GAS-MODEL` ideal gases now exactly ideal, 9 qualities 0 → ±100 of `CS-GAP-QUALITY-DOME`, 2 under-converged baselines; the CoolSolve register §9 analysis), no solve failure. All 356 baselines regenerated (199 `.sol` changed, with the `m^3/kg` volume labels); `COOLPROP_BASELINE` = `8eb3b778`. `CSL-0225` *co2_tank_ideal_gas* now matches its EES stored solution (13 common, only the K/°C rewrite of `T` differs; ideal-gas error −9.49 %) and `CSL-0283` *helium_bottle_lox_displacement* too (18 common, 0 differ, max 1.17e-4); READMEs and model.json rewritten. Quality wording of 10 READMEs: card C-523. Orchestrator. |
| 2026-11-21 | C-519 `CSL-0371` | Added *libr_heat_transformer* (EEX-105, Herold, Radermacher & Klein ex. 6.3, steady, level 3, blocked). LiBr-water heat transformer (absorption heat pump type II). Native file blocked by `CS-GAP-LIBR-PK`; the variant (ASHRAE routines, `INCOMP::LiBr` density, flash as balances) against the stored solution: 106 common variables, COP 1.8e-3, heat rates within 5.0e-3, max 4.46e-2 on the small adiabatic-section vapour flow `m_dot[19]` (difference of large enthalpies). All states inside the ASHRAE validity range (absorber 164.5 °C, 1.1 K below the limit). Worker glm (t333, 4 h 28 min including a 4-hour quota pause). |
| 2026-11-21 | C-519 `CSL-0372` | Added *nh3h2o_two_stage_triple_effect* (EEX-079, Herold, Radermacher & Klein ex. 10.2, steady, level 3, verified). Two-stage triple-effect ammonia-water cycle; the native file solves unmodified (initial enthalpies shifted to the CoolProp reference). Against the stored solution: COP 1.7 %, mass fractions within 3.4 %, explained by the NH3H2O backend (rich-solution bubble pressure +4.0 % at identical inputs, as for `CSL-0362`). Energy balance closes to 5.8e-11 W. Worker glm (t334, 42 min). |
| 2026-11-21 | C-519 `CSL-0373` | Added *libr_nh3_combined_triple_effect* (EEX-080, Herold, Radermacher & Klein ex. 10.2b, steady, level 4, blocked). Combined LiBr-water high stage and NH3-H2O low stage, triple effect. Native file blocked by `CS-GAP-LIBR-PK` and new `CS-GAP-FLUIDS-STEAM-NBS` (the EES fluid `Steam_NBS`; reproduced by the orchestrator: "Unknown fluid"). The variant (ASHRAE LiBr routines, NH3H2O kept) against the stored solution: COP 8.5e-3, triple-effect COP 1.9e-2, heat rates within 3.4e-2 (property backends). Worker glm (t335, 50 min). |
| 2026-11-22 | C-519 `CSL-0369` | Added *thermoseed_ablation_sphere* (EEX-374, Nellis & Klein ex. 1.3-1, steady, level 1, blocked). Spherical thermoseed with generation in tissue, closed-form two-material solution and lethal-isotherm lesion radius. Native file blocked by `CS-GAP-NAME-PRIME` and `CS-BUG-UNARY-POW`; the variant against the stored solution: 20 common, 0 differ, max 1.5e-6; energy balance 2.9e-14. Worker mimo (t331, 10 h including the free-quota pauses). |
| 2026-11-22 | C-519 `CSL-0374` | Added *nh3h2o_gax_heat_transfer_loop* (EEX-082, Herold, Radermacher & Klein ex. 11.1b, steady, level 3, verified), the first GAX cycle of the library. Native file unmodified, square 139/139. Compared on a copy at the stored ΔT = 14 K (the file ships 5 K): COP 0.8484 vs 0.8493 (1.1e-3), pressures within 9.6e-3; weak-solution fraction 0.128 off by 8.3e-2 relative (0.01 absolute), explained by identical-input probes of the NH3H2O backends (liquid composition −3.9 %). Energy balance −1.6e-9 W. Worker glm (t336, 3 h 41 min including a quota pause). |
| 2026-11-22 | C-519 triage | 13 `ees_examples` candidates deferred (EEX-023, 042, 043, 056, 065, 070, 076, 231, 243, 335, 339, 352, 357): they call the closed procedure libraries shipped with EES (Heat Transfer & Fluid Flow `PipeFlow_N`…, Compact Heat Exchanger geometry database, Component Library `*_CL`), whose correlations are not published with the examples. New register row `CS-GAP-EES-PROC-LIBRARIES` (P2). Rows stay `todo` with a deferral sentence. Orchestrator. |
| 2026-11-22 | C-519 `CSL-0375` | Added *nh3h2o_gax_branched* (EEX-084, Herold, Radermacher & Klein ex. 11.3, steady, level 3, verified). Branched GAX cycle; native file unmodified, square 156/156; against the stored solution the branch closure is exact and pressures are within 9.6e-3, other deviations explained by the NH3H2O backend as for `CSL-0374`. EEX-083 (ex. 11.2) merged into `CSL-0374`: the same system with ΔT = 0; a CoolSolve sweep figure of COP versus ΔT added there. Worker glm (t338, 17 min). |
| 2026-11-22 | C-511 `CSL-0376` | Added *octane_combustion_humid_excess_air* (EEL-015, steady, level 1, verified): octane with 30 % excess humid air, adiabatic flame 1699.35 °C (1972.5 K, the value the file documents; the stored run holds a degenerate root at 1.44 K). Stoichiometry within 6.1e-4 of the stored solution. EEX-055 duplicate of it (MIT text copy); EEL-057 duplicate of `CSL-0150` (input values only); EEL-068 merged into `CSL-0366` as the verified `_adiabatic` variant (temperature from H_R = H_P at 5 bar, max 7.1e-3, JANAF vs NASA-Glenn). C-511 closed. Worker glm (t339, 13 min). |
| 2026-11-22 | C-519 `CSL-0377` | Added *ammonia_two_stage_desuperheater* (EEX-216, Klein & Nellis ex. 4.4-1, steady, level 2, verified). Two-stage ammonia refrigeration with liquid quench into the desuperheater, the first liquid-injection mixing closure of the library (`CSL-0313` uses a water-cooled intercooler). Against the stored solution: 35 common, 15 differ: six absolute enthalpies by a constant reference offset (+145.5 to +146.1 kJ/kg), saturation quantities within 1.8e-3, five stale records recomputed by hand (within 0.65 %). P-h figure. Worker glm (t340, 11 min). |
| 2026-11-22 | C-519 `CSL-0378` | Added *hydrogen_vehicle_tank_filling* (EEX-217, Klein & Nellis ex. 4.5-1, dynamic, level 2, verified). Filling of a vehicle tank with real-gas hydrogen up to 300 bar, integrated with the (u, v) property pair (CoolSolve evaluates it for Hydrogen). Against the stored solution: max 3.5e-5 in the same units (`P_bar` flagged only by the bar-to-Pa scale of the comparison tool). Trajectory figure. Worker glm (t341, 16 min, one Bad Gateway retry). |
| 2026-11-22 | C-519 `CSL-0379` | Added *fire_extinguisher_discharge* (EEX-187, Klein & Nellis ex. 2.6-1, dynamic, level 2, verified). Water pushed out by an isothermal ideal-gas cushion, three ODEs over 120 s. Against the stored solution: 21 common, 0 differ, max 1.5e-4; P·V of the gas conserved to 5e-11. New register row `CS-GAP-CONVERT-GPM` (P3, not blocking; reproduced by the orchestrator: CONVERT rejects `gpm`, accepts `gal/min`). Worker glm (t342, 11 min). |
| 2026-11-22 | C-519 `CSL-0370` | Added *lens_volumetric_absorption* (EEX-375, Nellis & Klein ex. 1.3-2, steady, level 2, verified). Plane wall with Beer-Lambert volumetric absorption and convection on both faces, analytic solution. The stored outputs are stale (guess 1); the 9 stored inputs agree, a hand evaluation of the analytic solution matches to 1e-12 and the energy balance is exact (632.12 W/m² = 319.30 + 312.82). Profile figure. Worker glm (t343, 8 min). |
| 2026-11-22 | C-519 `CSL-0380` | Added *bent_beam_actuator_steady* (EEX-381, Nellis & Klein ex. 1.7-1, steady, level 1, blocked). Analytic steady fin with Joule generation driving the apex displacement, the steady counterpart of the transient `CSL-0353` (linked both ways). Native file blocked by `CS-GAP-NAME-PRIME`; the variant against the stored solution: 20 valid records within 2e-11, 7 stale records (stored as 1) checked by hand; energy balance 3.8e-14; same integration constants as `CSL-0353`. Worker glm (t344). |
| 2026-11-22 | C-519 `CSL-0381` | Added *temperature_sensor_mounting_error* (EEX-383, Nellis & Klein ex. 1.9-1, steady, level 2, blocked). Discretised sensor fin with self-heating and a position-dependent heat transfer coefficient (FUNCTION h(x)). Native file blocked by `CS-GAP-LINE-CONTINUATION`, `CS-GAP-INDEX-VAR` and new `CS-BUG-CONVERT-MILLIW` (reproduced by the orchestrator: CONVERT rejects `milliW`, accepts `mW`). The variant against the stored solution (two mixed runs): N = 100, 111 common, 0 differ; a N = 1000 copy, 2712 common, 2 explained, max 4.4e-10; energy balance 5.5e-11. Worker glm (t345, 3 h 26 min including a quota pause). |
| 2026-11-22 | C-519 `CSL-0382` | Added *thermostatic_expansion_valve_bulb* (EEX-182, Klein & Nellis ex. 2.4-1, steady, level 1, verified), the first TXV actuator of the library (R22 bulb charge, diaphragm, spring, superheat). Against the stored solution: 22 common, 3 differ, max 4.0e-3 (bulb pressure 0.21 %, R22 liquid backend). Worker glm (t346, 10 min). |
| 2026-11-22 | C-519 `CSL-0383` | Added *thermally_driven_micro_compressor* (EEX-185, Klein & Nellis ex. 2.5-1, steady, level 1, verified). Gas heated and cooled in a closed volume with check valves, ideal-gas states, equations unmodified (31 × 31). Against the stored solution: 31 common, 0 differ, max 4.9e-6. P-v figure. Worker glm (t347, 7 min). |
| 2026-11-22 | C-519 triage | EEX-009 (falling sphere, `DragCoef_sphere`), EEX-022 (bullet, `External_Flow_sphere_ND`) and EEX-026 (finned-tube UA, Compact HX library) deferred under `CS-GAP-EES-PROC-LIBRARIES` (`DragCoef_sphere` reproduced as unknown in CoolSolve 0.5): 16 candidates deferred in all. Orchestrator. |
| 2026-11-22 | C-519 `CSL-0384` | Added *giauque_hampson_heat_leak* (EEX-384, Barron & Nellis, Cryogenic Heat Transfer ex. 10-6, steady, level 2, verified): counterflow cryogenic recuperator with an ambient heat leak in the ε-NTU closure. No stored solution: energy balance −8.4e-11 W, zero-leak limit equals the counterflow ε-NTU value to 12 digits, an independent finite-difference integration agrees to 1.4e-7 on ε. Figure: sweep of the ambient conductance. Worker glm (t348, 13 min). |
| 2026-11-22 | C-519 `CSL-0385` | Added *regenerative_rankine_optimum_extraction* (EEX-437 added, EEL-094 merged: same equations; optimization, level 2, blocked by `CS-GAP-OPTIM`). Ideal regenerative Rankine cycle with an open feedwater heater; the variant fixes the extraction pressure at the EES optimum (620528 Pa = 90 psia): 45 common variables with the stored solution, max 8.0e-4. A 22-run CoolSolve sweep finds a flat maximum, η = 0.391653 at 60 psia, 0.11 % above the EES point; figure. **Borderline pair for the maintainer:** `CSL-0029` is the same one-extraction cycle, non-ideal and at a given extraction pressure; kept as the optimisation showcase of the steam categories. Worker glm (t349, 13 min). |
| 2026-11-22 | C-519 `CSL-0386` | Added *area_mach_isentropic_nozzle* (EEX-467, steady, level 1, verified): area-Mach relation of an ideal-gas nozzle, subsonic main file at A/A* = 3 and a `_supersonic` variant (branch chosen by the guess). No stored solution: 14 CoolSolve runs against an independent inversion of the closed-form relation, max 3.8e-10, critical ratio 0.52828. Not a duplicate of `CSL-0310` (throat sizing with a critical-pressure switch). Figure. Worker glm (t350, 11 min). |
| 2026-11-22 | C-517 triage + `CSL-0387` | Likely duplicates decided: EEX-349 and EEL-076 duplicate of `CSL-0350`; EEX-351 merged into `CSL-0347` (notes only); EEX-103 and EEX-346 merged into new `CSL-0387`; EEX-085 and EEX-106 left todo (zero-order endoreversible absorption models, new). Added *libr_single_effect_ua_exchangers* (EEX-104, Herold, Radermacher & Klein ex. 6.2, steady, level 3, blocked by `CS-GAP-LIBR-PK`): four-corner UA-coupled single-effect LiBr chiller; the variant (ASHRAE routines) against the stored solution: 107 common, COP 5.1e-3, max 7.5e-2 on the small flash quality `Q[6]`. Figure: COP and capacity versus driving temperature. Worker glm (t351, 14 min). |
| 2026-11-22 | C-519 `CSL-0388` | Added *absorption_zero_order_double_effect* (EEX-106 added, EEX-085 merged as the `_single_effect` variant; Herold, Radermacher & Klein ex. 7.2 and 2.2; steady, level 2, verified), the first property-free (endoreversible) absorption models of the library. Against the stored solutions: main 18 common, max 5.7e-8; variant 23 common, 0 differ at rtol 1e-9. The EES MinMax area allocation (`CS-GAP-OPTIM`) is replaced by a 294-run CoolSolve sweep (optimum A_h = 2.75 m², A_c = 5.0 m², +19.3 % capacity over the stored allocation); figure. Temperatures kept in K (no property calls, Carnot ratios), noted in the README. Worker glm (t352, 3 h 54 min including a quota pause). |
| 2026-11-22 | C-519 `CSL-0389` | Added *ahri540_compressor_map* (EEX-057, steady, level 2, blocked): the ANSI/AHRI 540-2004 ten-coefficient compressor polynomial as a PROCEDURE (coefficient sets A/B/C, °F and Btu/h kept inside the procedure). Native file blocked by three new register rows, each reproduced by the orchestrator with a 2–5-line file: `CS-GAP-CASE` (the CASE statement), `CS-GAP-CONVERT-DASH` (`Convert(…,'-')`), `CS-GAP-ARRAY-RANGE-ASSIGN` (`A[1..N]=[…]`). The variant against a hand evaluation of the polynomial: max 1.4e-13. Sweep figure. Worker glm (t353, 17 min). |
| 2026-11-22 | C-519 `CSL-0390` | Added *nh3h2o_reflux_cooler* (EEX-090 added, EEX-091 merged; Herold, Radermacher & Klein ex. 4.10 and 4.11; steady, level 2, verified): NH3-H2O reflux cooler as a component, and the plate rectifier (0 to 3 plates) as a second file whose native version is blocked by `CS-GAP-INDEX-VAR` (runnable `_coolsolve` variant with m = 3). Both compared with the stored solutions (NH3H2O backend conventions of `CSL-0372`). Worker glm (t354, 21 min). |
| 2026-11-22 | C-519 `CSL-0391` | Added *conduction_2d_heating_strip_series* (EEX-426, steady, level 2, blocked by `CS-GAP-NAME-PRIME`): steady 2-D conduction under a heating strip by an eigenvalue series (the contour-plot and alternate-unit wrapper dropped). No stored solution: the variant against an independent finite-volume solution, max 4.4e-3 °C on two grids; energy balance 1.8e-3 W of 300 W; eigenvalue residuals below 1.3e-10. Contour figure. Not a duplicate of `CSL-0341` (finite-difference field, other boundary-value problem). Worker glm (t355, 30 min). |
| 2026-11-22 | C-519 triage | Last high/medium rows: EEX-081 (conventional GAX, ex. 11.1) merged into `CSL-0374` (equation diff: the same cycle without the heat-transfer loop); EEX-002, EEX-053 and EEX-353 discarded (animation and macro feature demos whose physics is in `CSL-0378`, `CSL-0049`, `CSL-0009`); EEX-465 left todo (`CS-GAP-PARAMETRIC`: unshipped 168-hour table). EEL-104 and EEL-107 deferred under the new rows `CS-GAP-SOLID-PROPS`, `CS-GAP-VOLEXPCOEF` (C-518, reproduced by the orchestrator) and `CS-GAP-COMPLEX`, `CS-GAP-FLUIDS-STEAM-NBS`. Worker glm (t356, 5 min) and orchestrator. |
| 2026-11-22 | C-523 + EEL-099 | Quality wording rewritten in 9 READMEs (`CSL-0019`, `0036`, `0054`, `0159`, `0172`, `0208`, `0210`, `0238`, `hx_fem_evaporator_discretised`): CoolSolve 0.5 returns ±100 outside the dome as EES, compare counts and model.json verification updated (the cyclopentane ORC README made no such claim). EEL-099 (Regen_minmax) merged into `CSL-0385`. Worker glm (t357, stopped by the weekly z.ai limit after the edits; merged and tested by the orchestrator). |
| 2026-11-22 | Session close | Final regression with CoolSolve `main` @b90fef3 (`~/git/CoolSolve-csl/build/coolsolve`, CoolProp 8eb3b778): 387 targets (326 main files + 61 variants), 0 failure. `build_index.py --register ~/git/CoolSolve-csl/docs/model_library_support.md`: 362 models, 639 functions, 0 errors. Documentation check of every model.json: every blocked model lists its gaps, every gap ID exists in the register, every model has `verification.summary` (and `checks`, empty only for the three models without a runnable result: `CSL-0040`, `CSL-0081`, `CSL-0116`). Workers stopped: z.ai weekly limit (reset 2026-11-25), opencode free quota exhausted. Handover: SESSION block of §1. Orchestrator. |
| 2026-11-25 | C-519 `CSL-0392` | Added *variable_conductivity_wall* (EEX-181, Nellis & Klein ex. 2.3, steady, level 1, verified). Plane wall with k = b·T, profile and heat rate at x = 0. The original result `T^2` is stored as `T_sq`. Faces 26.85 °C and −253.15 °C. Compared with the stored solution: 7 common variables, 0 differ, max 7.94e-16. Hand check q̇ = 448000 W. Worker glm (t358, 4 min). |
| 2026-11-25 | C-519 `CSL-0393` | Added *reversible_irreversible_piston_work* (EEX-228, Klein & Nellis ex. 5.2-1, steady, level 1, verified). Isothermal expansion work versus the work against the atmosphere and a piston weight. Compared with the stored solution: 9 common variables, 0 differ. The piston mass differs by 3.57e-05 because CoolSolve uses g = 9.80665 m/s²; the irreversible work is 101250 J on both sides. Worker mimo (t359, 13 min). |
| 2026-11-25 | C-519 `CSL-0394` | Added *water_subcooled_throttle* (EEX-100, Herold ex. 4.7, steady, level 1, verified). Water throttled from 10 kPa to 1 kPa. The shipped point is 30 °C, where the exit flashes (quality 0.0388, 6.97 °C). The stored solution is the 5 °C run, still subcooled (quality −100): 8 common variables, 0 differ, max 1.64e-05 on the saturation temperature. Placed under components/piping_valves, next to the R134a throttle. Worker glm (t360, 4 min). |
| 2026-11-25 | C-519 `CSL-0396` | Added *hay_generation* (EEX-191, Nellis & Klein ex. 2.9, steady, level 1, blocked). Plane hay layer with uniform generation and surface convection. Native file blocked by `CS-GAP-NAME-PRIME` (the generation name has backticks). The variant against the stored solution: 9 common variables, 0 differ, max 4.4e-10. T_max = 56.098 °C, below the 76.67 °C ignition temperature. Worker glm (t362, 3 min). |
| 2026-11-25 | C-519 `CSL-0397` | Added *buried_sphere_power* (EEX-170, Nellis & Klein ex. 2.1-1, steady, level 1, verified). Heated sphere in agar above an ice bath. CoolSolve has no `SF_1`; the model writes the sphere-to-plane relation of `CSL-0106`, which matches the stored shape factor. Compared with the stored solution: 8 common variables, 0 differ, max 1.2e-10. Power 0.422 W. Worker glm (t363, 5 min). |
| 2026-11-25 | C-519 `CSL-0395` | Added *superconductor_quench* (EEX-199, Nellis & Klein ex. 3.4-1, steady, level 1, blocked). Semi-infinite body at 4.2 K with uniform generation, erfc solution at 10 mm and 0.1 s. Native file blocked by `CS-GAP-NAME-PRIME`, `CS-GAP-LINE-CONTINUATION` and `CS-BUG-UNARY-POW`. The variant against the stored solution: 8 common variables, 0 differ, max 7.4e-13. Temperature −268.849 °C. Worker mimo (t361, aborted at the quota gate after the files were complete). |
| 2026-11-25 | C-519 `CSL-0398` | Added *oven_wall* (EEX-179, Nellis & Klein ex. 2.2, steady, level 1, verified). Brick oven wall, heat-transfer-rate branch. 10 inch, 4 ft by 5 ft, 450 °F to 90 °F. Compared with the stored solution: 8 common variables, 0 differ, max 9.5e-13. Heat rate 1053.39 W. Worker glm (t364, 3 min). |
| 2026-11-25 | C-519 `CSL-0399` | Added *nitrogen_polynomial_entropy* (EEX-247, Klein & Nellis ex. 6.3-2, steady, level 1, verified). Entropy change of nitrogen from a four-coefficient cp polynomial, 30 °C to 150 °C. Compared with the stored solution: 13 common variables, 0 differ. The polynomial result differs by 4.7e-6; the built-in entropy difference by 1.4e-4 (CoolProp versus EES). Worker glm (t365, 5 min). |
| 2026-11-25 | C-519 `CSL-0400` | Added *two_source_second_law_efficiency* (EEX-270, Klein & Nellis ex. 7.2-1, steady, level 1, verified). Power from two heat reservoirs, 825 °C and 240 °C, dead state 20 °C. Compared with the stored solution: 12 common variables, 0 differ, max 3.3e-13. Second-law efficiency 0.3018, and the reversible-system check agrees. Worker glm (t366, 2 min). |
| 2026-11-25 | C-519 `CSL-0401` | Added *choked_nozzle_mass_flow* (EEX-161, Klein & Nellis ex. 16.5-1, steady, level 1, verified). Ideal-gas air nozzle at 500 kPa and 400 kPa, exit Mach capped by `Min`. Compared with the stored solution: 9 common variables, 0 differ, max 7.6e-6 on the mass flow (molar mass of air). Exit Mach 0.574, mass flow 0.02829 kg/s. Worker glm (t367, 7 min). |
| 2026-11-25 | C-519 `CSL-0402` | Added *nh3h2o_stream_mixing* (EEX-093, Herold ex. 4.1, steady, level 1, blocked). Adiabatic mixing of pure water and pure ammonia, 1 kg/s each, at 20 °C. Native file blocked by new `CS-BUG-NH3H2O-PURE` (the NH3H2O flash does not converge at x = 0 or x = 1; reproduced). The variant uses the stored pure-ammonia saturation pressure, 857514 Pa. Mixed mass fraction 0.5. Mixed temperature 60.59 °C versus 61.46 °C (0.88 K; the NH3H2O formulation). Absolute enthalpies differ by the reference state, about 343 kJ/kg on the ammonia stream. Worker glm (t368, 7 min). |
| 2026-11-25 | C-519 `CSL-0403` | Added *road_load_power* (EEX-380, Klein & Nellis ex. 1.6-2, steady, level 1, verified). Prius at 65 mph: rolling resistance plus aerodynamic drag. Power 15992 W. The stored solution is a parametric run at 50 m/s; a copy at that speed matched, 9 common variables, 0 differ, max 8.7e-8. Worker glm (t369, 6 min). |
| 2026-11-25 | C-519 `CSL-0404` | Added *laser_machining_surface* (EEX-248, Nellis & Klein ex. 6.3, steady, level 1, verified). Laser flux to melt an aluminium surface in 0.1 ms. Compared with the stored solution: 7 common variables, 0 differ, max 2.5e-11. Penetration depth 0.197 mm, flux 7.293e8 W/m². Worker glm (t370, 2 min). |
| 2026-11-25 | C-519 `CSL-0405` | Added *thermoelectric_cooler_battery* (EEX-371, Nellis & Klein ex. 1.1, steady, level 1, verified). Thermoelectric cooler at COP 0.5 between −15 °C and 30 °C, battery mass for two days. Compared with the stored solution: 12 common variables, 0 differ, max 2.7e-10. Battery mass 6.792 kg. Worker glm (t371, 3 min). |
| 2026-11-25 | C-519 `CSL-0406` | Added *libr_stream_mixing* (EEX-092, Herold ex. 4.1, steady, level 1, blocked). Mixing of two LiBr-water streams, 50 °C, mass fractions 0.5 and 0.6. Native file blocked by `CS-GAP-LIBR-PK`. The variant uses `H_LIBR`. Mixed temperature 51.405 °C versus 51.395 °C. Mass fraction 0.5833. Enthalpies differ by 1.7 to 3.2 percent (LiBrSSC versus the ASHRAE correlation). Worker glm (t372, 5 min). |
| 2026-11-25 | C-519 `CSL-0407` | Added *helium_knudsen_number* (EEX-307, Barron & Nellis ex. 9-1, steady, level 1, verified). Helium at 16.85 °C and 0.667 Pa in a 40 mm tube. Mean free path 0.028411 m, Knudsen number 0.710. Compared with the stored solution: 7 common variables, 0 differ, max 7.6e-06. Worker glm (t373, 3 min). |
| 2026-11-25 | C-519 `CSL-0408` | Added *helium_balloon_work* (EEX-203, Klein & Nellis ex. 3.5-2, steady, level 1, verified). Elastic balloon inflated from 8 cm to 9 cm. Final temperature 151.605 °C, heat input 34.822 J. Compared with the stored solution: 20 common variables, 0 differ, max 9.1e-05 on the internal energy. `IntEnergy(He, T, P)` matches the EES reference. Worker glm (t374, 3 min). |
| 2026-11-25 | C-519 `CSL-0409` | Added *composite_wall_contact* (EEX-188, Nellis & Klein ex. 2.6, steady, level 1, blocked). Two layers, contact resistance and a hot-side radiation resistance. Native file blocked by `CS-GAP-NAME-PRIME`. The variant renames the contact resistance. Heat rate 904.977 W. Compared with the stored solution: 18 common variables, 0 differ, max 2.5e-07. Worker glm (t375, 3 min). |
| 2026-11-25 | C-519 `CSL-0410` | Added *co2_separation_work* (EEX-135, Klein & Nellis ex. 11.2-2, steady, level 1, verified). Minimum work to separate CO2 from 50000 cfm of air. Work 21.632 MJ/kmol of CO2, 9.75 percent of the work a gasoline engine produces per kmol of CO2. Compared with the stored solution: 25 common variables, 0 differ, max 1.5e-05 from the gas-constant value. Worker glm (t376, 5 min). |
| 2026-11-25 | C-519 `CSL-0411` | Added *shunt_resistor* (EEX-171, Nellis & Klein ex. 2.10, steady, level 1, blocked). Cylindrical resistor with Joule heating, both ends on electrodes through a contact resistance. Native file blocked by `CS-GAP-NAME-PRIME` and `CS-GAP-PARAMETRIC`. Contact temperature rise 12.438 K. The stored coefficients C_1, C_2 and T are the default guess. The other 12 records agree, and both interface balances close. Worker glm (t377, 8 min). |
| 2026-11-25 | C-519 `CSL-0412` | Added *tank_wall_time_constants* (EEX-018, Nellis & Klein ex. 3.3-1, steady, level 1, verified). Tank wall between 126.85 °C and 226.85 °C. Heat rate 125000 W, diffusive time 2.56 s, lumped time 128 s. Compared with the stored solution: 19 common variables, 0 differ. Worker glm (t378, 4 min). |
| 2026-11-25 | C-519 `CSL-0413` | Added *composite_wall_series_parallel* (EEX-184, Nellis & Klein ex. 2.4, steady, level 1, verified). Two layers, series branch selected by a constant string. Equivalent resistance 0.11 K/W, heat rate 1818.18 W, interface 8.668 °C. Compared with the stored solution: 11 common variables, 0 differ. Worker glm (t379, 4 min). |
| 2026-11-25 | C-519 `CSL-0414` | Added *fuse_temperature* (EEX-208, Nellis & Klein ex. 3.7, steady, level 2, blocked). Eleven-node fuse with conduction, convection, radiation and ohmic heating. Native file blocked by `CS-GAP-INDEX-VAR` and `CS-GAP-LINE-CONTINUATION`. Midpoint temperature 499.948 °C at 100 A. Compared with the stored solution: 35 common variables, 0 differ, max 1.1e-08. The other stored records are an older finer grid. Worker glm (t380, 4 min). |
| 2026-11-25 | C-519 `CSL-0415` | Added *wire_periodic_generation* (EEX-232, Nellis & Klein ex. 5.3, steady, level 1, blocked). Lumped wire with sinusoidal generation, evaluated at 35 s. Native file blocked by `CS-GAP-NAME-PRIME` and `CS-GAP-LINE-CONTINUATION`. The variant converts the trig arguments from radians to degrees. Wire temperature 28.090 °C. Compared with the stored solution: 23 common variables, 0 differ, max 1.9e-10. Worker glm (t381, 7 min). |
| 2026-11-25 | C-519 `CSL-0416` | Added *square_fin_crossflow* (EEX-305, Nellis & Klein ex. 8.8, steady, level 1, verified). Square fin in liquid R134a, corner-on. Fin efficiency 0.305, heat rate 26.735 W, drag 1.853 N. Compared with the stored solution: 22 common variables, 0 differ, max 2.6e-10. Worker glm (t382, 3 min). |
| 2026-11-25 | C-519 `CSL-0417` | Added *conveyor_belt_cooling* (EEX-016, Nellis & Klein ex. 3.1-1, steady, level 1, verified). Disk cooled on one face from 180 °C to 80 °C. Cooling time 273.3 s, belt speed 0.01673 m/s. Compared with the stored solution: 17 common variables, 0 differ, max 1.4e-08. The feet-per-minute output was not shipped. Worker glm (t383, 4 min). |
| 2026-11-25 | C-519 `CSL-0418` | Added *nitrogen_cubic_equations* (EEX-114, Klein & Nellis ex. 10.1-2, steady, level 1, verified). Van der Waals and Dieterici volumes of nitrogen. The stored file is a parametric run at a reduced pressure of 40. A copy at that point matches: 19 common variables, 0 differ, max 2.4e-05. The shipped file is the exercise point, reduced pressure 0.9999 and reduced temperature 1. Worker glm (t384, 6 min). |
| 2026-11-25 | C-519 `CSL-0419` | Added *two_stage_mass_balances* (EEX-078, Herold ex. 10.1b, steady, level 1, verified). Mass and ammonia balances of a two-stage absorption cycle, no properties. Refrigerant flow 0.1695 kg/s on the first stage. Residuals are numerical noise. Compared with the stored solution: 20 common variables, 0 differ. Worker glm (t385, 6 min). |
| 2026-11-26 | C-519 `CSL-0420` | Added *water_condenser_evaporator* (EEX-098, Herold ex. 4.6, steady, level 1, verified). Water condenser, isenthalpic valve and evaporator. Condenser heat 360024 W, evaporator heat 348279 W, valve quality 0.06541. The original (h, x) temperature call is the registered gap `CS-GAP-PROP-HQ` and is written as (P, x). Compared with the stored solution: 17 common variables, 0 differ. Temperatures sit 0.0009 °C below the stored values. Worker glm (t386, 4 min). |
| 2026-11-26 | C-519 `CSL-0421` | Added *hydrodynamic_entry_length* (EEX-310, Nellis & Klein ex. 9.1, steady, level 1, verified). Laminar entry length of water in a 2 inch pipe at 1.5 gal/min. Reynolds number 2362.92, entry length 7.562 m. Compared with the stored solution: 10 common variables, 0 differ, max 4.2e-09. Worker glm (t387, 3 min). |
| 2026-11-26 | C-519 `CSL-0422` | Added *drug_delivery_friction* (EEX-326, Nellis & Klein ex. 9.5, steady, level 1, verified). Laminar developing friction in a 500 µm tube. Average friction factor 0.268, pressure drop 28656 Pa. `Convert(micron, m)` is unknown, so the diameter is `500*Convert(um, m)`. Compared with the stored solution: 14 common variables, 0 differ, max 2.5e-10. Worker glm (t388, 4 min). |
| 2026-11-26 | C-519 `CSL-0423` | Added *local_shear_nusselt* (EEX-276, Nellis & Klein ex. 7.4, steady, level 1, verified). Local Nusselt number from a measured wall shear through the Reynolds-Colburn analogy. Nusselt number 414.34, heat-transfer coefficient 513.78 W/m²-K. Compared with the stored solution: 14 common variables, 0 differ, max 8.7e-11. Worker glm (t389, 3 min). |
| 2026-11-26 | C-519 `CSL-0425` | Added *dowtherm_entry_lengths* (EEX-323, Nellis & Klein ex. 9.4, steady, level 1, verified). Hydrodynamic and thermal entry lengths of Dowtherm A in a 15 mm tube. Reynolds number 786.68, hydrodynamic entry length 0.743 m, thermal entry length 36.92 m. Compared with the stored solution: 12 common variables, 0 differ, max 2.0e-10. Worker mimo (t391, 8 min). |
| 2026-11-26 | C-519 `CSL-0426` | Added *buried_tubes_shape_factor* (EEX-212, Nellis & Klein ex. 4.2, steady, level 1, verified). Two buried tubes with the two-cylinder shape factor in series with convection on both fluids. Heat rate 25.565 W between 25 °C and 40 °C. Compared with the stored solution: 11 common variables, 0 differ, max 1.2e-10. A leftover stored record `c` has no equation. Worker mimo (t392, 16 min). |
| 2026-11-26 | C-519 `CSL-0424` | Added *water_heater_pipe_loss* (EEX-373, Nellis & Klein ex. 1.2, steady, level 1, verified). Convection and radiation from a 0.5 inch pipe at 54.4 °C over a 10 min shower. Convection 56.97 W, radiation 35.33 W, energy lost 55379 J, against a shower energy of 2.321e7 J. Compared with the stored solution: 14 common variables, 0 differ, max 2.5e-07. Worker glm (t390), after a quota pause. |
| 2026-11-26 | C-519 `CSL-0428` | Added *crossed_strings_view_factor* (EEX-121, Nellis & Klein ex. 10.3-1, steady, level 1, verified). View factors of a plate facing a cavity, from the crossed-string method as written. F[2,1] = 0.09873, F[1,1] = 0.5528, F[1,3] = 0.4141. Compared with the stored solution: 15 common variables, 0 differ, max 2.2e-10. Worker glm (t394, 4 min). |
| 2026-11-26 | C-519 `CSL-0429` | Added *maxwell_enthalpy_derivatives* (EEX-117, Klein & Nellis ex. 10.2-1, steady, level 1, verified). Central differences of steam enthalpy at 1 MPa and 8000 J/kg-K. The derivative temperature is 0.0014 °C from the property call. Compared with the stored solution: 13 common variables, 0 differ, max 1.5e-07. Worker glm (t395, 4 min). |
| 2026-11-26 | C-519 `CSL-0430` | Added *carbon_dioxide_sound_speed* (EEX-123, Klein & Nellis ex. 10.3-2, steady, level 1, blocked). Redlich–Kwong–Soave speed of sound of carbon dioxide. At 76.85 °C and 100 kPa the RKS speed is 289.06 m/s. The native file is blocked by `CS-BUG-UNARY-POW`. A copy of the variant at the stored point, 176.85 °C and 10 MPa, matches except the acentric factor, relative difference 4.3e-03. Worker glm (t396, 8 min). |
| 2026-11-26 | C-519 `CSL-0431` | Added *nh3h2o_desorber* (EEX-094, Herold ex. 4.2, steady, level 1, verified). Ammonia-water desorber per kilogram of vapour. Vapour mass fraction 0.924, circulation ratio 7.240, heat 2.257 MJ/kg. Those results agree with the stored solution within 3.8e-03. The saturation pressure differs by 4 percent between the mixture formulations, and the absolute enthalpies use a different reference state. Worker glm (t397, 6 min). |
| 2026-11-26 | C-519 `CSL-0432` | Added *nh3h2o_absorber* (EEX-096, Herold ex. 4.4, steady, level 1, verified). Ammonia-water absorber per kilogram of vapour. Circulation ratio 7.99. Heat of absorption 2.339 MJ/kg, within 2.2e-03 of the stored solution after converting its J/g record. The saturation pressure differs by 5.8 percent between the mixture formulations. Absolute enthalpies use a different reference state. Worker glm (t398, 12 min). |
| 2026-11-26 | C-519 `CSL-0433` | Added *nh3h2o_throttle* (EEX-102, Herold ex. 4.9, steady, level 1, verified). Ammonia-water liquid throttled from 1000 kPa to 500 kPa at 90 °C. Outlet temperature 79.37 °C against a stored 80.45 °C. Outlet quality 0.0305 against 0.0261. Phase mass fractions within 1.1 percent. Liquid specific heat 4628 J/kg-K against 4454 J/kg-K after converting the stored J/g-K record. Absolute enthalpies use a different reference state. Worker glm (t399, 7 min). |
| 2026-11-26 | C-519 `CSL-0434` | Added *rectangular_duct_friction* (EEX-318, Nellis & Klein ex. 9.2, steady, level 1, verified). Average friction factor of a rectangular duct implied by a measured 17 kPa pressure drop. Hydraulic diameter 8.889 mm, Reynolds number 5575, friction factor 0.03143. Compared with the stored solution: 14 common variables, 0 differ, maximum relative difference 7.4e-11. Worker glm (t400, 3 min). |
| 2026-11-26 | C-519 `CSL-0435` | Added *flat_plate_boundary_layer* (EEX-273, Nellis & Klein ex. 7.3, steady, level 1, blocked). Integral laminar boundary layer on a flat plate with an imposed heat flux of 500 W/m². Surface temperature 60.00 °C, heat-transfer coefficient 12.50 W/m²-K, thermal boundary-layer thickness 2.110 mm. The native file keeps the backtick in the heat-flux name and does not parse (`CS-GAP-NAME-PRIME`). The variant renames it and matches the 14 decoded stored values, maximum relative difference 3.5e-10. Worker glm (t401, 9 min). |
| 2026-11-26 | C-519 `CSL-0436` | Added *laminar_plate_average* (EEX-281, Nellis & Klein ex. 7.5, steady, level 1, blocked). Laminar flat-plate local and average coefficients. Trailing-edge Nusselt number 613, local heat flux 70.0 kW/m², total heat rate 1960 W. The native file keeps the backtick in the local-flux name and does not parse (`CS-GAP-NAME-PRIME`). The variant renames that flux `q_flux` and leaves `q_dot` as the total rate. 17 decoded stored values agree, maximum relative difference 2.1e-10. Worker glm (t402, 6 min). |
| 2026-11-26 | C-519 `CSL-0437` | Added *photovoltaic_panel* (EEX-376, Nellis & Klein ex. 1.3, steady, level 1, blocked). Panel energy balance. Temperature 59.38 °C, efficiency 0.121, electrical output 76.4 W, radiation 204 W, convection 351 W. The energy balance closes. The stored outputs are placeholders of 1; the stored inputs agree. The native file keeps the backtick in the solar-flux name and does not parse (`CS-GAP-NAME-PRIME`). Worker glm (t403, 22 min). |
| 2026-11-26 | C-519 `CSL-0438` | Added *platinum_thermometer* (EEX-227, Nellis & Klein ex. 5.1, steady, level 1, verified). Biot number and time constant of a platinum bead. Diameter 5 mm, length 20 mm. Biot number 4.57e-04, time constant 105.6 s. Compared with the stored solution: 16 common variables, 0 differ, maximum relative difference 3.8e-10. Worker glm (t404, 7 min). |
| 2026-11-26 | C-519 `CSL-0439` | Added *metal_wall_two_liquids* (EEX-246, Nellis & Klein ex. 6.2, steady, level 1, verified). Plane wall between a hot liquid at 226.85 °C and a cold liquid at 126.85 °C. Heat rate 125 kW, cold face 151.85 °C, hot face 201.85 °C. Diffusive time 2.56 s, gas-side lumped time 128 s. Compared with the stored solution: 19 common variables, 0 differ. Worker glm (t405, 13 min). |
| 2026-11-26 | C-519 `CSL-0440` | Added *blueberry_flash_freezer* (EEX-230, Nellis & Klein ex. 5.2, steady, level 1, verified). Closed-form lumped response of a 1 cm berry to an exponential freezer ramp. Lumped time 194 s, Biot number 0.095. The shipped default is time 0, when the air and the berry are both 20 °C. The stored parametric point at 600 s gives a berry temperature of -62.94 °C and an air temperature of -76.43 °C: 19 common variables, 0 differ, maximum relative difference 2.3e-10. Worker glm (t406, 5 min). |
| 2026-11-26 | C-519 `CSL-0441` | Added *unheated_starting_length* (EEX-300, Nellis & Klein ex. 8.4, steady, level 1, verified). Laminar plate in Therminol 66 with an unheated starting length. Reynolds number 6958, average Nusselt number 665, heat-transfer coefficient 390 W/m²-K, heat rate 176 W. Compared with the stored solution: 18 common variables, 0 differ, maximum relative difference 1.6e-10. Worker glm (t407, 4 min). |
| 2026-11-26 | C-519 `CSL-0442` | Added *heated_cylindrical_tank* (EEX-377, Nellis & Klein ex. 1.4, steady, level 1, verified). Air-filled tank, 3 inch by 6 inch, at 21.11 °C and 1 atm, in surroundings at 232.2 °C. Air mass 0.834 g. Convection 52.0 W, radiation 110.5 W. Instantaneous rates 271 K/s and 93.2 kPa/s. The radiation differs from the stored value by 2.5e-07, which is the Stefan-Boltzmann constant. 18 common variables, 0 differ. Worker glm (t408, 9 min). |
| 2026-11-26 | C-519 `CSL-0443` | Added *producer_gas_heating_value* (EEX-148, Klein & Nellis ex. 13.3-1, steady, level 1, blocked). Lower heating value 125.9 MJ/kmol (4.973 MJ/kg) and higher heating value 134.5 MJ/kmol (5.314 MJ/kg). The molar values agree with the stored solution. The mass-basis values differ by 2.8e-06 because the molar masses differ in the sixth digit. The native file keeps the line continuations and does not parse (`CS-GAP-LINE-CONTINUATION`). Worker glm (t409, 5 min). |
| 2026-11-26 | C-519 `CSL-0444` | Added *cylindrical_mounting_bracket* (EEX-193, Nellis & Klein ex. 3.2, steady, level 1, blocked). Bracket from a wall at 30 °C to an object at 400 °C under a flux of 4.5 kW/m². At the wall the temperature is 30 °C and the heat rate into the object is 10.32 W. 15 common variables, 0 differ, maximum relative difference 2.1e-10. The native file keeps the backtick in the flux name and does not parse (`CS-GAP-NAME-PRIME`). Worker glm (t410, 8 min). |
| 2026-11-26 | C-519 `CSL-0445` | Added *constriction_resistance* (EEX-177, Nellis & Klein ex. 2.2-2, steady, level 2, verified). Temperature rise under a heat-flux strip, 400-term series. At the default point the rise is 4.913 K against a 6 K rise with no constriction. 812 common variables, 0 differ. The rise agrees to 2.3e-11. The largest relative difference above 1e-6 K is 2.4e-07 on a small series term. The hyperbolic form overflows, so the shipped term is the same series written with exponentials. The 79 stored coefficients are only in the EES reference. `--ees-units` falsely shifts the rises because their names start with T. Worker glm (t411, 13 min). |
| 2026-11-26 | C-519 `CSL-0446` | Added *new_refrigerant_clapeyron* (EEX-129, Klein & Nellis ex. 10.5-1, steady, level 1, verified). Fitted saturation curve of a fictional refrigerant, no built-in fluid. Saturation pressure 111.9 kPa at 35 °C and 17.40 kPa at −10 °C. Latent heat 261.2 kJ/kg, evaporator heat 213.9 kJ/kg. The fit temperatures stay in kelvin. 20 common variables, 0 differ. The pressures agree to 3.3e-6. The heat differs by 1.8e-5 because CoolSolve uses R# = 8314.46 J/kmol-K and the stored solution uses 8314.34. Worker glm (t412, 4 min). |
| 2026-11-26 | C-519 `CSL-0447` | Added *helium_dewar_rupture* (EEX-198, Klein & Nellis ex. 3.4-1, steady, level 1, verified). A 100 L Dewar with 80 L of liquid helium at 1 atm, heated at 0.25 W to a rupture pressure of 150 psi. Initial temperature −268.926 °C, rupture temperature −265.527 °C. Those agree with the stored kelvin values. Helium mass 10.312 kg against a stored 10.337 kg. Heat 115.5 kJ and time 4.62e5 s against 118.1 kJ and 4.72e5 s, a relative difference of 2.2e-2 from the helium properties near the critical point. The stored energy balance closes. Worker glm (t413, 6 min). |
| 2026-11-26 | C-519 `CSL-0448` | Added *portable_r134a_cooling* (EEX-213, Klein & Nellis ex. 4.3-1, steady, level 1, verified). A 2 L tank of R134a at quality 0.05 and 20 °C vents saturated vapour at 30 °C. Heat input 138.03 kJ against a stored 138.10 kJ. Cooling density 177.73 kJ/kg against 177.71 kJ/kg. Ice is 92.667 W-h/kg. The enthalpies and internal energies sit 148.15 kJ/kg above the stored values, and that reference offset cancels in the energy balance. The final mass differs by 7.3e-4. The commented vapour-compression alternative was not imported. Worker glm (t414, 4 min). |
| 2026-11-26 | C-519 `CSL-0449` | Added *air_heater_entropy_generation* (EEX-250, Klein & Nellis ex. 6.5-1, steady, level 1, verified). A duct heater warms air from 15 °C to 35 °C. Heater power 6750 W, duct loss 103.84 W, both agreeing with the stored solution. Heater entropy generation 21.150 W/K. Duct entropy generation 1.510 W/K against a stored 1.526 W/K. That gap is a 0.047 J/kg-K difference in the air entropy rise. The air enthalpies sit 126.08 kJ/kg above the stored values, and that offset cancels in the energy balance. T_htr and T_sur are kelvin and agree; `--ees-units` falsely shifts them. Worker glm (t415, 4 min). |
| 2026-11-26 | C-519 `CSL-0450` | Added *soldering_two_pipes* (EEX-206, Nellis & Klein ex. 3.5, steady, level 1, verified). Two pipe ends treated as straight fins. Bare torch power 812.42 W. With an 8 inch insulating sleeve, 449.20 W. Fin efficiencies 0.335 and 0.447. 20 common variables, 0 differ, maximum relative difference 7.2e-11. Temperatures are stored in °C. Worker glm (t416, 4 min). |
| 2026-11-26 | C-519 `CSL-0451` | Added *gas_turbine_diffuser* (EEX-259, Klein & Nellis ex. 6.6-6, steady, level 1, blocked). Air slows from 300 mph to 60 m/s through a diffuser of efficiency 0.6. At the shipped exit speed the pressure is 89.93 kPa. The stored solution is the parametric point at 125 m/s, where the exit pressure is 85.79 kPa and agrees to 4.5e-8. The largest relative difference there is 4.9e-6 on the exit specific volume. Air enthalpy and entropy differ by the reference offsets. The native file keeps the backtick in the entropy-generation name and does not parse (`CS-GAP-NAME-PRIME`). Worker glm (t417, 6 min). |
| 2026-11-26 | C-519 `CSL-0452` | Added *air_tank_wall_equilibration* (EEX-195, Klein & Nellis ex. 3.3-2, steady, level 1, verified). Compressed air at 200 °C and 350 psi cools against a spherical steel wall initially at 20 °C. The common final temperature is 64.560 °C, agreeing with the stored value. Final pressure 1.722 MPa. The air mass differs by 5.0e-6. The internal energies sit 126.08 kJ/kg above the stored values, and that offset cancels in the energy balance. Worker glm (t418, 7 min). |
| 2026-11-26 | C-519 `CSL-0453` | Added *radiation_shield* (EEX-130, Nellis & Klein ex. 10.5-1, steady, level 1, verified). A 10 K object facing a 300 K enclosure. Without a shield the heat rate is 38.959 W. With the shield, the inactive branch gives 18.015 W. 13 common variables, 0 differ. The largest relative difference is 2.5e-7, which is the Stefan-Boltzmann constant. The radiation temperatures stay in kelvin. Worker glm (t419, 4 min). |
| 2026-11-26 | C-519 `CSL-0454` | Added *composite_cryogenic_support* (EEX-166, Barron & Nellis ex. 2-4, steady, level 2, verified). A stainless pipe in series with a fiberglass tube, from 300 K to 80 K. At the shipped cold end the heat rate is 0.1203 W and the interface is 254.23 K. The stored solution is the parametric point at 150 K: heat rate 0.08372 W, interface 268.43 K, 19 common variables, 0 differ, largest relative difference 3.4e-10. The conductivity integrals stay in kelvin. Worker glm (t420), after a quota pause. |
| 2026-11-26 | C-519 `CSL-0455` | Added *intercooled_compressor* (EEX-253, Klein & Nellis ex. 6.6-3 a-d, steady, level 1, verified). One air compressor with isentropic efficiency 0.74 and an aftercooler that returns the air to 20 °C. Compressor power 184742 W against a stored 184950 W (relative difference 1.12e-3). Pressures agree. The aftercooler entropy generation differs by 3.07e-3. Enthalpy and entropy differ by the air reference offsets. Property calls see Celsius. The entropy balance divides by ConvertTemp(C, K, 20). The file solves from a zero start. Worker glm (t421, 15 min). |
| 2026-11-26 | C-519 `CSL-0456` | Added *steam_liquid_equilibration* (EEX-194, Klein & Nellis ex. 3.3-1, steady, level 1, verified). A 10 m³ tank holds 9 m³ of steam at 600 °C and 1 m³ of liquid water at 40 °C, both at 20 MPa. The final state is two-phase: 3.189 MPa, 237.26 °C, quality 0.0889. The final pressure differs from the stored value by 1.76e-4 and the quality by 1.49e-4. The masses agree. The internal energies agree, so there is no water reference offset. Property calls see Celsius. `--ees-units` rescales the kPa helper. The file solves from a zero start. Worker glm (t422, 7 min). |
| 2026-11-26 | C-519 `CSL-0457` | Added *soldering_tubes* (EEX-379, Nellis & Klein ex. 1.6-1, steady, level 1, verified). An annular pipe wall treated as a straight fin. Torch power 812.42 W. Fin efficiency 0.33486. 15 common variables, 0 differ with `--ees-units`. The largest relative difference is 1.2e-10. Temperatures are a difference and are stored in °C. Part b, the insulated length for a 500 W torch, stays in the file and is skipped. That branch also solves, and the stored insulated length agrees to 3.1e-7. Worker glm (t423, 5 min). |
| 2026-11-26 | C-519 `CSL-0458` | Added *plane_wall_one_term* (EEX-264, Nellis & Klein ex. 6.8, steady, level 1, blocked). One-term cooling of a 10 cm iron slab from 1000 °C to a center temperature of 300 °C. The runnable variant gives a cooling time of 554.35 s and a surface temperature of 160.048 °C. 19 common variables, 0 differ. The largest relative difference is 4.7e-7. The native file keeps `Exp(-z1^2*Fo)` and is blocked by `CS-BUG-UNARY-POW`: the Fourier number and the time come out negative. Trigonometric arguments are converted from radians to degrees. Same plane wall as CSL-0340, at the one-term level. Worker glm (t424, 12 min). |
| 2026-11-26 | C-519 `CSL-0459` | Added *hydrogen_tube_near_critical* (EEX-242, Barron & Nellis ex. 6-9, steady, level 2, verified). Hydrogen at 1520 kPa is heated from 30 K to 50 K in a tube with a wall at 90 K. The required length is 1.023 m against a stored 1.018 m, a relative difference of 4.52e-3. The heat-transfer coefficient differs by the same amount. Conductivity and Prandtl number differ by 7.7e-3 and 7.6e-3, which is the hydrogen formulation near the critical point. Property calls see Celsius. The file solves from a zero start. Worker glm (t425, 13 min). |
| 2026-11-26 | C-519 `CSL-0460` | Added *nh3h2o_condenser_valve_evaporator* (EEX-099, Herold et al. ex. 4.6, steady, level 1, verified). Ammonia-water vapour at a mass fraction of 0.99 is condensed at 10 bar, expanded to 1 bar and evaporated. Condenser heat rate 183.7 kW against a stored 184.0 kW. Evaporator heat rate 185.0 kW against 185.7 kW. Valve-outlet quality differs by 5.48e-3. The absolute enthalpies differ by about 337 kJ/kg, the mixture reference state, and that offset largely cancels in the heat rates. Pressures are converted from bar. The file solves from a zero start. Worker glm (t426, 14 min). |
| 2026-11-26 | C-519 `CSL-0461` | Added *laser_ablation_particle* (EEX-233, Nellis & Klein ex. 5.4, dynamic, level 2, blocked). A lumped particle under a Gaussian laser pulse, 201 time steps. The runnable variant peaks at 1161.42 °C and ends at 58.94 °C. 417 common variables, 0 differ. The peak agrees to 7.8e-12 and the final temperature to 3.6e-10. The largest relative difference is 2.3e-9 on an early temperature near 20 °C. The native file keeps the line continuation and the unparenthesized Gaussian and does not parse (`CS-GAP-LINE-CONTINUATION`, `CS-BUG-UNARY-POW`). The radius is 7 µm. Temperatures are a difference and are stored in °C. Worker glm (t427, 6 min). |
| 2026-12-03 | C-524 `upheat_hthp` | New source (Abedini et al. 2023, ECM 277:116652; copy of the authors' code added by the maintainer): inventory `sources/upheat_hthp/` with 8 rows — 3 added, 1 duplicate, 1 merged, 2 discarded, 1 todo. |
| 2026-12-03 | C-525 `CSL-0464` | Added *hthp_zeotropic_hot_water* (UHP-001, optimization, level 3, verified): toluene/ethanol 0.67 with IHX at the pinch-limited design point, pinch found by a composite-profile search inside the loop. COP 3.8849 against 3.89 (Table 7), VHC 1427.8 against 1416 kJ/m3, compressor outlet 223.8 against 224 C. Source re-run (CoolProp 8.1.0) at the solved pressures: max rel. diff 5.2e-10. Variant without IHX (toluene/ethanol 0.60): COP 3.578 against 3.57. 239 equations, block 171, 17 iterations from the paper's point. |
| 2026-12-03 | C-526 `CSL-0465` | Added *hthp_transcritical_steam_drying* (UHP-002/UHP-006, optimization, level 3, verified): transcritical R1234ze(Z), gas cooler 71.10 bar against 71.1, steam 116-197 C, 91 % of the excess steam condensed. COP 3.8848 against 3.88 (Table 4), compressor outlet 202.0 against 202 C, VHC 8875 against 8871 kJ/m3; source re-run max rel. diff 2.7e-13 (the source's own pinch search is 0.02 K off at the steam-condensation kink). Variant R1336mzz(Z) with IHX for hot water (35.27 bar, COP 3.346 against 3.36). 346 equations, block 279, 8 iterations. |
| 2026-12-03 | C-527 `CSL-0463` | Added *hthp_water_hot_water* (UHP-003, optimization, level 3, verified): water at 0.626/12.16 bar for 140-200 C hot water, pinch imposed at the dew point and the evaporator inlet (pure fluid), composite-profile search as a check. COP 3.0985 against 3.10 (Table 6), VHC 1111.4 against 1112 kJ/m3; the paper's compressor outlet (232 C) is a misprint (557 C in the source code too). Source re-run max rel. diff 1.8e-9. Variant methanol: COP 3.259 against 3.28. 350 equations, block 16. |
| 2026-12-24 | `CSL-0137`, `CSL-0260` | Found to have an equation missing (unknowns left at their guesses) with the check of CoolSolve 0.6 for variables that no equation determines. Models not changed on that day. |
| 2026-12-25 | T-FIX `CSL-0137` | Hot outlet temperature of the design case added (`T_h_ex_1 = 17.5`, `T=17.5` of the TESPy doctest), repeated line `s[4]` replaced by `s[1]` to `s[3]`. Same solution without guesses. The duty and `UA_1` are now 1.6e-3 from TESPy: ideal-gas `Air` against real gas (CoolProp gives both values exactly). Tables of the condenser file renewed. CoolSolve 0.6.0@bfe459d. |
| 2026-12-25 | T-FIX `CSL-0260` | Swept volume of the EES diagram window restored (`V_dot_s_cp_m3h = 17.74`), repeated equation `t_sat_ex_cp = t_sat_su_cd` removed; results unchanged. The parametric table of the source was computed with 17.06 m3/h: with this value the model moves as EES does (M_dot_r −3.9 %, W_dot_cp −4.5 %). CoolSolve 0.6.0@bfe459d. |
| 2026-12-26 | T-DASHBOARD | First HTML dashboards, ten models: `CSL-0002`, `CSL-0009`, `CSL-0036`, `CSL-0042`, `CSL-0043`, `CSL-0050`, `CSL-0062`, `CSL-0065`, `CSL-0133`, `CSL-0144`. Written in one shot by Qwen 35B from the CoolSolve prompt, reviewed against the equations, sliders solved in the GUI (table and models left out: §1). New `diagrams.json` for `CSL-0036` and `CSL-0133`. `EMBED_FILES` of `build_index.py` extended, workflow §7 has the procedure. Merged into `main` on the same day; needs a CoolSolve newer than 0.6. |
| 2026-12-27 | T-DASHBOARD | 65 HTML dashboards more, 75 in all (list in §1). New: guide `docs/dashboards.md`, work list `docs/dashboard_backlog.md`, `tools/dashboard_tool.py` (check, pictures, sweep of the sliders, size), drawing helper `templates/dashboard/csl-draw.js`. No equation changed by the pages. Improvements wanted in CoolSolve and errors found in the models: §1. |
| 2026-12-27 | T-FIX `CSL-0428` | Crossed string `L_bd` in `F[2,1]` (the source names `L_bc` twice): `F[2,1]` 0.0987 -> 0.5248, `F[1,2]` 0.0331 -> 0.1760, `F[1,3]` 0.4141 -> 0.2712. Agrees with a direct integration over the plate and with ray tracing. README: the cavity is a V, not a square. Dashboard renewed. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0358` | `f = 0.5` Hz (the source converts it to rad/s and multiplies it by 2 pi again): `Temp` 323.138 -> 301.547 °C, `T_infinity` 345.201 -> 320 °C. Agrees with a numerical integration of the sensor equation. Dashboard renewed. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0115` | `until i>N`, all the area exchanges heat: `Q_dot` 15 581 -> 16 895 W, `T_hf_ex` 158.0 -> 157.0 °C. Checked with an independent calculation in Python. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0032` | Sign of the spray water: `M_dot_a` 0.7394 -> 0.8426 kg/s, `M_dot_cd` -0.01137 -> -0.01296 kg/s. Checked with an independent calculation in Python. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0031` | `h_1` superheated: `M_dot_r` 0.18152 -> 0.17933 kg/s. Checked with an independent calculation in Python. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0014` | `P_su_H = P_sat`: `Q_dot` 2382 -> 2235 kW, `T_ex_C` 20.69 -> 20.34 °C. Checked with an independent calculation in Python. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0295` | Fuel mass flow in the shaft balance and at the afterburner inlet: `Fs` 1045.7 -> 1055.6 m/s, `Cs` 4.502e-5 -> 4.489e-5. Checked with an independent calculation in Python. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0012` | Fanger's law: `PPD` 76.97 -> 96.62 %. Checked with an independent calculation in Python. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0119` | Azimuth computed (`FUNCTION solar_azimuth`), in agreement with a vector calculation. Checked with an independent calculation in Python. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0226` | Fuel mass flow in the shaft balance, as in `CSL-0295`: `Fs` 796.9 -> 808.2 m/s. Checked in Python. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0333`, `CSL-0334`, `CSL-0335` | Translation error, checked in `FreeConvection.mo`: `Q_pip` 197.7 -> 196.7 W/m², `T_flr` 14.6 -> 14.2 °C; the two dynamic models too (floor up to 0.5 K colder), and the three reference scripts. Trajectories renewed and compared again. CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0147`, `CSL-0019`, `CSL-0441`, `CSL-0025`, `CSL-0062`, `CSL-0313`, `CSL-0125`, `CSL-0133` | Equations, outputs or guesses corrected without effect on the results at the shipped point, except `s[3]` of `CSL-0147` (details in §1). CoolSolve 0.6.0@1611a8a. |
| 2026-12-27 | T-FIX `CSL-0003`, `CSL-0037`, `CSL-0060`, `CSL-0061`, `CSL-0067`, `CSL-0113`, `CSL-0135`, `CSL-0138`, `CSL-0160`, `CSL-0201`, `CSL-0250`, `CSL-0450`, `CSL-0453` | Texts, comments and limitations only; the equations are unchanged (details in §1). CoolSolve 0.6.0@1611a8a. |
| 2026-12-28 | T-DASHBOARD | 68 HTML dashboards more, 143 in all (list in §1), by Sonnet agents in batches (`tools/dashboard_run.py`, `docs/dashboard_run.md`), five function libraries with one drawing per correlation (helper `csl-cards`). Stopped after B09: 238 models left. Model errors listed in §1. |
| 2026-12-28 | T-FIX `CSL-0273`, `CSL-0311`, `CSL-0170`, `CSL-0100`, `CSL-0080`, `CSL-0122`, `CSL-0158`, `CSL-0196`, `CSL-0376` | Equations corrected, results change (old and new values in §1). Pages of `CSL-0273`, `CSL-0311`, `CSL-0170`, `CSL-0100` and `CSL-0196` adapted. CoolSolve 0.6.0@1611a8a. |
| 2026-12-28 | T-FIX `CSL-0366`, `CSL-0331`, `CSL-0146`, `CSL-0261`, `CSL-0279` | Equations or outputs without effect on the main results (`Lambda` of the Lagrange variant of `CSL-0366` divided by four). CoolSolve 0.6.0@1611a8a. |
| 2026-12-28 | T-FIX `CSL-0034`, `CSL-0047`, `CSL-0075`, `CSL-0092`, `CSL-0118`, `CSL-0120`, `CSL-0142`, `CSL-0154`, `CSL-0178`, `CSL-0192`, `CSL-0219`, `CSL-0233`, `CSL-0263`, `CSL-0265`, `CSL-0272`, `CSL-0274`, `CSL-0278`, `CSL-0285`, `CSL-0310`, `CSL-0325`, `CSL-0401` | Texts, comments, limitations and results tables only; the equations are unchanged. CoolSolve 0.6.0@1611a8a. |
| 2026-12-28 | T-REMOVE `CSL-0261`, `CSL-0279` | Ill-posed exercises, removed at the request of the maintainer; reasons in `retired.csv`, ids not reused. References in six related models, `TM-0172`, `TM-0249` and `TM-0237` (same engine, same contradiction) marked `discarded`. |
