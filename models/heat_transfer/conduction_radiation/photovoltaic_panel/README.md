# Photovoltaic panel operating point

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0437`

Steady-state **energy balance of a flat photovoltaic panel**: the absorbed solar
flux is split between the electrical output (efficiency falling linearly with
the panel temperature), long-wave radiation to the surroundings and convection
to the ambient air; the panel temperature is the unknown. Example 1.3 of
Nellis & Klein, *Introduction to Engineering Heat Transfer* (2021).

The **native file** `photovoltaic_panel.eescode` is valid EES but cannot be
read by CoolSolve, which refuses the backticked solar-flux name `q``_dot_s` of
the original (`CS-GAP-NAME-PRIME`). The **runnable variant**
`photovoltaic_panel_coolsolve.eescode` renames that one variable to `q_flux_s`
and is verified against the EES stored solution (see *Verification*).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | – (no fluid: solid-surface energy balance) |
| **Size** | 17 equations, 17 variables, system square (largest block: 5 — the coupling of `T`, `eta`, `w_dot`, `q_dot_rad`, `q_dot_conv`) |
| **Source** | F-Chart Software example collection — binary source `Example 1.3.EES` inside `example_1.3.eez` (EES X11.917); plain-text mirror: [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.3.ees) (MIT); inventory row `EEX-376` |
| **Authors** | G. F. Nellis and S. A. Klein (© F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file **blocked** by `CS-GAP-NAME-PRIME`; the runnable variant is **verified** against the EES stored solution (see *Verification*) |

## Problem statement

A PV panel of width *W* = 2 ft and length *L* = 4 ft receives a solar flux of
850 W/m². A fraction `eta` of the absorbed rate is converted to electrical
power; the rest is dissipated as heat by radiation (emissivity *e* = 1 to a
surroundings at 20 °C) and convection (*h_bar* = 12 W/m²-K to air at 20 °C).
The electrical efficiency decreases linearly with the panel temperature,
`eta = eta_o - beta*(T - T_o)`, with `eta_o` = 0.18 at the nominal temperature
`T_o` = 20 °C and `beta` = 0.0015 1/K. The balance

    q_dot_s = w_dot + q_dot_rad + q_dot_conv

with `w_dot = q_dot_s*eta`, `q_dot_rad = A_s*sigma#*e*(T_abs^4 - T_sur_abs^4)`
and `q_dot_conv = A_s*h_bar*(T - T_infinity)` determines the operating panel
temperature *T*. The system is implicit in *T* and solves without an initial
guess.

**Niche.** The library PV model `CSL-0160` *pv_module_single_diode* is
electrical only (five-parameter single-diode I-V curve at a *given* cell
temperature). This model is the complementary **thermal** side: the operating
cell/panel temperature follows from the energy balance, including the
efficiency-temperature feedback. No other library model carries this balance.

## Model

The equations of the native file (variable names as in the original):

| Equation | Meaning |
|---|---|
| `W=2 [ft]*Convert(ft,m)`, `L=4 [ft]*Convert(ft,m)` | panel dimensions (0.6096 m × 1.2192 m) |
| `e=1` | emissivity (dimensionless) |
| `T_sur=20 [C]`, `T_infinity=20 [C]`, `T_o=20 [C]` | surroundings, air and nominal temperatures (293.15 K in the original) |
| `h_bar=12 [W/m^2-K]` | convection coefficient |
| `eta_o=0.18`, `beta=0.0015 [1/K]` | efficiency at `T_o` and temperature coefficient |
| `q``_dot_s=850 [W/m^2]` (in the `$ifnot ParametricTable` branch) | solar flux (`q_flux_s` in the variant) |
| `eta=eta_o-beta*(T-T_o)` | efficiency (temperature difference, °C) |
| `A_s=W*L` | panel area (0.74322432 m²) |
| `q_dot_s=q``_dot_s*A_s` | total solar rate (631.740672 W) |
| `q_dot_s=w_dot+q_dot_rad+q_dot_conv` | energy balance |
| `w_dot=q_dot_s*eta` | electrical power |
| `q_dot_rad=A_s*sigma#*e*((T+273.15)^4-(T_sur+273.15)^4)` | radiation (T stored in °C; +273.15 to K for the fourth powers, as `T^4` of the original) |
| `q_dot_conv=A_s*h_bar*(T-T_infinity)` | convection (temperature difference, °C) |

The `$ifnot ParametricTable` … `$elseif` … `$ShowWindow Plot 'Figure 3'`
branch of the original is kept: with no parametric table the flux value
applies; the `$elseif` branch (GUI plot display) is inert.

