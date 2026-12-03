# upheat_hthp - Upheat-INES WP1 "VHT-HP system" comparison framework (Abedini et al. 2023)

Python/CoolProp model of a single-stage high-temperature heat pump on pure fluids and binary
mixtures, developed for the publication

> H. Abedini, E. Vieren, T. Demeester, W. Beyne, S. Lecompte, S. Quoilin, A. Arteconi,
> *A comprehensive analysis of binary mixtures as working fluid in high temperature heat pumps*,
> Energy Conversion and Management 277 (2023) 116652, doi:10.1016/j.enconman.2022.116652
> (ORBi: https://hdl.handle.net/2268/298552).

Added by the maintainer on 2026-12-02 as a copy of the authors' GitHub repository (folder name
`zetropic_HTHP_ahmed_github`, no git metadata, no LICENSE file) at
`~/Nextcloud/thermo_models/zetropic_HTHP_ahmed_github`; the publication is in the folder
(`1-s2.0-S0196890422014303-main.pdf`). Requirements of the original: REFPROP 10.0, CoolProp 6.4.1,
scipy 1.5.0 (the models of the library use CoolProp 8.1.0 only). Machine-readable backlog:
[`inventory.csv`](inventory.csv) (same columns as `sources/tespy`, ids `UHP-nnn`).

## Content

| path | content |
|---|---|
| `heat_pumps/single_stage.py`, `heat_pumps/components/*.py` | the cycle model: compressor (constant isentropic efficiency), condenser/gas cooler and evaporator (imposed subcooling/superheating, secondary streams given by the process, pinch by a local search on the composite T-h profiles), isenthalpic valve, counter-flow internal heat exchanger of given effectiveness; pure fluids (REFPROP or CoolProp) and binary mixtures (`A[x]&B[1-x]`, mole fractions) |
| `boundary_conditions/cases/*.json` | the three industrial cases of Table 1: `water_water` (pressurized hot water, PHWP), `SSD` (superheated steam drying), `distillation` (latent/latent), each with and without internal heat exchanger |
| `optimizers/`, `optimizers_double_stage/` | dual annealing + basin hopping maximisation of the penalised COP over (p_ev, p_cd, ΔT_sh, ΔT_sc, z) with "smart bounds", fluid screening of 1346 binary mixtures (55 pure fluids), sensitivity studies (results and plots of the paper) |
| `heat_pumps/double_stage.py`, `run_double_stage/`, `optimizers_double_stage/` | double-stage cycle with flash tank (Wang et al. 2019), not part of the publication |
| `testers/`, `boundary_conditions/selection_matrix/` | mixture screening tools (selection matrix, TP glide, flammability lists) |

## 2026-12-02 triage (cards C-524 … C-527, roadmap batch B-24)

The physics, not the code, is translated (workflow §5): the sequential Python evaluation and the
optimiser become an EES design model in which the 5 K pinch closes the two pressures (the variables
the source optimises together with ΔT_sh, ΔT_sc and the composition, which stay inputs at the
published optimum); `kind = optimization`, `CS-GAP-OPTIM` listed for information. The publication
(Tables 4–7) and a re-run of the source code with CoolProp 8.1.0 (the commit of the CoolSolve build)
are the verification references. Duplicate check: `CSL-0253` (own script, R1336mzz(Z), imposed
pressures, blocked), `CSL-0324` (TESPy propane/isobutane, imposed pinch, low temperature) and
`CSL-0251` (own script, R245fa 80/145 °C, imposed duty) are the nearest models; none brings the
process integration (sink/source streams of an industrial case), the transcritical gas cooler or a
publication as reference. No model is replaced.

What CoolProp 8.1.0 cannot compute (not translated): **cyclobutene** (the best fluid of the steam
drying case, Tables 4–5) is not a CoolProp fluid; the mixtures **water/ammonia** and
**water/toluene**, **water/heptane** do not initialise (`Ammonia&Water`, `Water&Toluene`: no usable
binary parameters in CoolProp for these pairs in a compression cycle); the paper's
**R1234ze(Z) with IHX** row (Table 5) is infeasible with the source code itself (gas-cooler outlet
100 °C below the 116 °C steam inlet).

| id | candidate | decision | library model |
|---|---|---|---|
| UHP-001 | PHWP, zeotropic toluene/ethanol with IHX (Table 7) and without IHX (Table 6); ethanol/p-xylene (Table 6) not shipped (no convergence from the rounded optimum in the session) | added | `CSL-0464` |
| UHP-002 | SSD, transcritical R1234ze(Z) (Table 4) | added | `CSL-0465` |
| UHP-003 | PHWP, pure water and methanol (Table 6) | added | `CSL-0463` |
| UHP-004 | distillation case (Tables 2–3): water, toluene, heptane, water/toluene, water/heptane | duplicate | same equations as `CSL-0463` with other streams (run it with the Table 1 boundary conditions); the water mixtures are not computable |
| UHP-005 | SSD, cyclobutene and R1234ze(Z)/cyclobutene (Tables 4–5) | discarded | cyclobutene is not a CoolProp fluid |
| UHP-006 | PHWP, R1336mzz(Z) and R1233zd(E) with IHX (Table 7, transcritical gas coolers) | merged | second design point of `CSL-0465` (variant file) |
| UHP-007 | the other 1340 mixtures of the screening and the relative-volatility (fractionation) analysis | discarded | screening results of the publication, not models; water/ammonia and water/ethanol are not computable or not retained |
| UHP-008 | double-stage cycle with flash tank | todo | not in the publication; to be assessed (low priority) |

CoolSolve notes of the session (not gaps): `pi` is a built-in constant (the compression ratio is
`r_p`); the search-based pinch has a residual floor of about 1e-7 K, hence `tolerance = 1e-6`;
`enableEquationScaling = true` divides the iteration count from a start away from the solution by
5 to 10 (README of each model).
