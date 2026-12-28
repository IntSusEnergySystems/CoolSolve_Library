# Reversible and irreversible piston work

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0393`

Textbook comparison of the two works of the *same* expansion of an ideal gas in a
piston-cylinder device: the work of the reversible process (`W_rev`, the closed form
$P_1V_1\ln(V_2/V_1)$ used by the original) and the irreversible work actually spent
pushing the atmosphere and the weight of the piston (`W_irrev`). The piston mass is not
given: it is the unknown that closes the force balance of the original at the final
pressure of the expansion.

| | |
|---|---|
| **Category** | Fundamentals › Piston-cylinder devices |
| **Fluids** | none (ideal gas of the exercise, no property call) |
| **Size** | 9 equations (largest block: 1) |
| **Source** | EES example of Klein & Nellis, *Thermodynamics* (2011), ex. 5.2-1 — [ees-examples@5c703d0](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_5.2-1.ees) |
| **Authors** | S. A. Klein, G. F. Nellis (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see verification field) |

## Problem statement

As in the original (Klein & Nellis, *Thermodynamics*, Cambridge University Press, 2011,
example 5.2-1, paraphrased from its equations and comments): a gas initially at
`P_1 = 450 kPa` and `V_1 = 0.45 m³` expands to `V_2 = 2·V_1` in a vertical
piston-cylinder device of cross-sectional area `A_c = 0.18 m²`, while the surroundings
are at `P_atm = 100 kPa`. Determine

1. the work accomplished during the reversible process,
2. the final pressure,
3. the mass of the piston (it balances the gas at the final pressure), and
4. the work accomplished during the irreversible process, spent against atmospheric
   pressure and the piston weight.

## Model

The file is an explicit, square system of 9 equations (largest block 1):

| Equation | Meaning |
|---|---|
| `V_2 = 2*V_1` | final volume |
| `W_rev = P_1*V_1*Ln(V_2/V_1)` | reversible work of the expansion [J] (the closed form of the original; `P_2*V_2 = P_1*V_1` below is the same ideal-gas relation used for the final pressure) |
| `P_2*V_2 = P_1*V_1` | final pressure of that expansion |
| `P_atm*A_c + m_p*g# = P_2*A_c` | force balance on the piston: atmosphere + piston weight = gas force at the final state |
| `W_irrev = P_atm*(V_2-V_1) + m_p*g#*(V_2-V_1)/A_c` | irreversible work against the constant surroundings pressure and the piston weight [J] |

The irreversible branch therefore pushes against the constant external pressure
`P_atm + m_p*g#/A_c = P_2 = 225 kPa` over the whole displacement, which is what makes it
irreversible compared with the reversible path of `W_rev`. `g#` is the built-in
gravitational constant (CoolSolve: 9.80665 m/s²), kept as in the original.

Inputs: `P_atm = 100 kPa`, `A_c = 0.18 m²`, `P_1 = 450 kPa`, `V_1 = 0.45 m³`.
Outputs: `W_rev`, `P_2`, `m_p`, `W_irrev`.

## How to run

```bash
coolsolve ./reversible_irreversible_piston_work.eescode
```

Guesses in `reversible_irreversible_piston_work.initials` (values stored by EES; the two
stale records `m[1]`, `m[2]`, which no equation of the file defines, were not copied).
The system is square (9 equations, 9 unknowns) and solves in 3 iterations.

## Results

| Quantity | Value | EES stored |
|---|---:|---:|
| `W_rev` reversible work | 140 362.3041 J | 140 362.3041 J |
| `P_2` final pressure | 225 000 Pa | 225 000 Pa |
| `m_p` piston mass | 2 294.3615 kg | 2 294.2796 kg |
| `W_irrev` irreversible work | 101 250 J | 101 250 J |

`W_rev − W_irrev = 39 112.3 J`: the reversible path delivers that much more work for the
same end states.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): parametric plot made in CoolSolve,
     saved in figures/, e.g.  ![Work versus expansion ratio](figures/reversible_irreversible_piston_work_work.png)  + one-line caption -->

## Verification

Reference: the solution stored in the `.eez` companion of the source file
(`ees-examples-raw/Case_Study/example_5.2-1.eez`, EES 11.912), compared with
`tools/compare_solution.py`:

