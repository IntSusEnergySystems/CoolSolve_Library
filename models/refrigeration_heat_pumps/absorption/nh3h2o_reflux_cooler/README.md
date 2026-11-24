# NH3-H2O reflux cooler and rectifier component analysis (Herold Examples 4.10 and 4.11)

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0390`

Component analysis of the purification section on top of an NH3-H2O desorber:
the **reflux cooler** (partial condenser) of Example 4.10 computes the cooling
and heating duties for a given purified vapour flow, and the plate-by-plate
**rectifier** of Example 4.11 (0 to 3 plates) gives the state on each plate,
the rectifier duty, the pole enthalpy and the desorber heat. Both are
component models, not cycles.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | NH3H2O |
| **Size** | 40 equations (largest block: 2) + rectifier files 45 equations (largest block: 10) |
| **Source** | `ex4_10.ees`, `ex4_11.ees`, F-Chart Software EES examples (EES-Community/ees-examples, Case_Study) |
| **Authors** | S. A. Klein (F-Chart Software); examples from Herold, Radermacher and Klein 2015 |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see the verification field) |

## Problem statement

Examples 4-10 and 4-11 of the book (paraphrased): a reflux cooler sits on top
of the desorber of an ammonia-water absorption system. In Example 4-10 the
desorber is fed with 8 kg/s of rich solution (100 °C, x = 0.5, saturated
liquid) and must deliver 1 kg/s of purified vapour at 60 °C; compute the
states, the reflux-cooler duty per kg of product vapour, the desorber heat
requirement and the pole enthalpy (Eq. 4.39). In Example 4-11 equilibrium
plates are added between the desorber vapour and the reflux cooler; for a
plate count m = 2 to 5 (plates = m − 2, flows normalized to 1 kg/s of
rectified vapour, f = 8) compute the plate profiles, the rectifier duty
q_rec, the pole enthalpy (Eq. 4.54) and the desorber heat (Eq. 4.56).

## Model

**`nh3h2o_reflux_cooler.eescode`** (native, verified): five states — rich
solution 1, poor solution 2, purified vapour 3, desorber vapour 4, reflux
liquid 5. The pressure follows from saturation of the rich solution at
T[1], x[1], Q[1] = 0; states 4 and 5 are the saturated vapour and liquid in
equilibrium at that pressure with T[4] = T[1] and T[5] = T[3]; x[3] follows
from T[3] = 60 °C at Q[3] = 1 and x[2] from the ammonia balance over the
desorber. Overall mass and ammonia balances on the reflux cooler give the
reflux fraction `ref = m_dot[5]/m_dot[3]`; the energy balances give q_ref,
the desorber flow fraction f = m_dot[1]/m_dot[3], q_des and the pole
enthalpy h_pole (Eq. 4.39). A post-processing block adds s[i] for the
diagrams (no effect on the results).

**`nh3h2o_reflux_cooler_rectifier_plates.eescode`** (native, **blocked**):
the same component with m − 2 equilibrium plates between states 1 and m,
`DUPLICATE i=2,m-1`, one overall and two ammonia/energy balances per plate,
each state saturated at the desorber pressure. CoolSolve does not resolve an
array index that depends on a main-program variable (`V[m-1]` with
`m = 3` set by an equation) — register **CS-GAP-INDEX-VAR** — so this file
does not solve.

**`nh3h2o_reflux_cooler_rectifier_plates_coolsolve.eescode`** (runnable
variant, verified): the same equations with m fixed to 3 (one plate) and the
indices written literally (`[2]`, `[3]`, `DUPLICATE i=2,2`); every change
logged in the conversion log. The original example varies m from 2 to 5 by
editing the variable; with the variant the other plate counts are obtained
the same way, by editing the two literals.

## How to run

```
coolsolve nh3h2o_reflux_cooler.eescode                              # 9 iterations
coolsolve nh3h2o_reflux_cooler_rectifier_plates_coolsolve.eescode   # 5 iterations
```

Both converge from `.initials` guesses taken from the EES stored solution
(x[3] = 0.999: the default guess 1.0 makes the `Temperature(P, x, Q=1)`
flash degenerate; plate-2 guesses for the coupled rectifier block).

## Results

Reflux cooler (main file; EES stored solution vs CoolSolve):

| Quantity | EES (stored) | CoolSolve |
|---|---:|---:|
| P[1] (sat. rich solution at 100 °C, x = 0.5) | 2 295 128 Pa | 2 359 489 Pa |
| x[3] (purified vapour at 60 °C) | 0.999302 | 0.999414 |
| x[4] (desorber vapour at 100 °C) | 0.978841 | 0.978783 |
| x[5] (reflux liquid at 60 °C) | 0.873305 | 0.910903 |
| x[2] (poor solution) | 0.428671 | 0.428655 |
| T[2] (poor solution) | 113.975 °C | 113.697 °C |
| ref = m_dot[5]/m_dot[3] | 0.193883 | 0.303941 |
| f = m_dot[1]/m_dot[3] | 8 | 8 |
| q_ref | 396 395 J/kg | 526 802 J/kg |
| q_des | 1 949 280 J/kg | 2 059 310 J/kg |
| h_pole | 1 707 110 J/kg | 2 176 989 J/kg |

Rectifier, m = 3 (variant; EES stored solution vs CoolSolve):

| Quantity | EES (stored) | CoolSolve |
|---|---:|---:|
| P (sat. rich solution at 130 °C, x = 0.2) | 1 063 787 Pa | 1 114 879 Pa |
| x_v[1] (desorber vapour) | 0.781105 | 0.786814 |
| T_v[2], x_v[2] (plate) | 118.205 °C / 0.858964 | 118.434 °C / 0.862003 |
| x_l[2] (plate liquid) | 0.248258 | 0.248476 |
| T_v[3] (rectified vapour at x = 0.994) | 60.342 °C | 61.084 °C |
| V[1] / L[2] / V[2] / L[3] | 1.39954 / 0.39954 / 1.42053 / 0.42053 | 1.38486 / 0.38486 / 1.40643 / 0.40643 |
| q_rec | 986 735 J/kg | 958 124 J/kg |
| h_pole | 2 376 579 J/kg | 2 685 266 J/kg |
| xl_out / hl_out | 0.0865714 / 620 764 J/kg | 0.0865714 / 639 362 J/kg |
| q_des | 3 317 433 J/kg | 3 265 015 J/kg |

![Reflux cooler states on the T-x plane (left) and rectifier plate profile for m = 3 (right), CoolSolve results](figures/nh3h2o_reflux_cooler_states.png)

## Verification

The CoolSolve solutions of the main file and of the rectifier variant were
compared with the EES stored solutions of the binary `Ex4_10.EES` and
`Ex4_11.EES` inside the `ex4_10.eez` / `ex4_11.eez` zips
(`compare_solution.py --ees-units`; 35 and 44 common variables). All
differences are property-backend driven, quantified with direct NH3H2O calls
at identical inputs:

| Property call (identical inputs, at the EES pressure) | EES | CoolSolve | rel. diff |
|---|---:|---:|---:|
| P(T = 100 °C, x = 0.5, Q = 0), fixes P[1] | 2 295 128 Pa | 2 359 489 Pa | 2.80e-02 |
| MassFraction(T = 100 °C, P = 2 295 128 Pa, Q = 1), state 4 | 0.978841 | 0.977869 | 9.93e-04 |
| MassFraction(T = 60 °C, P = 2 295 128 Pa, Q = 0), state 5 | 0.873305 | 0.887005 | 1.57e-02 |
| MassFraction(T = 100 °C, P = 2 295 128 Pa, Q = 0), state 1 | 0.5 (given) | 0.492327 | 1.53e-02 |
| Δh = h[4] − h[5] at the EES pressure | 1 265 398 J/kg | 1 290 272 J/kg | 1.97e-02 |

EES uses its own NH3H2O formulation (Ibrahim & Klein), CoolSolve the CoolProp
(IAPWS G4-01) model; the saturated-liquid composition at identical inputs
differs by 1.5–1.6 % here (up to ~4 % over the range, as in `CSL-0372`/`CSL-0374`),
and the saturation pressure by 2.8–4.6 %. The reflux fraction ref is a ratio
of composition differences across state 5, so the 1.6 % composition gap
amplifies to 8.4 % on m_dot[4] and 36 % on ref/m_dot[5], and q_ref (a small
difference of large enthalpy streams weighted by ref) differs by
**2.48e-01** (printed maximum, kept). Temperatures (≤ 1.9e-03), the plate
compositions (≤ 3.5e-03), xl_out (1.65e-11) and f agree well.

Excluded from the comparison, as printed:

- `h[1..5]` and the absolute enthalpies of the rectifier file — NH3H2O
  enthalpies carry a different reference state in EES and CoolProp (+167 to
  +344 kJ/kg at these states, measured with probes at the stored states);
  enthalpy *differences* are checked through q_ref, q_des, q_rec and Δh above.
- `q_des`, `h_pole`, `hl_out` (both files) — the EES records store them in
  **J/g** (= kJ/kg), a unit `compare_solution.py --ees-units` does not scale
  (register **CS-BUG-COMPARE-JGK**); converted by hand: q_des 5.64e-02 and
  h_pole 2.75e-01 (main file), q_des 1.58e-02, hl_out 3.00e-02, h_pole
  1.30e-01 (variant).
- main file, `T[7]`, `T[11]`, `T[12]`, `P[7]`… and variant, `m`, `V[3]`,
  `V[4]`, `L[4]`, `L[5]`, `*_v[4]`, `*_v[5]`, `*_l[4]`, `*_l[5]` — stale
  stored records of sibling runs of the same example (the book numbering and
  the m = 4/5 plate counts), not variables of these files.

The native rectifier file is blocked by **CS-GAP-INDEX-VAR** (not verified);
the numbers above concern the `_coolsolve` variant, which reproduces the same
equations for m = 3.

## Niche

The rectifier/purification sections of the library models `CSL-0249`
(single-effect NH3-H2O chiller) and `CSL-0363` (single-stage NH3H2O cycle,
Herold ex. 9.2) are inside full cycles — the rectifier is closed by an
imposed reflux state and no plate detail exists. This model is the
**component analysis** of the same section (reflux cooler alone, then
plate-by-plate with the pole-enthalpy construction of Eqs. 4.39/4.54), with
the plate count as a modelling parameter, so it can be reused for any
desorber top; the nearest other NH3H2O component models (`CSL-0360`–`CSL-0364`,
`CSL-0366`) treat precooled/recirculated desorbers, not the purification
section.

## Source and attribution

Examples 4-10 and 4-11 of K. E. Herold, R. Radermacher and S. A. Klein,
*Absorption Chillers and Heat Pumps*, CRC Press, 2nd edition, 2015. EES files
`ex4_10.ees`, `ex4_11.ees` by S. A. Klein / F-Chart Software, distributed in
the EES-Community/ees-examples repository (`Case_Study/`, MIT;
https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex4_10.ees).
Credit: (c) F-Chart Software / S. A. Klein, MIT via EES-Community/ees-examples.

## Conversion log

- **2026-11-22 — import**: `ees_extract.py` on the binaries inside the
  `.eez` zips (EES X11.926; 53 and 98 variable records, no tables; stale
  records of sibling runs flagged above). Unit system
  `SI MASS DEG KPA C KJ` converted by hand: the equations are homogeneous
  (pressures, enthalpies and duties come only from property calls; the only
  numeric inputs are °C, kg/s and mass fractions), so no numeric value
  changed — CoolSolve property calls already return Pa and J/kg, and the
  unit annotations were updated (the original kPa/kJ noted in the header).
  Dropped: the `$UnitSystem` and `$TabStops` directives and the "Press F2 to
  solve" comment lines. Comments kept in English; the alternative input
  `{x[3]=0.999}` of the original is kept as a comment. Diagram windows: the
  examples have none in the equations window (nothing dropped beyond the
  directives above). The main file got the diagram-ready `s[i]` block.
- **2026-11-22 — rectifier variant**: the native `rectifier_plates` file
  fails in CoolSolve with *"There are 45 equations and 51 unknowns"* —
  `V[m-1]`, `x_v[m-1]`, `h_v[m-1]` (and the `*_v[m]`/`*_l[m]` states) are not
  matched because `m` is a main-program variable set by the equation
  `m = 3` (register CS-GAP-INDEX-VAR; the file itself is the additional EES
  evidence the register cites for this construct). The runnable variant
  `..._coolsolve.eescode` changes only that: `m = 3` fixed and written as
  the literal index `[3]`, `m-1` → `[2]`, `DUPLICATE i=2,m-1` →
  `DUPLICATE i=2,2` (with a comment), variable names unchanged, CoolSolve
  runs it in 5 iterations. The other plate counts (m = 2, 4, 5) are obtained
  by editing the two literals, as the original comment instructs for `m`.
- **Guesses**: `.initials` hold a few EES stored values (see How to run);
  without them the main file fails on the pure-ammonia default guess
  (x[3] = 1.0) and the variant on the coupled plate block (trial T = 1 °C
  leaves the two-phase region). Q is always a literal (0 or 1) in every
  property call, so CS-BUG-PROP-QLIMIT does not apply.
- **Level**: equations 40 → 0 (< 50); largest block 2 → 0 (≤ 5); arrays and
  DUPLICATE → 1; no multi-zone/discretised structure → 0; no semi-empirical
  or off-design physics → 0; needs curated guesses → 1; score 2 → **level 2**
  (as guessed in the inventory row).

## Limitations and CoolSolve gaps

- `nh3h2o_reflux_cooler_rectifier_plates.eescode`: blocked by
  **CS-GAP-INDEX-VAR** (native EES kept as extracted; runnable variant
  beside it, `missing_features` in model.json).
- Physics: the NH3H2O formulation (IAPWS G4-01 vs EES Ibrahim & Klein, see
  Verification) and the imposed equilibrium closures (T[4] = T[1],
  T[5] = T[3], T_l[i] = T_v[i], as in the original examples).

## Related models

- `CSL-0249` nh3h2o_absorption_chiller: single-effect NH3-H2O chiller cycle
  with rectifier — the same purification section inside a full cycle.
- `CSL-0363` nh3h2o_absorption_rectifier: single-stage NH3H2O cycle with
  rectifier (Herold ex. 9.2) — same section, cycle closure (back-link).
