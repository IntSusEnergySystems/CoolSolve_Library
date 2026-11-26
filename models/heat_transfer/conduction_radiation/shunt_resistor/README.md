# Shunt resistor with generation and contact resistance

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0411`

A cylindrical resistor carries a current and dissipates it as heat (uniform
Joule generation). Both ends sit on electrodes at the same temperature
through an area-specific contact resistance. The model gives
the polynomial temperature profile along the resistor and the approximate
temperature rises due to conduction and to the contact resistance. Example
2.10 of Nellis & Klein, *Introduction to Engineering Heat Transfer* (2021).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid conduction) |
| **Size** | 17 equations (largest block: 2) |
| **Source** | EES example of the F-Chart *Introduction to Engineering Heat Transfer* collection (2021) |
| **Authors** | G. F. Nellis, S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — blocked by `CS-GAP-NAME-PRIME` and `CS-GAP-PARAMETRIC`; runnable variant verified (see *Verification*) |

## Problem statement

A shunt resistor of length L = 0.05 m and diameter D = 0.0045 m carries
I = 53 A. Its electrical resistivity is ρ_e = 3.2·10⁻⁸ Ω·m and its thermal
conductivity k = 58 W/m-K. The area-specific contact resistance between the
resistor and an electrode at T_m = 20 °C is R″_c = 1.4·10⁻³ K-m²/W. Determine
the temperature distribution and the approximate temperature rise due to
conduction and due to the contact resistance.

## Model

The uniform volumetric generation is $\dot g = I^2 \rho_e / A_c^2$ with
$A_c = \pi D^2/4$. The solution of the 1-D conduction equation with uniform
generation is the polynomial

$$T(x) = -\dot g\,x^2/(2k) + C_1 x + C_2$$

whose coefficients follow from the interface energy balances:

- at x = 0 (contact resistance): $(T_m - C_2)/R_c = -k A_c C_1$ with
  $R_c = R''_c/A_c$;
- at x = L: $-k A_c (-\dot g L/k + C_1) = (-\dot g L^2/(2k) + C_1 L + C_2 - T_m)/R_c$.

The model also reports the lumped approximations
$R_{cond} = (L/4)/(k A_c)$, $\Delta T_{cond} = (\dot g A_c L/2) R_{cond}$ and
$\Delta T_c = (\dot g A_c L/2) R_c$.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `T_m` electrode temperature | 20 °C | `g_dot` generation | 3.554·10⁵ W/m³ |
| `R_c_spec` contact resistance | 1.4·10⁻³ K-m²/W | `C_1` / `C_2` profile coefficients | 153.17 °C/m / 32.44 °C |
| `L` / `D` | 0.05 m / 0.0045 m | `T` at x = 0 | 32.44 °C |
| `I` current | 53 A | `R_c` / `R_cond` | 88.03 / 13.55 K/W |
| `rho_e` resistivity | 3.2·10⁻⁸ Ω·m | `DT_cond` conduction rise | 1.915 K |
| `k` conductivity | 58 W/m-K | `DT_c` contact rise | 12.44 K |

The generation totals $\dot g A_c L$ = 0.2826 W and splits half to each end.
0.1413 W crosses the contact resistance at each electrode ($\Delta T_c = C_2 - T_m$).

## How to run

The native file `shunt_resistor.eescode` keeps the original EES syntax and is
**blocked**: CoolSolve refuses the backtick names R``_c and g```_dot
(`CS-GAP-NAME-PRIME`) and the `$Ifnot ParametricTable 'Figure 4'` guard
(`CS-GAP-PARAMETRIC`). The runnable variant
`shunt_resistor_coolsolve.eescode` renames the two variables (`R_c_spec`,
`g_dot`), deletes the guard and sets `x = 0` (the default run of the
original); everything else is unchanged:

```bash
coolsolve ./shunt_resistor_coolsolve.eescode
```

The original selects `x = 0` through the `$Ifnot ParametricTable 'Figure 4'`
directive (the parametric table drives the Figure 4 plot of the textbook);
CoolSolve has no parametric-table files, hence the gap.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): temperature profile,
     figures/shunt_resistor_profile.png -->

## Verification

