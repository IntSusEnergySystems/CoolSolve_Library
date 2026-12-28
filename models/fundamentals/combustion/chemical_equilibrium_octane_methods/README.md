# Chemical equilibrium of octane + 120 % theoretical air: law of mass action and Lagrange multipliers

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0366`

Equilibrium mole fractions of the six product species CO2, CO, H2O, N2, O2 and NO of the combustion of
1 kmol of octane with 120 % of the theoretical air at 1850 K and 1 bar. The same problem is solved twice
with two classic methods: by the law of mass action with two dissociation reactions (main file, EES example
`ChemEq`) and by the Lagrange method of undetermined multipliers applied to the Gibbs function (variant,
EES example `LaGrange`). Both CoolSolve files agree on every mole fraction within 1.2e-7 (relative).
A third file (`…_adiabatic.eescode`, EES example `janaf.ees`) closes the same law-of-mass-action
equilibrium with the adiabatic energy balance instead of an imposed temperature: the equilibrium
flame temperature at 5 bar follows from H_reactants = H_products.

| | |
|---|---|
| **Category** | Fundamentals › Combustion |
| **Fluids** | CO2, CO, H2O, N2, O2, NO (ideal-gas species) |
| **Size** | main: 29 equations (largest block: 11); variant: 61 equations (largest block: 28); adiabatic variant: 40 equations (largest block: 28) |
| **Source** | EES-Community/ees-examples (MIT), `Case_Study/chemeq.ees` and `Case_Study/lagrange.ees`, commit `5c703d0`; the binary copies with the stored solutions are `~/Nextcloud/thermo_models/EES_library/ChemEq.EES` and `LaGrange.EES`. The adiabatic variant comes from `janaf.ees` (`~/Nextcloud/thermo_models/EES_library/janaf.ees`, row EEL-068; no `janaf.ees` copy in ees-examples) |
| **Authors** | S. A. Klein / F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` in `model.json`) |

## Problem statement

Octane is burned with 120 % of the theoretical air (a = 15 kmol O2, i.e. 1.2 × 12.5, and 3.76·a kmol N2 per kmol of
octane). The products leave at T = 1850 K and P = 1 bar and are assumed to be the six species
CO2, CO, H2O, N2, O2 and NO:

    C8H18 + a (O2 + 3.76 N2) = b CO2 + c CO + d H2O + e N2 + f O2 + g NO

The four atom balances (C, H, O, N) fix four of the six coefficients; the last two come from chemical
equilibrium, written either as two laws of mass action or as the stationarity of the Gibbs function.

## Model

**Main file — law of mass action (`chemical_equilibrium_octane_methods.eescode`).** The two dissociations
CO2 ⇌ CO + ½ O2 and N2 + O2 ⇌ 2 NO have the equilibrium constants K1, K2 defined from the
standard-state Gibbs energies g° = h − T·s of the species at T and the reference pressure of 1 bar
(`FUNCTION Gibbs`; `MolarMass()` converts the mass-basis property functions to J/kmol), with
ΔG° = −R·T·ln(K) (the law of mass action) and K1 = y_CO·sqrt(y_O2·P/P_ref)/y_CO2,
K2 = y_NO²/(y_O2·y_N2). Unknowns: b…g (kmol), K1, K2.

**Variant — Lagrange multipliers (`chemical_equilibrium_octane_methods_lagrange.eescode`).** The
extensive Gibbs function G = Σ nᵢ·gᵢ, with the partial Gibbs energies gᵢ = hᵢ − T·sᵢ(T, P·yᵢ), is
stationary under the four atom balances: dG[i] + Σⱼ Λ[j]·D[i,j] = 0 for the six species, with the
(negative) element potentials Λ[1..4] (C, H, O, N) as extra unknowns and D[i,j] the atoms of element j in species i.
No optimisation command is needed. The stationarity conditions are written in kJ/kmol (as in the
`$VarInfo` of the original), which does not change the equations and keeps the solver block well
conditioned.

