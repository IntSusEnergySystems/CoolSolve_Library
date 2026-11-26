# Heated cylindrical tank

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0442`

An air-filled rigid cylindrical tank (diameter 3 inch, length 6 inch) at 70 °F
and 1 atm stands in surroundings at 450 °F. The tank surface exchanges heat
with the surroundings by convection (h = 5.4 W/m²·K) and radiation
(emissivity 0.74); the model computes the mass of air, the two heat rates and
the **instantaneous** heating rates dT/dt and dP/dt of the air (ideal gas,
constant volume). No integration is performed: the file is Example 1.4 of
Nellis & Klein, *Introduction to Engineering Heat Transfer* (2021), which
computes the rates at the initial state.

| | |
|---|---|
| **Category** | Fundamentals › Tanks and vessels |
| **Fluids** | – (air characterised by its gas constant and c_v only, no property call) |
| **Size** | 18 equations (largest block: 1; all explicit) |
| **Source** | EES example of F-Chart Software — [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.4.ees), `Case_Study/example_1.4.ees` (commit 5c703d0); binary `.eez` from fchartsoftware.com; inventory row `EEX-377` |
| **Authors** | G. F. Nellis and S. A. Klein (the examples are © F-Chart Software) |
| **License** | MIT (via the EES-Community mirror) |
| **CoolSolve** | 0.5.0@b90fef3 — verified against the EES stored solution (see *Verification*) |

## Problem statement

Example 1.4 of Nellis & Klein (2021): a rigid tank contains air at 70 °F and
1 atm; it is placed in a large room at 450 °F. The tank surface has emissivity
0.74 and the convection coefficient between the room air and the tank is
5.4 W/m²·K. The example determines the rate at which the air temperature and
pressure increase at the start of the process (constant volume, ideal gas).

## Model

- geometry: `A_s = 2πD²/4 + πDL` (two ends + lateral surface), `V = πD²L/4`;
- mass of air from the ideal-gas law at the initial state:
  `m = V·P/(R·(T+273.15))`;
- heat rates: convection `q_dot_conv = h_bar·A_s·(T_infinity − T)` (temperature
  *difference*, unchanged by the °C/K conversion) and radiation
  `q_dot_rad = sigma#·e·A_s·((T_ext+273.15)⁴ − (T+273.15)⁴)` (absolute
  temperatures);
- heating rates: `dTdt = q_dot_in/(m·cv)` and, from the ideal-gas law at
  constant volume, `dPdt = P·dTdt/(T+273.15)`.

| Input | Value | Meaning |
|---|---|---|
| `T` | 21.11 °C | initial air temperature (70 °F, `ConvertTemp(F, C, 70)`) |
| `P` | 101 325 Pa | tank pressure (1 atm, `Convert(atm,Pa)`) |
| `T_infinity` | 232.22 °C | room temperature (450 °F, `ConvertTemp(F, C, 450)`) |
| `h_bar` | 5.4 W/m²·K | convection heat-transfer coefficient |
| `e` | 0.74 | emissivity of the tank surface |
| `D`, `L` | 0.0762 m, 0.1524 m | tank diameter and length (3 inch, 6 inch, `Convert(inch,m)`) |
| `R` | 287.05 J/kg·K | air gas constant, `8314.3/28.965` as in the original |
| `cv` | 719.95 J/kg·K | `1007 − R`, as in the original |

| Output | Value | Meaning |
|---|---|---|
| `q_dot_conv` | 51.99 W | convection heat transfer rate |
| `q_dot_rad` | 110.47 W | radiation heat transfer rate |
| `q_dot_in` | 162.46 W | total heat transfer rate to the air |
| `dTdt` | 270.66 K/s | instantaneous temperature rate |
| `dPdt` | 93 200 Pa/s | instantaneous pressure rate |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a parametric
     sweep of dTdt or dPdt against the room temperature, saved in figures/ -->

## How to run

```bash
coolsolve ./heated_cylindrical_tank.eescode
```

No guess file is needed: the system is a chain of 18 explicit equations
(largest block 1, 0 iterations). The baseline is `heated_cylindrical_tank.sol`.

## Verification

**Reference.** The solution stored by EES in the binary example
(`example_1.4.eez`, EES X11.917; the zip was unpacked and the inner `.EES`
extracted with `tools/ees_extract.py`, 18 variables, unit system
`SI MASS DEG PA K J`).

