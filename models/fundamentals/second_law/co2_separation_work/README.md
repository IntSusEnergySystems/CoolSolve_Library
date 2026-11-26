# Minimum work of separating CO2 from the atmosphere

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0410`

A reversible separator takes ambient air at a fixed volumetric flow rate and
separates it into a pure CO2 stream and the remaining N2/O2 mixture, all
streams at ambient temperature and pressure. An entropy balance on the
reversible separator (ideal-gas entropy of mixing, molar basis) gives the heat
rate; the energy balance closes with an equal work rate. The minimum work per
kmol of CO2 is compared with the work that a gasoline engine produces per kmol
of CO2 it emits: separation would take about 10 % of the engine work.

| | |
|---|---|
| **Category** | Fundamentals › Second law and exergy |
| **Fluids** | none (ideal-gas entropy of mixing written explicitly; built-in constant `R#`) |
| **Size** | 25 equations (largest block: 1) |
| **Source** | F-Chart Software EES example — Example 11.2-2 of Klein & Nellis, *Thermodynamics* (Cambridge University Press, 2011) |
| **Authors** | S. A. Klein, G. F. Nellis |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified against the EES stored solution of the `.eez` companion (see *Verification*) |

## Niche

No gas-separation model exists in the library: this is the only model of the
*minimum work of separation*, i.e. a reversible-separator entropy balance
rather than a component or cycle. It complements the mixing model of the
category (`CSL-0193` *mixing_chamber_exergy* computes the exergy destroyed by
mixing two streams; here the reverse process — unmixing air — is closed by
its own entropy balance).

## Problem statement

Atmospheric air (50000 cfm, 20 °C, 1 atm, mole fractions y_N2 = 0.7808,
y_CO2 = 0.00038) is reversibly separated into pure CO2 and the remaining
N2/O2 mixture, all streams at 20 °C and 1 atm. Determine the work required
per kmol of CO2 and compare it with the work produced per kmol of CO2 by
burning gasoline (heat of combustion 44.4 MJ/kg, molar mass 114.2 kg/kmol) in
an engine of efficiency 0.35 (1/8 kmol of CO2 per kg of gasoline burned).

## Model

The three molar flow rates follow from the ideal-gas law on the feed
(`n_dot = V_dot·y·P/(R#·T_abs)`, [kmol/s]). State 2 is the residual N2/O2
mixture, state 3 the pure CO2 stream. The entropy balance on the reversible
separator,

$$0 = \dot Q/T_{amb} - R\#\left[n_{O2}\ln\frac{y_{O2,2}}{y_{O2,1}} + n_{N2}\ln\frac{y_{N2,2}}{y_{N2,1}} + n_{CO2}\ln\frac{1}{y_{CO2,1}}\right]$$

gives $\dot Q$, the energy balance of the (adiabatic-work-only) reversible
separator gives $\dot W = \dot Q$, and `W_separator\n_CO2 = W_dot/n_dot_CO2`
[J/kmol]. The engine reference is
`W_engine\n_CO2 = HC_C8H18·MW_C8H18·eta_engine/8` [J/kmol], and
`fraction_separator` is their ratio.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `T_amb` ambient temperature | 20 °C | `n_dot_N2` / `n_dot_O2` | 0.76594 / 0.21466 kmol/s |
| `P_amb` ambient pressure | 101325 Pa | `n_dot_CO2` | 3.7277e-4 kmol/s |
| `V_dot[1]` feed volume flow | 23.5974 m³/s | `Q_dot = W_dot` | 8063.8 W |
| `y_N2[1]` / `y_CO2[1]` | 0.7808 / 0.00038 | `W_separator\n_CO2` | 21.63 MJ/kmol CO2 |
| `HC_C8H18` / `MW_C8H18` | 44.4 MJ/kg / 114.2 kg/kmol | `W_engine\n_CO2` | 221.83 MJ/kmol CO2 |
| `eta_engine` | 0.35 | `fraction_separator` | 0.09752 |

## How to run

```bash
coolsolve ./co2_separation_work.eescode
```

No guess values are needed (one implicit equation, one unknown `Q_dot`).

## Results

The reversible separation of CO2 from 50000 cfm of air requires 21.63
MJ/kmol of CO2, i.e. 9.75 % of the 221.83 MJ/kmol that a 35 %-efficient
gasoline engine produces per kmol of CO2 emitted. The numbers agree with the
solution stored in the source file (see *Verification*).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a parametric
     sweep of fraction_separator vs y_CO2[1] or vs eta_engine -->

