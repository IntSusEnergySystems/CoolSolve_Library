# Choked mass flow through a nozzle

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0401`

Air flows through a nozzle from a stagnation state (25 °C, 500 kPa) to an exit
pressure of 400 kPa. The book calls it converging-diverging, but the equations
are those of a converging nozzle: the exit is the smallest section and its Mach
number never exceeds 1. The exit Mach number follows
from the isentropic pressure-ratio relation on the subsonic branch and is
capped at 1 with `Min(1, x)` (the lesser of the two numbers, not the
optimiser); the closed-form mass-flow expression then saturates at the choked
value once the exit pressure falls below the critical ratio. At the default
pressures the exit Mach number is 0.574, i.e. the flow is *not* choked.

| | |
|---|---|
| **Category** | Other components › Nozzles, diffusers and ejectors |
| **Fluids** | Air (ideal gas) |
| **Size** | 9 equations (largest block: 1) |
| **Source** | Klein & Nellis, *Thermodynamics* (Cambridge University Press, 2011), example 16.5-1; F-Chart EES examples ([ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_16.5-1.ees)) |
| **Authors** | S. A. Klein, G. F. Nellis (University of Wisconsin-Madison) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see the `verification` field) |

## Problem statement

Example 16.5-1 of Klein & Nellis (2011): determine the mass flow rate through
a nozzle (*converging-diverging* in the source) with exit diameter 6.131 mm, fed with air at a
stagnation pressure of 500 kPa and stagnation temperature of 25 °C, discharging
to 400 kPa (default run). A parametric run of the original file (`Table 2`)
lowers the exit pressure to 100 kPa, where the nozzle is choked: the Mach cap
of `Min(1, x)` then gives M_exit = 1 and the mass flow reaches its choked,
pressure-independent value. Only the default branch (500 kPa / 400 kPa) is
kept in this library model, as in the task card.

## Model

Air is treated as an ideal gas with `k = 1.4` and
`R = R#/MolarMass(Air)` [J/kg-K]. All equations are explicit:

1. exit area `A_exit = pi*D_exit^2/4`;
2. exit Mach number on the subsonic isentropic branch,
   `Sqrt(((P_exit/P_o)^(-(k-1)/k)-1)*2/(k-1))`, capped at 1 with
   `Min(1, …)`;
3. closed-form choked/subsonic mass-flow expression in terms of
   `A_exit`, `M_exit`, `k`, `R`, `T_o` and `P_o`.

With `k = 1.4` the critical pressure ratio is
`(2/(k+1))^(k/(k-1)) = 0.5283`: for `P_exit < 0.5283*P_o` (≈ 264 kPa here)
the cap binds, `M_exit = 1` and `m_dot` is the choked mass flow.
The stagnation temperature is stored in °C and the mass-flow formula, which
needs absolute temperature, adds 273.15 to it (the original file worked in K).

| Input | Value | Output | Value |
|---|---|---|---|
| T_o | 25 °C | M_exit | 0.5737 |
| P_o | 500 kPa | m_dot | 0.02829 kg/s |
| P_exit | 400 kPa | | |
| D_exit | 6.131 mm | | |

## How to run

```bash
coolsolve ./choked_nozzle_mass_flow.eescode
```

Fully explicit system, no guesses needed (no `.initials`).

## Results

| Variable | Value | Unit |
|---|---:|---|
| R | 287.05 | J/kg-K |
| A_exit | 2.952e-05 | m^2 |
| M_exit | 0.5737 | – |
| m_dot | 0.02829 | kg/s |

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): diagram or plot made in CoolSolve,
     saved in figures/, e.g.  ![Mass flow rate vs exit pressure](figures/choked_nozzle_mass_flow_mdot_pexit.png)  + one-line caption -->

## Verification

Reference: the EES stored solution shipped in the binary `.eez` companion of
the source file (`example_16.5-1.eez`, EES 11.915), extracted with
`tools/ees_extract.py`. `compare_solution.py choked_nozzle_mass_flow.sol
reference/ees_variables.csv --ees-units`:

> 9 common variables, 0 differ (rtol=0.001); only in EES: 3; only in CoolSolve: 2

