# Cylindrical mounting bracket with incident heat flux

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0444`

A cylindrical bracket of diameter D = 1.1 cm and length L = 10.2 cm joins a wall
at 30 °C to an object at 400 °C and is exposed to a uniform incident flux of
4.5 kW/m² while convecting to air at 50 °C (h_bar = 25 W/m²-K, k = 24 W/m-K).
The constant-coefficient fin equation is solved with the
undetermined-coefficients solution, giving the temperature profile T(x) and the
heat rate conducted to the object; with a Parametric table, x is the sweep
variable. Example 3.2 of Nellis & Klein, *Introduction to Engineering Heat
Transfer* (Cambridge University Press, 2021). It adds another closure to the
library fin models: a distributed uniform incident flux with imposed end
temperatures, next to the fin-efficiency correlations of `CSL-0109`.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid conduction, surface convection, incident flux) |
| **Size** | 16 equations (largest block: 1) |
| **Source** | [fchartsoftware.com example 3.2 (.eez)](https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%203/example%203.2.eez); plain-text mirror in [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples) |
| **Authors** | G. F. Nellis and S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-NAME-PRIME`; the runnable variant is verified (see *Verification*) |

## Problem statement

A cylindrical mounting bracket (D = 1.1 cm, L = 10.2 cm, k = 24 W/m-K)
connects a wall at T_w = 30 °C to an object at T_o = 400 °C. The bracket is
exposed to a uniform incident heat flux q``_dot = 4.5 kW/m² and convects to
surrounding air at T_infinity = 50 °C with h_bar = 25 W/m²-K. Determine the
temperature distribution in the bracket and the heat-transfer rate to the
object.

## Model

Constant-coefficient fin equation with a uniform absorbed surface flux, solved
with the undetermined-coefficients method (as in the original):

- per = pi·D, A_c = pi·D²/4, solution parameter m = Sqrt(per·h_bar/(k·A_c));
- T = C_1·Cosh(m·x) + C_2·Sinh(m·x) + T_infinity + q``_dot/h_bar, with the
  constants from the end temperatures T(0) = T_w and T(L) = T_o;
- q_dot_obj = k·A_c·(C_1·m·Sinh(m·L) + C_2·m·Cosh(m·L)), the heat rate
  conducted into the object at x = L;
- `$ifnot ParametricTable`: without a Parametric table the default position is
  x = 0 (the temperature at the wall); with one, x is the sweep variable and
  the plot window is shown (original branch kept).

Temperatures are in °C. The original converted them from °C to kelvin with
`ConvertTemp`; here they are stored directly in °C: the model is linear in
temperature (no ideal-gas law, radiation or other absolute-temperature
relation), so the constants and profiles are unchanged and no `ConvertTemp`
call is needed.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| q``_dot | 4.5 kW/m² = 4500 W/m² | m | 19.46 1/m |
| D / L | 1.1 cm / 10.2 cm | C_1 / C_2 | −200 °C / 255.29 °C |
| k / h_bar | 24 W/m-K / 25 W/m²-K | T(x = 0) | 30 °C (= T_w) |
| T_w / T_o / T_infinity | 30 / 400 / 50 °C | T(x = L) | 400 °C (= T_o) |
| | | q_dot_obj | 10.322 W |

## How to run

The native file `cylindrical_mounting_bracket.eescode` keeps the original
variable names, including the flux `q``_dot` with its backticks — valid EES,
but CoolSolve refuses the backtick in a variable name (`CS-GAP-NAME-PRIME`,
parse error), so it is blocked. Run the runnable variant instead:

```bash
coolsolve ./cylindrical_mounting_bracket_coolsolve.eescode
```

The variant is identical to the native file except that the flux is renamed
`q_flux` (4 occurrences); `q_dot_obj` keeps its name. No `.initials` needed:
it converges from the default guesses (SUCCESS, 0 iterations, all equations
satisfied). It is regression-tested as `CSL-0444:coolsolve` against its `.sol`
baseline.

## Results

| Quantity | Value |
|---|---:|
| T(x = 0) / T(x = L) | 30 °C / 400 °C (end temperatures) |
| T at mid-length (x = L/2) | 220.2 °C |
| q_dot_obj (heat rate to the object) | 10.322 W |