## Verification

Compared with the EES solution stored in the `.eez` companion of the source
file (`ees-examples-raw/Case_Study/example_11.2-2.eez`, EES 11.913) with
`tools/compare_solution.py co2_separation_work.sol reference/ees_variables.csv --ees-units`:

> Converted EES reference values: T_amb (K->C), T[1] (K->C), T[2] (K->C), T[3] (K->C)
>
> 25 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1

Maximum relative difference **1.47e-05** (`W_separator\n_CO2`, `n_dot_*`,
`fraction_separator`); all other variables agree to 6.4e-09 or exactly. The
1.47e-05 deviations are explained by the built-in gas constant: EES uses
R# ≈ 8314.34 J/kmol·K, CoolSolve 8314.462618 J/kmol·K (CODATA 2019); the
molar flow rates scale as 1/R#, while `Q_dot` (R#-independent) agrees to
6.3e-09. The only CoolSolve-only variable is the constant `R#` itself (EES
stores no record for built-in constants).

## Source and attribution

EES example distributed by F-Chart Software with the textbook **S. A. Klein
and G. F. Nellis, *Thermodynamics*, Cambridge University Press, 2011**
(Example 11.2-2); MIT licence via the EES-Community/ees-examples collection.
Source file: `Case_Study/example_11.2-2.ees` of
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_11.2-2.ees)
(inventory candidate `EEX-135`); binary `.eez` companion:
`ees-examples-raw/Case_Study/example_11.2-2.eez`.
Original download page named in the file header:
https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%2011/example%2011.2-2.eez

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the `.EES` extracted from
  the `.eez` zip; EES 11.913): unit system `$UnitSystem SI MOLE RAD PA K J`
  converted by hand to CoolSolve SI-°C-Pa-J. `T_amb = 20 [°C]` (was
  `ConvertTemp(C,K,20 [C])`); `P_amb = 101325 [Pa]` (was
  `1 [atm]*Convert(atm,Pa)`); `V_dot[1] = 50000*4.71947443e-4 [m^3/s]` (was
  `50000 [cfm]*Convert(cfm,m^3/s)`); `HC_C8H18 = 44.4e6 [J/kg]` (was
  `44.4 [MJ/kg]*Convert(MJ/kg,J/kg)`). No `Convert`/`ConvertTemp` calls remain.
- **2026-11-25 — absolute temperatures**: with `T_amb` in °C, the ideal-gas
  law of the molar flow rates and the entropy balance use
  `(T + 273.15)` (the original divided by `T[1]` and `T_amb` in K).
- **2026-11-25 — line continuation**: the entropy balance ended with a `&`
  and continued on the next line (valid EES; CoolSolve gap
  `CS-GAP-LINE-CONTINUATION`). The two lines are joined into one equation and
  the `&` removed — the joined line is valid EES, so the file stays native and
  no `_coolsolve` variant is needed (same treatment as `CSL-0358`).
- **2026-11-25 — kept as in the original**: the variable names
  `W_separator\n_CO2` and `W_engine\n_CO2` (a backslash inside a name is
  accepted by EES and by CoolSolve), the mixed `Ln`/`ln` logarithm calls, the
  array notation `T[i]`, `P[i]`, `y_*[i]`, `V_dot[1]`, the `/8` of the engine
  work and `MW_C8H18 = 114.2 [kg/kmol]`. Units annotations rewritten in SI;
  dimensionless quantities carry no unit annotation.
- **Level**: 25 equations (<50 → 0), largest block 1 (≤5 → 0), arrays present
  (→ 1), no discretisation/multi-zone (0), no calibration/off-design (0), no
  curated guesses (0): score 1 → level 1.

## Limitations and CoolSolve gaps

- Ideal-gas entropy of mixing at ambient conditions: the model is the
  thermodynamic minimum; real separations (adsorption, membranes) need far
  more work.
- No CoolSolve gap blocks this model (`missing_features` is empty). The
  `&` line continuation of the original is joined (valid EES either way);
  the `&` gap itself (`CS-GAP-LINE-CONTINUATION`) is registered in the
  CoolSolve register and used by other models.

## Related models

None (`related` = []). Nearest neighbour in the category: `CSL-0193`
*mixing_chamber_exergy* (exergy of mixing — the reverse process).