Inputs: none (T and P fixed in the equations). Outputs: mole fractions y_CO2 … y_NO [-], the molar
amounts b…g [kmol], K1, K2 [-] and the element potentials [kJ/kmol] (variant).

## How to run

    coolsolve ./chemical_equilibrium_octane_methods.eescode
    coolsolve ./chemical_equilibrium_octane_methods_lagrange.eescode
    coolsolve ./chemical_equilibrium_octane_methods_adiabatic.eescode

The `.initials` files carry guess values taken from the EES stored solutions; `coolsolve.conf` selects the
`Newton, TrustRegion` pipeline with equation scaling (the equilibrium blocks mix kmol-scale amounts with
mole fractions of 1e-5…0.7; plain Newton alone does not converge on the law-of-mass-action block).
Both files are regression-tested as `CSL-0366`, `CSL-0366:lagrange` and `CSL-0366:adiabatic`.

## Results

| Quantity | Law of mass action | Lagrange multipliers | EES ChemEq stored | EES LaGrange stored |
|---|---|---|---|---|
| y_CO2 [-] | 0.105192 | 0.105192 | 0.105192 | 0.105384 |
| y_CO [-] | 1.9925e-4 | 1.9925e-4 | 1.9968e-4 | 1.6812e-5 |
| y_H2O [-] | 0.118565 | 0.118565 | 0.118565 | 0.118576 |
| y_N2 [-] | 0.742079 | 0.742079 | 0.742078 | 0.742147 |
| y_O2 [-] | 0.0321041 | 0.0321041 | 0.0321037 | 0.0320165 |
| y_NO [-] | 1.86062e-3 | 1.86062e-3 | 1.86194e-3 | 1.85950e-3 |

Largest difference between the two CoolSolve methods: **1.16e-7 (relative, on g/y_NO)**.
The EES `LaGrange.EES` stored solution differs from its own `ChemEq.EES` (y_CO lower by a factor 12):
the original file pairs `dG[4] = g_O2` with D-row 4, the nitrogen balance, and `dG[5] = g_N2` with
D-row 5, the oxygen balance — the stored solution satisfies these crossed equations and is therefore
not the Gibbs minimum; see the conversion log.

**Adiabatic variant** (EES example `janaf.ees`, its own stored solution): T = 1835.38 °C
(EES 2107.27 K = 1834.12 °C, +0.07 %), y_CO2 0.104538, y_CO 8.207e-4, y_H2O 0.118528,
y_N2 0.740871, y_O2 0.031428, y_NO 3.814e-3 (sum 1); HR = HP = −2.4610e8 J/kmol
(EES −2.46098e8 kJ/kmol ×1000).

![Equilibrium mole fractions versus temperature](figures/chemical_equilibrium_octane_methods_species_vs_T.svg)

## Verification

1. **EES stored solutions** (`tools/compare_solution.py --ees-units`, CoolSolve 0.5.0@b90fef3):
   main file vs `ChemEq.EES`: 28 common variables, 4 differ (rtol = 0.001) — c, K_1, y_CO at
   2.16e-3, K_2 at 1.43e-3 (EES 8.868 species data — JANAF-based NO — vs the NASA-Glenn polynomials
   of CoolSolve; the same deviation as the CoolSolve example `chemical_equilibrium_octane`,
   y_CO −0.22 % in the register). Variant vs `LaGrange.EES`: 58 common variables, 24 differ —
   expected, the variant fixes the dG[4]/dG[5] swap of the original (y_CO 9.16e-1 against the
   crossed-equation stored value; y_CO2 1.82e-3, y_O2 2.73e-3, the same property-data deviation).