Largest relative differences: `m_dot` 7.55e-06 and `R` 1.51e-05, both from the
slight difference of `MolarMass(Air)` between EES and CoolProp
(R#/M = 287.043 in EES vs 287.047 in CoolSolve). `T_o` was converted K → °C by
the tool (298.15 K → 25 °C, exact). Only-in-EES records: `M` (stale value,
equal to M_exit, defined by no equation of the file), `P_o_kPa` and
`P_exit_kPa` (intermediates of the dropped `$if` branches).
A hand recomputation (Python) of `A_exit`, `M_exit` and `m_dot` with
R = 8314.462618/28.966 reproduces 2.9522e-05 m², 0.573723 and
0.028290 kg/s, confirming the stored solution.

## Source and attribution

S. A. Klein and G. F. Nellis, *Thermodynamics*, Cambridge University Press,
2011, example 16.5-1; EES file of the F-Chart Software example set,
plain-text mirror published under MIT in
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_16.5-1.ees)
(commit 5c703d0). The binary `.eez` companion
(`fchartsoftware.com`, `ees-examples-raw` collection) provided the stored
solution used as verification reference.

## Conversion log

- **2026-11-25 — import**: `ees_extract.py` run on the inner `.EES` of the
  `.eez` zip (EES 11.915, unit system `SI MASS DEG PA K J`); the plain-text
  mirror of the same file was cross-checked, its final `$ShowWindow` line
  carries binary garbage that is not part of the model. Unit system K → °C
  converted by hand: `T_o = 25 [°C]` (original `ConvertTemp(C,K,25)`),
  `(T_o+273.15)` written at the two places of the mass-flow formula that need
  absolute temperature; `P_o = 500E3 [Pa]` and `P_exit = 400E3 [Pa]`
  (500/400 kPa); `D_exit = 0.006131 [m]` (6.131 mm). No `Convert`/`ConvertTemp`
  call remains.
- **2026-11-25 — `$if`/`$ifnot`/`$endif` dropped, default branch kept**: the
  original selects `P_o_kPa = 500` and `P_exit_kPa = 400` by default and
  `P_exit_kPa = 100` for the parametric `Table 2` run; the default branch is
  kept, the `_kPa` intermediates are folded into `P_o`/`P_exit` in Pa. The
  `$ShowWindow` directive was dropped. No change of the default-run equations
  (the stored EES solution is that default run).
- **2026-11-25 — line continuation joined**: the mass-flow equation was
  continued with `&` in the original; CoolSolve does not parse a trailing `&`
  (registered gap `CS-GAP-LINE-CONTINUATION`), so the two lines were joined.
  Purely lexical, no change of the equation; the file keeps valid EES syntax
  and no gap blocks it (`missing_features` is empty).
- **Level**: equations 9 (< 50) → 0; largest block 1 (≤ 5) → 0; no
  functions/arrays → 0; single component → 0; no calibration/off-design → 0;
  no tuned numerics → 0; score 0 → **level 1**.
- **2026-12-28 — correction** (CoolSolve 0.6.0@1611a8a): texts: the equations are those of a converging nozzle, whose exit is the smallest section.
- **2026-12-27 — dashboard** `dashboards/main.html`: the reservoir and nozzle with the exit state, mass flow and exit Mach number against back pressure with the choked plateau. The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

- Air is treated as a constant-k ideal gas (as in the original): valid for the
  moderate temperature range of the example.
- No CoolSolve gap blocks this model (`missing_features` is empty); the
  registered gap `CS-GAP-LINE-CONTINUATION` concerns the original file's `&`
  continuation, resolved by joining the lines at import.

## Related models

- `CSL-0310` (`isentropic_nozzle_critical`): isentropic nozzle with critical
  pressure — computes the same choked/unchoked distinction with property calls
  and the critical-pressure closure; this model uses the closed-form ideal-gas
  expression with the `Min` cap instead.
- `CSL-0386` (`area_mach_isentropic_nozzle`): area-Mach isentropic nozzle flow
  (converging-diverging nozzle) — the inverse problem, exit area vs Mach
  number, with parametric sweeps.
