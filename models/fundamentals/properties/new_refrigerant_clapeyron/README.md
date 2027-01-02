# Fitted vapor-pressure curve of a new refrigerant (Klein & Nellis ex. 10.5-1)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0446`

Properties of a fictional refrigerant described only by fitted constants (no
built-in fluid): a four-constant vapor-pressure fit gives the saturation
pressures at the condenser and evaporator temperatures, and the Clapeyron
equation applied at the evaporator state gives the latent heat and the
evaporator heat transfer per unit mass. The saturation fit and the Clapeyron
derivative are evaluated in kelvin.

| | |
|---|---|
| **Category** | Fundamentals › Properties |
| **Fluids** | none (fitted fluid, MW 117 kg/kgmol) |
| **Size** | 20 equations, all single-unknown (largest block: 1) |
| **Source** | EES example of F-Chart Software — Klein & Nellis, *Thermodynamics* (Cambridge University Press, 2011), Example 10.5-1 |
| **Authors** | S. A. Klein, G. F. Nellis (University of Wisconsin-Madison) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified (see *Verification*) |

## Problem statement

A new refrigerant has a molecular weight of 117 kg/kgmol, a critical
temperature of 477 K, a critical pressure of 4250 kPa, a liquid specific heat
capacity of 1050 J/kg-K and a liquid specific volume of 0.00077 m³/kg. Its
saturation curve is represented by a four-constant fit (`a1`…`a4`). Determine
the saturation pressures at 35 °C (condenser) and −10 °C (evaporator), the
specific volume of the saturated vapour at −10 °C, the latent heat of
vaporisation at −10 °C from the Clapeyron equation, and the evaporator heat
transfer per unit mass between −10 °C and 35 °C.

## Model

- Vapor-pressure fit (written in kelvin; `T_cond`, `T_evap` come from
  `ConvertTemp(C, K, …)`):
  $\ln(P_{sat}/a_1) = a_2/T + a_3\,T + a_4\,(1 - T/T_{crit})^{1.5}$,
  evaluated at `T_4 = T_cond` and `T_1 = T_evap`.
- Clapeyron relation at state 1: $dP_{sat}/dT = D h_{fg}/(T\,(v_g - v_f))$
  with `v_g = R*T_1/P_1` the ideal-gas specific volume of the saturated vapour
  (`R = R#/MW`) and `v_f` the liquid specific volume;
  $(dP_{sat}/dT)/P_{sat} = -a_2/T^2 + a_3 - 1.5\,a_4\,(1 - T/T_{crit})^{0.5}/T_{crit}$
  is the exact derivative of the fit (the original EES file omitted the `^0.5`
  exponent; corrected 2027-01-02).
- Evaporator heat transfer per unit mass:
  `Q_dot_evap\m_dot = Dh_fg_1 - c_f*(T_4 - T_1) - v_f*(P_4 - P_1)`
  (liquid cooled from `T_4` to `T_1` and pumped from `P_1` to `P_4`, per unit
  mass of vapour evaporated), as in the original.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `MW` molecular weight | 117 kg/kgmol | `P_4` saturation pressure at 35 °C | 111 926 Pa |
| `P_crit` critical pressure | 4250 kPa | `P_1` saturation pressure at −10 °C | 17 401 Pa |
| `T_crit` critical temperature | 477 K | `v_g` saturated-vapour volume | 1.0747 m³/kg |
| `c_f` liquid specific heat | 1050 J/kg-K | `dPsatdT_1` Clapeyron derivative | 864.1 Pa/K |
| `v_f` liquid specific volume | 0.00077 m³/kg | `Dh_fg_1` latent heat | 244 202 J/kg |
| `a1`…`a4` fit constants | see file | `Q_dot_evap\m_dot` | 196 880 J/kg |
| `T_cond` / `T_evap` | 35 / −10 °C (308.15 / 263.15 K) | | |

## How to run

```bash
coolsolve ./new_refrigerant_clapeyron.eescode
```

The file solves with no initial guesses (47 iterations, one unknown per block).
Change `T_cond`/`T_evap` (via `ConvertTemp(C, K, …)`) to read the fit at other
temperatures.

## Results

The saturation pressure of the fitted fluid falls from 1.12 bar at 35 °C to
0.174 bar at −10 °C (ratio 6.4); the Clapeyron latent heat, 244.2 kJ/kg,
exceeds the evaporator duty per unit mass, 196.9 kJ/kg, by the enthalpy
difference of the liquid between the two states: c_f*(T_4−T_1) = 47.25 kJ/kg
(sensible cooling from 35 °C to −10 °C) plus v_f*(P_4−P_1) = 0.07 kJ/kg
(pressure term of the incompressible liquid).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): saturation curve of the fitted
     fluid, e.g. a parametric sweep of P_sat vs T between T_evap and T_cond,
     figures/new_refrigerant_clapeyron_psat.png -->

