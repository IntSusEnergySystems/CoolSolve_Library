# Water (R718) high-temperature heat pump at the pinch-limited design point: pressurized hot water 140 → 200 °C from 110 °C waste water

🟠 **Level 3 · Advanced** &nbsp;|&nbsp; 🎯 **Optimisation** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0463`

Single-stage subcritical heat pump on **water** (variant: **methanol**) with the process streams
of the *pressurized hot water production* case of Abedini et al. (2023): 30 kg/s of water at
55 bar heated from 140 °C to 200 °C by a 70 kg/s waste-water stream at 110 °C. The
superheating and subcooling are those of the published optimum; the 5 K minimum temperature
approach is imposed where it occurs for a pure fluid (dew point of the condenser, refrigerant
inlet of the evaporator), so that **CoolSolve solves the two pressures** of the design — the two
variables the publication optimises together with the superheating, the subcooling and the
composition. The model is a demonstration of CoolSolve on a process-integrated high-temperature
heat pump: real-fluid properties from 0.6 bar saturated steam to 557 °C, a composite-profile
pinch search (`DUPLICATE`, `MIN`/`MAX`, golden-section `REPEAT` loop) as a check, and state
arrays for the T-s / P-h diagram.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › High-temperature heat pumps |
| **Fluids** | Water (main file), Methanol (variant); water as sink and source streams |
| **Size** | 350 equations (largest block: 16, the cycle closed by the two pinch equations) |
| **Source** | Abedini et al. (2023), *Energy Conversion and Management* 277, 116652, [doi:10.1016/j.enconman.2022.116652](https://doi.org/10.1016/j.enconman.2022.116652) ([ORBi](https://hdl.handle.net/2268/298552)); code `~/Nextcloud/thermo_models/zetropic_HTHP_ahmed_github` |
| **Authors** | Hamed Abedini, Elias Vieren, Toon Demeester, Wim Beyne, Steven Lecompte, Sylvain Quoilin, Alessia Arteconi (KU Leuven, Ghent University, Università Politecnica delle Marche) |
| **License** | MIT (library); original code without LICENSE file, credited and linked (the maintainer is a co-author) |
| **CoolSolve** | 0.5.0@9dc4e70 (CoolProp 8.1.0, 4e195377) — verified against Table 6 of the publication and a re-run of the source code |

## Problem statement

Which pressures does a single-stage heat pump on a pure fluid need to deliver pressurized hot
water at 200 °C from a 110 °C waste-heat stream with a 5 K pinch in both exchangers? The
publication answers it by maximising the COP over five variables (p_ev, p_cd, ΔT_sh, ΔT_sc,
composition) with soft 5 K pinch constraints; at the optimum of a pure fluid the pinch constraints
are active, so the two pressures follow from the two pinch equations once ΔT_sh and ΔT_sc are
fixed at their optimal values. This is the formulation used here: a *design* model (pinch
imposed, pressures unknown) rather than a simulation at fixed pressures.

## Model

States (numbering of the publication): 1 evaporator outlet, 2 compressor inlet (= 1, no
internal heat exchanger), 3 compressor outlet, 4 condenser outlet, 5 valve inlet (= 4), 6 valve
outlet.

- **Compressor** 2 → 3: `h_3 = h_2 + (h_3s − h_2)/eta_is`, `h_3s = ENTHALPY(fluid$, P=P_cd, s=s_2)`, `eta_is = 0.75` (fixed in the publication for a fair comparison of fluids); `W_dot = M_dot (h_3 − h_2)/eta_drive`.
- **Condenser** 3 → 4: subcooling below the bubble point, `T_4 = T_bub(P_cd) − DELTAT_sc` (`h_cond_out`); the sink enters at `T_si_in` and leaves at `T_si_out` at `P_si`, so the duty is fixed by the process, `Q_dot_cd = M_dot_si (h_si_out − h_si_in)`, and the refrigerant flow follows from `Q_dot_cd = M_dot (h_3 − h_4)`.
- **Valve** 4 → 6: isenthalpic.
- **Evaporator** 6 → 1: superheating above the dew point, `T_1 = T_dew(P_ev) + DELTAT_sh` (`h_evap_out`; saturated vapour if 0); the source inlet is given and its outlet results from `Q_dot_ev = M_dot (h_1 − h_6) = M_dot_so (h_so_in − h_so_out)`.
- **Performance**: `COP = Q_dot_cd/W_dot`, `VHC = rho_2 (h_3 − h_4)` (volumetric heating capacity at the suction, as in the source), `r_p = P_cd/P_ev`, `V_dot_2`.
- **Pinch imposition** (pure fluid between single-phase streams): the condensation and the evaporation are isothermal, so the smallest temperature approach of the condenser is at the **dew point** (hottest point of the condensation, against the sink leaving it) and that of the evaporator at the **refrigerant inlet** (against the source leaving it): `PPTD_cd = dT_hx(fluid$, P_cd, h_cd_dew, h_3, 'Water', P_si, h_si_out, r_cd, 1)` and `PPTD_ev = dT_hx(fluid$, P_ev, h_6, h_6, 'Water', P_so, h_so_out, r_ev, −1)`, where `dT_hx` is the temperature difference of the two streams at a refrigerant enthalpy from the energy balance of a counter-flow exchanger (`h_sf = h_sf_a + r (h − h_a)` at the matched end).
- **Composite-profile search** (check, explicit once the pressures are known): each exchanger is discretised on `N` = 40 nodes of equal refrigerant enthalpy step (`DUPLICATE`), the kinks of the two profiles (dew and bubble points of the refrigerant, saturation point of the secondary stream, when inside the exchanger) are added as candidates, and a golden-section search (`GS_min`, 20 steps) refines the minimum in the two node intervals around the smallest node; `MTA_cd`, `MTA_ev` must equal the imposed pinches.

| inputs | value (main / variant) | outputs |
|---|---|---|
| `T_si_in`, `T_si_out`, `P_si`, `M_dot_si` (sink) | 140 °C, 200 °C, 55 bar, 30 kg/s | `P_ev`, `P_cd`, `r_p` |
| `T_so_in`, `P_so`, `M_dot_so` (source) | 110 °C, 3 bar, 70 kg/s | `M_dot`, `W_dot`, `Q_dot_cd`, `Q_dot_ev`, `COP`, `VHC`, `V_dot_2` |
| `fluid$` | `'Water'` / `'Methanol'` | `T_1 … T_6`, `h_1 … h_6`, `x_6`, `T_so_out` |
| `DELTAT_sh`, `DELTAT_sc` (published optimum) | 1 K, 29 K / 0 K, 31 K | `MTA_cd`, `MTA_ev` (check), `i_cd`, `i_ev` (nodes of the smallest nodal value), profiles `h_cd[]`, `dT_cd[]`, `h_ev[]`, `dT_ev[]` |
| `eta_is`, `eta_drive`, `PPTD_ev`, `PPTD_cd`, `N` | 0.75, 1, 5 K, 5 K, 40 | state arrays `P[i]`, `h[i]`, `T[i]`, `s[i]` (diagrams) |

## How to run

```bash
coolsolve ./hthp_water_hot_water.eescode                      # water, about 2 s
coolsolve ./hthp_water_hot_water_methanol.eescode             # methanol variant, about 2 s
```

Both files use their `.initials` (the guess of a block of 16 unknowns is needed; the `k_cd[]`,
`k_ev[]` index arrays are read as guesses too) and the `coolsolve.conf` of the folder
(`tolerance = 1e-6`: the search-based pinch has a residual floor of about 1e-7 K;
`enableEquationScaling = true`: enthalpies, powers and temperature differences share the
block). From the shipped guesses a solve takes 4 iterations (regression baseline); from the
pressures rounded in the publication about 15 (methanol) to 66 (water) iterations, in a few
seconds. Changing `DELTAT_sh`, `DELTAT_sc` or the streams within the subcritical range keeps the
model explicit except for the 16-unknown block; the pinch location hypothesis (dew point, cold
end) must be re-checked with `MTA_cd`, `MTA_ev` when a stream changes phase.

## Results

| quantity | water (main file) | methanol (variant) |
|---|---:|---:|
| `P_ev` / `P_cd` | 0.6257 bar / 12.157 bar | 2.278 bar / 31.42 bar |
| `r_p` | 19.43 | 13.79 |
| `T_1 … T_6` | 88.01, 88.01, 556.97, 159.55, 159.55, 87.01 °C | 86.58, 86.58, 289.29, 156.18, 156.18, 86.58 °C |
| `h_1 … h_6` | 2656.7, 2656.7, 3601.5, 673.9, 673.9, 673.9 kJ/kg | 1119.2, 1119.2, 1479.9, 304.3, 304.3, 304.3 kJ/kg |
| `x_6` | 0.135 | 0.0 (saturated liquid) |
| `M_dot` | 2.678 kg/s | 6.670 kg/s |
| `W_dot` | 2530.7 kW | 2405.8 kW |
| `Q_dot_cd` / `Q_dot_ev` | 7841.5 / 5310.8 kW | 7841.5 / 5435.7 kW |
| `COP` | 3.0985 | 3.2594 |
| `VHC` / `V_dot_2` | 1111.4 kJ/m³ / 7.06 m³/s | 3109.4 kJ/m³ / 3.13 m³/s |
| `T_so_out` | 92.01 °C | 91.58 °C |
| `MTA_cd` / `MTA_ev` (check) | 5.000 / 5.000 K | 5.000 / 5.000 K |
| pinch location (`i_cd`, `i_ev`) | dew point, node 1 (cold end) | dew point, node 1 (cold end) |

Energy balance: `Q_dot_cd − Q_dot_ev − W_dot eta_drive` = 0 (it is an identity of the equations;
the `.sol` gives 0 W and 1e-6 W). Water needs a pressure ratio of 19.4 and leaves the compressor
at 557 °C — the known drawback of water as refrigerant, which the publication mitigates with
ammonia (a mixture CoolProp cannot compute for a compression cycle, see the source inventory).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): T-h diagram with the composite profiles
     (refrigerant and the two water streams) or T-s diagram of the cycle, saved in figures/, e.g.
     ![T-h diagram of the heat pump](figures/hthp_water_hot_water_th.png) + one-line caption -->

## Verification

1. **Publication** (`publication`), Table 6 of Abedini et al. (2023) — design point at the
   published superheating/subcooling:

   | quantity | water: CoolSolve | paper | rel. diff | methanol: CoolSolve | paper | rel. diff |
   |---|---:|---:|---:|---:|---:|---:|
   | `P_ev` [bar] | 0.6257 | 0.6 | 4.3e-2 | 2.278 | 2.3 | 9.4e-3 |
   | `P_cd` [bar] | 12.157 | 12.2 | 3.5e-3 | 31.42 | 31.5 | 2.5e-3 |
   | `P_cd/P_ev` | 19.43 | 19.4 | 1.5e-3 | 13.79 | 13.8 | 6.6e-4 |
   | `COP` | 3.0985 | 3.10 | 4.7e-4 | 3.2594 | 3.28 | 6.3e-3 |
   | `VHC` [kJ/m³] | 1111.4 | 1112 | 5.1e-4 | 3109.4 | 3108 | 4.5e-4 |
   | `T_c,out` [°C] | 556.97 | 232 | — | 289.29 | 289 | 1.0e-3 |

   The table values are rounded (pressures to 0.1 bar), and the published optimum satisfies the
   5 K pinch constraints only approximately once rounded (0.6/12.2 bar give 6.20/5.39 K in the
   source code); imposing the pinches exactly reproduces the published COP within 0.05 % (water)
   and 0.6 % (methanol). **The compressor outlet temperature of water in the paper (232 °C) is
   not reproducible**: the pressure ratio 19.4 from saturated steam at 0.6 bar gives 557 °C with
   `eta_is` = 0.75, in CoolSolve as in the source code (556.97 °C on both sides); 232 °C is
   probably a misprint.
2. **Source re-run** (`source-rerun`): `hthp.heat_pumps.single_stage.HeatPump` (the original
   class, run with the CoolProp HEOS back end 8.1.0 = the commit built into CoolSolve, from a
   copy under `/tmp`, never the source folder) at the pressures solved by the model: the six
   states (T, h, s), the suction density, `x_6`, `M_dot`, `W_dot`, both duties, `COP`, `VHC`,
   `r_p`, the glides, `T_so_out` — **maximum relative difference 1.8e-9 (water, on `T_3`) and
   1.4e-11 (methanol)**; `MTA_ev`, `MTA_cd` agree within 2e-8 K with the local search of the
   source. No variable was excluded.
3. **Checks** (`energy-balance`, `order-of-magnitude`): the composite-profile search confirms
   that the imposed pinch locations are the minima of the profiles (`MTA_cd = MTA_ev = 5.000 K`,
   next candidates ≥ 5.4 K away from the solution); the suction volume flow (7 m³/s for 7.8 MW)
   and the source outlet (92 °C, above the 87 °C evaporating temperature) are physically
   consistent.

## Source and attribution

- H. Abedini, E. Vieren, T. Demeester, W. Beyne, S. Lecompte, S. Quoilin, A. Arteconi, *A
  comprehensive analysis of binary mixtures as working fluid in high temperature heat pumps*,
  Energy Conversion and Management **277** (2023) 116652, doi:10.1016/j.enconman.2022.116652;
  open-access record on [ORBi](https://hdl.handle.net/2268/298552). Funding: Flemish
  Government / Vlaio, Moonshot project Upheat-INES (HBC.2020.2616).
- Code: the authors' GitHub repository "Upheat-INES WP1: comparison framework VHT-HP system"
  (`heat_pumps/single_stage.py` and `heat_pumps/components/`), copy of the maintainer at
  `~/Nextcloud/thermo_models/zetropic_HTHP_ahmed_github` (no git metadata, no LICENSE file:
  credited and linked; the maintainer is a co-author). Original requirements: REFPROP 10.0,
  CoolProp 6.4.1, scipy 1.5.0.
- Inventory rows: `sources/upheat_hthp/inventory.csv` UHP-003.

## Conversion log

- **2026-12-03 — translation (T-TRANSLATE, card C-527)**: the sequential Python evaluation
  (compressors.py, heat_exchangers.py, valves.py, IHX.py) becomes simultaneous EES equations
  with the variable names of the source (`p_ev` → `P_ev`, `deltaT_sh` → `DELTAT_sh`,
  `m_dot_hf`/`m_dot_cf` → `M_dot_si`/`M_dot_so`, `pi` → `r_p`, `pi` being a built-in constant
  of EES). Units: the source works in K, Pa, J; temperatures become °C (differences unchanged).
  The REFPROP 10.0 back end of the source is replaced by CoolProp 8.1.0 (decision D12).
- **2026-12-03 — design formulation**: the source *simulates* a cycle at given pressures and
  leaves the pinch to a penalty of an external optimiser. The model *imposes* the 5 K pinch of
  the optimum: for a pure fluid between single-phase streams the pinch lies at the dew point of
  the condenser and at the refrigerant inlet of the evaporator (isothermal phase change), so two
  plain property-call equations close the two pressures — the two variables the optimiser
  adjusted. `DELTAT_sh` and `DELTAT_sc` stay inputs at the published optimum. `kind =
  optimization`, `CS-GAP-OPTIM` listed for information.
- **2026-12-03 — composite-profile pinch search kept as a check**: the `local_globalized`
  method of the source (breakpoints + bounded minimisation of the temperature difference along
  the exchanger) is translated as a 40-node grid (`DUPLICATE`), the kink candidates
  (`Cand_dT_hx`: property calls only for a point inside the exchanger) and a 20-step golden-section
  search (`GS_min`) in the two node intervals around the smallest node (located with `IdxEq` and
  the `MAX` aggregate). An earlier formulation with this search *inside* the loop did not converge
  reliably (the automatic derivatives of a search that switches between nodes and kinks are
  inconsistent far from the solution): the search is now downstream of the block.
- **2026-12-03 — `coolsolve.conf`**: `tolerance = 1e-6` (residual floor of the search, about
  1e-7 K, as `CSL-0324`) and `enableEquationScaling = true` (enthalpies of 1e6 J/kg, powers of
  1e7 W and temperature differences of 1 K in one block: without it Newton needs 100 damped
  iterations from the rounded pressures, with it 15 to 66).
- **2026-12-03 — glide definitions** of the source kept: condenser glide `T_dew − T_bub`,
  evaporator glide `T_dew − T_6` (both 0 for a pure fluid). `VHC` = suction density ×
  condenser enthalpy drop (the paper writes the ratio, the code and the values use the product).
- **Level**: score of taxonomy §3: equations 350 → 2; largest block 16 → 1; `FUNCTION`,
  `DUPLICATE` arrays → 1; ≥ 3 coupled components (compressor, two exchangers, valve) → 1; no
  semi-empirical/off-design physics → 0; needs `.initials` → 1. Total 6 → level 3.

## Limitations and CoolSolve gaps

- `CS-GAP-OPTIM` is listed for information only: the optimum over ΔT_sh, ΔT_sc and the
  composition is that of the publication (basin hopping on the penalised COP in the source);
  the model runs as a steady design problem and does not re-optimise.
- The pinch-location hypothesis (dew point, cold end) holds for a pure fluid between
  single-phase streams; a condensing source or an evaporating sink (a kink of the secondary
  profile) can move the pinch, which `MTA_cd`/`MTA_ev` would then report below the imposed value.
- No pressure drops, no compressor model beyond `eta_is` (as in the source); water leaves the
  compressor at 557 °C, far above what compressors sustain (the publication's motivation for
  water/ammonia, not computable with CoolProp).

## Niche

Nearest library models: `CSL-0251` (simple R245fa heat pump 80/145 °C from the maintainer's own
notebook: imposed duty, water loops recomputed from imposed pinches — a *component design*
problem) and `CSL-0253` (R1336mzz(Z), imposed pressures, blocked). This model adds the process
integration (sink and source streams of an industrial case, the duty fixed by the process), the
pinch-closing design formulation, water as refrigerant at 200 °C and a peer-reviewed reference
for every number. It is not a near-copy of `CSL-0251` (other problem statement, fluids and
temperature level); whether `CSL-0251` is still needed is left to the maintainer.

## Related models

- `CSL-0464` (zeotropic toluene/ethanol heat pump with IHX): same process and equations on a
  CoolProp mixture, pinch interior to the glide-matched profiles (search inside the loop).
- `CSL-0465` (transcritical R1234ze(Z) for steam drying): gas cooler above the critical pressure.
- `CSL-0251` (simple R245fa HTHP): imposed-duty design of a single-fluid cycle, water loops
  from imposed pinches.
- `CSL-0253` (zeotropic/transcritical R1336mzz(Z), own script): imposed pressures, blocked.
- `CSL-0133` (propane heat pump with pinch-sized exchangers): imposed-pinch formulation at low
  temperature (LaboThapPy).
