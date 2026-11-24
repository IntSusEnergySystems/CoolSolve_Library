# Double-effect parallel-flow LiBr-H2O absorption cycle (Herold ch. 7)

🟠 **Level 3 · Advanced** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0368`

<!-- Badges (copy exactly, see docs/taxonomy.md):
  🟢 **Level 1 · Introductory** | 🔵 **Level 2 · Intermediate** | 🟠 **Level 3 · Advanced** | 🔴 **Level 4 · Research**
  ⚙️ **Steady-state** | ⏱️ **Dynamic** | 🎯 **Optimisation** | 🧩 **Function library**
  ✅ **Verified** | ⚠️ **Runs (modified)** | ⛔ **Blocked** | ❌ **Failing** | 📄 **Documented only**
-->

Double-effect (two-lift) LiBr-water absorption chiller in the **parallel-flow**
configuration of Herold, Radermacher & Klein (2015), chapter 7: the weak
solution leaving the absorber is split, desorbed in parallel at the high
(`P_h`) and mid (`P_m`) pressure levels, and the high-pressure condenser is
internally coupled to the low-pressure desorber, so the driving heat is used
twice. The four external heat exchangers (high desorber, low condenser,
evaporator, absorber) are UA-LMTD models; the two internal solution heat
exchangers are effectiveness models. The native file calls the EES **LiBrSSC**
solution-property library (Yuan & Herold 2005), which CoolSolve does not
implement, and is therefore blocked; a faithful runnable variant
(`libr_double_effect_parallel_flow_coolsolve.eescode`) substitutes the
ASHRAE LiBr routines.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | Water (refrigerant), LiBr-H2O solution |
| **Size** | 171 equations (largest block: 100) |
| **Source** | [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/dbl_effect_p.ees), case study `dbl_effect_p.ees` |
| **Authors** | S. A. Klein / F-Chart Software (file); textbook: K. E. Herold, R. Radermacher, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — blocked by CS-GAP-LIBR-PK; the `_coolsolve` variant is verified against the EES stored solution (see `verification` field) |

## Problem statement

Textbook case study (ch. 7 of *Absorption Chillers and Heat Pumps*, Herold,
Radermacher & Klein, CRC Press, 2nd ed. 2015): compute the operating point of a
double-effect parallel-flow LiBr-H2O cycle driven by a 150 °C external heat
source, cooling water at 25 °C on absorber and condenser and a chilled water
stream entering the evaporator at 12 °C, with the external heat exchangers
sized by their UA and the two internal solution heat exchangers fixed by an
effectiveness of 50 %. Paraphrased; the problem text is copyrighted.

Inputs (design values of the example):

| Input | Value | Meaning |
|---|---|---|
| `m_dot[1]` | 1 kg/s | weak-solution flow at the pump inlet |
| `Eff_HX` | 0.5 | effectiveness of both solution heat exchangers |
| `m_dot[21]`, `T[21]` | 8 kg/s, 150 °C | external stream, high-pressure desorber |
| `m_dot[23]`, `T[23]` | 12 kg/s, 25 °C | external stream, absorber |
| `m_dot[25]`, `T[25]` | 14 kg/s, 25 °C | external stream, low-pressure condenser |
| `m_dot[27]`, `T[27]` | 20 kg/s, 12 °C | external stream, evaporator |
| `UA_d/c/e/a/cd` | 25/65/85/50/10 kW/K | sizes of the five heat exchangers |
| `Q[...]` | 0 or 1 | saturated-liquid/vapour states at the given points |

Outputs: the three pressure levels `P_l`, `P_m`, `P_h`, the solution
concentrations and all state points, the four external heat rates
`Q_dot_des2` (driving heat), `Q_dot_cond1`, `Q_dot_evap`, `Q_dot_abs`, and the
COP.

## Model

One operating point, solved as a simultaneous algebraic system (171 equations,
largest block 100). Mass and LiBr balances around each component; energy
balances on internal and external streams; rate equations `UA = Q_dot/LMTD`
with `LMTD_F` on the four external exchangers; effectiveness rate equations
`Q_dot = Eff_HX*C_dot_min*ΔT` on the two solution heat exchangers; isenthalpic
valves; ideal pump work from the solution specific volume. The pressure levels
are fixed by the saturated states `T[18]` (high condenser), `T[8]` (low
condenser) and `T[10]` (evaporator), and simultaneously by the solution
equilibria `Psat_LiBrSSC(T[1],x[1])` and `Psat_LiBrSSC(T[14],x[14])`.

Solution properties in the native file are the EES LiBrSSC library functions
`h_LiBrSSC`, `Psat_LiBrSSC`, `TSat_LiBrSSC`, `v_LiBrSSC` and the procedure
`Flash_LIBRSSC` (Yuan & Herold 2005 formulation); the refrigerant is pure
water (`Water`). The solution concentration `x[...]` is a **mass fraction**
(kg LiBr per kg solution; the stored solution annotates it `%`, the values are
fractions).

## How to run

The native file is **blocked**: CoolSolve does not implement the LiBrSSC
library (`h_LiBrSSC` fails with *Unknown or unsupported function*, register
CS-GAP-LIBR-PK).

The runnable variant is tested in the regression:

```bash
coolsolve ./libr_double_effect_parallel_flow_coolsolve.eescode
```

The variant needs guesses near the solution: its `.initials` file carries the
stored EES solution values (the solver's default guesses do not converge; the
native file's stored guesses fail with `MaxIterations` on the 100-variable
block). The two flash states add six auxiliary variables to the variant
(`x_liq_*`, `h_liq_*`, `h_vap_*`), not present in the original.

## Results

CoolSolve solution of the `_coolsolve` variant (SI units):

| Quantity | CoolSolve | EES stored | rel. diff |
|---|---:|---:|---:|
| `P_l` | 891.8 Pa | 885.9 Pa | 6.7e-03 |
| `P_m` | 4207.3 Pa | 4228.5 Pa | 5.0e-03 |
| `P_h` | 64099 Pa | 64549 Pa | 7.0e-03 |
| `x[1]` (weak solution) | 0.5266 | 0.5236 | 5.9e-03 |
| `x[14]` (strong solution) | 0.6193 | 0.6172 | 3.3e-03 |
| `Q_dot_des2` (driving heat) | 271.9 kW | 273.1 kW | 4.3e-03 |
| `Q_dot_cond1` (low condenser) | 189.9 kW | 193.4 kW | 1.8e-02 |
| `Q_dot_evap` | 356.9 kW | 362.0 kW | 1.4e-02 |
| `Q_dot_abs` | 438.9 kW | 441.8 kW | 6.4e-03 |
| `COP` | 1.313 | 1.326 | 9.8e-03 |

![Dühring diagram of the solution states](figures/libr_double_effect_parallel_flow_duhring.png)

Solution states of the variant in Dühring coordinates (temperature against
LiBr mass fraction): the weak solution at 52.7 % and the strong solution at
61.9 %, the high-pressure desorber outlet 14 at 144.7 °C, the refrigerant
(water) states at x = 0 on the left.

## Verification

The comparison concerns the **runnable variant** (the native file cannot run).
`compare_solution.py` against the EES stored solution of the original file
(unit conversion `--ees-units`, plus the `J/g` values hand-converted — tool
bug CS-BUG-COMPARE-JGK): **165 common variables, 122 differ (rtol=0.001); only
in EES: 5; only in CoolSolve: 6**. The 6 variables only in CoolSolve are the
variant's flash auxiliaries (`x_liq_*`, `h_liq_*`, `h_vap_*`); the 5 only in
EES are stale Variable-Information records of the original (`P`, `Q[11]`,
`Q[15]`, `SI`, `x`) that no equation uses. Maximum relative difference over
the common variables: **4.86e-02**, on the solution enthalpies `h[1]`/`h[2]`
(65.4 vs 68.7 kJ/kg). Excluding the nine solution enthalpies `h[1]`–`h[6]`,
`h[11]`–`h[16]` (which carry the reference-state offset between the ASHRAE
McNeely enthalpy and the LiBrSSC formulation), the largest differences are
`Q[6]` 3.82e-02 (the small flash quality at the absorber inlet, 0.00353 vs
0.00339), `UA_s2` 2.27e-02 and `Q[16]` 2.00e-02; on the main results: COP
9.78e-03, heat rates 4.3e-03–1.8e-02, concentrations 3.3e-03–5.9e-03.

All differences are attributed to the **property formulation**: the variant
uses the ASHRAE LiBr routines (Dühring relation, vapour pressure, McNeely
enthalpy) plus CoolProp water, where the original uses the Yuan & Herold 2005
LiBrSSC formulation plus EES water; solution enthalpies differ by up to 5 %
in absolute value (reference state and enthalpy of mixing), which shifts the
equilibrium temperatures, the desorbed vapour fractions and the flow split by
0.3–2 %. The energy balance closes in the variant (`err_energy` ≈ 1e-12 W) and
in the stored solution (−8e-16 kW).

## Source and attribution

- File: `Case_Study/dbl_effect_p.ees`, [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/dbl_effect_p.ees)
  (MIT, commit 5c703d0), EES X11.926; the stored `.eez` solution was used as
  reference. The same example is the `dbl_effect_p` case study distributed
  with the textbook.
- Textbook: K. E. Herold, R. Radermacher, S. A. Klein, *Absorption Chillers
  and Heat Pumps*, 2nd ed., CRC Press, 2015, chapter 7 (parallel-flow double
  effect). The book text is copyrighted; nothing of it is reproduced here.
- File credits: S. A. Klein / F-Chart Software. No personal data.

## Conversion log

- **2026-11-21 — import**: extracted from the `.eez` companion of the
  ees-examples row with `tools/ees_extract.py` (EES X11.926, RTF equations
  decoded; the decoded equations match the plain-text `.ees` of the
  repository). Unit system `SI C kPa kJ mass` converted by hand to
  SI-°C-Pa-J: pressures ×1000 (kPa → Pa), heat rates, enthalpies, UA and
  capacitances ×1000 (kJ → J); the input `P=101.3 [kPa]` of the `cp` call
  became 101300 Pa. `$TabStops`, the `{Press F2 to solve.}` line and the
  download-URL comment dropped; typo comments fixed ("wate"/"desorberr",
  "blance" → balance). Unit annotations updated (kg/sec → kg/s, kW/K → W/K)
  with the original values kept in the comments.
- **2026-11-21 — decision D11**: the two `(T,H)` quality calls of the original
  (`q[9]=Quality(Water,h=h[9],T=T[9])`, `Q[19]=Quality(Water,h=h[19],T=T[19])`)
  were rewritten as `(P,H)` calls (`P=P_l`, `P=P_m` of the same states,
  decision D11), in the native file and in the variant.
- **2026-11-21 — `_coolsolve` variant** (only what CS-GAP-LIBR-PK forces):
  `h_LiBrSSC(T,X)` → `H_LIBR('SI',T,X*100)*1000` (ASHRAE/McNeely enthalpy,
  mass % in, kJ/kg out); `Psat_LiBrSSC(T,X)` → `P_LIBR('SI',T,X*100)*1000`;
  `TSat_LiBrSSC(P,x)` → `T_LIBR('SI',P/1000,x*100)`; `v_LiBrSSC(T,X)` →
  `1/density(LiBr,T=T,C=X*100)` (CoolProp INCOMP::LiBr density; LiBrSSC
  specific volumes agree to 2.9e-03–4.6e-03 relative, see `v[1]`/`v[11]` in
  the comparison); `CALL Flash_LIBRSSC(h,P,x:Q,T)` → three equations per flash:
  liquid concentration `x_liq = x/(1-Q)` (the flashed liquid is richer than
  the feed; this reproduces the stored-solution behaviour where `T[16]`
  78.2 °C > `T16f` 76.4 °C, the saturation temperature of the feed),
  equilibrium temperature `T = T_LIBR(P,x_liq)`, and energy balance
  `h = (1-Q)*h_liq + Q*h_vap` with the saturated-water-vapour enthalpy at the
  flash pressure. The two diagnostics `T15f`/`T16f` become `T_LIBR` calls.
  Valid EES syntax; no CoolSolve-only construct.
- **2026-11-21 — level**: score 7 (equations 171 → 1; largest block 100 → 2;
  indexed state arrays → 1; ≥ 3 coupled components → 1; UA/effectiveness
  semi-empirical closures → 1; needs stored-solution guesses → 1) → 4, moved
  down one level to 3 (single-operating-point textbook case study of moderate
  size; the card level) — docs/taxonomy.md §3 allows ±1.
- No source file enters the library; the work folder was deleted.

## Limitations and CoolSolve gaps

- Physical: one operating point with fixed UA and effectiveness values (no
  off-design); the LiBrSSC-based results are the reference, the shipped
  variant differs by the property formulation (up to ~2 % on the heat rates,
  see Verification); `LMTD_F` of the desorber has `T[21]-T[14] > 0` only near
  the solution (150 °C source against a 144.7 °C outlet).
- CoolSolve gap blocking the **native file** (and hence listed in
  `missing_features`): **CS-GAP-LIBR-PK** — the EES LiBr-H2O solution
  libraries (`LiBrH2O` of Pátek & Klomfar; `LiBrSSC` of Yuan & Herold 2005)
  are not implemented; `h_LiBrSSC`/`v_LiBrSSC`/`Flash_LIBRSSC` fail with
  *Unknown or unsupported function*. The ASHRAE routines
  `X_LIBR`/`H_LIBR`/`T_LIBR`/`P_LIBR` are available and used by the variant.
  Tool bug noted (not blocking): `compare_solution.py --ees-units` does not
  convert `J/g` units (CS-BUG-COMPARE-JGK, worked around by hand).

## Related models

- `CSL-0388` *absorption_zero_order_double_effect*: the property-free zero-order (endoreversible)
  double-effect model of the same machine — conductance heat rates and the second-law closure instead of
  LiBr-H2O property calls (with the single-effect Example 2.2 as a variant file).

- `CSL-0043` *libr_water_absorption_chiller*: the single-effect LiBr-H2O
  absorption chiller of the library (ASHRAE routines, same working pair);
  this model is its double-effect, parallel-flow extension with UA external
  exchangers and effectiveness internal exchangers (see Niche).
- CoolSolve example `examples/water_libr.eescode` (ASHRAE LiBr routines, the
  test case of CS-GAP-FLUIDS-ABS).
- `CSL-0371` *libr_heat_transformer*: the single-stage LiBr-H2O heat
  transformer (Herold ex. 6.3); reuses this model's ASHRAE-routine rewrite
  pattern for the blocked LiBrSSC calls and the same flash-equation treatment.
- `CSL-0373` *libr_nh3_combined_triple_effect*: the combined LiBr + NH3
  triple-effect cycle (Herold ex. 10.2b); reuses this model's ASHRAE-routine
  rewrite pattern for the blocked LiBrSSC calls and the same flash-equation
  treatment.

## Niche

Compared with `CSL-0043` (single-effect exercise with fixed temperatures and
a 75 % solution HX), this model adds: the **double effect** (two desorbers at
`P_h`/`P_m`, the high condenser internally coupled to the low desorber, hence
COP > 1.3 against ~0.75), the **parallel-flow** solution routing with its
splitter/valve network, **UA-LMTD closures** on all four external exchangers
(the operating point, including the pressure levels, follows from the exchanger
sizes) and **effectiveness closures** on the two internal solution HXs, plus
two flash states (absorber inlet, low-pressure desorber inlet) treated as
two-phase LiBr-water flashes.
- `CSL-0387` *libr_single_effect_ua_exchangers*: the single-effect LiBr-H2O
  cycle of Herold ex 6.2, same UA-LMTD/effectiveness closure family and the
  same native-blocked/LiBrSSC + `_coolsolve`-variant treatment.
