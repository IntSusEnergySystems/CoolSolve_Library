# Mixing of two LiBr-water solution streams (Herold et al., Example 4.1 water/LiBr)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0406`

Adiabatic mixing of two LiBr-water solution streams at the same temperature
(50 °C): 1.5 kg/s at LiBr mass fraction 0.5 and 7.5 kg/s at 0.6. The mass and
LiBr balances give the mixed flow (9 kg/s) and composition (x = 0.5833); the
energy balance and the LiBrSSC enthalpy function give the mixed temperature
`T[3]`, above 50 °C because of the heat of mixing. The smallest water/LiBr
property exercise of Herold et al., the solution-side counterpart of
`CSL-0402`.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | LiBrH2O (water/lithium bromide solution, via the EES LiBrSSC library) |
| **Size** | 12 equations, all explicit (largest block: 1) |
| **Source** | EES example `ex4_1_h2olibr.ees` (F-Chart Software) — textbook Example 4.1 (water/LiBr version) of Herold et al. (2015) |
| **Authors** | S. A. Klein (F-Chart Software); book example by K. E. Herold, R. Radermacher and S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — native file blocked by `CS-GAP-LIBR-PK`; runnable variant verified (see [Verification](#verification)) |

## Problem statement

Example 4.1 (water/lithium bromide version) of Herold, Radermacher and Klein,
*Absorption Chillers and Heat Pumps* (CRC Press, 2015): "Mixing of two
streams at different concentration and same temperature". Both inlet streams
are at 50 °C; stream 1 is 1.5 kg/s of solution at LiBr mass fraction 0.5,
stream 2 is 7.5 kg/s at 0.6. Determine the mixed flow, composition and
temperature. The original notes that the enthalpy of a mixture would in
general depend on pressure as well; for water/LiBr that dependence is small
and ignored by the property models of the book — no pressure appears in the
model.

## Model

Overall mass balance `m_dot[3] = m_dot[1] + m_dot[2]`; LiBr balance
`m_dot[3]*x[3] = m_dot[1]*x[1] + m_dot[2]*x[2]`; inlet enthalpies
`h[1..2] = h_LiBrSSC(T, x)`; steady-state energy balance
`m_dot[3]*h[3] = h[1]*m_dot[1] + h[2]*m_dot[2]`; and the property relation
`h[3] = h_LiBrSSC(T[3], x[3])` that inverts the mixed enthalpy into the mixed
temperature `T[3]`. All equations explicit; no iterations beyond the property
calls.

## How to run

```bash
coolsolve ./libr_stream_mixing.eescode            # native file: blocked, fails
coolsolve ./libr_stream_mixing_coolsolve.eescode  # runnable variant
```

The native file fails on the first `h_LiBrSSC` call with *Unknown or
unsupported function: h_LiBrSSC with 2 arguments* (`CS-GAP-LIBR-PK`). The
runnable variant `libr_stream_mixing_coolsolve.eescode` (its `.sol` baseline
is tested as `CSL-0406:coolsolve`) replaces each of the three calls by
`H_LIBR('SI', T, x*100)*1000`; every other equation is unchanged and the
syntax is valid EES. No `.initials` needed (all blocks explicit).

## Results (variant, CoolSolve 0.5.0; EES stored solution in parentheses)

| Quantity | CoolSolve | EES |
|---|---:|---:|
| `m_dot[3]` mixed flow [kg/s] | 9 | 9 |
| `x[3]` mixed mass fraction [kg/kg] | 0.583333 | 0.583333 |
| `T[3]` mixed temperature [°C] | 51.405 | 51.395 |
| `h[1]` (stream 1) [J/kg] | 103 918 | 107 299 |
| `h[2]` (stream 2) [J/kg] | 134 993 | 137 271 |
| `h[3]` (mixture) [J/kg] | 129 814 | 132 276 |

The mixing raises the temperature by 1.405 K in CoolSolve against 1.395 K in
EES (the exothermic heat of mixing of LiBr and water; both inlet streams at
the same temperature, so the rise is small). The energy balance closes
exactly in CoolSolve (`(1.5*h[1] + 7.5*h[2])/9 = h[3]`, hand-checked on the
`.sol` values). The absolute enthalpies differ by the property formulation
(LiBrSSC, Yuan & Herold 2005, in EES against ASHRAE/McNeely in the variant):
they are shown for completeness; `T[3]`, `x[3]` and `m_dot[3]` are the
compared results.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a
     parametric plot of T[3] against the inlet mass fraction difference,
     figures/libr_stream_mixing_t3.png -->

## Verification

The runnable variant was solved in CoolSolve and compared with the solution
stored in the original binary EES file (`Ex4_1_H2OLiBr.EES` inside
`ex4_1_h2olibr.eez`, EES 11.925) with `tools/compare_solution.py
libr_stream_mixing_coolsolve.sol reference/ees_variables.csv --ees-units`.
Its printed table:

```
Converted EES reference values: h[1] (kJ x1000), h[2] (kJ x1000), h[3] (kJ x1000)

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| h[1] | 107299 | 103918 | 3.15e-02 | **DIFF** |
| h[2] | 137271 | 134993 | 1.66e-02 | **DIFF** |
| h[3] | 132276 | 129814 | 1.86e-02 | **DIFF** |

12 common variables, 3 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 0
```

Judgement: the compared physics results agree — `T[3]` within 1.95e-04
(51.4053 against 51.3953 °C), `x[3]` and `m_dot[3]` exactly. The three `h`
lines are **excluded from the comparison**: they are absolute solution
enthalpies whose reference state and formulation differ between the LiBrSSC
library of the original and the ASHRAE/McNeely correlation the variant uses
(the card's instruction: absolute enthalpies may differ by the property
formulation; compare the mixed temperature and the mass fraction). The
printed relative differences of the h lines (3.15e-02, 1.66e-02, 1.86e-02)
match that formulation difference. The EES stored solution carries no stale
or missing-record warning; `x[3] = 0.5833333333` and `m_dot[3] = 9` follow
explicitly from the balances. No independent reference beyond the EES stored
solution.

## Source and attribution

EES example `ex4_1_h2olibr.ees` distributed by F-Chart Software with
*Absorption Chillers and Heat Pumps* (K. E. Herold, R. Radermacher,
S. A. Klein, CRC Press, 2nd ed., 2015), Example 4.1 water/lithium bromide
version; the text copy carries the download link of the original `.eez`.
Distributed by the EES-Community/ees-examples repository:
<https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex4_1_h2olibr.ees>
(inventory candidate `EEX-092`). Credit: (c) F-Chart Software / S. A. Klein,
MIT via EES-Community/ees-examples.

## Conversion log

- **2026-11-25 — import**: the binary `Ex4_1_H2OLiBr.EES` extracted from the
  companion zip `ex4_1_h2olibr.eez`, then `tools/ees_extract.py`: EES 11.925,
  unit system `SI MASS DEG KPA C KJ`, 12 variable records with stored
  solution, no lookup or parametric tables; `$ID$`, `$PX$`, `$ST$`,
  `$TabStops` tags/directives removed. The report lists one function called
  but not defined (`h_LiBrSSC`, printed lower-case by the report): the EES
  LiBrSSC library, absent from CoolSolve.
- **Unit conversion (kPa → Pa, kJ → J)**: no numeric pressure or energy
  constant appears in the equations of the original — only temperatures in
  °C (unchanged), mass fractions and kg/s flows (unchanged) — and the
  balances are homogeneous, so no equation changed value. The enthalpy
  results are read in J/kg (`h_LiBrSSC` returns kJ/kg in the original);
  temperatures stay in °C. There is no pressure in the model.
- **Native file blocked** (`CS-GAP-LIBR-PK`, registered): the three
  `h_LiBrSSC(T, x)` calls fail with *Unknown or unsupported function* — the
  LiBrSSC library (Yuan & Herold 2005) is not implemented in CoolSolve and
  is not planned in the near term (CoolProp's `INCOMP::LiBr` has no enthalpy
  of mixing, so it cannot substitute). The native file solves unmodified up
  to the property calls: 12 equations, 12 variables, `System square: Yes`.
- **Variant `libr_stream_mixing_coolsolve`** (one gap-forced change, applied
  to each of the three calls): `h_LiBrSSC(T,x)` → `H_LIBR('SI', T, x*100)*1000`
  (the EES built-in ASHRAE routine takes the mass percent and returns kJ/kg;
  ×1000 gives the library's J/kg). Variable names unchanged; every other
  equation unchanged; valid EES (no CoolSolve-only construct). Consequence:
  the solution enthalpies and `T[3]` follow the ASHRAE/McNeely correlation
  instead of LiBrSSC (see Verification).
- Comments kept as in the original (already English); quantities annotated
  in SI units (mass fractions `[kg/kg]`); no `[-]` units; state indexes
  `[1]`, `[2]`, `[3]` are the literal stream numbers of the original.
- Property input pair used: (T, x) enthalpy calls of a solution library — no
  (T, H) rewrite (decision D11) needed.
- **Level**: score of taxonomy.md §3 — equations 12 (< 50) 0; largest block 1
  (≤ 5) 0; functions/arrays: arrays present 1; multi-zone/discretised: no 0;
  semi-empirical/off-design/dynamics: no 0; curated guesses: no 0 → total 1
  → level 1 (as the level guess of the inventory).

## Limitations and CoolSolve gaps

- `CS-GAP-LIBR-PK` (registered): the EES LiBrSSC library (`h_LiBrSSC` here)
  is not implemented in CoolSolve; blocks the native file. The runnable
  variant substitutes the ASHRAE routines, whose enthalpy formulation
  differs (1.7–3.2 % on the absolute enthalpies here).
- The verification relies on the EES stored solution only.
- The model ignores the pressure dependence of the enthalpy, as in the
  original (no pressure variable).

## Related models

- `CSL-0402` (*nh3h2o_stream_mixing*): the ammonia/water version of the same
  Herold Example 4.1 — a different fluid (NH3H2O) and pure-stream limit
  case; `related` stays empty per the task card, mentioned here for context.
- `CSL-0371` (*libr_heat_transformer*), `CSL-0368`
  (*libr_double_effect_parallel_flow*), `CSL-0373`
  (*libr_nh3_combined_triple_effect*): LiBr cycles blocked by the same
  `CS-GAP-LIBR-PK`, with `_coolsolve` variants on the same `H_LIBR`
  substitution pattern.