**Comparison** (`compare_solution.py heated_cylindrical_tank.sol
reference/ees_variables.csv --ees-units`, which converts the stored kelvin
temperatures `T`, `T_ext`, `T_infinity` to °C):

```
18 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 2
```

The two "only in CoolSolve" are the built-in constants `pi` and `sigma#`,
which EES does not list. The maximum relative difference over the 18 common
variables is **2.5e-07** (on `q_dot_rad`; the same 1.7e-07 shift appears on
`q_dot_in`, `dTdt` and `dPdt`, consistent with the 9-digit precision of the
stored EES values).

**Analytical check.** `m = V·P/(R·T_abs) = 6.95e-4·101325/(287.05·294.261)`
= 8.337e-4 kg; `q_dot_conv = 5.4·0.045604·(232.222−21.111)` = 51.988 W;
`dTdt = 162.462/(8.337e-4·719.954)` = 270.66 K/s; `dPdt =
101325·270.66/294.261` = 93 200 Pa/s — all agree with the stored solution.

## Source and attribution

Example 1.4 of G. F. Nellis and S. A. Klein, *Introduction to Engineering Heat
Transfer*, Cambridge University Press, 2021, shipped as an EES example by
F-Chart Software (© F-Chart). The plain-text mirror published under the MIT
licence by [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
(commit 5c703d0, file `Case_Study/example_1.4.ees`) carries the book reference
and the download URL of the binary `example_1.4.eez` (fchartsoftware.com,
EES X11.917), which holds the stored solution used above. The `{$ID$…}` stamp
of the binary identifies the EES licence holder, not the author of the model.

## Conversion log

- **2026-11-26 — import**: the `.eez` (zip) was downloaded from the URL given
  in the plain-text mirror and the inner `.EES` extracted;
  `tools/ees_extract.py` → 18 variables, no tables, unit system
  `SI MASS DEG PA K J`. The plain-text mirror carries stray bytes after the
  last equation (`dPdt=P*dTdt/T` followed by junk): the binary file confirms
  the last equation is `dPdt=P*dTdt/T` and the junk was not copied.
- **2026-11-26 — unit conversion (K → °C)**: the model is converted by hand to
  SI-°C-Pa-J. The two input temperatures become
  `T = ConvertTemp(F, C, 70)` and `T_infinity = ConvertTemp(F, C, 450)`
  (in °C instead of K). Absolute temperatures are restored by adding 273.15
  in the three places that need them: the ideal-gas mass
  (`m = V*P/(R*(T+273.15))`), the radiation term
  (`(T_ext+273.15)^4-(T+273.15)^4`) and `dPdt = P*dTdt/(T+273.15)`.
  The convection rate uses the temperature *difference* `T_infinity-T` and is
  unchanged. `R = 8314.3 [J/kmol-K]/28.965 [kg/kmol]`, `cv = 1007 - R`,
  `Convert(atm,Pa)`, `Convert(inch,m)`, `pi` and `sigma#` are kept as in the
  original; the `[-]` annotation of `e` is dropped (no unit written);
  `$UnitSystem` deleted. Verified against the stored solution: all 18
  variables agree, max rel diff 2.5e-07.
- **Level**: taxonomy §3 score — equations 18 (< 50 → 0), largest block 1
  (≤ 5 → 0), no function/procedure/array (0), no multi-zone structure (0),
  steady rate computation, no dynamics/optimisation (0), no curated guess
  needed (0) — total 0 → **level 1** (as the inventory row announces).

## Limitations

- The model is the *instantaneous* rate at the initial state, as in the
  original: the air properties (`cv`, `h_bar`, `e`) are constants, the room
  temperature is fixed, and no integration in time is performed.
- It is not the rigid vessel of `CSL-0230` (a water vessel whose final
  equilibrium state after heat removal is computed from an energy balance):
  here the air is treated by the ideal-gas law with hand-written constants,
  no property call is made, and the result is a rate, not a final state.

## Related models

- `CSL-0230` (*rigid vessel water heat removal*): another rigid-tank energy
  balance, but a real-fluid final state computed with an energy balance,
  where this model is an ideal-gas instantaneous rate.
