# Heating value of a producer gas

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0443`

Lower (LHV) and higher (HHV) heating value of a producer gas of given molar
composition, computed from tabulated formation enthalpies of the species and
hand stoichiometric balances of its complete combustion with air. Results are
given per kmol and per kg of gas; the LHV assumes the product water vapour,
the HHV assumes it condensed.

| | |
|---|---|
| **Category** | Fundamentals › Combustion |
| **Fluids** | none (molar masses of the ideal-gas species CH4, C2H6, CO2, H2, O2, CO, N2 only) |
| **Size** | 19 equations, all explicit (largest block: 1) |
| **Source** | Klein & Nellis, *Thermodynamics*, Cambridge University Press, 2011, example 13.3-1 (EES example set of F-Chart Software; binary example `example_13.3-1.eez`) |
| **Authors** | S. A. Klein and G. F. Nellis (F-Chart Software) |
| **License** | MIT (F-Chart Software EES examples collection) |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-LINE-CONTINUATION`; the runnable variant is verified (see *Verification*) |

## Problem statement

A producer gas has the molar composition y_CH4 = 0.038, y_C2H6 = 0.001,
y_CO2 = 0.048, y_H2 = 0.117, y_O2 = 0.006, y_CO = 0.232 (balance N2).
Determine its lower and higher heating value, per kmol and per kg of gas,
from the standard formation enthalpies of the species (water vapour for the
LHV, liquid water for the HHV).

## Model

