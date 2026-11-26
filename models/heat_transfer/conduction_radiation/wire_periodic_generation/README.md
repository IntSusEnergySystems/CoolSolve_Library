# Wire with periodic volumetric generation

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0415`

A wire of diameter D and length L generates heat volumetrically at a rate
that oscillates sinusoidally around its average (g``` = g```_bar + Dg```·sin(2πf·t))
and rejects it by convection to an ambient at T_infinity. The lumped
capacitance response is written in closed form: the wire temperature at a
given time is expanded on undetermined coefficients (C_1…C_4), and the
periodic regime reached after the initial transient has decayed is given
separately (T_periodic). A Biot-number check (resistance ratio) confirms
the lumped assumption.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid wire with a convection boundary) |
| **Size** | 25 equations (largest block: 2) |
| **Source** | Nellis & Klein, *Introduction to Engineering Heat Transfer*, Cambridge University Press, 2021, example 5.3 ([EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_5.3.ees)) |
| **Authors** | G. F. Nellis and S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-NAME-PRIME`, `CS-GAP-LINE-CONTINUATION`; the runnable variant is verified (see *Verification*) |

## Problem statement

Example 5.3 of Nellis & Klein (2021): a wire with k = 24.3 W/m-K,
rho = 8200 kg/m³, c = 387 J/kg-K, D = 0.7 mm, L = 25 mm, convecting with
h_bar = 100 W/m²-K to T_infinity = 20 °C, generates heat at
g```_bar = 4.8e6 W/m³ with amplitude Dg_dot``` = 1.2e6 W/m³ at f = 0.2 Hz.
Find the wire temperature at time = 35 s and the periodic (long-time)
temperature at that instant.

## Model

- Lumped capacitance (single node): the conduction length L_cond = Vol/A_s
  = D/4 gives Bi = R_cond_int/R_conv = 7.2e-4 << 1, so the wire is
  isothermal — as in the original.
- Energy balance with sinusoidal generation, solved analytically by the
  method of undetermined coefficients: T = C_1·exp(−time/tau_lumped) +
  C_2 + C_3·sin(2πf·time) + C_4·cos(2πf·time), with the three coefficient
  equations of the original and the initial condition
  T_infinity = C_1 + C_2 + C_4.
- T_periodic: the same response with the exponential term omitted.
- tau_lumped = rho·Vol·c/(h_bar·A_s) = 5.553 s.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| g_dot```_bar / Dg_dot``` | 4.8e6 / 1.2e6 W/m³ | T (t = 35 s) | 28.090 °C |
| f | 0.2 Hz | T_periodic (t = 35 s) | 28.105 °C |
| h_bar / T_infinity | 100 W/m²-K / 20 °C | tau_lumped | 5.553 s |
| D / L | 0.7 / 25 mm | Bi | 7.20e-4 |
| time | 35 s | C_1 / C_2 / C_3 / C_4 | −8.105 / 28.4 / 0.0423 / −0.2949 °C |

At time = 35 s exactly 7 oscillation periods have elapsed, so
T_periodic = T_infinity + g```_bar·Vol/(h_bar·A_s) − Dg```/(rho·c·(2πf +
1/(2πf·tau_lumped²))) = 20 + 8.4 − 0.2949 = 28.105 °C, and the transient
term C_1·exp(−35/5.553) ≈ −0.015 °C still separates T from T_periodic.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): plot of T and T_periodic vs time,
     figures/wire_periodic_generation_temperature.png + one-line caption -->

## How to run

The native file `wire_periodic_generation.eescode` keeps the original EES
text (backtick names, `&` line continuation); CoolSolve cannot parse it
(two gaps, see *Limitations and CoolSolve gaps*). Run the runnable variant
instead:

```bash
coolsolve ./wire_periodic_generation_coolsolve.eescode
```

No `.initials` needed: the system is small and linear and converges from
the default guesses (6 iterations). The variant is regression-tested as
`CSL-0415:coolsolve` against its `.sol` baseline.

## Verification

The verification concerns the **runnable variant** (the native file does
not parse in CoolSolve). Reference: the solution stored in the binary
example (inner `Example 5-3.EES` of the .eez, extracted with
`tools/ees_extract.py`, EES X11.917, 23 decoded variables, run at
time = 35 s).

`compare_solution.py wire_periodic_generation_coolsolve.sol
reference/ees_variables.csv --ees-units`: *"23 common variables, 0 differ
(rtol=0.001); only in EES: 0; only in CoolSolve: 3"* — the three are `pi`
(built-in) and the renamed `g_dot_bar`/`Dg_dot`, for which the EES file
stores no Variable Information records. Maximum relative difference over
the common variables: 1.85e-10 (on `R_conv`, at `--rtol 1e-12`), i.e.
agreement to the last stored digits. Hand check: T_periodic = 20 + 8.4 −
0.29486 = 28.105 °C and T = 28.105 − 8.105·exp(−35/5.55345) = 28.090 °C
match the stored values.

## Source and attribution

Example 5.3 of **G. F. Nellis and S. A. Klein**, *Introduction to
Engineering Heat Transfer*, Cambridge University Press, 2021, distributed
as an EES example by F-Chart Software (the file's own header links
`https://fchartsoftware.com/ees/examples/examples_heat_transfer_2021/chapter%205/example%205.3.eez`).
Plain-text mirror published under MIT by
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_5.3.ees)
(commit 5c703d0, file `Case_Study/example_5.3.ees`, inventory candidate
`EEX-232`); the stored solution was extracted from the inner
`Example 5-3.EES` of the .eez (zip) companion. Licence tag `{$ID$ … S.A.
Klein, F-Chart Software}`: licence holder, not authorship.

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the inner `Example
  5-3.EES` of the .eez): EES X11.917, unit system `SI MASS RAD PA K J`.
  Manual conversion to SI-°C-Pa-J: trigonometric arguments converted from
  radians to degrees, `Sin(2*pi*f*time)` → `Sin(2*pi*f*time*180/pi)` (RAD
  setting of the original; `time = 35 s` gives exactly 7 periods, so the
  stored sin = 0, cos = 1 values confirm it); `D = 0.7 [mm]*Convert(mm,m)`
  → 0.0007 m and `L = 25 [mm]*Convert(mm,m)` → 0.025 m (`Convert` calls
  removed); temperatures kept as stored in °C (T_infinity = 20, no 273.15
  anywhere: every temperature equation is a sum of rises around
  T_infinity). Input `time` restored in the equations as 35 s (the stored
  run; the original keeps `{time=0 [s]}` commented out and sets the value
  outside the equations — without it the system is underdetermined by
  one). Display directives `$UnitSystem Radian`, `$TabStops`,
  `$ShowWindow Plot` removed; `{$ID$}`/`{$PX$}`/`{$ST$}` tags and the
  concatenated `{$NC$…}` text after the last equation removed by the
  extractor; the long commented temperature formula of the original kept
  commented (not activated: it holds a second definition of T).
