# Inflating a helium balloon (elastic boundary work)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0408`

A helium balloon is inflated from an initial diameter `D_b_1` to a final
diameter `D_b_2`. The balloon material stretches like a linear spring
(balloon constant `K`): the helium pressure follows `P = P_amb + 4*K*D`, so
the boundary work splits between the work done on the atmosphere and the
work stored in the stretching balloon. With the helium mass fixed by the
initial state, the first law gives the heat input
`Q_in = W_out_A + m*(u_2 - u_1)` and the final temperature follows from the
helium properties at `(v_2, P_2)`.

| | |
|---|---|
| **Category** | Fundamentals › Tanks and vessels |
| **Fluids** | He |
| **Size** | 20 equations (largest block: 1) |
| **Source** | EES example set of F-Chart Software, [example 3.5-2](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_3.5-2.ees) |
| **Authors** | S. A. Klein, G. F. Nellis (textbook: *Thermodynamics*, Cambridge University Press, 2011) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — verified (see `verification` field of `model.json`) |

## Problem statement
As in the original (Klein & Nellis, *Thermodynamics*, 2011, example 3.5-2): a
helium balloon, modelled as a linear-elastic boundary (`K` = 5.2e4 N/m^3), is
inflated at ambient pressure from `D_b_1` = 8 cm to `D_b_2` = 9 cm, starting
at 20 °C. Determine (a) the mass of helium, (b) the final temperature,
(c, d) the split of the boundary work between the atmosphere and the balloon,
and (e) the heat transfer to the helium, with the net-work check.

## Model
Balloon pressure–diameter relation (linear-elastic boundary, as in the
original):

`P = P_amb + 4*K*D`

Boundary work done by the helium, split into the atmosphere part and the
balloon-stretching part:

`W_out_A = P_amb*(Vol_2 - Vol_1) + pi*K*(D_b_2^4 - D_b_1^4)/2`
`W_out_B = P_amb*(Vol_2 - Vol_1)`,  `W_net = W_out_B - W_out_A`

Closed-system first law: `Q_in = W_out_A + m*(u_2 - u_1)`. The mass follows
from the initial state (`m = Vol_1/v_1`), the final specific volume from the
final volume (`v_2 = Vol_2/m`), and both `u` and `T_2` from the He property
calls.

### Niche
First elastic-balloon (membrane + linear spring) closed-system model of the
library: no other model in `fundamentals/tanks_vessels` covers a variable
boundary working against both the atmosphere and an elastic wall. The
neighbours (tank blowdown, bottle displacement, rigid vessels) all have rigid
boundaries.

## How to run
```
coolsolve ./helium_balloon_work.eescode
```
No `.initials` needed (the system solves explicitly, 0 iterations).

## Results

| Quantity | CoolSolve | EES (stored) |
|---|---:|---:|
| `m` — mass of helium [kg] | 5.1933e-05 | 5.1934e-05 |
| `T_2` — final temperature [°C] | 151.605 | 151.605 |
| `P_1` / `P_2` — balloon pressure [Pa] | 117 965 / 120 045 | 117 965 / 120 045 |
| `W_out_A` — work done by helium on balloon [J] | 13.526 | 13.526 |
| `W_out_B` — work done on atmosphere [J] | 11.513 | 11.513 |
| `W_net` — net work from the balloon [J] | −2.0134 | −2.0134 |
| `Q_in` — heat transfer to balloon [J] | 34.822 | 34.821 |
| `u_2 − u_1` — internal-energy change [J/kg] | 410 067 | 410 034 |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![P-h diagram of the cycle](figures/<name>_ph.png)  + one-line caption -->

## Verification
Reference: the solution stored in the original binary example
(`ees-examples-raw/Case_Study/example_3.5-2.eez`, extracted with
`ees_extract.py`). `compare_solution.py --ees-units` (it converts the EES
kelvin values of the `T*` names to °C):

```
20 common variables, 0 differ (rtol=0.001); only in EES: 6; only in CoolSolve: 1
Only in EES reference: C, P[1], P[2], T[1], T[2], T_2_C
```

