# Adiabatic flame temperature of octane with humid excess air

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0376`

Octane gas at 25 °C is burned steadily and adiabatically with 30 % excess air, also at 25 °C and
1 atm, whose relative humidity is 60 %: the exit temperature of the products follows from the first
law, H_reactants = H_products. The combustion air carries water vapour (humidity ratio from
`HumRat(AirH2O)`), which enters both the oxygen balance and the enthalpy balance.

| | |
|---|---|
| **Category** | Fundamentals › Combustion |
| **Fluids** | AirH2O (psychrometrics), O2, N2, H2O, CO2 (ideal-gas species) |
| **Size** | 14 equations (largest block: 3) |
| **Source** | EES example `adiabatic_combustion` (EES-Community/ees-examples, MIT), commit `5c703d0`; the binary copy with the stored solution is `~/Nextcloud/thermo_models/EES_library/adiabatic_combustion.EES` (row EEL-015) |
| **Authors** | S. A. Klein / F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@e7e814d — verified (see `verification` in `model.json`) |

## Problem statement

    C8H18 + a (O2 + 3.76 N2 + w H2O) = 8 CO2 + b H2O + c N2 + d O2

The water carried by the air is expressed per kmol of O2, `w = 4.76·W·MM(Air)/MM(H2O)` with `W` the
humidity ratio [kg/kg dry air] of AirH2O at 25 °C, 1 atm and 60 % RH. The theoretical reaction
(`a_theo`, `b_theo`, with `d = 0`) and the excess-air reaction (30 % excess: `a = 1.3·a_theo`) are
written as separate atom balances. The water of the air crosses the theoretical reaction unchanged
(`a_theo*(2+w) = 16 + b_theo`), so `a_theo` = 12.5 kmol O2/kmol octane, as with dry air. The original
writes `b`, the water of the real reaction, in that balance: `a_theo` = 12.67 (see the conversion log).
The fuel enthalpy is the formation enthalpy of gaseous octane (−208450 kJ/kmol, data); the reactants
enter at 25 °C, so their sensible enthalpy is zero and the balance reduces to the products' enthalpy.

## Model

14 equations: the humidity ratio `w`, the five stoichiometric unknowns (`a_theo`, `a`, `b`, `b_theo`,
`c`, `d` minus the two data), and the enthalpy balance `HR = HP` on `T`. Molar species enthalpies
[J/kmol] are ideal-gas property calls converted from the CoolSolve mass basis with `MolarMass()`
(the original ran in EES molar units, kJ/kmol). The original's `$VarInfo T Guess=100` sets the guess
on T — the example's pedagogical point is that the system also has a root near absolute zero
(EES stored T = 1.4359 K), absurd but satisfying the equations; EES reaches the physical root with a
guess of 100–500 K.

## How to run

    coolsolve ./octane_combustion_humid_excess_air.eescode

## Results

| Quantity | CoolSolve | CoolSolve, original equation | EES stored | rel. diff of the two last |
|---|---:|---:|---:|---:|
| w [kmol H2O/kmol O2] | 0.0914490 | 0.0914490 | 0.0910685 | 4.16e-3 |
| a_theo [kmol] | 12.5 | 12.673852 | 12.673118 | 5.8e-5 |
| a [kmol] | 16.25 | 16.476007 | 16.475054 | 5.8e-5 |
| b [kmol] | 10.486047 | 10.506715 | 10.500358 | 6.1e-4 |
| b_theo [kmol] | 10.143113 | 10.159012 | 10.154122 | 4.8e-4 |
| c [kmol] | 61.1 | 61.949787 | 61.946202 | 5.8e-5 |
| d [kmol] | 3.75 | 3.976007 | 3.975054 | 2.4e-4 |
| T [°C] | 1717.67 | 1699.35 | (−271.71, degenerate root) | — |

CoolSolve: T = 1717.67 °C = **1990.8 K**. With the oxygen balance of the original it gives 1699.35 °C =
1972.5 K, the physical root documented in the comment of the file ("the expected solution of T=1972 K"):
1.4 % too much air cools the flame by 18 K. `HR = HP = −5.6781e8 J/kmol`; the EES stored HR/HP
(−5.7125e8) belong to the degenerate-T run and are not comparable. The stoichiometry is independent
of the root, so the seven mole-number rows verify the system directly. The largest deviation, 4.2e-3
on `w`, is the humid-air property backend (EES moist air vs CoolProp AirH2O); it propagates at
≤ 6.1e-4 into the mole numbers (`w` enters `a_theo` only through `0.15·w` in the original equation).

No figure: single operating point, no sweep or profile in the original.

## Verification

Made on the equations of the original, before the correction of the theoretical oxygen balance.

1. **EES stored solution** of the binary copy (`~/Nextcloud/thermo_models/EES_library/adiabatic_combustion.EES`,
   EES X8.868) with `tools/compare_solution.py --ees-units`: 12 common variables, 4 differ
   (rtol = 0.001) — `w` 4.16e-3 (humid-air backend), `T` and `HR`/`HP` 2.7e-3/1.16 because the stored
   run holds the degenerate root near absolute zero documented in the file comment. All stoichiometric
   variables and the two data agree within 6.1e-4. (`R_h`, `P_atm` have no EES records.)
2. **Physical root**: T = 1972.5 K against the value 1972 K stated in the original file's comment
   (+0.02 %). In CoolSolve the physical root is reached from the default guess of 1, from the
   faithful `$VarInfo` guess (100 K → −173.15 °C) and from the binary's 500 K recipe (the shipped
   `.initials`); the degenerate root was not recovered by the CoolSolve solver at any of the tested
   guesses (tested −270 °C).

## Niche

Nearest library model: `CSL-0046` (*octane_combustion_400pct_air*, same fuel and the same
H_R = H_P closure, but 400 % theoretical **dry** air, mass-basis data for the formation enthalpies
and the dosage outputs; equation diff: different balances, different closure of the air stream —
no humidity). The other flame-temperature models, `CSL-0150` (CH4/fuel oil, with optional
dissociation) and `CSL-0366` (equilibrium at fixed T), use dry air too. This model adds the **humid
combustion air**: the humidity ratio of the air enters the atom balances and the enthalpy of the
reactants, and the adiabatic temperature drops accordingly (60 % RH at 25 °C: w ≈ 0.091 kmol
H2O/kmol O2). It also documents the guess-value pitfall (two roots) of the original EES example.

## Source and attribution

EES example file distributed with EES by S. A. Klein / F-Chart Software (MIT licence), citable copy:
https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/adiabatic_combustion.ees
(no book is named in the file). The binary `.EES` copy in `~/Nextcloud/thermo_models/EES_library/`
(EES X8.868, licence stamp of Professor S. A. Klein removed by the extraction tool) provided the
stored solution used for verification. Property data: CoolProp ideal-gas substances (formation
enthalpies included) and CoolProp AirH2O for the humid-air state; EES 8.868 its own moist-air and
JANAF-based ideal-gas data: `w` agrees within 4.2e-3.

## Conversion log

- **2026-11-22 — import** (`tools/ees_extract.py` on `adiabatic_combustion.EES`, EES X8.868; the
  text copy `Case_Study/adiabatic_combustion.ees` of ees-examples carries the same equations):
  unit system `SI MOLE DEG KPA K KJ` converted by hand to SI-°C-Pa-J mass basis. `P = 101.3 kPa →
  101325 Pa`; `h_octane_g = −208450 kJ/kmol → −208450E3 J/kmol`; `TR = ConvertTemp(C,K,25)` →
  `TR = 25` (°C, the CoolSolve property calls take °C; the original converted to 298.15 K for its
  molar JANAF calls); the molar enthalpy balance (kJ/kmol) is kept per kmol of fuel with the
  property calls converted to J/kmol by `MolarMass(X)*enthalpy(X,T=…)`; `HumRat(Airh2o,T=TR,P=…,r=…)`
  keeps its form with `P` in Pa. Relative humidity named `R_h` (`R` alone is too generic next to
  the gas constant; value unchanged).
- **2026-11-22 — dropped GUI/display lines**: `$UnitSystem`, `$TabStops 1 5 cm` (binary) /
  `$TabStops 10 cm` (text copy). The `$VarInfo T Guess=100` directive (unsupported in CoolSolve,
  units-only + guess) is replaced by the guess in `octane_combustion_humid_excess_air.initials`;
  CoolSolve converges to the physical root from every guess tested (see Verification).
- **2026-11-22 — equations kept as written** (corrected on 2026-12-28, see below): the theoretical oxygen balance closes on `b`
  (`a_theo*(2+w) = 2*8 + b`, with `b` the excess-water coefficient, not `b_theo`); this looks like a
  typo but is exactly what both copies of the original contain and what the stored solution
  satisfies (`a_theo = 12.5/(1−0.15·w)` = 12.6731 ✓), so it is kept unchanged. Long original
  comments (guess-value discussion, EES iteration notes) paraphrased and shortened; English
  comments; trailing comments carry the SI units.
- **2026-11-22 — row bookkeeping**: EEL-015 (binary, stored solution) is the imported row (`added`);
  EEX-055 (ees-examples text copy of the same example) is `duplicate` of it — one model, CSL-0376.
- **Level** (taxonomy.md §3): 14 equations (0) + largest block 3 (0) + no functions/arrays (0) +
  no multi-zone (0) + no off-design (0) + no curated guesses needed in CoolSolve (0) = 0 → level 1.
- **2026-12-28 — correction** (CoolSolve 0.6.0@1611a8a): the oxygen balance of the theoretical reaction uses `b_theo`, the water of that reaction, instead of `b`, the water of the real one: `a_theo` 12.67 → 12.5 kmol, `a` 16.48 → 16.25 kmol, `T` 1699.35 → 1717.67 °C. The error of the original (typo) grew with the humidity: 40 % too much air with saturated air at 60 °C and 70 kPa.
- **2026-12-28 — dashboard** `dashboards/main.html`: adiabatic chamber with the amounts of reactants and products, flame temperature, composition of the products and origin of their water. Needs a CoolSolve newer than 0.6.

## Related models

- CSL-0046 (Combustion of octane with 400 % theoretical air): same fuel, same H_R = H_P closure,
  dry air, 400 % theoretical air, dosage outputs.
- CSL-0150 (Adiabatic flame temperature of CH4 or fuel oil, with or without dissociation): the
  same enthalpy-balance closure for other fuels, dry air.
- CSL-0366 (Chemical equilibrium of octane + 120 % theoretical air): equilibrium products instead
  of complete combustion.