## How to run

The native file cannot be parsed by CoolSolve (backticked name, see
*Conversion log*). Run the **variant** instead:

```bash
coolsolve ./photovoltaic_panel_coolsolve.eescode
```

It solves in 5 iterations without any guess file (no `.initials`). The variant
uses no CoolSolve-only syntax: it is valid EES and can be solved by EES as
well.

## Results

Run of `photovoltaic_panel_coolsolve.eescode` (CoolSolve 0.5.0):

| Quantity | Value |
|---|---|
| T (panel temperature) | 59.385 °C |
| eta (efficiency) | 0.120923 |
| w_dot (electrical power) | 76.392 W |
| q_dot_rad (radiation) | 204.087 W |
| q_dot_conv (convection) | 351.262 W |
| q_dot_s (total solar rate) | 631.741 W |
| A_s (panel area) | 0.74322432 m² |

The panel settles around 59 °C: the balance closes, `w_dot + q_dot_rad +
q_dot_conv = 631.74067 W = q_dot_s` (residual 1.2·10⁻¹¹ W).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. panel
     temperature T and efficiency eta vs solar flux q_flux_s (a Parametric
     sweep of the flux), figures/photovoltaic_panel_operating_point.png -->

## Verification

1. **Native file**: CoolSolve refuses to parse it, as registered
   (`CS-GAP-NAME-PRIME`):

   ```
   Parse failed:
     Line 32: Invalid variable name 'q``_dot_s': the character '`' is not allowed in a name
     Line 39: Invalid variable name 'q``_dot_s': the character '`' is not allowed in a name
   ```

2. **Runnable variant against the EES stored solution** of the binary source
   (`Example 1.3.EES` inside `example_1.3.eez`; temperatures converted by
   `--ees-units`, which turns a stored kelvin `T*` into °C):

   ```
   Converted EES reference values: T_sur (K->C), T_infinity (K->C), T_o (K->C), T (K->C)

   | Variable | EES | CoolSolve | rel. diff | |
   |---|---:|---:|---:|---|
   | eta | 1 | 0.120923 | 8.79e-01 | **DIFF** (suspect stored value) |
   | q_dot_conv | 1 | 351.262 | 9.97e-01 | **DIFF** (suspect stored value) |
   | q_dot_rad | 1 | 204.087 | 9.95e-01 | **DIFF** |
   | T | -272.15 | 59.3849 | 1.22e+00 | **DIFF** |
   | w_dot | 1 | 76.3918 | 9.87e-01 | **DIFF** (suspect stored value) |

   16 common variables, 5 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 2
   ```

   The 11 non-stale common variables agree **exactly** (rel. diff 0.0): the
   inputs `W`, `L`, `e`, `T_sur`, `T_infinity`, `h_bar`, `eta_o`, `T_o`,
   `beta` and the derived `A_s`, `q_dot_s` (631.740672 W).

   The 5 differences are **stale records, not model errors**: the file stores
   the placeholder 1 for `eta`, `w_dot`, `q_dot_conv`, `q_dot_rad` and T =
   1 K. The extractor flags `eta`, `w_dot` and `q_dot_conv` as inconsistent
   with the equations ("Stored solution may be STALE"); `q_dot_rad` and `T`
   carry the same placeholder (the suspect check cannot see them: the
   radiation equation contains the unknown `T`, and `T` is the implicit
   unknown). The file was evidently last saved without rewriting the records
   of the solved unknowns, so the stored solution holds **no reference value
   for the unknowns**; they are verified analytically instead (item 3). No
   variable was excluded from the printed comparison.

   The two "only in CoolSolve" variables are `sigma#` (built-in constant, no
   record in EES) and `q_flux_s`: **the extractor skips the backticked name**,
   so the reference has no row for the solar flux. It is matched by the energy
   balance instead: `q_flux_s = q_dot_s/A_s = 631.740672/0.74322432 =
   850.0 W/m²`, exactly the value of the `$ifnot ParametricTable` branch — the
   balance equation `q_dot_s = q_flux_s*A_s` reproduces the stored `q_dot_s`
   to 0.0.

3. **Analytical recomputation of the balance** (hand check of the unknowns,
   since the stored records are stale). With `sigma#` = 5.670374419·10⁻⁸
   W/m²-K⁴:

   | Variable | CoolSolve | recomputed | rel. diff |
   |---|---:|---:|---:|
   | eta = 0.18 − 0.0015·(T − 20) | 0.1209226605935 | 0.1209226605935 | 0 |
   | w_dot = q_dot_s·eta | 76.391762863372 | 76.391762863372 | 0 |
   | q_dot_conv = A_s·12·(T − 20) | 351.261723262382 | 351.261723262382 | 0 |
   | q_dot_rad = A_s·sigma#·e·((T+273.15)⁴ − 293.15⁴) | 204.087185874258 | 204.087185874258 | 0 |
   | balance residual w+r+c − q_dot_s | | 1.2·10⁻¹¹ W | |

   All five agree to machine precision; the balance closes to 1.2·10⁻¹¹ W.