## Verification

Compared with the solution stored in the original `.EES` file (extracted with
`tools/ees_extract.py` from the `.eez` companion, EES 11.913) using
`compare_solution.py` **without** `--ees-units` (the EES file and this model
both carry absolute temperatures in kelvin for the names starting with `T`;
`--ees-units` would wrongly shift them to °C):

```
20 common variables, 0 differ (rtol=0.001); only in EES: 4; only in CoolSolve: 1
```

The saturation pressures agree to 3.3e-6. The evaporator heat differs by
1.8e-5, and the latent heat and the gas constant by 1.5e-5, because CoolSolve
uses `R#` = 8314.46 J/kmol-K while the stored solution uses 8314.34. The 4 EES-only records (`a`, `c`, `P_sat`, `T`) are variable
records left in the file for names that do not occur in the equations; the
CoolSolve-only entry is the built-in constant `R#`. Hand checks: `R = 8314.46/117 = 71.064 J/kg-K`, and
`Dh_fg_1 - c_f*(T_4-T_1) - v_f*(P_4-P_1) = 261237 - 47250 - 72.8 = 213914 J/kg`.

## Niche

The only library model of a fluid whose properties are entirely user-fitted:
no built-in fluid is called, the saturation curve is a four-constant fit and
the Clapeyron equation replaces a property table for the latent heat. The
nearest neighbour `CSL-0015` (*refrigeration_cycle_basic_r134a*) computes a
complete cycle on the built-in R134a, not on a fitted fluid; no `related`
link is declared.

## Source and attribution

Example 10.5-1 (*Evaluating a New Refrigerant*) of **S. A. Klein and
G. F. Nellis**, *Thermodynamics*, Cambridge University Press, 2011, as
distributed by F-Chart Software with the EES example set (MIT, via the
EES-Community/ees-examples collection).

Source file: `Case_Study/example_10.5-1.ees` of `ees-examples`
(https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_10.5-1.ees);
the stored solution used for the verification was extracted from the binary
`.eez` companion of the collection (inventory candidate `EEX-129`).

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py` on the `.EES` file extracted
  from `example_10.5-1.eez`): unit system `SI MASS RAD PA K J` — already Pa
  and J; the temperatures (`T_crit`, `T_cond`, `T_evap`, `T_4`, `T_1`) are kept
  **in kelvin** because the saturation fit and the Clapeyron derivative are
  written in kelvin (no property call uses them); the RAD setting affects no
  equation (no trigonometric function). No value converted. `$UnitSystem` and
  `$TabStops` directives removed; EES licence/display tags removed by the
  extractor; equations unchanged (including `Convert(kPa, Pa)`,
  `ConvertTemp(C, K, …)`, `Ln` and the backslash of `Q_dot_evap\m_dot`);
  the `[-]` annotation of `a4` was dropped from its comment (dimensionless);
  header added. Verified against the stored solution (see above).
- **Level**: 20 equations (< 50) → 0; largest block 1 (≤ 5) → 0; no
  functions/arrays → 0; no zones → 0; no calibration/off-design → 0; no
  curated guesses → 0. Score 0 → **level 1** (the inventory guessed 2; the
  model is a one-page explicit exercise).
- **2027-01-02 — dashboard** `dashboards/main.html`: vapour-pressure curve P_sat(T) on a log axis with states 1, 4 and critical point, Clapeyron latent heat curve comparing the model derivative against the exact analytic derivative, evaporator energy split bar, state summary table, and sliders for MW, T_crit and c_f. The model is unchanged. Needs a CoolSolve newer than 0.6.
- **2027-01-02 — bug fix**: added the missing `^0.5` exponent in the Clapeyron derivative `dPsatdT_1/P_1 = -a2/T_1^2+a3-1.5*a4*(1-T_1/T_crit)^0.5/T_crit` (the original Klein & Nellis EES file omitted `^0.5` when differentiating `(1-T/T_crit)^1.5`). Re-solved with CoolSolve 0.6.0 (47 iterations): `dPsatdT_1` 924.43 → 864.15 Pa/K (matches central finite difference to 9.3e-8 Pa/K), `Dh_fg_1` 261.24 → 244.20 kJ/kg, `Q_dot_evap\m_dot` 213.91 → 196.88 kJ/kg. Updated `.sol`, README, and dashboard.

## Limitations and CoolSolve gaps

- The latent heat assumes an ideal-gas vapour volume (`v_g = R*T/P`) and
  neglects the vapour non-ideality, as in the original; the fit is valid
  between the two temperatures and up to the critical point.
- No CoolSolve gap blocks this model (`missing_features` is empty).

## Related models

- `CSL-0015` *refrigeration_cycle_basic_r134a*: a full vapour-compression
  cycle on the built-in R134a — different object (this model evaluates the
  properties of a fitted fluid only; it adds no compressor or cycle).
