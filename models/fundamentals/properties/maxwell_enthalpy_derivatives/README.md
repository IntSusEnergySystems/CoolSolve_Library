# Maxwell relations on steam: enthalpy derivatives by finite differences

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0429`

A numerical check of the Maxwell relations with a complete equation of state:
with h = h(s, P), the partial derivatives of the enthalpy give the state
properties, (∂h/∂s)_P = T and (∂h/∂P)_s = v. Both derivatives are estimated
by central finite differences of the built-in `Enthalpy` function on steam
(1 MPa, s = 8000 J/kg-K, superheated at ~588 °C) and compared with the
temperature and specific volume returned directly by the `Temperature` and
`Volume` property functions.

| | |
|---|---|
| **Category** | Fundamentals › Properties |
| **Fluids** | Water (the file keeps the fluid name `'Steam'`, an alias of Water) |
| **Size** | 14 equations, all explicit (largest block: 1) |
| **Source** | F-Chart EES examples — S. A. Klein & G. F. Nellis, *Thermodynamics*, Cambridge University Press, 2011, Example 10.2-1 |
| **Authors** | S. A. Klein and G. F. Nellis (University of Wisconsin-Madison) |
| **License** | MIT (EES-Community/ees-examples, © F-Chart Software) |
| **CoolSolve** | 0.5.0 — verified (see *Verification*) |

## Problem statement

Use a complete equation of state to estimate the temperature and the specific
volume of a state from the Maxwell relations, evaluated with central finite
differences of h(s, P), and compare the estimates with the values returned by
the property functions (Example 10.2-1 of Klein & Nellis, *Thermodynamics*,
2011). State point: F$ = 'Steam', s = 8000 J/kg-K, P = 1 MPa.

## Model

All equations are explicit property evaluations; there is no iteration.

- temperature from (∂h/∂s)_P: `T = (h_plus_s - h_minus_s)/(2*ds)` with
  `ds = 0.001*s` and the enthalpies evaluated at `s ± ds` at the same
  pressure; the difference of enthalpies over a difference of entropies is an
  absolute temperature (in K), stored in °C (`- 273.15` in the converted
  model);
- specific volume from (∂h/∂P)_s: `v = (h_plus_P - h_minus_P)/(2*dP)` with
  `dP = 0.001*P`; a J/kg enthalpy change over a Pa pressure change is a
  m³/kg volume, no scaling needed;
- reference values: `T_EES = Temperature(F$, s=s, P=P)` and
  `v_EES = Volume(F$, s=s, P=P)`.

The state is superheated steam: T_EES = 587.88 °C, far above the saturation
temperature of 179.9 °C at 1 MPa, so all five enthalpy evaluations are
single-phase vapour states.

## How to run

```bash
coolsolve ./maxwell_enthalpy_derivatives.eescode
```

No guesses needed (no implicit equation). Change `F$`, `s` and `P` to check
other states and fluids.

## Results (CoolSolve)

| Quantity | Finite difference | Property function | Difference |
|---|---:|---:|---:|
| h [J/kg] | — | 3 671 665 | — |
| T [°C] | 587.8796 | 587.8782 | 0.0014 K |
| v [m³/kg] | 0.395430 | 0.395429 | 9.2·10⁻⁸ m³/kg |

The central differences reproduce the property-function values to within
0.0014 K and 10⁻⁷ m³/kg (the residual error of a central difference with
steps of 0.1 % of `s` and `P`), confirming the Maxwell relations on the
equation of state.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a parametric
     sweep plot (finite-difference T vs property T around the state point),
     figures/maxwell_enthalpy_derivatives_*.png -->

## Verification

Compared with the solution stored in the `.eez` companion of the original EES
file (extracted from the zip, EES 11.913) with
`compare_solution.py maxwell_enthalpy_derivatives.sol reference/ees_variables.csv --ees-units`
(the two stored temperatures, in K, were converted to °C by `--ees-units`):

> 13 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 1

(the extra CoolSolve entry is the string variable `F$`). Maximum relative
difference 1.45·10⁻⁷ on `T`; all enthalpies agree within 3.6·10⁻⁹. CoolSolve
and EES 11.9 use the same steam property formulation, hence the close
agreement. The finite-difference estimates `T` and `v` were also checked
against the property-function values `T_EES` and `v_EES` within the same run
(see the results table).

## Niche

First library model that checks the Maxwell relations numerically through the
built-in property functions. The nearest library model, `CSL-0317`
(*pseudo_critical_properties*), is a different object: a function library
scanning the cp maximum for the pseudo-critical point of supercritical
fluids, not a Maxwell-relation check; no `related` link is declared.

## Source and attribution

Example 10.2-1 ("Using a Complete Equation of State") of S. A. Klein & G. F.
Nellis, *Thermodynamics*, Cambridge University Press, 2011, distributed as an
EES example file by F-Chart Software. Source file (EES 11.913, comments in
English): EES-Community/ees-examples collection, commit 5c703d0,
`Case_Study/example_10.2-1.ees` (inventory candidate `EEX-117`), with the
binary `.eez` companion holding the stored solution used as verification
reference. The plain-text copy lives in `/tmp/opencode/ees-examples/` (not
part of the library).

## Conversion log

- **2026-11-26 — import** (`tools/ees_extract.py` on the inner `.EES` of the
  `.eez` zip companion): unit system `SI MASS RAD PA K J` → converted by hand
  to CoolSolve's SI-°C-Pa-J:
  - `s = 8000 [J/kg-K]` and `P = 1*Convert(MPa,Pa)` unchanged (already SI);
  - the central difference `(h_plus_s-h_minus_s)/(2*ds)` is an absolute
    temperature (K in the original): stored as
    `T = ... - 273.15` [°C]; `ConvertTemp` deliberately not used;
  - `T_EES = Temperature(F$,s=s,P=P)` now returns °C directly (the original
    unit system stored it in K; verified by `--ees-units`);
  - the volume difference `(h_plus_P-h_minus_P)/(2*dP)` needs no scaling
    (J/kg / Pa = m³/kg);
  - `$TabStops` display directive and `$UnitSystem` line removed; comments
    kept (English in the original) with units added.
- **Level**: 14 equations (<50 → 0), largest block 1 (≤5 → 0), no
  functions/arrays (0), no multi-zone (0), no calibration/off-design (0), no
  curated guesses (0): score 0 → level 1.
- **2027-01-02 — dashboard** `dashboards/main.html`: Steam h–s diagram with the state point, five-point central finite-difference stencil in (s, P), side-by-side comparison bars and table of finite-difference vs. EOS derivatives with a log-scale relative-error indicator, and an entropy slider with wet/saturation/superheat presets. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations

- The finite-difference accuracy depends on the step sizes `ds = 0.001*s` and
  `dP = 0.001*P`; smaller steps reduce the truncation error but amplify the
  rounding of the property backend.
- The check is done at one state point of superheated steam (the property
  calls with an `(s, P)` input pair evaluate in CoolSolve).

## Related models

None declared (`related` is empty). See the *Niche* section for the nearest
neighbour `CSL-0317`.