The **variant** (the native file cannot parse in CoolSolve) was compared with
the EES stored solution of the `.eez` companion of the source file
(EES 11.917) with `compare_solution.py --ees-units`:

```
| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| C_1 | 1 | 153.174 | 9.93e-01 | **DIFF** |
| C_2 | 1 | 32.4377 | 9.69e-01 | **DIFF** |
| T | -272.15 | 32.4377 | 1.12e+00 | **DIFF** |

15 common variables, 3 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 3
```

The tool converted T_m and T from K to °C (DT_cond and DT_c are temperature
differences and are correctly not shifted). The 12 other common variables
agree — `DT_c` (12.43769618), `DT_cond` (1.914669979), `R_c` (88.02643766),
`R_cond` (13.55086787), `A_c` (1.590431281·10⁻⁵) and the six inputs to at
least 1e-10 relative. The 3 DIFF rows are **stale EES records**: the stored
values of `C_1`, `C_2` and `T` are 1 — the default guess — never rewritten
when the file was saved (`T = C_2` at x = 0, so the staleness is
self-consistent and the extraction tool could not flag it). The solved values
were confirmed by hand: C_1 = 153.1736 °C/m, C_2 = T(0) = 32.4377 °C; both
interface balances hold to machine precision and the generated heat splits
half to each end, with C_2 − T_m = 12.4377 K exactly the EES-stored `DT_c`.

## Source and attribution

Example 2.10 of **G. F. Nellis and S. A. Klein**, *Introduction to
Engineering Heat Transfer*, Cambridge University Press, 2021. EES example
(c) F-Chart Software, MIT, distributed via the EES-Community/ees-examples
collection. Download page quoted in the file header:
<https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%202/example%202.10.eez>

Source file: `Case_Study/example_2.10.ees` of `sources/ees_examples`
(inventory candidate `EEX-171`); its binary companion
`ees-examples-raw/Case_Study/example_2.10.eez` (EES 11.917) carries the
stored solution used as verification reference.

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the `.EES` file extracted
  from the `.eez` companion): unit system `SI MASS RAD PA K J` → hand
  conversion to SI-°C: `T_m = 20 °C` (the original called
  `ConvertTemp(C,K,20)`), `L = 0.05 m` (5 cm, `Convert(cm,m)` removed),
  `D = 0.0045 m` (4.5 mm, `Convert(mm,m)` removed). Temperatures appear only
  in differences (interface balances), so no 273.15 shift anywhere.
  `$TabStops`, `{Press F3 to solve}` and the GUI tags (`{$ID$…}`, `{$PX$…}`,
  `{$ST$ON}`) removed. Comments kept (already English). No other
  unit-dependent constant.
- **2026-11-25 — runnable variant** `shunt_resistor_coolsolve.eescode`:
  R``_c → `R_c_spec` and g```_dot → `g_dot` (backtick names,
  `CS-GAP-NAME-PRIME`); `$Ifnot ParametricTable 'Figure 4'` block deleted and
  `x = 0` set directly — the default run the directive selects
  (`CS-GAP-PARAMETRIC`). No other change; the variant is valid EES.
- **Stale reference records**: the stored solution of the `.eez` carries
  `C_1 = C_2 = T = 1` (guess values never rewritten); see *Verification*.
- **Level**: equations 17 (< 50) → 0; largest block 2 (≤ 5) → 0; no
  functions/arrays → 0; no multi-zone → 0; no calibration/off-design → 0; no
  curated guesses → 0; score 0 → level 1 (the inventory guessed level 2; the
  scoring rubric of docs/taxonomy.md §3 gives 1).

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME`: the backtick names R``_c and g```_dot of the
  original are refused ("Invalid variable name"); renamed in the variant.
- `CS-GAP-PARAMETRIC`: the `$Ifnot ParametricTable 'Figure 4'` guard (which
  sets `x = 0` for the default solve and switches to the Figure 4 plot
  otherwise) is not supported ("$IFNOT: unexpected text 'Figure 4'");
  deleted in the variant, with `x = 0` set directly.
- The two "approximate" rises are the lumped estimates of the original, not
  the exact profile values.

## Related models

None yet (`related` is empty). Other conduction-with-generation models of
the category: `hay_generation`, `conduction_2d_heating_strip_series`.
