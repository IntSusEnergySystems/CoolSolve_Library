# CO2 in a 200 L tank: real-gas mass and ideal-gas error (exercise)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0225`

A 200 L tank holds carbon dioxide at 35 °C and 2 MPa. The model computes the
mass from the real-gas specific volume and the percentage error of the mass
obtained from `volume(CO2)`. A second specific volume uses the ideal-gas
constant. The vapour quality is the original check that the state is not
two-phase. Teaching exercise of the ULiège course *Thermodynamique appliquée*
(MECA0002), repetition 1 (2022-2023).

| | |
|---|---|
| **Category** | Fundamentals › Processes |
| **Fluids** | CarbonDioxide, CO2 |
| **Size** | 13 equations (largest block: 1) |
| **Source** | thermo_models, file `R1_E2_2022.EES` |
| **Authors** | S. Quoilin |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified against the EES stored solution (see *Verification*) |

## Problem statement

A 200 L tank contains carbon dioxide at 35 °C and 2 MPa.

a. Calculate the mass of gas in the tank.

b. Evaluate the percentage error made in a. if the ideal-gas model is used.

The equation window also computes a second ideal-gas specific volume from the
gas constant, and the vapour quality, as a check that the state is gaseous.
The inventory titles this file exercise 3.9.

## Model

One tank state, as written in the equation window. The real-gas mass uses
`volume(CarbonDioxide)`. The ideal-gas mass uses `volume(CO2)`. The percentage
error is \((m_{gp}-m)/m \times 100\).

The second method is the ideal-gas law written in the original,
\(v = r T / p\), with \(r = R/M\). `R` is 8.3144621 J/(mol·K). `MolarMass`
returns kg/kmol, so `r_CO2` is in J/(g·K), the same number as in the stored
solution. With `p` in Pa the specific volume is

\[
v_{gp2} = r_{CO2}\, T / (p/1000)
\]

The quality call is the original check. The original comment says that
`x_CO2 = 100` means the state is superheated vapour, not under the saturation
dome, and that under the dome `T` and `p` are not independent for the
azeotropic fluids of the course.

| Input | Value |
|---|---|
| `Vol` | 0.2 m³ (200 L, `200e-3`) |
| `T` | 35 °C, stored as `35 [K]+273.15 [K]` (308.15 K) |
| `p` | 2×10³ kPa (2×10⁶ Pa) |
| `R` | 8.3144621 J/(mol·K) |

Those four assignments are already equations. The system is square without
any further assignment (13 equations, 13 variables). No diagram-state array
is added: the window computes one tank state.

Property calls pass `T - 273.15` because CoolSolve reads the temperature
argument as °C. No `temperature()` result is stored, so nothing adds 273.15
back. `T` stays in kelvin.

## How to run

```bash
coolsolve ./co2_tank_ideal_gas.eescode
```

Every block is explicit. CoolSolve reports 0 iterations with the shipped
`.initials` and 0 iterations without them. There is no `abs()`, so the
guesses do not select a root. The `.initials` file is the EES stored
solution with `p` in Pa. The other stored values, including `T` in kelvin,
are unchanged.

## Results

| Quantity | CoolSolve 0.5 | EES stored | rel. diff. printed by the tool |
|---|---:|---:|---:|
| `m` [kg] | 7.591476 | 7.591625 | 1.96e-05 |
| `m_gp` [kg] | 6.870851 | 6.871023 | 2.50e-05 |
| `erreur` [%] | −9.492553 | −9.492064 | 5.15e-05 |
| `v` [m³/kg] | 0.02634534 | 0.02634482 | 1.96e-05 |
| `v_gp` [m³/kg] | 0.02910847 | 0.02910775 | 2.50e-05 |
| `v_gp2` [m³/kg] | 0.02910831 | 0.02910817 | 4.54e-06 |
| `T` | 308.15 K | 308.15 K | 8.86e-01 against 35 °C |
| `x_CO2` | 100 | 100 | 0 |

Treating CO2 as an ideal gas underestimates the mass in the tank by 9.49 %
(6.871 kg instead of 7.591 kg): at 35 °C and 2 MPa the gas is just above its
critical temperature (30.98 °C) and far from ideal.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![P-h diagram of the cycle](figures/<name>_ph.png)  + one-line caption -->