## Source and attribution

Example 1.3 of **Nellis, G. F. and Klein, S. A., *Introduction to Engineering
Heat Transfer*, Cambridge University Press, 2021** — EES example distributed by
F-Chart Software (© F-Chart Software, MIT via EES-Community/ees-examples).

Source files: binary `Example 1.3.EES` (EES X11.917, the stored-solution
reference) inside `example_1.3.eez` of the F-Chart example set
(<https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%201/example%201.3.eez>);
plain-text mirror of the equations window:
<https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.3.ees>
(commit 5c703d0). Inventory row `EEX-376` of
`sources/ees_examples/inventory.csv`. Published under the MIT licence of the
library. The binary source is not kept in the library (never copied); the
extraction was done in a temporary work folder.

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py` on the binary `.EES` from the
  `.eez`, which is a zip): EES X11.917, plain-text equations, 29 lines, 16
  variables decoded, no lookup or parametric table. `{$ID$...}` licence tag
  (`{$ID$ #0002: For developmental use by S.A. Klein, F-Chart Software}`) and
  `{$PX$144}`, `{$ST$ON}` display tags removed. The extractor writes no row
  for the backticked `q``_dot_s` (16 variables for 17 names).
- **2026-11-26 — unit conversion by hand**: the file is `$UnitSystem SI MASS
  RAD PA K J`. Radian: the file has no trigonometric function, no change. K →
  °C: `T_sur`, `T_infinity` and `T_o` were `ConvertTemp(C,K,20 [C])` and
  become `20 [C]`; the `ConvertTemp` calls are gone. The radiation term
  `(T^4-T_sur^4)` (absolute temperatures) becomes
  `((T+273.15)^4-(T_sur+273.15)^4)`. The efficiency and convection equations
  use temperature differences, so `beta*(T-T_o)`, `h_bar*(T-T_infinity)` and
  `beta=0.0015 [1/K]` are unchanged (a K difference equals a °C difference).
  No `[-]` unit annotation is written (library style); the dimensionless
  quantities are noted as such in their comments. `$UnitSystem` and
  `$TabStops` deleted.
- **2026-11-26 — comments**: the source comments are already in English and
  were kept (units added, the °C→K note on the radiation line added). The
  equations are unchanged except as logged above.
- **2026-11-26 — native file blocked** (`CS-GAP-NAME-PRIME`, registered):
  CoolSolve refuses the backtick in the variable name `q``_dot_s` (the EES
  name of the solar flux), while EES accepts it. The name is kept in the
  native file `photovoltaic_panel.eescode` (valid EES, blocked in CoolSolve)
  and renamed `q_flux_s` in the runnable variant
  `photovoltaic_panel_coolsolve.eescode` — the only change of the variant.
  The total solar rate keeps its original name `q_dot_s` in both files. The
  variant header states the rename; no CoolSolve-only syntax is used.
- **Level**: 1 (equations 17 → 0, largest block 5 → 0, no function/procedure
  and no array → 0, not multi-zone → 0, semi-empirical efficiency-temperature
  coefficient `beta` → 1, no curated guesses → 0, score 1 → level 1). The
  triage guess of the inventory row was 2; the chapter-1 introductory example
  is level 1.

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME` (registered, not re-reported): CoolSolve refuses the
  backtick in a variable name, EES accepts it; the native file is blocked, the
  runnable variant renames the flux. Reproducer in the register; the error on
  this file is quoted under *Verification*.
- The stored EES solution of the source file is stale for the five unknowns
  (`eta`, `w_dot`, `q_dot_rad`, `q_dot_conv`, `T` — placeholder 1), so the
  EES-side reference for the unknowns is the analytical recomputation above,
  not the file records.
- The `$ShowWindow Plot 'Figure 3'` branch of the original refers to a plot of
  the EES file that carries no data in the binary format decoded by the
  extractor; CoolSolve ignores the branch, as it is inert without a parametric
  table.

## Related models

- `CSL-0160` *pv_module_single_diode*: the electrical side of a PV module
  (single-diode I-V curve at a given cell temperature); this model provides
  the thermal operating point. Not linked in `related` (kept empty per the
  import card).