```
9 common variables, 0 differ (rtol=0.001); only in EES: 2; only in CoolSolve: 1
```

| Variable | EES | CoolSolve | rel. diff |
|---|---:|---:|---:|
| `A_c` | 0.18 | 0.18 | 0.00e+00 |
| `m_p` | 2294.28 | 2294.36 | 3.57e-05 |
| `P_1` | 450000 | 450000 | 0.00e+00 |
| `P_2` | 225000 | 225000 | 0.00e+00 |
| `P_atm` | 100000 | 100000 | 0.00e+00 |
| `V_1` | 0.45 | 0.45 | 0.00e+00 |
| `V_2` | 0.9 | 0.9 | 0.00e+00 |
| `W_irrev` | 101250 | 101250 | 0.00e+00 |
| `W_rev` | 140362 | 140362 | 2.61e-10 |

Maximum relative difference **3.57e-05** (tolerance as printed: `rtol=0.001`), on `m_p`
only. Its cause is the built-in gravitational constant: the stored value implies
`22500/2294.279596 = 9.807 m/s²` in the EES run, against CoolSolve's standard
`g# = 9.80665 m/s²` (`src/constants.cpp`), i.e. 3.6e-5 relative on `m_p`. `W_irrev` is
unaffected because the force balance makes `m_p*g#` exactly `P_2*A_c − P_atm*A_c` in both
tools.

Hand checks of the two closed forms: `450000·0.45·ln 2 = 140362.3040634 J`
(EES stores 140362.3041 J, 2.6e-10) and `225000·0.45 = 101250 J` exactly.

The two records *only in EES* (`m[1]`, `m[2]`) are stale Variable Information entries that
no equation of the file defines; the one *only in CoolSolve* is the built-in constant
`g#`, which EES does not export.

## Source and attribution

S. A. Klein and G. F. Nellis, *Thermodynamics*, Cambridge University Press, 2011,
example 5.2-1; EES example © F-Chart Software, distributed under MIT by
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples)
(commit `5c703d0`). Source: `Case_Study/example_5.2-1.ees` of that repository; the
equations were extracted from its binary companion
`ees-examples-raw/Case_Study/example_5.2-1.eez`, which also carries the stored solution
used as reference. The plain-text `.ees` of the repository holds the same equations.

## Conversion log

- **2026-11-25 — import**: extracted from the `.eez` companion (EES 11.912, unit system
  `SI MASS RAD PA K J`). Hand conversion to SI-°C-Pa-J (ees_import.md §6): the two
  `Convert(kPa,Pa)` factors replaced by ×1000 values — `P_atm = 100E3 [Pa]`,
  `P_1 = 450E3 [Pa]` (100 kPa and 450 kPa in the original); the file contains no
  temperature and no trigonometric function, so the K and RAD settings change nothing
  else. `$UnitSystem` and `$TabStops` directives dropped, comments in English, header
  added, stale records `m[1]`/`m[2]` not copied to `.initials`. No equation changed.
- **Level**: taxonomy.md §3 score — equations 0 (< 50), largest block 0 (≤ 5), no
  functions/arrays 0, no multi-zone 0, no semi-empirical/dynamics 0, no curated guesses 0
  → score 0 → level 1.
- **2026-12-28 — dashboard** `dashboards/main.html`: piston at the start and at the end under its load, p-V areas of the reversible and irreversible works, bars of where the difference goes. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

None: no CoolSolve gap blocks the native file (`missing_features` is empty), `g#` is
accepted in the main program. The model has no property call — the gas behaviour enters
only through the ideal-gas relation `P_2·V_2 = P_1·V_1` of the original — and no figure of
a thermodynamic state (there is no fluid); the placeholder above is for a parametric plot
of the two works against the expansion ratio.

## Niche and nearest models

What this model adds: a *reversible-versus-irreversible* pair of works for one expansion,
with the irreversible branch closed by a piston-mass force balance (a work difference of
39.1 kJ on the same end states). Nearest library models, quoted here as prose only
(`model.json` `related` is empty): `CSL-0285` (argon compression compared adiabatic /
isothermal / polytropic, no irreversible branch) and `CSL-0047` (isothermal work of a
non-ideal gas through an equation of state and an integral).
