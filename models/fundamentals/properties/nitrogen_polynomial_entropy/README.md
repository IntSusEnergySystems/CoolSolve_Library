# Entropy change of nitrogen from a polynomial specific heat

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0399`

The entropy change of low-pressure nitrogen between 30 °C and 150 °C, computed
by analytical integration of a four-coefficient cp(T) polynomial and checked
against the difference returned by the built-in entropy function (ideal-gas
N2). A constant-cv estimate at the average temperature completes the example:
it lands within 0.1 % of the polynomial result, showing why a constant
specific heat is often good enough over a moderate temperature interval.

| | |
|---|---|
| **Category** | Fundamentals › Properties |
| **Fluids** | N2 (ideal gas) |
| **Size** | 13 equations, all explicit (largest block: 1) |
| **Source** | Klein & Nellis, *THERMODYNAMICS*, Cambridge University Press, 2011 — example 6.3-2 (F-Chart Software EES example) |
| **Authors** | S. A. Klein, G. F. Nellis |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified against the EES stored solution (see *Verification*) |

## Problem statement

Example 6.3-2 of Klein & Nellis (2011): the specific heat of nitrogen at low
pressure is approximated by the polynomial

$$c_p = a + b\,(T/T_{ref})^{1.5} + c\,(T/T_{ref})^{2} + d\,(T/T_{ref})^{3}$$

with a = 1394.3, b = −18302, c = 38292, d = −29286 J/kg-K and T_ref = 100 K.
Determine the entropy change between 30 °C and 150 °C by analytical
integration of (c_p − R)/T, and compare it with the value returned by the EES
entropy function evaluated at a large specific volume (v = 999 m³/kg, far in
the ideal-gas region), as well as with the estimate c_v(T_avg)·ln(T_2/T_1).

## Model

All equations are explicit (no iteration):

- `DELTAs` — analytical integral of the polynomial, corrected for the gas
  constant `R = R#/MolarMass(N2)`;
- `DELTAs_EES` — the same difference from the built-in `Entropy(N2, T, v=999)`;
- `T_avg`, `c_v_avg`, `DELTAs_app` — constant-cv estimate at the average
  temperature.

The original file works in kelvin; the library stores temperatures in °C
(T_1 = 30 °C, T_2 = 150 °C, T_ref = −173.15 °C for the 100 K of the original)
and every logarithm and power of the polynomial uses the absolute temperature
`(T + 273.15)`.

## How to run

```bash
coolsolve ./nitrogen_polynomial_entropy.eescode
```

No guesses needed (fully explicit, solves in 0 iterations).

## Results

| Variable | EES (stored) | CoolSolve |
|---|---:|---:|
| `DELTAs` [J/kg-K] | 248.6245 | 248.6233 |
| `DELTAs_EES` [J/kg-K] | 248.4862 | 248.5218 |
| `DELTAs_app` [J/kg-K] | 248.4335 | 248.4323 |
| `c_v_avg` [J/kg-K] | 744.9303 | 744.9268 |
| `R` [J/kg-K] | 296.7987 | 296.8022 |

As in the original, the constant-cv estimate (248.43 J/kg-K) sits slightly
below both the polynomial integral (248.62) and the property function
(248.52 for CoolSolve, 248.49 for EES): the three values agree within 0.08 %.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): plot made in CoolSolve,
     e.g. a parametric sweep of DELTAs, DELTAs_EES and DELTAs_app vs T_2  + one-line caption -->

## Verification

Compared with the EES solution stored in the `.eez` companion of the source
file (`compare_solution.py --ees-units`, the tool converted T_1, T_2, T_ref
and T_avg from K to °C): **13 common variables, 0 differ (rtol=0.001); only
in EES: 1; only in CoolSolve: 1**. The stray EES record `T` is a leftover of
`ConvertTemp` (not a variable of the equations); CoolSolve additionally lists
the built-in constant `R#`. The tool prints no difference table when all
variables agree; the largest relative difference, recomputed by hand, is
**1.4318e-4** on `DELTAs_EES` (248.5218 against 248.4862 J/kg-K) — the
ideal-gas N2 entropy of CoolProp against that of EES, within the ≤ 0.1 %
property tolerance of the import procedure. The polynomial result `DELTAs`
itself agrees within 4.7e-6. `R` differs by 1.2e-5: EES applies
R = 8.314 kJ/kmol-K exactly, CoolSolve uses 8314.462618.

## Source and attribution

Example 6.3-2 of **S. A. Klein and G. F. Nellis**, *THERMODYNAMICS*,
Cambridge University Press, 2011; EES example © F-Chart Software, MIT, via
the [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
collection (`Case_Study/example_6.3-2.ees`; the binary `.eez` companion with
the stored solution is `ees-examples-raw/Case_Study/example_6.3-2.eez`).
Original download page named in the file header:
<https://fchartsoftware.com/ees/examples/examples_thermodynamics_2011/chapter%206/example%206.3-2.eez>.

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py`, CoolSolve repository): the
  inner `.EES` file was extracted from the `.eez` zip (binary, EES 11.912)
  before extraction; unit system of the original SI-K-Pa-J (RAD trigonometry,
  no trigonometry in the model). Temperatures converted by hand from K to °C:
  T_1 = 30 °C and T_2 = 150 °C (the original reached them with
  `ConvertTemp(C,K,30[C])` / `150[C]`, removed), T_ref stored as −173.15 °C
  (100 K in the original); the polynomial uses the absolute temperature, so
  every logarithm and power carries `T + 273.15`. The entropy equation of the
  original was continued over two lines with `&`; the lines were joined into
  one (equation unchanged; gap `CS-GAP-LINE-CONTINUATION`, model not blocked).
  `R = R#/MolarMass(N2)` kept, it matches the stored gas constant. Comments
  already in English; standard header added. Verified (see above).
- **Level**: score 0 (13 equations < 50 → 0; largest block 1 ≤ 5 → 0; no
  functions/arrays, no multi-zone structure, no calibration, no curated
  guesses) → level 1.
- **2027-01-02 — dashboard** `dashboards/main.html`: plots the nitrogen polynomial c_p(T) and c_v(T) = c_p(T) − R with the [T_1, T_2] integration range shaded, the c_v(T)/T integrand area equal to Δs, and a comparison against CoolSolve's N2 entropy function and the constant-c_v approximation. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- None blocking. CoolSolve emits a heuristic warning on `v=999`
  (*"unusually large"*), which is exactly the intent of the original: place
  the ideal-gas state far from the two-phase region.
- The polynomial represents cp at low pressure; it is not valid near the
  critical region or at high density.

## Related models

- `CSL-0237` *air_isentropic_compression_cp*: same idea of comparing a
  constant/polynomial property approximation with the built-in property
  functions, on the isentropic compression of air.
