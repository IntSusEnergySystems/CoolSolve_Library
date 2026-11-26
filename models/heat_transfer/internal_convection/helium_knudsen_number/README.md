# Knudsen number of helium in a tube

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0407`

Example 9-1 of Barron & Nellis, *Cryogenic Heat Transfer* (2nd ed., CRC Press,
2016): gaseous helium flows inside a tube of inner diameter D = 40 mm at
T = 290 K and p = 0.005 torr (5 mtorr); the viscosity, the mean free path and
the Knudsen number are computed to determine the flow regime. A minimal
property-call model demonstrating a very-low-pressure gas state in CoolSolve.

| | |
|---|---|
| **Category** | Heat transfer › Internal convection |
| **Fluids** | Helium |
| **Size** | 8 equations (largest block: 1) |
| **Source** | EES example of F-Chart Software, `Case_Study/example_9-1.ees` — https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_9-1.ees |
| **Authors** | R.F. Barron, G.F. Nellis (textbook); EES file: F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see `verification` field) |

## Problem statement

As stated in the original: gaseous helium flows inside a tube having an ID of
D = 40 mm at a temperature of T = 290 K and a pressure of p = 0.005 torr. The
specific gas constant for helium gas is R = 2077 J/kg-K. Determine the flow
regime.

## Niche

The library had no rarefied-flow / Knudsen-number model: the six other models
of the category are convection correlations for continuum internal flow.
This model adds the mean-free-path calculation (kinetic theory, EES `R#` and
`MolarMass`) and the Knudsen number for a very-low-pressure gas, the usual
first check of a cryogenic vacuum line.

## Model

Inputs: `D` tube inner diameter [m], `T` gas temperature [°C], `p` gas
pressure [Pa]. Outputs: `mu` viscosity [Pa-s], `M` molar mass [kg/kmol],
`lambda` mean free path [m], `Kn` Knudsen number.

- `mu = Viscosity(Helium, T=T, P=p)` (EES/CoolProp transport property; CoolSolve
  warns that `p` "may be bar or MPa" because it looks small — the pressure is
  in Pa, as in the original, and the warning is expected).
- Kinetic-theory mean free path, as in the original:
  `lambda = mu*sqrt(pi*R#*(T+273.15)/(2*M))/p`, with `R#` the universal gas
  constant [J/kmol-K] and `M` the molar mass (so `R#/M` = 2077.26 J/kg-K,
  matching the R = 2077 J/kg-K of the statement). The original takes T in K;
  here T is in °C and the absolute temperature is restored inside the formula.
- `Kn = lambda/D` — the flow-regime indicator.

## How to run

```bash
coolsolve ./helium_knudsen_number.eescode
```

Explicit equations, no guesses needed (0 iterations), no `.initials`.

## Results

| Variable | Value | Unit |
|---|---:|---|
| `mu` | 1.947E-05 | Pa-s |
| `M` | 4.002602 | kg/kmol |
| `lambda` | 0.028411 | m |
| `Kn` | 0.71027 | — |

The Knudsen number (0.71) is far above the continuum limit, i.e. the flow is
rarefied: it does not meet continuum assumptions (the original file stops at
`Kn`; the regime classification is the reader's).

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7) -->

## Verification

Reference: the solution stored in the EES file of the `.eez` companion of the
example (downloaded from fchartsoftware.com, chapter 9; extracted with
`tools/ees_extract.py`). `compare_solution.py --ees-units` (T converted K→°C):

> 7 common variables, 0 differ (rtol=0.001); only in EES: 0; only in CoolSolve: 3

with `--all`:

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| D | 0.04 | 0.04 | 0.00e+00 | ok |
| Kn | 0.710268 | 0.710274 | 7.62e-06 | ok |
| lambda | 0.0284107 | 0.028411 | 7.62e-06 | ok |
| M | 4.0026 | 4.0026 | 0.00e+00 | ok |
| mu | 1.94695e-05 | 1.94695e-05 | 1.05e-09 | ok |
| p | 0.666612 | 0.666612 | 2.40e-07 | ok |
| T | 16.85 | 16.85 | 1.27e-15 | ok |

Maximum relative difference **7.62e-06** (`lambda`, `Kn`), explained by the
input pressure: the model uses p = 0.66661184 Pa (0.005 torr × 133.322368) while
EES stores the rounded display value 0.666612 Pa; the tiny input difference
propagates to `lambda` and `Kn`. The only-in-CoolSolve records are the string
variable `F$` and the built-in constants `pi` and `R#`. A hand recomputation of
`lambda` and `Kn` (one-liner, same inputs) reproduces the CoolSolve values
exactly.

## Source and attribution

Example 9-1 of R.F. Barron and G.F. Nellis, *Cryogenic Heat Transfer*, 2nd ed.,
CRC Press, 2016. EES example file distributed by F-Chart Software
(https://fchartsoftware.com/ees/examples/examples_cryogenic_heat_transfer_2016/chapter%209/example%209-1.eez);
plain-text mirror published under MIT by the EES-Community/ees-examples
repository (commit 5c703d0). Credit: (c) F-Chart Software. The binary `.eez`
companion holds the stored solution used as verification reference.

## Conversion log

- **2026-11-25 — import** (task card C-519, inventory row EEX-307):
  `ees_extract.py` on the `.EES` file extracted from `example_9-1.eez` (a zip;
  the plain-text mirror of ees-examples was not used as input — its last line
  carries stray characters). Unit system `SI MASS DEG PA K J` converted by
  hand to CoolSolve SI-°C-Pa-J: `T = 290 [K]` → `T = 16.85 [C]` with the
  absolute temperature `(T+273.15)` restored inside the mean-free-path formula;
  `D = 40 [mm]*Convert(mm,m)` → `D = 0.04 [m]`;
  `p = 0.005 [torr]*Convert(torr,Pa)` → `p = 0.66661184 [Pa]`. The
  `Convert` calls, `$TabStops` and `$UnitSystem` directives were removed
  (CoolSolve has one unit system). Comments kept (English in the original);
  no equation changed otherwise.
- **Level**: equations 8 (< 50 → 0), largest block 1 (≤ 5 → 0), no
  functions/arrays (→ 0), no multi-zone (→ 0), no calibration/off-design (→ 0),
  explicit numerics (→ 0); score 0 → **level 1**.

## Limitations and CoolSolve gaps

- Kinetic-theory mean free path for a dilute monatomic gas, as in the original;
  valid far from saturation. The Viscosity call at 0.67 Pa is extrapolated by
  the property library (transport properties are pressure-independent for
  dilute gases); CoolSolve prints a warning suggesting the value may be in
  bar or MPa — expected here, the pressure is in Pa.
- No CoolSolve gap blocks this model (`missing_features` empty).

## Related models

None (`related` empty): the nearest library models are continuum-flow convection
correlations of the same category, of a different physics.