## Verification

Reference: the solution stored in `R1_E2_2022.EES` (EES X10.836, 13 variables),
compared with `compare_solution.py --ees-units` (CoolSolve 0.5.0@b90fef3, 2026-11-21):

`13 common variables, 1 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0`

The one difference is `T`: the equation window stores 308.15 K and the model
keeps 308.15 K; the tool rewrites a stored kelvin temperature into °C and
compares 308.15 with 35. All other variables agree within 5.2e-05 (largest
on `erreur`). Since CoolSolve 0.5 the substance `CO2` is an exactly ideal gas
and `CarbonDioxide` the real fluid, as in EES, and `quality()` returns 100
for a superheated state, as in EES.

History: with CoolSolve 0.3–0.4, `volume(CO2)` returned the real-gas volume
(so `erreur` was 0) and `quality()` was clamped to [0, 1]; the teacher's
Python/CoolProp solution (B-21, `sources/thermo_models/python_refs/C-500.csv`)
agreed with the EES values.

## Source and attribution

The equation window names no person. The EES licence tag is the student and
staff licence of the Laboratoire de Thermodynamique, University of Liège. The
file itself names nobody. The inventory attributes the course to S. Quoilin,
so the authors field is S. Quoilin.

Source file (not copied into the library):
`~/Nextcloud/thermo_models/thermodynamique appliquee/2022-2023/R1/R1_E2_2022.EES`.

Candidate TM-0379, the representative of duplicate group DG-0089. Teaching
exercise. Course: *Thermodynamique appliquée* (ULiège, MECA0002), repetition 1,
2022-2023. EES X10.836. The inventory title calls the problem exercise 3.9.

## Conversion log

- **2026-10-15 — import**: `ees_extract.py` on `R1_E2_2022.EES` (EES X10.836, plain text, decimal commas already rewritten as dots, European argument separators, 13 variables, no tables). With `$UnitSystem` removed, the extraction is square: 13 equations, 13 variables, largest block 1. No diagram input and no stored unknown was turned into an equation. `$UnitSystem` was deleted. No `$TABSTOPS` and no `$Export`. Comments translated to English.
- **Units**: `$UnitSystem SI MASS DEG KPA K J`. Pressure: `p` 2e3 kPa → `2e6` Pa. Temperature stays in kelvin: `T = 35 [K]+273.15 [K]`, as the equation window stores it. Property calls pass `T - 273.15` because CoolSolve reads the temperature argument as °C. `R = 8.3144621` J/(mol·K) is already in J, so it is not multiplied by 1000. `MolarMass` returns kg/kmol, and `r_CO2 = R/MCO2` stays in J/(g·K) (stored 0.1889221109). `v_gp2 = r_CO2*T/(p/1000)` uses that constant with `p` in Pa, so the specific volume stays in m³/kg. `.initials`: `p` ×1000; temperatures and the other stored values left as stored.
- **Fluids**: `volume(CARBONDIOXIDE, ...)`, `Quality(CarbonDioxide, ...)` and `MolarMass(CarbonDioxide)` are written `CarbonDioxide`. `volume(CO2, ...)` stays `CO2`. `MolarMass(C)` is not used.
- **Level**: equations 13 → 0; largest block 1 → 0; no function, procedure, array or `DUPLICATE` → 0; one closed tank, not discretised → 0; no calibration, off-design or dynamics → 0; explicit, 0 iterations with or without guesses → 0. Score 0 → level 1.
- **2027-01-02 — dashboard** `dashboards/main.html`: rigid CO2 tank with pressure gauge and density visual, scaled real vs. ideal-gas mass bars with error deficit highlight, comparison table of all three property methods, compressibility factor and 35 °C pressure regime bar, and sliders for `p` and `Vol` with four presets. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

`compare_solution.py --ees-units` rewrites a stored kelvin temperature whose
name starts with `T` into °C, so `T` prints a large relative difference while
308.15 K agrees with the stored 308.15 K.

The results need CoolSolve 0.5 or later (ideal-gas `CO2`, EES quality
convention). No CoolSolve gap. `missing_features` is empty.

## Related models

`related` is empty. No other tank model is linked.
