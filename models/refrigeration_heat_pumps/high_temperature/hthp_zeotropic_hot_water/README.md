# Zeotropic toluene/ethanol high-temperature heat pump with internal heat exchanger at the pinch-limited design point (hot water 140 → 200 °C)

🟠 **Level 3 · Advanced** &nbsp;|&nbsp; 🎯 **Optimisation** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0464`

Single-stage heat pump on a **zeotropic mixture** (CoolProp binary mixture, mole fractions in
the fluid string) with the process streams of the *pressurized hot water production* case of
Abedini et al. (2023) and a counter-flow **internal heat exchanger**. The 30 K glide of the
mixture is matched to the 60 K glide of the water stream being heated, so that the 5 K pinch
lies *inside* the two-phase profiles: it is **found by a search on the composite T-h profiles
that is part of the solution**, and CoolSolve solves the two pressures of the design (the
variables the publication optimises together with the superheating, the subcooling and the
composition, kept here at the published optimum). COP 3.885 against 3.89 in the publication —
the best mixture cycle of the paper. Variant without internal heat exchanger: toluene/ethanol 0.60 (COP 3.57 published); the
ethanol/p-xylene case of the same table (3.60) is run from it by changing `fluid$`, `DELTAT_sh` and
`DELTAT_sc` (see *How to run*).

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › High-temperature heat pumps |
| **Fluids** | Toluene/Ethanol (0.67 and 0.60 mole toluene); water (sink and source); ethanol/p-xylene by changing `fluid$` |
| **Size** | 239 equations (largest block: 171, the cycle and the two profile searches closed by the two pinch equations); variant 230 (165) |
| **Source** | Abedini et al. (2023), *Energy Conversion and Management* 277, 116652, [doi:10.1016/j.enconman.2022.116652](https://doi.org/10.1016/j.enconman.2022.116652) ([ORBi](https://hdl.handle.net/2268/298552)); code `~/Nextcloud/thermo_models/zetropic_HTHP_ahmed_github` |
| **Authors** | Hamed Abedini, Elias Vieren, Toon Demeester, Wim Beyne, Steven Lecompte, Sylvain Quoilin, Alessia Arteconi (KU Leuven, Ghent University, Università Politecnica delle Marche) |
| **License** | MIT (library); original code without LICENSE file, credited and linked (the maintainer is a co-author) |
| **CoolSolve** | 0.5.0@9dc4e70 (CoolProp 8.1.0, 4e195377) — verified against Tables 6 and 7 of the publication and a re-run of the source code |

## Problem statement

Pressurized hot water from 140 °C to 200 °C from a waste-water stream at 110 °C is a
sensible/sensible case: both streams glide (60 K and 18 K). A pure fluid condenses and
evaporates at constant temperature and must trade pinch against glide; a zeotropic mixture
glides too and can follow the streams. Which mixture, which composition and which pressures give
the highest COP at a 5 K pinch? The publication optimises all five variables; at the optimum
the pinch constraints are active. Given the optimal superheating, subcooling and composition,
this model *imposes* the pinch through a search on the composite profiles, so that the two
pressures are the unknowns — and the minimum temperature approach is located by CoolSolve in
the glide of the mixture (the condenser: just above the dew point, where the profiles are
tangent; the evaporator: inside the two-phase zone).

## Model

States (numbering of the publication): 1 evaporator outlet, 2 compressor inlet, 3 compressor
outlet, 4 condenser outlet, 5 valve inlet, 6 valve outlet.

- **Internal heat exchanger** 1 → 2 (cold stream at `P_ev`) and 4 → 5 (hot stream at `P_cd`),
  counter-flow, same mass flow on both sides, effectiveness `epsilon_IHX = 0.75` as defined in
  the source: `q_IHX = epsilon_IHX MIN(h_2_max − h_1, h_4 − h_5_min)` with `h_2_max` the cold
  stream heated to the hot-stream inlet temperature and `h_5_min` the hot stream cooled to the
  cold-stream inlet temperature (`DELTAT_IHX = T_4 − T_1 > 0` makes the exchange possible);
  `h_2 = h_1 + q_IHX`, `h_5 = h_4 − q_IHX`.
- **Compressor** 2 → 3: `eta_is = 0.75`, `h_3s = ENTHALPY(fluid$, P=P_cd, s=s_2)`.
- **Condenser** 3 → 4: `T_4 = T_bub(P_cd) − DELTAT_sc` (`h_cond_out`); the sink heats from
  `T_si_in` to `T_si_out` at `P_si`, `Q_dot_cd = M_dot_si (h_si_out − h_si_in) = M_dot (h_3 − h_4)`.
- **Valve** 5 → 6: isenthalpic. **Evaporator** 6 → 1: `T_1 = T_dew(P_ev) + DELTAT_sh`
  (saturated vapour if 0); the source cools from `T_so_in`, `Q_dot_ev = M_dot (h_1 − h_6) =
  M_dot_so (h_so_in − h_so_out)` gives `T_so_out`.
- **Performance**: `COP`, `VHC = rho_2 (h_3 − h_4)` (suction state), `r_p`,
  `T_glide_cd = T_dew_cd − T_bub_cd`, `T_glide_ev = T_dew_ev − T_6` (definitions of the source).
- **Pinch search** (inside the loop), as in `CSL-0465`: `N` = 20 nodes of equal refrigerant
  enthalpy step per exchanger, `dT_hx` (temperature difference of the counter-flow streams at a
  refrigerant enthalpy, energy balance `h_sf = h_sf_a + r (h − h_a)`), kink candidates
  (`Cand_dT_hx`: dew and bubble points of the mixture, saturation point of the water streams —
  outside here), the smallest node located with `IdxEq`/`MAX` and refined by the golden-section
  search `GS_min` (20 steps) over the two node intervals around it; `MTA = MIN(nodal minimum,
  search result, kink candidates)`; `PPTD_cd = MTA_cd`, `PPTD_ev = MTA_ev` close the pressures.

| inputs | value (main / variant `noihx`) | outputs |
|---|---|---|
| `T_si_in`, `T_si_out`, `P_si`, `M_dot_si` | 140 °C, 200 °C, 55 bar, 30 kg/s | `P_ev`, `P_cd`, `r_p` |
| `T_so_in`, `P_so`, `M_dot_so` | 110 °C, 3 bar, 70 kg/s | `M_dot`, `W_dot`, `Q_dot_cd`, `Q_dot_ev`, `COP`, `VHC`, `V_dot_2`, `T_so_out` |
| `fluid$` | `'Toluene[0.67]&Ethanol[0.33]'` / `'Toluene[0.60]&Ethanol[0.40]'` | `T_1 … T_6`, `h_1 … h_6`, `x_6`, `T_dew/bub` of both pressures, glides |
| `DELTAT_sh`, `DELTAT_sc` | 0 K, 24 K / 3 K, 33 K | `MTA_cd`, `MTA_ev`, `i_cd`, `i_ev`, profiles `h_cd[]`, `dT_cd[]`, `h_ev[]`, `dT_ev[]` |
| `epsilon_IHX` (main only) | 0.75 (variants: no IHX, state 2 = 1, 5 = 4) | `q_IHX`, `q_IHX_max`, `DELTAT_IHX`, `T_2`, `T_5` |
| `eta_is`, `eta_drive`, `PPTD_ev`, `PPTD_cd`, `N` | 0.75, 1, 5 K, 5 K, 20 | state arrays `P[i]`, `h[i]`, `T[i]`, `s[i]` (diagrams) |

## How to run

```bash
coolsolve ./hthp_zeotropic_hot_water.eescode                                   # with IHX, about 1 min
coolsolve ./hthp_zeotropic_hot_water_noihx.eescode                             # toluene/ethanol 0.60, about 2 min
```

The two files need their `.initials` (blocks of 171 resp. 165 unknowns) and the
`coolsolve.conf` of the folder (`tolerance = 1e-6`: the mixture flashes of CoolProp carry a
noise of about 1e-8 and the search-based pinch a residual floor of 1e-7; `enableEquationScaling =
true`: without it the Newton path from the rounded pressures needs more than 200 damped
iterations — 24 minutes — instead of 15 to 30 iterations). From the shipped guesses the solves
take a few iterations (regression: `CSL-0464`, `CSL-0464:noihx`). **Ethanol/p-xylene** (Table 6, COP 3.60,
the best mixture of the case without IHX): change `fluid$` to `'Ethanol[0.68]&pXylene[0.32]'`, `DELTAT_sh`
to 0 and `DELTAT_sc` to 32 in a copy of the `noihx` file. From the rounded optimum of the paper
(1.1/14.6 bar) the Newton path did not converge in this session; a run with `N` = 40 started from the
solution of the `noihx` file did converge in a scratch run (lost with the scratch folder), so the
variant is not shipped.
CoolSolve prints a warning on every run: *the properties of a CoolProp mixture come from
CoolProp's mixture model, which is predictive* — the binary interaction parameters of CoolProp
8.1.0 are those of REFPROP 10 for this pair, which is why the results follow the publication.

## Results

| quantity | toluene/ethanol 0.67 + IHX (main) | toluene/ethanol 0.60 (`noihx`) |
|---|---:|---:|
| `P_ev` / `P_cd` | 1.193 bar / 11.177 bar | 1.251 bar / 14.136 bar |
| `r_p` | 9.37 | 11.30 |
| `T_1 … T_6` | 103.24, 134.86, 223.79, 145.00, 123.88, 85.14 °C | 104.48, 104.48, 206.38, 145.00, 145.00, 85.86 °C |
| `h_1 … h_6` | 456.1, 506.4, 638.3, 125.7, 75.5, 75.5 kJ/kg | 486.2, 486.2, 621.6, 137.2, 137.2, 137.2 kJ/kg |
| `x_6` / `q_IHX` | 0.194 / 50.3 kJ/kg | 0.299 / — |
| `M_dot` | 15.30 kg/s | 16.19 kg/s |
| `W_dot` | 2018.4 kW | 2191.6 kW |
| `Q_dot_cd` / `Q_dot_ev` | 7841.5 / 5823.1 kW | 7841.5 / 5649.9 kW |
| `COP` | 3.8849 | 3.5780 |
| `VHC` / `V_dot_2` | 1427.8 kJ/m³ / 5.49 m³/s | 1481.5 kJ/m³ / 5.29 m³/s |
| `T_glide,cd` / `T_glide,ev` | 30.06 / 18.10 K | 27.85 / 15.62 K |
| `T_so_out` | 90.27 °C | 90.86 °C |
| `MTA_cd` / `MTA_ev` | 5.000 / 5.000 K | 5.000 / 5.000 K | 5.000 / 5.000 K |
| pinch location | condenser: interior, just above the dew point (`dT_cd_dew` = 5.016 K, search 5.000 K); evaporator: interior, node 13 (`i_ev`), dew point 6.76 K | interior (search), nodes 1 / 21 are 6 K away | interior (search) |

Energy balance: `Q_dot_cd − Q_dot_ev − W_dot eta_drive` = 0 (identity of the equations; the
`.sol` gives −5e-10 W). With the IHX the suction is superheated from 103 °C to 135 °C by the
liquid leaving the condenser (145 → 124 °C): the compression ratio drops from 11.3 to 9.4 and
the COP rises from 3.58 to 3.88 — the trend of the publication (3.57 → 3.89).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): T-h diagram with the composite profiles of the
     condenser and the evaporator (mixture glide against the water streams) and the internal heat exchanger,
     saved in figures/, e.g. ![T-h diagram of the heat pump](figures/hthp_zeotropic_hot_water_th.png) + one-line caption -->

## Verification

1. **Publication** (`publication`):

   | quantity | main (Table 7) | paper | rel. diff | `noihx` (Table 6) | paper | rel. diff |
   |---|---:|---:|---:|---:|---:|---:|
   | `P_ev` [bar] | 1.193 | 1.2 | 5.7e-3 | 1.251 | 1.2 | 4.3e-2 |
   | `P_cd` [bar] | 11.177 | 11.1 | 6.9e-3 | 14.136 | 14.2 | 4.5e-3 |
   | `P_cd/P_ev` | 9.37 | 9.5 | 1.4e-2 | 11.30 | 11.5 | 1.8e-2 |
   | `COP` | 3.8849 | 3.89 | 1.3e-3 | 3.5780 | 3.57 | 2.2e-3 |
   | `VHC` [kJ/m³] | 1427.8 | 1416 | 8.3e-3 | 1481.5 | 1472 | 6.4e-3 |
   | `T_c,out` [°C] | 223.79 | 224 | 9.3e-4 | 206.38 | 207 | 3.0e-3 |
   | `T_glide,cd` [K] | 30.06 | 30.2 | 4.6e-3 | 27.85 | 27.9 | 1.9e-3 |
   | `T_glide,ev` [K] | 18.10 | 17.8 | 1.7e-2 | 15.62 | 15.4 | 1.5e-2 |

   The optima are published rounded (pressures to 0.1 bar, composition to 0.01): at the rounded
   pressures the source code finds pinches of 4.6–6.3 K instead of 5 K, and the COP within 1 %
   of the published value; imposing the pinches exactly gives the table above (COP within 0.3 % and 0.2 %).
2. **Source re-run** (`source-rerun`): the original `HeatPump` class run with the CoolProp HEOS
   mixture back end 8.1.0 (the commit built into CoolSolve) at the pressures solved by the
   models — the six states (T, h, s), suction density, `x_6`, `M_dot`, `W_dot`, duties, `COP`,
   `VHC`, `r_p`, both glides, `T_so_out`, `q_IHX`: **maximum relative difference 5.2e-10 (main,
   on `T_glide_ev`) and 4.9e-11 (`noihx`)**; the pinches agree
   within 2e-8 K with the local search of the source (the source's search is exact here: the
   minima are interior).
3. **Checks** (`energy-balance`, `order-of-magnitude`): the glides (30 K and 28 K against 27.9
   and 30.2 in the paper), the mass flow of 15 kg/s for 7.8 MW (latent heat of 400 kJ/kg) and the
   compressor outlet of 224 °C are consistent with the publication.

## Source and attribution

As for `CSL-0463`: H. Abedini et al., *A comprehensive analysis of binary mixtures as working
fluid in high temperature heat pumps*, Energy Conversion and Management **277** (2023) 116652,
doi:10.1016/j.enconman.2022.116652 ([ORBi](https://hdl.handle.net/2268/298552)); code: copy of
the authors' GitHub repository at `~/Nextcloud/thermo_models/zetropic_HTHP_ahmed_github`
(`heat_pumps/single_stage.py`, `components/IHX.py`, `boundary_conditions/cases/water_water*.json`),
no LICENSE file, credited and linked. Inventory row `sources/upheat_hthp/inventory.csv`
UHP-001.

## Conversion log

- **2026-12-03 — translation (T-TRANSLATE, card C-525)**: units K → °C, names of the source
  (`x_molar` → mole fractions in `fluid$`, `'Toluene[0.67]&Ethanol[0.33]'`, CoolProp mixture
  syntax accepted by CoolSolve; `pi` → `r_p`); REFPROP 10.0 → CoolProp 8.1.0 (decision D12). The
  publication uses the Lemmon–McLinden estimates for pairs without parameters in REFPROP; for
  toluene/ethanol and ethanol/p-xylene REFPROP 10 has parameters, which CoolProp 8.1.0 carries
  (the results follow the publication within its rounding).
- **2026-12-03 — design formulation**: the source simulates at given pressures and leaves the
  pinch to a penalty of an external optimiser; the model imposes the 5 K pinch through the
  composite-profile search, so that the two pressures are solved (the two of the five
  optimised variables that the pinch determines at the optimum). `DELTAT_sh`, `DELTAT_sc` and
  the composition stay inputs at the published optimum; `kind = optimization`, `CS-GAP-OPTIM`
  listed for information.
- **2026-12-03 — pinch search inside the loop**: the `local_globalized` search of the source
  (breakpoints, bounded minimisation) becomes a 20-node grid + kink candidates + golden-section
  refinement; the nodal minimum is part of the closing `MIN` (clean derivative when the minimum
  is at a node). N = 20 suffices here: the minima are interior and smooth, the refinement gives
  them to 1e-7 K.
- **2026-12-03 — internal heat exchanger** (`components/IHX.py`): effectiveness definition and
  minimum of the two maximum possible heat transfers kept; the condenser outlet (state 4) is
  computed before the IHX (it does not depend on the compressor).
- **2026-12-03 — variant**: the toluene/ethanol 0.60 cycle of the case without IHX (Table 6) is
  generated from the equation set of `CSL-0463` (no IHX) with the pinch-closing search of this model;
  the ethanol/p-xylene row was not shipped (see *How to run*). `rho_1` is the compressor suction
  density (state 2, superheated by the IHX in the main file).
- **2026-12-03 — `coolsolve.conf`**: `tolerance = 1e-6`, `enableEquationScaling = true` (see
  the conversion log of `CSL-0463`).
- **Level**: score of taxonomy §3: equations 239 → 1; largest block 171 → 2; `FUNCTION`,
  `DUPLICATE` → 1; ≥ 3 coupled components (compressor, two exchangers, valve, IHX) → 1; no
  semi-empirical physics → 0; needs `.initials` → 1. Total 6 → level 3.

## Limitations and CoolSolve gaps

- `CS-GAP-OPTIM` listed for information only (optimum of the publication, not re-optimised).
- CoolProp's mixture model is predictive (warning at every run); the comparison with the
  publication is within its rounding, but the REFPROP 10.0 binary parameters of the source were
  not available for an independent check. Water/ammonia and water/toluene, the mixtures the
  publication highlights next to these, do not initialise in CoolProp.
- The (P, h) flashes of a CoolProp mixture cost about 1 ms each: a solve from a start far from
  the solution takes one to three minutes (hundreds of flashes per iteration); from the
  shipped `.initials` a few seconds.
- No pressure drops, constant `eta_is`, no compressor outlet-temperature limit.

## Niche

Nearest library models: `CSL-0324` (zeotropic propane/isobutane heat pump from TESPy, imposed
pinch on 51 sectioned profiles, low temperature, tutorial) and `CSL-0253` (own script, imposed
pressures, blocked). This model adds the high-temperature range with an internal heat exchanger,
the process-integrated streams (duty fixed by the industrial case), the kink candidates of the
secondary stream, the golden-section refinement of the pinch and a peer-reviewed reference for
every number. It is not a near-copy of `CSL-0324`
(other fluid behaviour: HTHP mixtures with 30 K glides, IHX, 200 °C).

## Related models

- `CSL-0465` (transcritical R1234ze(Z) for steam drying): same search for the interior pinch of
  a gas cooler; its variant adds this model's IHX on R1336mzz(Z).
- `CSL-0463` (water and methanol, hot-water case): pure fluids, pinch imposed at kink/end.
- `CSL-0324` (zeotropic propane/isobutane, TESPy): imposed pinch on sectioned profiles at low
  temperature.
- `CSL-0253` (zeotropic/transcritical R1336mzz(Z), own script): imposed pressures, blocked.
- `CSL-0133` (propane heat pump with pinch-sized exchangers, LaboThapPy).