- **2026-11-25 — native file blocked** by two CoolSolve gaps (each with a
  minimal reproducer in the gap register): `CS-GAP-NAME-PRIME`
  (*"Invalid variable name 'g_dot```_bar': the character '`' is not allowed
  in a name"* on `g_dot```_bar` and `Dg_dot```), and `CS-GAP-LINE-CONTINUATION`
  (the T_periodic equation continued with `&`: *"Could not parse line"*).
- **2026-11-25 — runnable variant** `wire_periodic_generation_coolsolve.eescode`,
  two changes forced by the gaps, physics and equation structure unchanged
  (valid EES, no CoolSolve-only syntax): the backtick names renamed
  `g_dot```_bar` → `g_dot_bar` and `Dg_dot``` → `Dg_dot` (`CS-GAP-NAME-PRIME`);
  the `&`-continued T_periodic equation joined into a single line
  (`CS-GAP-LINE-CONTINUATION`). Solved with CoolSolve 0.5.0: SUCCESS
  (6 iterations).
- **Level**: 25 equations → 0; largest algebraic block 2 → 0; no
  functions/arrays → 0; single node → 0; transient response evaluated at a
  given time → 1; curated guesses: no → 0. Score 1 → **level 1**
  (the inventory guess of 2 reflected the analytic-transient subject; the
  equation count and block size are those of a short exercise).

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME`: the backtick in the variable names `g_dot```_bar`
  and `Dg_dot``` (valid EES names) is a parse error; the native file keeps
  them, the variant renames them.
- `CS-GAP-LINE-CONTINUATION`: the equation continued with `&` does not
  parse; the variant joins the lines.
- Lumped capacitance, constant properties, convection only (no radiation),
  closed-form solution of the first-order balance — as in the original.

## Related models

No library model covers periodic internal generation; the closest is
`CSL-0358` *coated_sensor_oscillating* (sine forcing applied to the
ambient temperature of a coated sensor, same undetermined-coefficients
technique), while this file forces the generation rate inside the balance
and adds the resistance/Biot check.
