# Near-critical hydrogen heating in a tube (Barron & Nellis example 6-9)

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0459`

Hydrogen at 1520 kPa enters a tube at 30 K and leaves at 50 K, the tube wall
being held at 90 K. The model sizes the tube: it computes the film
properties, a Dittus-Boelter Nusselt number corrected for near-critical
effects through the wall-to-bulk kinematic-viscosity ratio, the heat-transfer
coefficient, and the tube length required by the rate equation
`h_c*A_w/(m_dot*c_b) = Ln((T_in-T_w)/(T_out-T_w))`. Result: about 1.02 m of
18.9 mm tube for 3.15 g/s.

| | |
|---|---|
| **Category** | Heat transfer › Internal convection |
| **Fluids** | Hydrogen |
| **Size** | 25 equations, all explicit (largest block: 1) |
| **Source** | *Cryogenic Heat Transfer*, 2nd ed. (Barron & Nellis, CRC Press, 2016), example 6-9 — EES file `example_6-9.ees` of the MIT-licensed [ees-examples](https://github.com/EES-Community/ees-examples) repository |
| **Authors** | R.F. Barron, G.F. Nellis, S.A. Klein (F-Chart Software, EES file) |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified (see *Verification*) |

## Problem statement

Hydrogen enters a tube at T_in = 30 K and P_in = 1520 kPa and leaves the tube
at T_out = 50 K with little loss of pressure. The mass flow rate is
3.15 g/s. The tube inner diameter is D = 18.9 mm and the tube-wall
temperature is T_w = 90 K. Determine the required length of the tube.

## Model

- Bulk and film temperatures: `T_b = (T_in+T_out)/2`, `T_f = (T_b+T_w)/2`;
  film properties (density, viscosity, conductivity, Prandtl) at `T_f`, `P_in`.
- Base Nusselt number (Dittus-Boelter form as written in the file):
  `Nusselt_0 = 0.0208*Re_f^0.8*Pr_f^0.4`.
- Near-critical region correction: `NC = 1 + 0.01457*(nu_w/nu_b)` with the
  kinematic viscosities at the wall and bulk temperatures
  (`KinematicViscosity`); `Nusselt_f = Nusselt_0*NC`.
- Heat-transfer coefficient `h_c = Nusselt_f*k_f/D`; specific heat `c_b`
  at the bulk temperature.
- Rate equation and area: `h_c*A_w/(m_dot*c_b) = Ln((T_in-T_w)/(T_out-T_w))`,
  `A_w = pi*D*L` (L = required length).

The correlation is the one written in the source file (no `PipeFlow` call).
In CoolSolve temperatures are in °C: `T_in = -243.15`, `T_out = -223.15`,
`T_w = -183.15`; the property calls take these values and the rate equation
uses temperature differences, unchanged by the K → °C conversion
((30−90)/(50−90) = 1.5 in both systems).

| Inputs | Value | Outputs (CoolSolve) | Value |
|---|---|---|---|
| `T_in` | −243.15 °C (30 K) | `Re_f` | 67 639 |
| `T_out` | −223.15 °C (50 K) | `Nusselt_f` | 141.46 |
| `T_w` | −183.15 °C (90 K) | `NC` | 1.0738 |
| `P_in` | 1 520 000 Pa | `h_c` | 397.86 W/m²-K |
| `m_dot` | 0.00315 kg/s | `c_b` | 18 920 J/kg-K |
| `D` | 0.0189 m | `L` | 1.0229 m |

## How to run

```bash
coolsolve ./hydrogen_tube_near_critical.eescode
```

The file solves from a zero start (4 iterations).

## Results

Required tube length `L = 1.0229 m` (EES stored: 1.0183 m), heat-transfer
coefficient `h_c = 397.86 W/m²-K` (EES: 399.66 W/m²-K). The 0.45 % difference
on `L` and `h_c` comes from the hydrogen properties near the critical point
(see *Verification*).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric plot, e.g.
     tube length L vs wall temperature T_w, figures/hydrogen_tube_near_critical_sweep.png -->

## Verification

The reference is the solution stored in the binary `Example 6-9.EES` member of
the `example_6-9.eez` companion (inventory `ees-examples-raw`, candidate
EEX-242), extracted with `tools/ees_extract.py` (EES 11.927, unit system
SI K Pa J mass, 28 variables, no tables). The stored `T`, `P`, `cP`, `k`
records do not belong to the equations of the file (older version) and are
reported as *only in EES* by the comparison.

Plain comparison (temperatures differ by design, EES stores K and CoolSolve
uses °C):

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| A_w | 0.0604623 | 0.0607367 | 4.52e-03 | **DIFF** |
| h_c | 399.662 | 397.857 | 4.52e-03 | **DIFF** |
| k_f | 0.053568 | 0.0531577 | 7.66e-03 | **DIFF** |
| L | 1.01829 | 1.02291 | 4.52e-03 | **DIFF** |
| Nusselt_0 | 131.328 | 131.738 | 3.12e-03 | **DIFF** |
| Nusselt_f | 141.01 | 141.456 | 3.16e-03 | **DIFF** |
| Pr_f | 0.692512 | 0.697797 | 7.57e-03 | **DIFF** |

24 common variables, 12 differ (rtol=0.001); only in EES: 4; only in
CoolSolve: 2 (`F$`, `pi`). The 5 temperature differences (up to 1.49e+00) are
the K → °C conversion, checked with `--ees-units`:

```
python3 tools/compare_solution.py hydrogen_tube_near_critical.sol reference/ees_variables.csv --ees-units
Converted EES reference values: T (K->C), P (kPa x1000), cP (kJ x1000), T_in (K->C), T_out (K->C),
T_w (K->C), T_b (K->C), T_f (K->C)
24 common variables, 7 differ (rtol=0.001); only in EES: 4; only in CoolSolve: 2
```

With `--ees-units` all temperatures agree exactly; the remaining 7 differences
are the hydrogen properties near the critical point: `k_f` differs by 7.66e-03
and `Pr_f` by 7.57e-03 (EES vs CoolProp hydrogen transport properties at
65 K, 1520 kPa — near the critical pressure 1.3 MPa), which propagates to
`Nusselt_0/…_f` (≈ 3.2e-03) and to `h_c`, `A_w`, `L` (4.52e-03). Within the
"near the critical point: up to a few %" tolerance of the import guide.
`max_rel_diff` in `model.json` is taken on the tube length and heat-transfer
coefficient: 4.52e-03. The rate equation closes in both tools
(`h_c*A_w/(m_dot*c_b)` = ln 1.5 = 0.4054651).

## Source and attribution

Example 6-9 of **R.F. Barron and G.F. Nellis**, *Cryogenic Heat Transfer*,
2nd edition, CRC Press, 2016; the EES file ships in the book's example set
(download page fchartsoftware.com, `examples_cryogenic_heat_transfer_2016`,
`chapter 6/example 6-9.eez`) and its plain-text mirror is published under MIT
by the EES-Community/ees-examples repository (commit `5c703d0`). The binary
`.eez` companion in `ees-examples-raw.zip` (inventory candidate `EEX-242`)
provided the stored solution used as verification reference. The header
comment of the file mislabels the example as 6-7 (the statement is 6-9; the
`.eez` name and the book agree on 6-9).

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py` on the `Example 6-9.EES`
  member of `example_6-9.eez`): unit system `SI MASS DEG PA K J` converted by
  hand to SI-°C-Pa-J. The three kelvin inputs are written
  `ConvertTemp(K, C, 30)`, `ConvertTemp(K, C, 50)`, `ConvertTemp(K, C, 90)`
  (original values kept in the comments); every property call receives the
  converted temperature. The length equation keeps the temperature
  *differences* `(T_in-T_w)/(T_out-T_w)`, unchanged by the conversion
  (−60/−40 K = −60/−40 °C = 1.5). `P_in = 1520*Convert(kPa, Pa)` and
  `D = 18.9*Convert(mm, m)` kept as in the original. No equation or
  correlation coefficient changed; no absolute-temperature relation exists in
  the file.
- The file solves from a zero start in 4 iterations, so no `.initials` file
  is kept. The `$TabStops`/`$UnitSystem` directives and the EES GUI tags
  (`{$ID$…}`, `{$PX$…}`, `{$ST$ON}`) removed by the extractor; comments kept
  as in the original (English already), tabs replaced by spaces.
- **Level**: 25 equations (< 50) → 0; largest block 1 (≤ 5) → 0; no
  functions/arrays → 0; no multi-zone → 0; semi-empirical correlation
  (near-critical correction) → 1; no curated guesses → 0. Score 1 → level 1,
  moved +1 to level 2: specialised near-critical cryogenic topic (graduate
  textbook chapter), matching the inventory triage.

## Limitations and CoolSolve gaps

None. The model uses only built-in property calls on the real fluid
`Hydrogen` and the correlation of the source file. Physical limitation: the
result inherits the accuracy of the hydrogen property backend near the
critical point (EES vs CoolProp differ by up to 0.77 % on `k_f` here).

## Related models

None (`related` stays empty). The closest library model, `CSL-0104`
*supercritical_internal_nu*, discretises a vertical tube with property
variation along the length and other correlations; this model is the lumped,
correlation-based sizing exercise of the book.