- Mole fractions, the nitrogen balance closing them to 1.
- Stoichiometric balances of the complete combustion with air
  (21 % O2 / 79 % N2): carbon, hydrogen, oxygen and nitrogen balances give
  the product coefficients b_s (CO2), c_s (H2O), d_s (N2) and the
  stoichiometric air coefficient a_s [kmol air/kmol gas]. The O2 already
  present in the gas is credited (the original's oxygen balance, as is).
- Reactant enthalpy H_R and product enthalpies H_P (water vapour) and
  H_P_hhv (liquid water) from the formation enthalpies at 25 °C:
  CH4 −74 595 000, C2H6 −83 846 000, CO2 −393 486 000, CO −110 528 000,
  H2O −241 811 000 (vapour) / −285 813 000 (liquid) J/kmol; H2, O2, N2 = 0.
- LHV = H_R − H_P, HHV = H_R − H_P_hhv [J/kmol]; MW_f from the
  `MolarMass` of the species [kg/kmol]; LHV_m = LHV/MW_f,
  HHV_m = HHV/MW_f [J/kg].

| Inputs | Value | Outputs (variant) | Value |
|---|---|---|---|
| y_CH4 / y_C2H6 / y_CO2 | 0.038 / 0.001 / 0.048 | MW_f molar mass | 25.3099 kg/kmol |
| y_H2 / y_O2 / y_CO | 0.117 / 0.006 / 0.232 | a_s stoichiometric air | 1.18095 kmol/kmol |
| | | LHV | 125.862 MJ/kmol |
| | | LHV_m | 4.973 MJ/kg |
| | | HHV | 134.487 MJ/kmol |
| | | HHV_m | 5.314 MJ/kg |

The HHV exceeds the LHV by c_s·(h°_f,H2O(liq) − h°_f,H2O(vap)) =
0.196 · 44.002 = 8.624 MJ/kmol, the condensation heat of the water produced.
The low heating value is typical of a producer gas, diluted by its large
nitrogen content (y_N2 = 0.558).

## Niche

The nearest library models compute flame temperatures and product
composition of hydrocarbon combustion (`CSL-0046` *octane_combustion_400pct_air*,
`cpbar_combustion_products`), not the heating value of a *fuel gas mixture*
of given composition from formation enthalpies. This model adds that small,
widely used calculation (gasifiers, engines on syngas/producer gas) with an
explicit, dependency-free equation set.

## How to run

The native file `producer_gas_heating_value.eescode` keeps the original
trailing-`&` line continuations and does not parse in CoolSolve. Solve the
runnable variant:

```bash
coolsolve ./producer_gas_heating_value_coolsolve.eescode
```

## Results (variant)

| Quantity | CoolSolve | EES stored | unit |
|---|---:|---:|---|
| y_N2 | 0.558 | 0.558 | – |
| b_s / c_s / d_s | 0.32 / 0.196 / 1.49095 | same | kmol/kmol gas |
| a_s | 1.18095 | 1.18095 | kmol air/kmol gas |
| MW_f | 25.30988 | 25.30981 | kg/kmol |
| H_R | −47 448 280 | −47 448 280 | J/kmol |
| H_P | −173 310 476 | −173 310 476 | J/kmol |
| LHV | 125 862 196 | 125 862 196 | J/kmol |
| LHV_m | 4 972 848 | 4 972 862 | J/kg |
| HHV | 134 486 588 | 134 486 588 | J/kmol |
| HHV_m | 5 313 600 | 5 313 615 | J/kg |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric sweep plot,
     e.g. LHV_m and HHV_m vs the mole fraction of CO (or of H2) in the gas,
     figures/producer_gas_heating_value_lhv_vs_yco.png -->

## Verification

The verification concerns the **runnable variant** (the native file does not
parse in CoolSolve). Reference: the solution stored in the binary example
`ees-examples-raw/Case_Study/example_13.3-1.eez`, extracted with
`tools/ees_extract.py` (EES X11.915, 20 variables; the stored record `a`
names no variable of the equations — leftover of an older version — and is
not compared). The stored values agree with the model's own explicit
balances (checked by hand), so they are not stale.

```
python3 tools/compare_solution.py producer_gas_heating_value_coolsolve.sol reference/ees_variables.csv --ees-units
```

Output: *"Converted EES reference values: H_R (kJ x1000), H_P (kJ x1000),
LHV (kJ x1000), LHV_m (kJ x1000), H_P_hhv (kJ x1000), HHV (kJ x1000),
HHV_m (kJ x1000)" — "19 common variables, 0 differ (rtol=0.001); only in
EES: 1; only in CoolSolve: 0"*. Maximum relative difference 2.9e-6, on
MW_f and the two mass-basis results (the EES and CoolSolve molar masses
differ from the 6th digit); all other variables agree to the last stored
digit.

## Source and attribution

EES example 13.3-1 of the textbook **THERMODYNAMICS, S.A. Klein and G.F.
Nellis, Cambridge University Press, 2011**, distributed by F-Chart Software
in its EES example set (licence MIT). The file header names the book and its
authors; the `$ID$` tag names S.A. Klein (F-Chart Software).

Binary example (the import source, stored solution used for verification):
`ees-examples-raw/Case_Study/example_13.3-1.eez`;
plain-text mirror: <https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_13.3-1.ees>
(inventory candidate `EEX-148`).

## Conversion log

- **2026-11-26 — import.** The companion `.eez` (a zip) was extracted to the
  inner `Example 13.3-1.EES` and decoded with `tools/ees_extract.py`
  (EES X11.915): 20 variables with their stored solution, no tables. The
  plain-text mirror of the ees-examples collection has the same equations.
- **Unit system** `$UnitSystem SI, Mass, Radian, J, K, Pa` → CoolSolve's
  fixed SI-°C-Pa-J. The model uses no temperature and no trigonometric
  function, so the K and Radian settings affect nothing; the energy unit is
  already J. The bracketed `[kJ/kmol]` annotations are EES unit conversions
  to the current energy unit: the formation enthalpies are written as
  J/kmol numbers (×1000, annotation `[J/kmol]`), and LHV/HHV/H_R/H_P are in
  J/kmol, LHV_m/HHV_m in J/kg.
- `[-]` annotations of the mole fractions dropped (nothing is dimensionless-
  annotated in the library files); `MolarMass(…)` returns kg/kmol, as in EES
  with a mass-basis unit system.
- **Native file** `producer_gas_heating_value.eescode`: equations kept as in
  the original, including the trailing-`&` line continuations. It does not
  parse (gap `CS-GAP-LINE-CONTINUATION`, already registered).
- **Runnable variant** `producer_gas_heating_value_coolsolve.eescode`: the
  two three-line equations `H_R` and `MW_f` are joined onto one line each and
  the `&` dropped — the only change, still valid EES (no CoolSolve-only
  syntax). Variable names, comments and equation content unchanged.
- **Level 1 justification**: score 0 — 19 explicit equations (largest block
  1), no function/loop structure, textbook arithmetic.
- The original's download comment and title block moved to this README and
  the file header; section titles as `!` display comments.

## Limitations and CoolSolve gaps

- Native file blocked by `CS-GAP-LINE-CONTINUATION` (trailing `&`
  continuations, valid EES, not parsed by CoolSolve; registered, with
  reproducers). The variant is the workaround the register suggests (lines
  joined).
- The LHV/HHV here are standard heating values at 25 °C (formation
  enthalpies only): no sensible-heat terms, as in the original.

## Related models

None listed (`related` = []). Nearest neighbours for browsing: `CSL-0046`
*octane_combustion_400pct_air* (stoichiometric combustion with excess air)
and `cpbar_combustion_products` (product-gas property library) in the same
category.