- Entries only in the EES reference: `T_2_C` was dropped in the conversion
  (CoolSolve `Temperature` returns °C, the result is named `T_2`). `C`,
  `P[1]`, `P[2]`, `T[1]` and `T[2]` are leftover variable-information
  records; they are not unknowns of this example. The one entry only in
  CoolSolve is the constant `pi`.
- Absolute internal energy: the import card announced a ~1.55 MJ/kg
  reference offset of `u` above the EES value, but with CoolSolve
  0.5.0@b90fef3 the absolute `u_1`/`u_2` agree with EES within 9.1e-5
  relative (largest deviation of the comparison, on `u_2`), so no offset had
  to be applied. The physical check is the change: `u_2 − u_1` = 410 067
  (CoolSolve) against 410 034.17 J/kg (EES), 8.0e-5 relative.
- Energy balance: `W_out_A + m*(u_2 − u_1)` = `Q_in` = 34.82194 J (residual
  0.0000e+00, all 20 equations satisfied).

## Source and attribution
Example 3.5-2 of Klein & Nellis, *Thermodynamics*, Cambridge University
Press, 2011 (S. A. Klein and G. F. Nellis); EES example file distributed by
F-Chart Software (licence tag of the developmental EES copy removed by the
extraction). Plain-text mirror: `EES-Community/ees-examples` (commit
5c703d0); binary example with stored solution:
`ees-examples-raw/Case_Study/example_3.5-2.eez` of the same repository.

## Conversion log
- **2026-11-25 — import**: `ees_extract.py` on the inner `.EES` of the
  `.eez` (EES X11.912, 26 variables, no tables); unit system was
  `SI MASS RAD PA K J` — converted by hand to CoolSolve's SI-°C-Pa-J:
  `T_1 = 20 [°C]` (was `ConvertTemp(C,K,20)` = 293.15 K, kept in the
  comment), `P_amb = 101325 [Pa]` (was `1 [atm]`), `D_b_1 = 0.08 [m]`,
  `D_b_2 = 0.09 [m]` (were `8/9 [cm]`); the `Convert`/`ConvertTemp` calls and
  the `$UnitSystem`/`$TABSTOPS` directives were removed. No other equation
  uses an absolute temperature or a unit factor. Input values as imposed by
  the import card.
- **2026-11-25 — `IntEnergy` call**: the original one-argument call
  `u_1 = IntEnergy(He, T=T_1)` (internal energy of the ideal gas as a
  function of `T` alone) is not accepted by CoolSolve, which requires two
  independent properties: rewritten as `u_1 = IntEnergy(He, T=T_1, P=P_1)`
  — a form that is also valid EES and equivalent here (for He, `u = u(T)`
  at these states; the second state already calls `IntEnergy(He, v=v_2,
  P=P_2)` as in the original). Not registered as a gap (card decision).
- **2026-11-25 — `T_2_C` removed**: with the K → °C conversion,
  `Temperature(He, v=v_2, P=P_2)` returns °C, so `T_2` is already the
  temperature in °C and the `T_2_C = ConvertTemp(K,C,T_2)` line of the
  original has no counterpart (verified: `T_2` = 151.6049 °C = stored
  `T_2_C`).
- **2026-11-25 — comments**: inline `[unit]` annotations of the original
  moved to the trailing comments with SI units (no `[-]`); the original's
  wording kept otherwise.
- **Level**: 20 equations after analysis (<50 → 0), largest block 1 (≤5 → 0),
  no functions/arrays (0), no multi-zone (0), no off-design/dynamics (0), no
  curated guesses (0) → score 0 → level 1 (the inventory `level_guess` was 2;
  lowered per the taxonomy score, a short explicit textbook exercise).

## Limitations and CoolSolve gaps
None blocking: the native file runs in CoolSolve. (One-argument
`IntEnergy(He, T=…)` is rewritten with the two-property form above; per the
import card this is not registered as a gap.)

## Related models
None (`related` = []): the neighbours of `fundamentals/tanks_vessels` model
rigid boundaries; this is the first elastic-boundary closed system.