2. **Cross-check with the 14-species equilibrium** at the same conditions
   (`CALL CHEM_EQUIL(1E5, 1576.85 °C, 0, 8/25.2, 18/25.2, 3.76)`, the EES external routine built into
   CoolSolve, NASA-Glenn data): x_CO 1.99986e-4 (+0.37 %), x_CO2 0.105167 (−0.024 %), x_H2O
   0.118121 (−0.37 %), x_N2 0.741912 (−0.02 %), x_O2 0.0319303 (−0.54 %), x_NO 1.85511e-3
   (−0.30 %) against the six-species model. All six species agree within 0.6 %: the six-species set
   is closed under the same element potentials, and the small differences are the atoms taken by the
   eight extra species of the large set (H2, OH, H, O, N, NO2, CH4, Ar are near-zero here except
   x_OH = 7.2e-4, x_O = 3.4e-5, x_H2 = 5.6e-5).
3. **Adiabatic variant vs `janaf.EES`** (EEL-068) stored solution (`--ees-units`, CoolSolve 0.5.0@e7e814d):
   40 common variables, 7 differ (rtol = 0.001) — c, K_1, y_CO at 7.1e-3, K_2, y_NO, g at 2.5e-3,
   h_H2O at 1.5e-3; all of them are the same EES-JANAF vs NASA-Glenn property-data deviation as in
   item 1, amplified through `ln(K)` at the higher equilibrium temperature (2107 K) and 5 bar. The
   mole amounts b…g, the Gibbs energies and DELTAG° values, HR/HP and T (T +0.07 %, 6.9e-4) agree
   within rtol. `R#` (built-in constant) has no EES record to compare.

## Niche

Nearest library models: `CSL-0264` (*temperature_pressure_effects_dissociation*, same octane fuel with
20 % excess air, but the mole fractions come from the EES `CALL CHEM_EQUIL` external routine instead of
equations written in the model, and its sweeps are pressure/temperature effects at 2500 K default) and
`CSL-0150` (*adiabatic_flame_dissociation*, CH4/fuel-oil adiabatic flame solved with `CALL CHEM_EQUIL`).
This model adds the equilibrium conditions written out explicitly in the model — the law of mass action
with its standard-state Gibbs energies, and the Lagrange multiplier stationarity — at fixed T and P, so
the two classic textbook methods can be studied and compared (they agree to 1e-7 in CoolSolve, and the
import documents and corrects the crossed dG[4]/dG[5] pairing of the original LaGrange example).
`min_G.ees`/EEL-077, the third example of the set (direct Gibbs minimisation with Min/Max), is documented
only: CoolSolve has no optimiser (CS-GAP-OPTIM). `chemeq_converge.ees`/EEL-030 (11 species, 3000 K,
convergence showcase) is described in the conversion log and not shipped as a file.

## Source and attribution

EES example files distributed with EES by S. A. Klein / F-Chart Software (© 1993–2024, MIT licence),
citable copy: https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/chemeq.ees and
`lagrange.ees` (the `Case_Study` examples; no book is named in the files). The binary `.EES` copies in
`~/Nextcloud/thermo_models/EES_library/` (EES X8.868, licence stamp of Professor S. A. Klein removed by
the extraction tool) provided the stored solutions used for verification. Property data: CoolProp
ideal-gas substances (formation enthalpies included) and the NASA-Glenn polynomials for NO
(CS-GAP-FLUIDS-NASA-SPECIES), EES its own JANAF-based data: absolute Gibbs energies agree within ~1e-4.

## Conversion log

