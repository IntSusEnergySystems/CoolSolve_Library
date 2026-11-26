# Quenching of a superconductor

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0395`

Temperature at one position and one time in a semi-infinite superconductor
that starts at 4.2 K, is held at 4.2 K on its surface and dissipates a uniform
volumetric heat generation, evaluated with the erfc solution of the
one-dimensional transient conduction equation. Textbook Example 3.4-1 of
Nellis & Klein, *Heat Transfer* (2009). The native file keeps the original
EES text and is blocked by three CoolSolve gaps; the runnable variant gives
the same temperature as the EES stored solution.

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid, constant properties) |
| **Size** | 9 equations, all explicit (largest block: 1) |
| **Source** | EES example of F-Chart Software (`ees-examples`, `Case_Study/example_3.4-1_quenching_of_a_superconductor.ees`, companion `example_3.4-1_quenching_of_a_superconductor.eez`) |
| **Authors** | G. F. Nellis and S. A. Klein (textbook); EES example (c) F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — native file blocked by `CS-GAP-NAME-PRIME`, `CS-GAP-LINE-CONTINUATION`, `CS-BUG-UNARY-POW`; the runnable variant is verified (see *Verification*) |

## Problem statement

A superconductor is initially at a uniform 4.2 K and its surface is held at
4.2 K. It dissipates heat at a uniform volumetric rate of 1×10⁶ W/m³; its
thermal conductivity is 500 W/m-K and its thermal diffusivity is
6.25×10⁻⁴ m²/s. Determine the temperature 10 mm from the surface after
0.1 s. Paraphrased from the inputs and comments of the original file.

## Model

Semi-infinite medium, one-dimensional conduction with constant properties and
a uniform volumetric generation g_dot; as in the original, the temperature at
position `x` and time `time` is evaluated by the closed-form solution

$$T = (T_s - T_{ini})\,\mathrm{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right)
 + \frac{\dot g\,\alpha}{k}\left[t - \left(t + \frac{x^2}{2\alpha}\right)\mathrm{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right)
 + x\sqrt{\frac{t}{\pi\alpha}}\,e^{-x^2/(4\alpha t)}\right] + T_{ini}.$$

The first bracket is the response to the surface/initial temperature
difference (zero here, since `T_s` = `T_ini`), the second the contribution of
the internal generation. Temperatures are stored in °C: both 4.2 K inputs
become −268.95 °C; the equation is linear in temperature, so the differences
are unchanged and the result is a temperature in °C.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `T_ini` initial temperature | −268.95 °C (4.2 K) | `T` at x = 10 mm, t = 0.1 s | −268.8487 °C (4.3013 K) |
| `T_s` surface temperature | −268.95 °C (4.2 K) | | |
| `g_dot` volumetric generation | 1×10⁶ W/m³ | | |
| `k` / `alpha` | 500 W/m-K / 6.25×10⁻⁴ m²/s | | |
| `time` / `x_mm` / `x` | 0.1 s / 10 mm / 0.01 m | | |

## How to run

The native file `superconductor_quench.eescode` keeps the original EES text
(the name `g```_dot`, the `&` continuation of the temperature equation and the
unparenthesised `-x^2`); CoolSolve cannot parse it (see *Limitations and
CoolSolve gaps*). Run the runnable variant instead:

```bash
coolsolve ./superconductor_quench_coolsolve.eescode
```

No `.initials` needed: every equation is explicit (9 equations, square, one
solve, no iterations). The variant is regression-tested as
`CSL-0395:superconductor_quench_coolsolve` against its `.sol` baseline. The
solve prints the harmless warning `Unknown function 'Erfc'` (`CS-BUG-ERF-WARNING`)
and computes the value anyway.

## Results

| Variable | Value |
|---|---:|
| `T` at x = 10 mm, t = 0.1 s | −268.8486993002 °C (4.3013007 K) |
| `T_ini`, `T_s` | −268.95 °C (4.2 K) |

The generation raises the temperature by 0.1013 K above the initial 4.2 K in
0.1 s at 10 mm, as expected for a source of 1×10⁶ W/m³ with k = 500 W/m-K.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric sweep of T vs x
     (or vs time), e.g.  ![Temperature profile](figures/superconductor_quench_profile.png)  + one-line caption -->

## Verification

