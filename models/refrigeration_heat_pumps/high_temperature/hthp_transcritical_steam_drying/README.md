# Transcritical R1234ze(Z) high-temperature heat pump at the pinch-limited design point: superheated steam drying (steam 116 → 197 °C)

🟠 **Level 3 · Advanced** &nbsp;|&nbsp; 🎯 **Optimisation** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0465`

Single-stage **transcritical** heat pump with the streams of the *superheated steam drying* case
of Abedini et al. (2023): 2.27 kg/s of drying steam at 1.018 bar heated from 116 °C to 197 °C
by the excess steam of the dryer (115 °C, condensed to saturated liquid at 1.008 bar — the
condensed flow is a result, 0.12 of the 0.13 kg/s available). The high pressure (71 bar) lies
above the critical pressure of R1234ze(Z) (35.3 bar): the condenser is a **gas cooler** whose
outlet is defined by the critical temperature minus the subcooling, the refrigerant stays
single-phase on that side, and the pinch lies *inside* the glide of the supercritical T-h curve
against the steam. The 5 K pinch is therefore **found by a search on the composite profiles
that is part of the solution**, which makes the two pressures unknowns of the design — the
demonstration of CoolSolve here. Variant: R1336mzz(Z) with internal heat exchanger for the
hot-water case (second transcritical design point of the publication, Table 7).

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › High-temperature heat pumps |
| **Fluids** | R1234ze(Z) (main file), R1336mzz(Z) (variant); water as steam (sink and source) |
| **Size** | 346 equations (largest block: 279, the cycle and the two profile searches closed by the two pinch equations); variant 353 (284) |
| **Source** | Abedini et al. (2023), *Energy Conversion and Management* 277, 116652, [doi:10.1016/j.enconman.2022.116652](https://doi.org/10.1016/j.enconman.2022.116652) ([ORBi](https://hdl.handle.net/2268/298552)); code `~/Nextcloud/thermo_models/zetropic_HTHP_ahmed_github` |
| **Authors** | Hamed Abedini, Elias Vieren, Toon Demeester, Wim Beyne, Steven Lecompte, Sylvain Quoilin, Alessia Arteconi (KU Leuven, Ghent University, Università Politecnica delle Marche) |
| **License** | MIT (library); original code without LICENSE file, credited and linked (the maintainer is a co-author) |
| **CoolSolve** | 0.5.0@9dc4e70 (CoolProp 8.1.0, 4e195377) — verified against Tables 4 and 7 of the publication and a re-run of the source code |

## Problem statement

Steam drying needs superheated steam at 197 °C and produces excess steam at 115 °C that must be
condensed: a heat pump with a *latent* source and a *sensible* sink. The publication shows that
the best cycles for this case are **transcritical** (constant temperature at the evaporator, a
large glide in the gas cooler). Given the superheating and subcooling of the published optimum,
which evaporation and gas-cooler pressures give a 5 K minimum temperature approach in both
exchangers? The pinch of the gas cooler is not at an end or at a kink but where the slope of
the supercritical isobar matches the steam line — an interior minimum that the model locates.

## Model

States (numbering of the publication): 1 evaporator outlet, 2 compressor inlet (= 1), 3
compressor outlet, 4 gas-cooler outlet, 5 valve inlet (= 4), 6 valve outlet.

- **Compressor** 2 → 3: `eta_is = 0.75`, `h_3s = ENTHALPY(fluid$, P=P_cd, s=s_2)` (an
  isentropic (P, s) flash into the supercritical region).
- **Gas cooler** 3 → 4: `T_4 = T_crit(fluid$) − DELTAT_sc` (`T_gc_out`; definition of the
  source for transcritical cycles, `P_cd > P_crit_fluid` is part of the design result), `h_4 =
  ENTHALPY(fluid$, P=P_cd, T=T_4)`; the steam sink heats from `T_si_in` to `T_si_out` at
  `P_si` (superheated: `ENTHALPY('Water', T, P)`), so `Q_dot_cd = M_dot_si (h_si_out − h_si_in)`
  and `Q_dot_cd = M_dot (h_3 − h_4)`.
- **Valve** 4 → 6: isenthalpic.
- **Evaporator** 6 → 1 at the subcritical `P_ev`: `T_1 = T_dew(P_ev) + DELTAT_sh`; the source
  steam is cooled from `T_so_in` and condensed to saturated liquid, `h_so_out = ENTHALPY('Water',
  P=P_so, x=0)`, and the condensed flow results from `Q_dot_ev = M_dot (h_1 − h_6) = M_dot_so
  (h_so_in − h_so_out)`; `f_so_avail = M_dot_so/M_dot_so_avail` (0.13 kg/s available) must stay
  below 1.
- **Performance**: `COP = Q_dot_cd/W_dot`, `VHC = rho_2 (h_3 − h_4)`, `T_glide_cd = 0` (source
  convention), `T_glide_ev = T_dew_ev − T_6`.
- **Pinch search** (inside the loop): each exchanger on `N` = 40 nodes of equal refrigerant
  enthalpy step (`DUPLICATE`); `dT_hx(fluid$, P, h, h_a, sf$, P_sf, h_sf_a, r, sgn)` is the
  temperature difference of the counter-flow streams at refrigerant enthalpy `h` from the energy
  balance (`h_sf = h_sf_a + r (h − h_a)` at the matched end); the kinks of the profiles are
  candidates (`Cand_dT_hx`: dew and bubble points of the refrigerant, saturation point of the
  steam source — the evaporator pinch of the main file lies exactly where the steam starts to
  condense); the smallest node is located (`IdxEq`, `MAX`) and refined by a golden-section search
  `GS_min` (20 steps) in the two node intervals around it; `MTA = MIN(nodal minimum, search
  result, kink candidates)` closes the pressure: `PPTD_cd = MTA_cd`, `PPTD_ev = MTA_ev`.

| inputs | value (main / variant) | outputs |
|---|---|---|
| `T_si_in`, `T_si_out`, `P_si`, `M_dot_si` (sink) | 116 °C, 197 °C, 1.018 bar, 2.27 kg/s / 140 °C, 200 °C, 55 bar, 30 kg/s | `P_ev`, `P_cd`, `r_p`, `P_cd/P_crit_fluid` |
| source | `T_so_in` 115 °C, `P_so` 1.008 bar, `M_dot_so_avail` 0.13 kg/s, outlet saturated liquid / `T_so_in` 110 °C, `P_so` 3 bar, `M_dot_so` 70 kg/s, outlet a result | `M_dot`, `M_dot_so`, `f_so_avail`, `W_dot`, `Q_dot_cd`, `Q_dot_ev`, `COP`, `VHC`, `V_dot_2` |
| `fluid$` | `'R1234ze(Z)'` / `'R1336mzz(Z)'` | `T_1 … T_6`, `h_1 … h_6`, `x_6`, `T_so_out` |
| `DELTAT_sh`, `DELTAT_sc` (published optimum) | 3.1 K, 29.1 K / 19 K, 26 K | `T_crit_fluid`, `P_crit_fluid`, `MTA_cd`, `MTA_ev`, `i_cd`, `i_ev`, profiles `h_cd[]`, `dT_cd[]`, `h_ev[]`, `dT_ev[]` |
| `eta_is`, `eta_drive`, `epsilon_IHX`, `PPTD_ev`, `PPTD_cd`, `N` | 0.75, 1, 0 / 0.75, 5 K, 5 K, 40 | state arrays `P[i]`, `h[i]`, `T[i]`, `s[i]` (diagrams) |

The variant adds the internal heat exchanger of `CSL-0464` (1 → 2 at `P_ev`, 4 → 5 at `P_cd`,
`q_IHX = epsilon_IHX MIN(h_2_max − h_1, h_4 − h_5_min)`, the effectiveness definition of the
source).

## How to run

```bash
coolsolve ./hthp_transcritical_steam_drying.eescode                                   # R1234ze(Z), steam drying, about 2 s
coolsolve ./hthp_transcritical_steam_drying_r1336mzz_hot_water_ihx.eescode            # R1336mzz(Z) with IHX, hot water, about 15 s
```

Both files need their `.initials` (a block of 279 resp. 284 unknowns: without guesses the files
fail with `SingularJacobian`) and the `coolsolve.conf` of the folder (`tolerance = 1e-6`: the
search-based pinch has a residual floor of about 1e-7 K; `enableEquationScaling = true`:
enthalpies, powers and temperature differences share the block). From the shipped guesses a
solve takes a few iterations (regression baseline); from the pressures rounded in the
publication 8 iterations (main) and 34 (variant). The regression tests them as `CSL-0465` and
`CSL-0465:r1336mzz_hot_water_ihx`.

## Results

| quantity | R1234ze(Z), steam drying (main) | R1336mzz(Z) + IHX, hot water (variant) |
|---|---:|---:|
| `P_ev` / `P_cd` | 11.587 bar / 71.100 bar | 5.021 bar / 35.267 bar |
| `P_crit_fluid` (transcritical if `P_cd` above) | 35.31 bar | 29.04 bar |
| `r_p` | 6.14 | 7.02 |
| `T_1 … T_6` | 96.09, 96.09, 202.00, 121.02, 121.02, 92.99 °C | 105.00, 135.32, 209.60, 145.35, 123.80, 86.00 °C |
| `h_1 … h_6` | 481.9, 481.9, 522.0, 366.3, 366.3, 366.3 kJ/kg | 465.1, 497.5, 541.9, 393.3, 361.0, 361.0 kJ/kg |
| `x_6` / `q_IHX` | 0.266 / — | 0.385 / 32.3 kJ/kg |
| `M_dot` | 2.348 kg/s | 52.79 kg/s |
| `W_dot` | 94.13 kW | 2343.6 kW |
| `Q_dot_cd` / `Q_dot_ev` | 365.7 / 271.5 kW | 7841.5 / 5497.8 kW |
| `COP` | 3.8848 | 3.3459 |
| `VHC` / `V_dot_2` | 8875 kJ/m³ / 0.041 m³/s | 3959 kJ/m³ / 1.98 m³/s |
| source outlet | `M_dot_so` 0.1187 kg/s (91.3 % of the available), 99.83 °C | `T_so_out` 91.37 °C |
| `MTA_cd` / `MTA_ev` | 5.000 / 5.000 K | 5.000 / 5.000 K |
| pinch location | gas cooler: hot end (`i_cd` = 40, compressor outlet against the steam leaving at 197 °C); evaporator: start of the steam condensation (`dT_ev_kink`) | gas cooler: interior (`i_cd` = 31); evaporator: node 40 (refrigerant outlet) |

Energy balance: `Q_dot_cd − Q_dot_ev − W_dot eta_drive` = 0 (identity of the equations; the
`.sol` gives −6e-8 W and 1e-6 W). In the main file the gas-cooler outlet (121.0 °C) is 5 K
above the steam inlet, but the minimum approach is at the hot end; in the evaporator the
refrigerant (93 °C) faces condensing steam at 99.8 °C, and the smallest approach is where the
superheated refrigerant (96 °C) meets the steam that just started to condense.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): T-h diagram with the composite profiles of
     the gas cooler and the evaporator, or T-s diagram of the cycle, saved in figures/, e.g.
     ![T-h diagram of the transcritical heat pump](figures/hthp_transcritical_steam_drying_th.png) + one-line caption -->

## Verification

1. **Publication** (`publication`):

   | quantity | main: CoolSolve | paper (Table 4) | rel. diff | variant: CoolSolve | paper (Table 7) | rel. diff |
   |---|---:|---:|---:|---:|---:|---:|
   | `P_ev` [bar] | 11.587 | 11.6 | 1.2e-3 | 5.021 | 5.1 | 1.5e-2 |
   | `P_cd` [bar] | 71.100 | 71.1 | 6.2e-6 | 35.267 | 35.4 | 3.8e-3 |
   | `P_cd/P_ev` | 6.136 | 6.1 | 6.0e-3 | 7.023 | 7.0 | 3.4e-3 |
   | `COP` | 3.8848 | 3.88 | 1.2e-3 | 3.3459 | 3.36 | 4.2e-3 |
   | `VHC` [kJ/m³] | 8875.4 | 8871 | 5.0e-4 | 3958.6 | 3998 | 9.9e-3 |
   | `T_c,out` [°C] | 202.00 | 202 | 0 | 209.60 | 218 | 3.9e-2 |

   The published optima are given rounded; the variant's compressor outlet in the paper (218 °C)
   is not reproduced by the source code either (209.5 °C at the rounded optimum, 209.6 °C here):
   the paper's value is probably a misprint, the source re-run below is the reference.
2. **Source re-run** (`source-rerun`): the original `HeatPump` class run with the CoolProp HEOS
   back end 8.1.0 (the commit built into CoolSolve) at the pressures solved by the model — the
   six states (T, h, s), suction density, `x_6`, `M_dot`, `M_dot_so`, `W_dot`, duties, `COP`,
   `VHC`, `r_p`, `T_so_out`: **maximum relative difference 2.7e-13 (main) and 1.8e-11
   (variant)**. `MTA_cd` agrees within 1e-7 K on both sides; `MTA_ev` of the main file differs by
   +0.022 K: the source's local search mis-scales the bound of the secondary-fluid saturation
   point (`add_bounds((h_sf − h_sf_0)/delta_h_wf)` in `get_pinch_point`) and stops at 4.970 K
   where the true minimum, at the start of the steam condensation, is 4.948 K — the model
   evaluates that point exactly (`dT_ev_kink`).
3. **Checks** (`energy-balance`, `order-of-magnitude`): 91 % of the available excess steam is
   condensed; the suction volume flow of 0.04 m³/s for 366 kW is typical of an HFO at 11 bar.

## Source and attribution

As for `CSL-0463`: H. Abedini et al., *A comprehensive analysis of binary mixtures as working
fluid in high temperature heat pumps*, Energy Conversion and Management **277** (2023) 116652,
doi:10.1016/j.enconman.2022.116652 ([ORBi](https://hdl.handle.net/2268/298552)); code: copy of
the authors' GitHub repository at `~/Nextcloud/thermo_models/zetropic_HTHP_ahmed_github`
(`heat_pumps/single_stage.py`, `components/`, `boundary_conditions/cases/SSD.json`,
`water_water_IHX.json`), no LICENSE file, credited and linked. Inventory rows
`sources/upheat_hthp/inventory.csv` UHP-002 (main), UHP-006 (variant).

## Conversion log

- **2026-12-03 — translation (T-TRANSLATE, card C-526)**: units K → °C, names of the source
  (`p_cd` → `P_cd`, `m_dot_hf`/`m_dot_cf` → `M_dot_si`/`M_dot_so`, `pi` → `r_p`, `pi` being a
  built-in constant); REFPROP 10.0 → CoolProp 8.1.0 (decision D12). Cyclobutene, the best fluid
  of this case in the paper (COP 4.11), is not a CoolProp fluid; R1234ze(Z) is the best
  computable pure fluid (3.88).
- **2026-12-03 — design formulation**: the source simulates at given pressures; the model
  imposes the 5 K pinch of the optimum through the composite-profile search, so that the two
  pressures are solved (the variables the optimiser adjusted). `DELTAT_sh` and `DELTAT_sc` stay
  at the published optimum; `kind = optimization`, `CS-GAP-OPTIM` listed for information. The
  paper's R1234ze(Z) row with IHX (Table 5) was not used: its gas-cooler outlet (critical
  temperature − 50 K = 100 °C) lies below the 116 °C steam inlet, which the source code itself
  rejects (pinch −15.9 K).
- **2026-12-03 — pinch search inside the loop**: the `local_globalized` search of the source
  (breakpoints, bounded minimisation) becomes the 40-node grid + kink candidates + golden-section
  refinement; the evaporator pinch of the main file is a *kink* (the source's own search misses
  it by 0.02 K). The nodal minimum `dT_*_min` is part of the closing `MIN` so that, when the
  minimum lies at a node (gas cooler: hot end), the derivative of the residual is that of a plain
  property call.
- **2026-12-03 — variant**: generated from the equations of the main file (gas cooler) and of
  `CSL-0464` (internal heat exchanger) with the hot-water streams; R1336mzz(Z) is available in
  CoolSolve 0.5.0 (`CS-GAP-FLUIDS-R1336MZZ` of `CSL-0253` no longer reproduces with this build).
- **2026-12-03 — `coolsolve.conf`**: `tolerance = 1e-6`, `enableEquationScaling = true` (see
  the conversion log of `CSL-0463`).
- **Level**: score of taxonomy §3: equations 346 → 2; largest block 279 → 2; `FUNCTION`,
  `DUPLICATE` → 1; ≥ 3 coupled components → 1; no semi-empirical physics → 0; needs `.initials` →
  1. Total 7 → level 4 by the rubric, moved to **level 3**: the block size is the 40-node search
  grid (3 equations per node), the physics is a single-stage cycle.
- **2026-12-27 — dashboard** `dashboards/main.html`: schematic of the heat pump, T-s diagram, temperature profile of the steam generation with the pinch. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- `CS-GAP-OPTIM` listed for information only (optimum of the publication, not re-optimised).
- The search-based pinch makes the Newton path from a start far from the solution irregular;
  from the shipped `.initials` (or the rounded pressures of the publication) the files solve in
  seconds. N = 40 nodes and 20 golden-section steps give the pinch to 1e-7 K here; a sharper
  interior minimum would need more nodes.
- No pressure drops, constant `eta_is`, no compressor outlet-temperature limit (the source
  penalises 2000 K only).

## Niche

Nearest library models: `CSL-0253` (transcritical R1336mzz(Z) from the maintainer's own script:
imposed pressures, imposed duty, blocked) and `CSL-0145` (CO2 transcritical booster for
refrigeration). This model adds a transcritical *high-temperature* cycle with a steam sink and a
condensing-steam source (latent/sensible case), the `T_crit`-based outlet definition of the
publication, the interior pinch of the gas cooler solved by CoolSolve, and a peer-reviewed
reference. The variant covers the HFO transcritical cycles with an internal heat exchanger
(Table 7).

## Related models

- `CSL-0464` (zeotropic toluene/ethanol with IHX): same search for the glide-matched pinch of a
  mixture, subcritical, hot-water case.
- `CSL-0463` (water and methanol, hot-water case): pinch imposed at kink/end, search as a check.
- `CSL-0253` (zeotropic/transcritical R1336mzz(Z), own script): imposed pressures, blocked.
- `CSL-0145` (CO2 transcritical booster refrigeration): transcritical gas cooler at low temperature.
- `CSL-0324` (zeotropic propane/isobutane, TESPy): imposed pinch on sectioned profiles at low temperature.
