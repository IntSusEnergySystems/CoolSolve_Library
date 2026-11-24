# Single-effect LiBr-H2O absorption cycle with UA heat exchangers (Herold ex 6.2)

🟠 **Level 3 · Advanced** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0387`

<!-- Badges (copy exactly, see docs/taxonomy.md):
  🟢 **Level 1 · Introductory** | 🔵 **Level 2 · Intermediate** | 🟠 **Level 3 · Advanced** | 🔴 **Level 4 · Research**
  ⚙️ **Steady-state** | ⏱️ **Dynamic** | 🎯 **Optimisation** | 🧩 **Function library**
  ✅ **Verified** | ⚠️ **Runs (modified)** | ⛔ **Blocked** | ❌ **Failing** | 📄 **Documented only**
-->

Single-effect LiBr-water absorption chiller of Herold, Radermacher & Klein
(2015), section 6.2 (also the Appendix B example): the internal cycle
(desorber, condenser, evaporator, absorber, solution heat exchanger, two
expansion valves, pump) is coupled to external water loops on all four corners
through UA-LMTD rate equations, so the four corner temperatures and the two
pressure levels are **outputs** of the heat-transfer closure instead of
imposed inputs (as in CSL-0043 and in the internal model of ex 6.1). The
native file calls the EES **LiBrSSC** solution-property library (Yuan & Herold
2005), which CoolSolve does not implement, and is therefore blocked; a faithful
runnable variant (`libr_single_effect_ua_exchangers_coolsolve.eescode`)
substitutes the ASHRAE LiBr routines.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | Water (refrigerant), LiBr-H2O solution |
| **Size** | 107 equations (largest block: 57) |
| **Source** | [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex6_2.ees), case study `ex6_2.ees` |
| **Authors** | S. A. Klein / F-Chart Software (file); textbook: K. E. Herold, R. Radermacher, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — blocked by CS-GAP-LIBR-PK; the `_coolsolve` variant is verified against the EES stored solution (see `verification` field) |

## Niche

Nearest library models: `CSL-0043` (`libr_water_absorption_chiller`, single-effect
LiBr cycle with **imposed** corner temperatures, ASHRAE `X_LIBR`/`H_LIBR`
properties, reduced component detail) and `CSL-0368`
(`libr_double_effect_parallel_flow`, double effect). This model adds the
**four-corner UA-coupled closure of the single effect**: all four corner
temperatures, both pressure levels and the desorbed vapour flow follow from
the UA*LMTD external exchangers, the effectiveness solution HX and the
solution equilibria, at one operating point with the component effectivities
as outputs. Related merged candidates (rows of `sources/ees_examples`, not
imported): `EEX-103` (`ex6_1.ees`, the same internal cycle with the four
corner states imposed at the values of this model's solution, no external
exchangers) and `EEX-346` (`libr-h2o_absorption_cycle.ees`, the same system
with an own guarded `LMTD` FUNCTION instead of the library `LMTD_F` and a
90 °C driving-temperature default open as a parametric input).

## Problem statement

Textbook example (section 6.2 of *Absorption Chillers and Heat Pumps*, Herold,
Radermacher & Klein, CRC Press, 2nd ed. 2015; also Appendix B): compute the
operating point of a single-effect LiBr-H2O chiller driven by a 100 °C hot-water
loop, with cooling water at 25 °C on absorber and condenser and a chilled-water
stream entering the evaporator at 10 °C; the external exchangers are sized by
their UA and the internal solution heat exchanger by an effectiveness of 64 %.
Paraphrased; the problem text is copyrighted.

Inputs (Table 6.4 of the book):

| Input | Value | Meaning |
|---|---|---|
| `m_dot[1]` | 0.05 kg/s | weak-solution flow at the pump inlet |
| `Eff_Hx` | 0.64 | effectiveness of the solution heat exchanger |
| `UAa`, `UAc`, `UAd`, `UAe` | 1.8 / 1.2 / 1 / 2.25 kW/K | sizes of absorber, condenser, desorber, evaporator |
| `m_dot[11]`, `T[11]` | 1 kg/s, 100 °C | external hot-water loop, desorber |
| `m_dot[13]`, `T[13]` | 0.28 kg/s, 25 °C | external cooling-water loop, absorber |
| `m_dot[15]`, `T[15]` | 0.28 kg/s, 25 °C | external cooling-water loop, condenser |
| `m_dot[17]`, `T[17]` | 0.4 kg/s, 10 °C | external chilled-water loop, evaporator |
| `Q[8]=0`, `Q[10]=1` | | saturated liquid at the condenser exit, saturated vapour at the evaporator exit |

Outputs: the pressure levels `P_high` (≈ 7.4 kPa) and `P_low` (≈ 0.68 kPa),
the solution concentrations, all state points, the four external heat rates
`Q_dot_d` (driving heat), `Q_dot_c`, `Q_dot_e`, `Q_dot_a`, the component
effectivenesses `Eff_d/c/e/a` and the COP.

## Model

One operating point, solved as a simultaneous algebraic system (107 equations,
largest block 57). Mass and LiBr balances around each component; energy
balances on internal and external streams; rate equations `Q_dot = UA*LMTD`
with `LMTD_F` on the four external exchangers and `Q_dot = Eff_Hx*C_dot_min*ΔT`
on the solution heat exchanger; isenthalpic expansion valves; ideal pump work
from the solution specific volume. The pressure levels are fixed
simultaneously by the water saturation states `T[8]`/`T[10]` and by the
solution equilibria `Psat_LiBrSSC(T[4],x[4])` and `Psat_LiBrSSC(T[1],x[1])`;
state 7 is in equilibrium with the solution entering the condenser
(`TSat_LiBrSSC(P_high,x[3])`) and state 6 is a two-phase flash across the
solution valve (`CALL Flash_LIBRSSC`). The solution concentration `x[...]` is
a **mass fraction** (kg LiBr per kg solution).

Solution properties in the native file are the EES LiBrSSC library functions
`h_LiBrSSC`, `Psat_LiBrSSC`, `TSat_LiBrSSC`, `v_LiBrSSC` and the procedure
`Flash_LIBRSSC` (Yuan & Herold 2005 formulation); the refrigerant is pure
water (`Water`).

## How to run

The native file is **blocked**: CoolSolve does not implement the LiBrSSC
library (`TSat_LiBrSSC` fails with *Unknown or unsupported function*, register
CS-GAP-LIBR-PK; the file is square, 107 equations / 107 variables).

The runnable variant is tested in the regression:

```bash
coolsolve ./libr_single_effect_ua_exchangers_coolsolve.eescode
```

The variant needs guesses near the solution: its `.initials` file carries the
stored EES solution values (converted to SI). It adds five auxiliary flash
variables (`x_liq_6`, `h_liq_6`, `h_vap_6`, plus the two flash outputs), not
present in the original.

## Results

CoolSolve solution of the `_coolsolve` variant at the table inputs (SI units):

| Quantity | CoolSolve | EES stored | rel. diff |
|---|---:|---:|---:|
| `P_high` | 7358.6 Pa | 7409.7 Pa | 6.9e-03 |
| `P_low` | 679.8 Pa | 676.2 Pa | 5.3e-03 |
| `T[4]` (strong solution, desorber exit) | 89.41 °C | 89.36 °C | 5.6e-04 |
| `T[1]` (weak solution, absorber exit) | 32.90 °C | 32.73 °C | 5.2e-03 |
| `x[4]` (strong solution) | 0.6236 | 0.6216 | 3.2e-03 |
| `x[1]` (weak solution) | 0.5671 | 0.5648 | 4.1e-03 |
| `Q_dot_d` (driving heat) | 14.67 kW | 14.73 kW | 3.5e-03 |
| `Q_dot_e` (cooling capacity) | 10.57 kW | 10.67 kW | 8.6e-03 |
| `Q_dot_c` | 11.21 kW | 11.31 kW | 8.6e-03 |
| `Q_dot_a` | 14.04 kW | 14.09 kW | 3.2e-03 |
| `Q_dot_hx` (solution HX) | 3.06 kW | 3.10 kW | 1.4e-02 |
| `W_dot` (pump) | 0.203 W | 0.205 W | 9.8e-03 |
| `COP` | 0.7206 | 0.7243 | 5.1e-03 |

![COP and heat rates against the driving temperature](figures/libr_single_effect_ua_exchangers_cop_sweep.png)

Sweep of the driving hot-water inlet temperature `T[11]` with the variant
(85–110 °C, everything else unchanged): the cooling capacity rises from 8.0 to
12.2 kW while the COP falls slightly from 0.730 to 0.714, the strong-solution
concentration rises from 0.586 to 0.648 and the strong-solution temperature
`T[4]` from 76.6 to 98.2 °C. The EES stored solution (`T[11]` = 100 °C, COP
0.7243) agrees with the sweep point within the property-formulation difference
(5.1e-03). At `T[11]` = 115 °C the variant does not converge (no solution
found; the cause was not investigated further). 85–110 °C all solve.

## Verification

The comparison concerns the **runnable variant** (the native file cannot run).
`compare_solution.py` against the EES stored solution of the original file
(`.eez` companion of row EEX-104, hand-converted to SI — kPa/kW/J·g⁻¹ ×1000;
the `J/g` unit is not converted by `--ees-units`, tool bug
CS-BUG-COMPARE-JGK): **107 common variables, 63 differ (rtol=0.001); only in
EES: 1 (the stale record `SI`); only in CoolSolve: 3** (the variant's flash
auxiliaries `x_liq_6`, `h_liq_6`, `h_vap_6`). Maximum relative difference over
the common variables: **7.510e-02**, on the small flash quality `Q[6]`
(0.005813 vs 0.005376), followed by `T[9]`/`T[10]` 5.0e-02 (evaporator states
at ≈ 1.4 °C, an absolute difference of 0.07 K). On the main results: COP
5.1e-03, heat rates 3.2e-03–8.6e-03, pressures 5.3e-03–6.9e-03,
concentrations 3.2e-03–4.1e-03. The nine solution enthalpies `h[1]`–`h[5]`
differ by 1.9e-02–2.3e-02 (absolute reference-state offset between the ASHRAE
McNeely enthalpy and the LiBrSSC formulation). All differences are attributed
to the **property formulation** (ASHRAE/McNeely + CoolProp water vs
LiBrSSC + EES water), as for CSL-0368. The overall energy balance closes in
the variant (`err_energy` ≈ 9e-12 W) and in the stored solution (1.6e-16 kW).

## Source and attribution

- File: `Case_Study/ex6_2.ees`, [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex6_2.ees)
  (MIT, commit 5c703d0), EES X11.926; the stored solution was recovered from
  the `.eez` companion of the inventory row (`ees-examples-raw/Case_Study/ex6_2.eez`).
- Textbook: K. E. Herold, R. Radermacher, S. A. Klein, *Absorption Chillers
  and Heat Pumps*, 2nd ed., CRC Press, 2015, section 6.2 (single effect with
  external heat exchangers; also Appendix B). The book text is copyrighted;
  nothing of it is reproduced here.
- File credits: S. A. Klein / F-Chart Software. No personal data.

## Conversion log

- **2026-11-22 — import**: extracted from the `.eez` companion of the
  ees-examples row with `tools/ees_extract.py` (EES X11.926); the decoded
  equations are identical to the plain-text `Case_Study/ex6_2.ees` of the
  repository (comment-stripped diff). Unit system `SI C kPa kJ mass` converted
  by hand to SI-°C-Pa-J: UA values ×1000 (kW/K → W/K); the LiBrSSC calls carry
  explicit unit factors, since the EES library returns kPa / kJ·kg⁻¹ in the
  original unit system: `Psat_LiBrSSC(...)*1000`, `h_LiBrSSC(...)*1000`,
  `TSat_LiBrSSC(P_high/1000,…)` and `CALL Flash_LIBRSSC(h[6]/1000,P_low/1000,…)`
  — unit conversion of the equations, not a physics change. `$TabStops`,
  `$UnitSystem`, the `{Press F2 to solve this problem.}` line and the
  download-URL comment dropped; typo comments fixed ("rate fo cold stream" →
  of, "hot steam" → hot stream, "valvel" → valve, `h7s` is an enthalpy, not an
  entropy as its original comment said). No diagram/plot lines existed in the
  file (nothing dropped on that account).
- **2026-11-22 — `_coolsolve` variant** (only what CS-GAP-LIBR-PK forces):
  `h_LiBrSSC(T,X)*1000` → `H_LIBR('SI',T,X*100)*1000` (ASHRAE/McNeely
  enthalpy, mass % in, kJ/kg out); `Psat_LiBrSSC(T,X)*1000` →
  `P_LIBR('SI',T,X*100)*1000`; `TSat_LiBrSSC(P/1000,x)` →
  `T_LIBR('SI',P/1000,x*100)`; `v_LiBrSSC(T,X)` →
  `1/density(LiBr,T=T,C=X*100)` (CoolProp INCOMP::LiBr density);
  `CALL Flash_LIBRSSC(h[6]/1000,P_low/1000,x[6]:Q[6],T[6])` → five equations
  around the flashed liquid: `x_liq_6 = x[6]/(1-Q[6])` (richer than the feed),
  `T[6] = T_LIBR(P_low,x_liq_6)`, `h_liq_6 = H_LIBR(T[6],x_liq_6)*1000`,
  `h_vap_6 = Enthalpy(Water,P=P_low,x=1)`, `h[6] = (1-Q[6])*h_liq_6 +
  Q[6]*h_vap_6` (same rewrite as CSL-0368). Valid EES syntax; no CoolSolve-only
  construct. No (T,H) property input pair exists in this file (no decision-D11
  rewrite needed).
- **2026-11-22 — level**: score 7 (equations 107 → 1; largest block 57 → 2;
  indexed state arrays → 1; ≥ 3 coupled components → 1; UA/effectiveness
  semi-empirical closures → 1; needs stored-solution guesses → 1) → 4, moved
  down one level to 3 (single-operating-point textbook example of moderate
  size; the card level) — docs/taxonomy.md §3 allows ±1.
- No source file enters the library; the work folder was deleted.

## Limitations and CoolSolve gaps

- Physical: one operating point with fixed UA and effectiveness values (no
  part load, no crystallisation check); the `Eff_d/c/e/a` outputs are
  diagnostics of the solved exchangers.
- CoolSolve: the native file is blocked by CS-GAP-LIBR-PK (LiBrSSC library not
  implemented; the `*_LiBrSSC` spellings are not known names of build
  0.5.0@b90fef3 and fail with the generic *Unknown or unsupported function*).
  The variant's `LMTD_F` call solves (a spurious *Unknown function 'LMTD_F'*
  warning is printed although the call evaluates correctly).

## Related models

- `CSL-0043` — single-effect LiBr chiller with imposed corner temperatures
  (internal closure, ASHRAE properties).
- `CSL-0368` — double-effect parallel-flow LiBr cycle, same UA-LMTD + LiBrSSC
  conventions (native blocked, `_coolsolve` variant).