The native file does not run; the runnable variant was compared with the EES
stored solution extracted from the `.eez` companion of the source file
(EES X11.912), `tools/compare_solution.py --ees-units` (converts the K-stored
`T`, `T_ini`, `T_s` to °C):

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| alpha | 0.000625 | 0.000625 | 0.00e+00 | ok |
| k | 500 | 500 | 0.00e+00 | ok |
| T | −268.849 | −268.849 | 7.44e-13 | ok |
| T_ini | −268.95 | −268.95 | 0.00e+00 | ok |
| T_s | −268.95 | −268.95 | 0.00e+00 | ok |
| time | 0.1 | 0.1 | 0.00e+00 | ok |
| x | 0.01 | 0.01 | 0.00e+00 | ok |
| x_mm | 10 | 10 | 0.00e+00 | ok |

8 common variables, 0 differ (rtol=0.001); only in EES: 0; only in
CoolSolve: 2 — `g_dot` (the EES name `g```_dot` has no stored record) and
`pi`; the EES record `c` carries no value and is not compared.

Hand recomputation of the closed form with Python `math.erfc` gives
T = 4.30130069984 K = −268.848699300 °C, against the stored 4.3013007 K and
CoolSolve −268.8486993002 °C (relative difference 7.4e-13).

## Source and attribution

Textbook Example 3.4-1 of **G. F. Nellis and S. A. Klein**, *Heat Transfer*,
Cambridge University Press, 2009. EES example distributed by F-Chart Software
(MIT, EES-Community/ees-examples); original download page in the file header:
https://fchartsoftware.com/ees/examples/examples_heat_transfer_2009/chapter%203/example%203.4-1%20quenching%20of%20a%20superconductor.eez

Source: `Case_Study/example_3.4-1_quenching_of_a_superconductor.ees` of the
ees-examples collection (inventory candidate `EEX-199`); the binary companion
`ees-examples-raw/Case_Study/example_3.4-1_quenching_of_a_superconductor.eez`
carried the stored solution used as verification reference (inner `.EES`
file extracted with `tools/ees_extract.py`, EES X11.912).

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the inner `.EES` of the
  `.eez` companion): unit system `SI MASS RAD PA C J` — already °C/Pa/J; no
  trigonometric function, so the RAD setting is irrelevant. The two inputs
  tagged `[K]` are stored as −268.95 °C (4.2 K in the original); `T` then
  comes out in °C (EES stored it as 4.3013007 K, converted by
  `compare_solution.py --ees-units`). Directives dropped: `$UnitSystem`,
  `$TabStops` (display), and the `$ifnot ParametricTable / $elseif /
  $ShowWindow` GUI block, whose only effect outside a parametric table was
  `x_mm = 10` (kept as a plain equation). `Convert(mm,m)` is not called:
  `x = 0.01 [m]` written directly (10 mm in the original). Licence and
  display tags removed by the extractor.
- **2026-11-25 — runnable variant** `superconductor_quench_coolsolve.eescode`
  (only what the gaps force, all logged in its header): generation name
  `g```_dot` → `g_dot` (`CS-GAP-NAME-PRIME`); the two halves of the
  temperature equation joined, dropping the trailing `&`
  (`CS-GAP-LINE-CONTINUATION`); `-x^2` written `-(x^2)`
  (`CS-BUG-UNARY-POW`, otherwise CoolSolve evaluates `(-x)^2` and the
  exponent becomes +0.4 instead of −0.4). Nothing else changes.
- **Level**: 9 equations (< 50) → 0; largest block 1 (≤ 5) → 0; no
  functions/procedures or arrays → 0; no multi-zone → 0; no
  off-design/dynamics → 0; no curated guesses → 0. Score 0 → level 1
  (the triage guess of level 2 was not kept).

## Limitations and CoolSolve gaps

- Physical limitations (as in the original): semi-infinite medium, constant
  properties, uniform generation, one position and one time (the original's
  parametric-table/plot wrapper was dropped); the temperature rise is tiny
  (0.1 K) because the source acts for only 0.1 s.
- `CS-GAP-NAME-PRIME`: the generation name `g```_dot` carries backticks;
  CoolSolve refuses them in a name (the native file stops at parse).
- `CS-GAP-LINE-CONTINUATION`: the temperature equation is continued with a
  trailing `&` (valid EES); CoolSolve reports `Could not parse line`.
- `CS-BUG-UNARY-POW`: CoolSolve evaluates `-x^2` as `(-x)^2`, EES as
  `-(x^2)`; in the native file this silently changes the exponential
  argument (the file does not parse anyway).
- `CS-BUG-ERF-WARNING` (not blocking): the parser does not list `erf`/`erfc`
  among the built-ins and warns "Unknown function 'Erfc'", but the evaluator
  computes it correctly (verified: `Erfc(0.6324555) = 0.37109337`, the value
  of `math.erfc`).

## Related models

None (`related` = []): per the source inventory the nearest library model is
`CSL-0340` *transient_conduction_plane_wall*, a plane-wall series solution —
a different system.