- **2026-11-21 — import** (`tools/ees_extract.py` on `ChemEq.EES`/`LaGrange.EES`, EES X8.868): unit
  system `SI MOLE DEG BAR K KJ` converted by hand to SI-°C-Pa-J: T = 1576.85 °C ("1850 K in the
  original"), P = P_ref = 1E5 Pa ("1 bar in the original"), R = R# in J/kmol-K, the Gibbs energies
  in J/kmol through `MolarMass()`, and `T_K = T + 273.15` in `R*T_K*ln(K)`; mole amounts stay in kmol.
  Mole fractions unchanged. Files named `chemeq.ees`/`lagrange.ees` in the citable ees-examples copy
  are the same programs in plain text.
- **2026-11-21 — units of the variant**: the EES file is in kJ/kmol (molar basis); the CoolSolve
  property functions return J/kg, so `g_i = MolarMass(...)*(Enthalpy - T_K*Entropy)` [J/kmol]; the
  stationarity conditions are divided by 1000 (Λ in kJ/kmol, as in the `$VarInfo` of the original,
  which CoolSolve ignores — unknown directive, warning P010-free since the line was dropped).
- **2026-11-21 — equivalent-input rewrite (decision D11 type) in the variant**: the original evaluates
  the entropy at the partial pressure, `Entropy(...,P=P*y_i)`; with y_CO ≈ 2e-4 the iterated calls sit
  at partial pressures of 20–186 Pa, at the 1000 Pa evaluation floor of the solver, and the block never
  converged (thousands of iterations, then negative mole fractions). The Gibbs energy is therefore
  evaluated as `g_i = MolarMass*(Enthalpy(T) - T_K*Entropy(T,P_ref)) + R*T_K*ln(y_i*P/P_ref)`, the
  exact ideal-gas identity s(T,P·y) = s(T,P_ref) − R·ln(y·P/P_ref): the property calls leave the
  iterative block and the equations are unchanged mathematically (the file then solves in 3 iterations
  to rtol 1e-9). `P_ref` and `R=R#` added for the identity. Verified: the two files agree to 1.16e-7.
- **2026-11-21 — correction of a genuine error of the original** (`lagrange.ees`): the assignments
  `dG[5]=g_N2` / `dG[4]=g_O2` pair g_O2 with D-row 4 (the nitrogen balance) and g_N2 with D-row 5
  (the oxygen balance). The stored solution of `LaGrange.EES` satisfies these crossed equations
  (g_CO = Λ[1] + Λ[3] with the crossed pairing holds to 5 digits, and the resulting y_CO is 12× lower
  than the true equilibrium). The variant swaps them (`dG[4]=g_N2`, `dG[5]=g_O2`); impact: y_CO from
  1.68e-5 to 1.9925e-4, y_CO2 −0.18 %, y_O2 +0.27 %.
- **2026-11-21 — variable names**: kept (b…g, g|o_CO2, DELTAG|o_1, y_CO2…; CoolSolve parses `|` in
  names). EES GUI lines dropped: `$TabStops`, `$ShowWindow`/plot comments of `chemeq.ees` (none
  present), the `{$WD$ C:\EES_DEV}` tag of `lagrange.ees`, and the `$VarInfo` units directives
  (unsupported, units only). Guesses of the variant in `.initials` are the stored-solution values
  (converted); those of the main file are the EES guess values.
- **2026-11-21 — EEL-030 (`chemeq_converge.ees`) documented, no file**: the 11-species example
  (O2, N2, CO2, CO, H2O, H2, OH, NO, NO2, C(gr), CH4) at T = 3000 K, near-stoichiometric air
  (molesO = 25, molesN = 94.35) is a convergence showcase (guess values and limits for the exp
  equations), not a new physics case: its purpose is covered by the built-in 14-species
  `CALL CHEM_EQUIL` (CS-GAP-CHEM-EQUIL, used by CSL-0264/CSL-0150) and by this model's equations.
  Shipping it would have needed a rewrite of `GibbsFreeEnergy(...)` (not a CoolSolve built-in;
  unverified suggestion) and of the string array N$[i..] (decision D14), and the graphite species
  'C' of the NASA-Glenn table is not registered (`CALL NASA: unknown species`), so dGdN10 could not
  be kept faithfully.
- **2026-11-21 — EEL-077 (`min_G.ees`) documented, no file**: direct minimisation of the same Gibbs
  function with the Min/Max command on c and g (two degrees of freedom); CoolSolve has no optimiser
  (CS-GAP-OPTIM, registered) and the model is a third writing of the same equilibrium (stored values
  of min_G.EES: y_CO2 0.10538, y_CO 1.68e-5 — the crossed-equation values, as in the unfixed
  LaGrange.EES).
- **Level** (taxonomy.md §3): 39/60 equations (1) + largest block 11 and 28 (2) + functions/arrays
  present (1) + no multi-zone (0) + no off-design (0) + needs guesses and a tuned `coolsolve.conf` (1)
  = 5 → level 3; moved to **level 2** (−1): a single-state textbook example whose difficulty is the
  property-data plumbing, not the modelling.
- **2026-11-22 — EEL-068 (`janaf.ees`) merged here as the adiabatic variant** (card C-511): the
  equation diff against the main file shows the identical six-species stoichiometry, mass-action
  equations and Gibbs closure; the additions are the unknown product temperature T from the adiabatic
  balance `HR = HP` (liquid octane, air at 300 K), `P = 5 bar`, and the liquid-octane formation
  enthalpy −249952 kJ/kmol given as data. Shipped as `chemical_equilibrium_octane_methods_adiabatic.eescode`.
  Unit system `SI MOLE DEG BAR K KJ` converted by hand: `P = 5E5 Pa`, `P_ref = 1E5 Pa`, T unknown in °C
  with `T + 273.15` inside the `ln(K)` equations, molar enthalpies and Gibbs energies in J/kmol through
  `MolarMass()`, `h_f_C8H18 = −249952E3 J/kmol`, reactant temperature `300 K → 26.85 °C`. The original's
  `CALL NASA` in procedure `h&g` and function `hf` (redundant since EES 8, as the file's own comment
  says) is replaced by direct ideal-gas property calls (decision D12; NASA-Glenn species built into
  CoolSolve); the procedure is renamed `h_and_g` and takes `P_ref` as an argument. `$TabStops 0.25 3 in`
  and the `$UnitSystem` line dropped (GUI/display lines). `.initials` = stored values of T (converted
  to °C) and b…g. No figure: single operating point, no sweep in the original. `coolsolve.conf` of the
  folder (Newton + TrustRegion, equation scaling) applies to the variant as well (largest block 28).
- **2026-12-28 — correction** (CoolSolve 0.6.0@1611a8a): in the Lagrange variant, `dG[i]` was inside the sum over the four elements, as in the original, and counted four times: `dG[i]/1000+sum(Lambda[j]*D[i,j],j=1,4)=0`. The composition is the same, `Lambda` is divided by four (−418 124, −223 187, −245 565, −207 499 kJ/kmol for C, H, O, N). Text: `a` is 15 kmol. Limits of the main file stated.
- **2026-12-28 — dashboard** `dashboards/main.html`: equilibrium reactor with the two reactions, mole fractions of the law of mass action beside a Lagrange solve done in the page, element potentials. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- Six product species only: NO2, H2, OH, OH-derived species and solid carbon are absent (the
  14-species cross-check quantifies the effect: ≤ 0.6 % on the six major fractions at 1850 K).
- The `.initials` of the variant are specific to the 1850 K point; at other temperatures the
  mole-fraction block may converge to non-physical mole fractions without re-tuned guesses
  (observed in a 1200–2600 K sweep of the main file).
- The main file does not converge at high temperature together with high pressure, and at 1900 °C and 1 bar it can end on a
  root with `y_NO` < 0: check the sign of the mole fractions.
- No CoolSolve gap blocks the native files: `missing_features` is empty. CS-GAP-OPTIM (registered,
  not listed here: no Min/Max in the shipped files) is documented for EEL-077 only.

## Related models

- CSL-0264 (Temperature and pressure effects on dissociation of combustion products): same fuel and
  air type, 14-species equilibrium by `CALL CHEM_EQUIL`; used here as the cross-check reference.
- CSL-0150 (Adiabatic flame temperature of CH4 or fuel oil with or without dissociation): solves the
  equilibrium and the energy balance together by `CALL CHEM_EQUIL`; the 6-species adiabatic case of
  its file is the closest relative of this model's fixed-T equilibrium.