The profile rises monotonically from the cool wall towards the hot object
(T = 136.8 °C at x = L/4, 301.2 °C at 3L/4), passing near the flux/convection
balanced level T_infinity + q``_dot/h_bar = 230 °C at mid-length — as in the
original figure of the book.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): Parametric tab, sweep x = 0..L
     of T(x), figures/cylindrical_mounting_bracket_profile.png + one-line caption -->

## Verification

The runnable variant was compared with the solution stored in the original EES
file (extracted from the companion `.eez` with `tools/ees_extract.py`), with
`compare_solution.py --ees-units` (stored kelvin temperatures T_w, T_o,
T_infinity and T converted to °C by the tool):

> 15 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 2

Maximum relative deviation 2.08e-10 (on m) over the 15 common variables —
exact agreement. The 2 variables without an EES record are `pi` (built-in
constant) and the flux itself: the extractor skips the backtick name `q``_dot`,
so `q_flux` is not in the comparison; its value (4500 W/m²) is matched by the
overall energy balance computed from the solution, which closes exactly:

q_dot_obj (10.3223 W) + absorbed flux q_flux·per·L (15.8619 W) = heat into the
wall at x = 0 (11.3324 W) + net convection to the air (14.8519 W) = 26.1842 W.

The stored value x = 0 agrees with the shipped default ($ifnot ParametricTable
branch), so the stored solution and the default run are the same run.

## Source and attribution

Example 3.2 of G. F. Nellis and S. A. Klein, *Introduction to Engineering Heat
Transfer*, Cambridge University Press, 2021, published by F-Chart Software as
an EES example (raw `.eez` at fchartsoftware.com; plain-text mirror
`Case_Study/example_3.2.ees` in EES-Community/ees-examples, MIT licence). The
file was saved by EES X11.917. Source: `ees_examples` candidate EEX-193
(companion `ees-examples-raw/Case_Study/example_3.2.eez`).

## Conversion log

- **2026-11-26 — import**: extracted with `tools/ees_extract.py` from the
  `.EES` file inside the companion `.eez` zip (EES X11.917, unit system
  `SI MASS RAD PA K J`); 15 variables with a stored solution, no lookup or
  parametric tables, `{$ID$}`, `{$PX$}`, `{$ST$}` tags removed. Unit conversion
  by hand (ees_import.md §6): temperatures stored as 30 / 400 / 50 °C, the
  `ConvertTemp(C,K,…)` calls dropped (the model is linear in temperature, so
  °C are fine; the kelvin values of the constants C_1 = −200, C_2 = 255.29 and
  T are temperature levels/differences, numerically unchanged). The RADIAN
  setting affects no equation (only `Cosh`/`Sinh`, not trigonometric
  functions). `Convert(kW/m^2,W/m^2)`, `Convert(cm,m)`, `pi`, `Cosh`, `Sinh`
  and the `$ifnot ParametricTable` branch with the default x = 0 kept as in the
  original. Typo of the displayed title fixed ("Cylindical" → "Cylindrical").
- **2026-11-26 — runnable variant** (`_coolsolve`): the flux `q``_dot` renamed
  `q_flux` — the only change, forced by `CS-GAP-NAME-PRIME` (CoolSolve refuses
  `'` and backticks in variable names); `q_dot_obj` keeps its name. Valid EES,
  no CoolSolve-only syntax. Physics and all other variable names unchanged.
- **Level**: equations 16 < 50 → 0; largest block 1 ≤ 5 → 0; no
  functions/arrays → 0; not multi-zone → 0; no calibration/off-design → 0; no
  curated guesses → 0; score 0 → level 1 (the inventory guessed 2; the model is
  a one-screen explicit exercise).

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME` (registered): a `'` or a backtick in a variable name is
  refused by CoolSolve, while EES accepts any keyboard character in a name
  except `( ) * / + - ^ { } ;`. The native file fails to parse on the flux name
  `q``_dot` (4 lines); hence status `blocked` and the `q_flux` variant.

## Related models

None yet (`related` is empty). The nearest library model, `CSL-0109`
(fin-efficiency and wall-temperature correlations), treats fins with a
different closure; see the introduction.
