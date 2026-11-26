# Composite wall with contact resistance and radiation

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0409`

A five-resistance thermal network of a composite wall: convection on the hot
and cold sides, conduction through two layers (A and B), an area-specific
contact resistance between the layers, and a linearised radiation resistance
on the hot side evaluated at the computed surface temperature. The model
returns the heat transfer rate, the equivalent resistance, the hot-side
surface temperature and the radiation resistance.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid conduction and surface exchange) |
| **Size** | 19 equations, all explicit (largest block: 1) |
| **Source** | Nellis & Klein, *Introduction to Engineering Heat Transfer*, Cambridge University Press, 2021, Example 2.6 ([EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_2.6.ees)) |
| **Authors** | G. F. Nellis and S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-NAME-PRIME` (backticks in `R``_c`); the runnable variant is verified (see *Verification*) |

## Problem statement

A composite wall of cross-sectional area A_c = 1 m² is made of two layers of
thickness L = 0.1 m each (conductivities k_A = 10 W/m-K and k_B = 1 W/m-K)
separated by an imperfect contact of area-specific resistance R``_c =
1e-3 K-m²/W. Hot fluid at T_infinity_H = 26.85 °C (300 K in the original)
blows on the hot side with h_bar_H = 10 W/m²-K; cold fluid at
T_infinity_C = −173.15 °C (100 K in the original) with h_bar_C = 100 W/m²-K
on the cold side. The hot surface, of emissivity e_H = 0.2, also radiates.
Find the heat transfer rate through the wall and the hot-surface temperature.

## Model

- Convection: R_conv_H = 1/(h_bar_H·A_c), R_conv_C = 1/(h_bar_C·A_c) [K/W].
- Conduction: R_pw_A = L/(k_A·A_c), R_pw_B = L/(k_B·A_c) [K/W].
- Contact: R_c = R``_c/A_c [K/W].
- Series network: R_eq = R_conv_H + R_pw_A + R_c + R_pw_B + R_conv_C [K/W];
  q_dot = (T_infinity_H − T_infinity_C)/R_eq [W].
- Radiation, linearised at the computed hot-surface temperature:
  T_s_H = T_infinity_H − q_dot·R_conv_H [°C] and
  R_rad_H = 1/(e_H·sigma#·A_c·(T_s_H² + T_infinity_H²)·(T_s_H +
  T_infinity_H)) with all temperatures absolute [K/W].

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| L / A_c | 0.1 m / 1 m² | R_eq | 0.221 K/W |
| k_A / k_B | 10 / 1 W/m-K | q_dot | 904.977 W |
| R``_c | 1e-3 K-m²/W | T_s_H | −63.65 °C (209.50 K) |
| h_bar_H / h_bar_C | 10 / 100 W/m²-K | R_rad_H | 1.2926 K/W |
| T_infinity_H / T_infinity_C | 26.85 / −173.15 °C | | |
| e_H | 0.2 | | |

The radiation resistance is evaluated at the computed surface temperature,
as in the original; it is not added to R_eq (no equation couples it back).

## How to run

The native file `composite_wall_contact.eescode` keeps the original EES text
(the name `R``_c` with backticks); CoolSolve cannot parse it (see
*Limitations and CoolSolve gaps*). Run the runnable variant instead:

```bash
coolsolve ./composite_wall_contact_coolsolve.eescode
```

No `.initials` needed: every equation is explicit and the solver converges in
0 iterations. The variant is regression-tested as `CSL-0409:coolsolve`
against its `.sol` baseline.

## Results

| Quantity | Value |
|---|---:|
| Equivalent resistance R_eq | 0.221 K/W |
| Heat transfer rate q_dot | 904.9773756 W |
| Hot-surface temperature T_s_H | −63.6477 °C (209.5023 K) |
| Radiation resistance R_rad_H | 1.292588 K/W |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. the
     resistance network or q_dot vs R``_c sweep of the variant,
     figures/composite_wall_contact_network.png -->

## Verification

The verification concerns the **runnable variant** (the native file does not
parse in CoolSolve). Reference: the solution stored in the binary example
inside `ees-examples-raw/Case_Study/example_2.6.eez` (zip), whose inner
`Example 2.6.EES` was extracted with `tools/ees_extract.py` (EES X11.917, 18
decoded variables, no tables).

`compare_solution.py composite_wall_contact_coolsolve.sol
reference/ees_variables.csv --ees-units` (which converts the K-stored
`T_infinity_H`, `T_infinity_C` and `T_s_H` to °C): *"18 common variables, 0
differ (rtol=0.001); only in EES: 0; only in CoolSolve: 2"*. The two
only-in-CoolSolve variables are `R_c_spec` (the renamed `R``_c`) and
`sigma#`. No variable excluded. Maximum relative difference over the 18
common variables: **2.50e-07** (on `R_rad_H`, 1.292588011 against
1.292588335, the precision with which each tool stores `sigma#`); every other
variable agrees to better than 1e-9.

## Source and attribution

Example 2.6 of **G. F. Nellis and S. A. Klein**, *Introduction to
Engineering Heat Transfer*, Cambridge University Press, 2021, from the EES
example set of F-Chart Software (MIT licence). Plain-text mirror published by
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_2.6.ees);
the binary example (`example_2.6.eez`) of the same repository holds the
stored solution (inventory candidate `EEX-188`).

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py`, CoolSolve repository):
  - Unit conversion by hand (§6 of CoolSolve `docs/ees_import.md`): the
    original is `$UnitSystem SI Mass J K Pa` (the stored binary reports
    `…RAD PA K J`; no trigonometric function in the equations, so no impact).
    Temperatures converted K → °C: `T_infinity_H = 26.85 [°C] "300 K in the
    original"`, `T_infinity_C = -173.15 [°C] "100 K in the original"`. The
    heat rate only uses their difference (unchanged). The radiation
    resistance, which needs absolute temperatures, adds 273.15 to each
    temperature inside its formula. Resistances (K/W), conductivities,
    coefficients and powers are unchanged.
  - The stored binary also holds a variable record for a name `C` that
    appears nowhere in the equations (a leftover of an earlier version of
    the example); it is not decoded into the model and is ignored.
  - The EES licence and display tags were removed; comments kept as in the
    original (English already), section titles added; `[-]` unit annotation
    of `e_H` dropped (dimensionless).
  - Level: 19 explicit equations, no function, no loop, no property call —
    score 0 → level 1 (the inventory guessed level 2).
- **2026-11-25 — runnable variant** `composite_wall_contact_coolsolve.eescode`:
  the only change forced by `CS-GAP-NAME-PRIME` (CoolSolve rejects a backtick
  in a name) is the rename of `R``_c` to `R_c_spec` (definition and use in
  `R_c = R_c_spec/A_c`); every other variable keeps its name and every
  equation its form. Valid EES, no CoolSolve-only syntax.

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME`: CoolSolve refuses a backtick (or a prime) in a
  variable name, so the native file — kept in valid EES with the original
  name `R``_c` — does not parse. The runnable variant renames the variable.
- The radiation coefficient is linearised at the computed surface
  temperature (one pass, as in the original): R_rad_H is a diagnostic
  quantity, not an extra series resistance of R_eq (no equation couples it
  back, as in the original).

## Related models

- (none yet: first composite-wall network with contact resistance in the
  library; see `EEX-184`, a related candidate not yet processed.)
