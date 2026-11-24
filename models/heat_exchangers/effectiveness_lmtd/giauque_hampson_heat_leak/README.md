# Giauque-Hampson cryogenic heat exchanger with an ambient heat leak

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0384`

Rating of a Giauque-Hampson (coiled-tube) counterflow cryogenic heat exchanger
whose cold stream also receives a heat leak from the ambient air — a
parasitic load that the classic effectiveness-NTU (eps-NTU) relations ignore.
The coupled conductance equations of the two streams (constant capacitance
rates, uniform area distribution) are solved analytically as a sum of two
exponentials; the model returns the effectiveness, both outlet temperatures
and the heat-leak rate.

| | |
|---|---|
| **Category** | Heat exchangers › Single-phase exchangers |
| **Fluids** | none (given capacitance rates, no property calls) |
| **Size** | 33 equations, all explicit (largest block: 1) |
| **Source** | EES example of *Cryogenic Heat Transfer*, 2nd ed. (Barron & Nellis), Example 10-6 — [ees-examples `Case_Study/example_10-6.ees`](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_10-6.ees) |
| **Authors** | R. F. Barron, G. F. Nellis (book); S. A. Klein / F-Chart Software (EES example) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified (energy balance, zero-leak limit, numerical cross-check; see *Verification*) |

## Problem statement

A Giauque-Hampson heat exchanger (Section 10.4 of the book) operates between
a hot stream entering at 300 K (26.85 °C) and a cold stream entering at 90 K
(−183.15 °C). The hot and cold capacitance rates are 3243 W/K and 2329 W/K,
the overall conductance is UA = 125.5 × 155.3 W/K over 8.37 transfer units,
and the casing (9.316 m long, 0.8604 m diameter) exposes the cold stream to
ambient air at 305 K (31.85 °C) with a heat-transfer coefficient of
15 W/m²-K. Determine the effectiveness of the exchanger, the outlet
temperatures and the ambient heat-leak rate. (Statement paraphrased; the
book text is copyrighted.)

## Model

With uniform area distribution, the two-stream conductance equations along
the exchanger are linear and are solved analytically (Section 10.4 of the
book), with the heat leak entering the cold-stream equation only:

- dimensionless groups: conductance ratio `R_c = U_ac·A_ac/(U_0·A_0)` (hot
  side `R_h = 0`), ambient temperature ratio `Theta_a`, capacitance ratio
  `C_R = C_dot_c/C_dot_h`, `NTU = U_0·A_0/C_dot_c`;
- exponential rates `r_1 = (p+q)·NTU`, `r_2 = (p−q)·NTU` from the quadratic
  roots `p`, `q` of the coupled equations, one integration constant `B_1`
  from the two inlet conditions;
- effectiveness `eff = mu_1·[(1−Theta_a)(1−e^{r_2}) − B_1·(e^{r_1}−e^{r_2})]`,
  closed by the hot-side definition
  `eff = C_dot_h·(T_h_1−T_h_2)/(C_dot_c·(T_h_1−T_c_1))` (this equation makes
  `T_h_2` an unknown of the system), the cold outlet ratio `Theta_c_2` and
  the dimensionless leak `Phi_a = (Q_dot_c−Q_dot_h)/Q_max = Q_dot_a/Q_max`.

The file has no property calls: both streams enter as given capacitance
rates, as in the original. The energy balance `Q_dot_c = Q_dot_h + Q_dot_a`
is enforced by the `Phi_a` equations and checked as post-processing.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `C_dot_h` / `C_dot_c` | 3243 / 2329 W/K | `eff` effectiveness | 0.92681 |
| `U_0` / `A_0` | 125.5 W/m²-K / 155.3 m² | `ineff` | 0.07319 |
| `T_h_1` / `T_c_1` | 26.85 / −183.15 °C | `T_h_2` / `T_c_2` | −112.93 °C (160.22 K) / 22.65 °C (295.80 K) |
| `L_cs` / `D_oc` | 9.316 m / 0.8604 m | `Q_dot_h` | 453.29 kW |
| `T_a` / `U_ac` | 31.85 °C (305 K) / 15 W/m²-K | `Q_dot_a` | 26.01 kW |
| | | `Q_dot_c` | 479.30 kW |
| | | `NTU` / `R_c` | 8.3685 / 0.01938 |

## How to run

```bash
coolsolve ./giauque_hampson_heat_leak.eescode
```

No guess values needed (fully explicit system). Set `U_ac = 0` to recover
the classic (adiabatic) counterflow case.

## Results

The ambient leak (ambient hotter than every stream in this example) heats
the cold stream, consumes part of its capacity and drops the effectiveness
from 0.9714 (adiabatic) to 0.9268, while 26 kW leaks into the cold stream.

![Effect of the ambient heat leak on the effectiveness](figures/giauque_hampson_heat_leak_sweep.png)

Sweep of the ambient heat-transfer coefficient `U_ac` (each point solved by
CoolSolve): the effectiveness decreases monotonically towards the
high-leak regime; the dashed line is the zero-leak limit, the classic
counterflow eps-NTU value 0.97141.

## Verification

No stored EES solution exists for this file (plain-text `.ees`, no `.eez`
companion). Three independent checks were run instead:

1. **Energy balance** (`balance` variable, post-processing):
   `Q_dot_c − Q_dot_h − Q_dot_a = −8.4·10⁻¹¹ W` on a 479 kW duty (relative
   2·10⁻¹⁶, machine precision).
2. **Zero-leak limit** (`U_ac = 0`): CoolSolve gives
   `eff = 0.9714086064591`, identical to the classic counterflow eps-NTU
   closed form `(1−e^{−NTU(1−C_R)})/(1−C_R·e^{−NTU(1−C_R)})` with
   NTU = 8.36846 and C_R = 0.718162 = 0.9714086064591 (12 printed digits);
   `Q_dot_a` and `Phi_a` are zero to solver tolerance (−1.6·10⁻¹⁰ W).
3. **Numerical cross-check**: the two coupled conductance ODEs of the book
   (dT_h/df = −U₀A₀(T_h−T_c)/C_h; dT_c/df = −[U₀A₀(T_h−T_c) +
   U_acA_ac(T_a−T_c)]/C_c, counterflow, cold inlet at f = 1) were integrated
   by finite differences (numpy, 2000 nodes): `eff` = 0.92680690 against
   0.92680677 (relative difference 1.4·10⁻⁷), outlet temperatures and heat
   rates agreeing to the last printed digit.

## Source and attribution

Example 10-6 of **R. F. Barron and G. F. Nellis**, *Cryogenic Heat Transfer,
2nd ed.*, CRC Press, 2016 (Section 10.4), as published by **S. A. Klein /
F-Chart Software** in the EES examples collection, redistributed under MIT by
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
(commit 5c703d0), file `Case_Study/example_10-6.ees`. The original file cites
the F-Chart download page for the chapter examples.

## Conversion log

- **2026-11-22 — import** (hand transcription from the plain-text `.ees`; no
  binary extraction needed and no stored solution to compare):
  - unit system `SI Mass J K Pa` converted by hand to CoolSolve SI-°C: only
    the three input temperatures change (300 K → 26.85 °C, 90 K → −183.15 °C,
    305 K → 31.85 °C); every temperature occurs inside differences or ratios
    of differences, so all results are unchanged; the `$UnitSystem` and
    `$TabStops` lines were dropped.
  - comments translated/paraphrased in English, standard header added; no
    Diagram-window, animation or `$ShowWindow` lines in this file.
  - a post-processing block (`Q_dot_c`, `balance`) was added; it changes no
    model equation.
  - the original defines `eff`, `Theta_c_2` and `Phi_a` twice (analytical
    formula + definition); the double definitions were kept — they are the
    closure that turns `T_h_2`, `T_c_2` and `Q_dot_a` into unknowns
    (`coolsolve -d`: 33 equations, 33 variables, square, largest block 1).
- **Level**: score 0 (33 < 50 equations; largest block 1 ≤ 5; no
  functions/arrays; not multi-zone; no off-design/dynamics; no curated
  guesses) → level 1, moved +1 to **level 2**: the two-exponential analytical
  closure and its verification are beyond an introductory exercise, although
  the algebraic system is fully explicit.
- **Novelty (niche)**: the library eps-NTU models (`CSL-0090`,
  `CSL-0332`, `CSL-0002`) all assume an adiabatic exchanger; this is the
  first library model with a heat leak to ambient in the closure (the
  extra `R_c`, `Theta_a` terms and the second exponential), i.e. a different
  closure, not another input set.

## Limitations and CoolSolve gaps

- Constant capacitance rates (constant-cp streams); no property calls, so
  the fluid nature of the streams (e.g. nitrogen) is not represented.
- `R_h = 0`: the model keeps the book's assumption that the leak reaches the
  cold stream only.
- No CoolSolve gap blocks this model (`missing_features` is empty).

## Related models

- `CSL-0090` *hx_effectiveness_ntu*: eps-NTU relations function library —
  the `U_ac = 0` limit of this model; here the leak adds the `R_c`/`Theta_a`
  terms and the second exponential.
- `CSL-0332` *hx_ees_function*: the EES `HX` function by flow arrangement
  (adiabatic); this model covers the non-adiabatic recuperator case it does
  not.
