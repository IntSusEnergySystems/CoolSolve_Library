# Single-stage LiBr-H2O heat transformer (Herold ex. 6.3)

🟠 **Level 3 · Advanced** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0371`

<!-- Badges (copy exactly, see docs/taxonomy.md):
  🟢 **Level 1 · Introductory** | 🔵 **Level 2 · Intermediate** | 🟠 **Level 3 · Advanced** | 🔴 **Level 4 · Research**
  ⚙️ **Steady-state** | ⏱️ **Dynamic** | 🎯 **Optimisation** | 🧩 **Function library**
  ✅ **Verified** | ⚠️ **Runs (modified)** | ⛔ **Blocked** | ❌ **Failing** | 📄 **Documented only**
-->

Single-stage LiBr-water **heat transformer** (absorption heat pump of type II):
waste heat at about 120 °C drives the desorber at the **low** pressure, and the
absorber — coupled to the evaporator at the **high** pressure — delivers useful
heat at the highest temperature of the cycle (about 154 °C), while the
condenser and the refrigerant pump close the refrigerant loop at 30–55 °C.
The four external heat exchangers (desorber, condenser, evaporator, absorber)
are UA-LMTD models, the solution heat exchanger an effectiveness model, and
the highest absorber temperature is estimated with an adiabatic absorption
section. The native file calls the EES **LiBrSSC** solution-property library
(Yuan & Herold 2005), which CoolSolve does not implement, and is therefore
blocked; a faithful runnable variant (`libr_heat_transformer_coolsolve.eescode`)
substitutes the ASHRAE LiBr routines.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | Water (refrigerant), LiBr-H2O solution |
| **Size** | 106 equations (largest block: 61) |
| **Source** | [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex6_3.ees), exercise `ex6_3.ees` |
| **Authors** | S. A. Klein / F-Chart Software (file); textbook: K. E. Herold, R. Radermacher, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — blocked by CS-GAP-LIBR-PK; the `_coolsolve` variant is verified against the EES stored solution (see `verification` field) |

## Problem statement

Textbook exercise (section 6.3 of *Absorption Chillers and Heat Pumps*,
Herold, Radermacher & Klein, CRC Press, 2nd ed. 2015, Table 6.8 data): compute
the operating point of a single-stage LiBr-H2O heat transformer upgrading waste
heat: an external stream enters the desorber at 120 °C, another enters the
absorber at 135 °C and leaves at the upgraded temperature, cooling water
enters the condenser at 30 °C and a third stream the evaporator at 120 °C.
The external heat exchangers are sized by their UA and the solution heat
exchanger by an effectiveness of 0.9. Paraphrased; the problem text is
copyrighted.

Inputs (design values of the example):

| Input | Value | Meaning |
|---|---|---|
| `m_dot[6]` | 1 kg/s | solution flow through the solution pump |
| `m_dot[11]`/`T[11]` | 4 kg/s, 135 °C | external stream, absorber (upgraded heat) |
| `m_dot[13]`/`T[13]` | 4 kg/s, 120 °C | external stream, desorber (waste heat) |
| `m_dot[15]`/`T[15]` | 4 kg/s, 120 °C | external stream, evaporator |
| `m_dot[17]`/`T[17]` | 4 kg/s, 30 °C | external stream, condenser (cooling) |
| `UA_d/c/e/a` | 25/10/15/10 kW/K | sizes of the four external heat exchangers |
| `Eff_Hx` | 0.9 | effectiveness of the solution heat exchanger |
| `Q[...]` | 0 or 1 | saturated-liquid/vapour states at the given points |

Outputs: the two pressure levels `P_low`, `P_high`, all state points, the four
external heat rates `Q_dot_d` (waste heat in), `Q_dot_a` (upgraded heat out),
`Q_dot_c`, `Q_dot_e`, and the COP (defined here as `Q_dot_a/(Q_dot_e+Q_dot_d)`).

## Model

One operating point, solved as a simultaneous algebraic system (106 equations,
largest block 61). Mass and LiBr balances around each component; energy
balances on internal and external streams; rate equations `UA = Q_dot/LMTD`
with `LMTD_F` on the four external exchangers; the effectiveness rate equation
`Q_dot_hx = Eff_Hx*C_dot_min*ΔT` on the solution heat exchanger; isenthalpic
solution valve; ideal pump work from the solution specific volume. The pressure
levels follow from the saturated water states `T[8]` (condenser exit, `P_low`)
and `T[10]` (evaporator exit, `P_high`). A last block estimates the highest
absorber temperature with an adiabatic absorption section (state 20) and gives
the diagnostics `err_mass_abs`, `err_LiBr_abs`, `err_energy` and the
circulation ratio `f`.

Solution properties in the native file are the EES LiBrSSC library functions
`h_LiBrSSC`, `TSat_LiBrSSC`, `v_LiBrSSC` and the procedure `Flash_LIBRSSC`
(Yuan & Herold 2005 formulation); the refrigerant is pure water (`Water`).
The solution concentration `x[...]` is a **mass fraction** (the stored solution
annotates it `%`, the values are fractions). The file has no `(T,H)` property
call (nothing to rewrite under decision D11).

## How to run

The native file is **blocked**: CoolSolve does not implement the LiBrSSC
library (`h_LiBrSSC` fails with *Unknown or unsupported function*, register
CS-GAP-LIBR-PK).

The runnable variant is tested in the regression:

```bash
coolsolve ./libr_heat_transformer_coolsolve.eescode
```

It runs with the default settings. Its `.initials` are **not** the stored EES
solution: from those the solver walks away to an unphysical branch (all four
heat rates negative; a chiller-like root at `P_low` ≈ 3.5 kPa also exists for
these equations). The shipped guesses come from a bootstrap solve of the same
equations with `P_low`/`P_high` fixed at the stored values (work folder,
deleted); from there the default Newton converges to the physical root. The
solution-valve flash adds three auxiliary variables to the variant
(`x_liq_1`, `h_liq_1`, `h_vap_1`), not present in the original.

## Results

CoolSolve solution of the `_coolsolve` variant (SI units):

| Quantity | CoolSolve | EES stored | rel. diff |
|---|---:|---:|---:|
| `P_low` | 15.879 kPa | 15.784 kPa | 6.0e-03 |
| `P_high` | 105.07 kPa | 105.43 kPa | 3.4e-03 |
| `T[3]` (absorber exit) | 153.47 °C | 153.90 °C | 2.8e-03 |
| `T[20]` (absorber maximum) | 164.49 °C | 164.01 °C | 3.0e-03 |
| `x[1]` (weak solution) | 0.5942 | 0.5943 | <1e-3 |
| `x[4]` (strong solution) | 0.6499 | 0.6398 | 1.6e-02 |
| `Q_dot_d` (waste heat) | 185.69 kW | 185.42 kW | 1.5e-03 |
| `Q_dot_a` (upgraded heat) | 184.66 kW | 184.40 kW | 1.4e-03 |
| `Q_dot_c` | 189.38 kW | 188.43 kW | 5.0e-03 |
| `Q_dot_e` | 188.29 kW | 187.35 kW | 5.0e-03 |
| `COP` | 0.4938 | 0.4947 | 1.8e-03 |
| `f` (circulation ratio) | 12.99 | 13.06 | 5.3e-03 |

![Dühring diagram of the solution states](figures/libr_heat_transformer_duhring.png)

Solution states of the variant in Dühring coordinates (temperature against
LiBr mass fraction) on the two equilibrium lines `P_low` (blue) and `P_high`
(red): the desorber runs on the low line (states 1, 6), the absorber on the
high line (states 3, 20), states 2 and 4 leave the solution heat exchanger
subcooled, and the water states 7, 8, 10 sit at x = 0. The shaded band is the
45–75 % validity range of the ASHRAE Dühring relation; all states of the
cycle are inside it.

## Verification

The comparison concerns the **runnable variant** (the native file cannot run).
`compare_solution.py` against the EES stored solution of the original file
(unit conversion `--ees-units`): **106 common variables, 54 differ
(rtol=0.001); only in EES: 8; only in CoolSolve: 3**. The 3 variables only in
CoolSolve are the variant's flash auxiliaries (`x_liq_1`, `h_liq_1`,
`h_vap_1`); the 8 only in EES are stale Variable-Information records of the
original (`h[11]`, `h[12]`, `h[13]`, `h[17]`, `h[18]`, `m_dot[18]`, `SI`,
`x[18]` — no equation of the file uses them). The stored record of `cp`
carries no unit, so the tool cannot convert it (4.18495 kJ/kg-K against
4184.95 J/kg-K, the values agree); it is excluded from the maximum. Maximum
relative difference over the comparable variables: **4.46e-02**, on
`m_dot[19]` (the adiabatic-section vapour inflow, 0.01058 vs 0.01108 kg/s);
the solution enthalpies `h[1]`–`h[6]`, `h[20]` differ by 1.4e-02–2.1e-02
(reference-state offset between the ASHRAE McNeely enthalpy and the LiBrSSC
formulation), `Q_dot_hx`/`UA_s` by 2.4e-02–3.4e-02; on the main results: COP
1.8e-03, the four external heat rates 1.4e-03–5.0e-03, the pressure levels
3.4e-03 and 6.0e-03, the concentrations below 1.6e-02.

All differences are attributed to the **property formulation**: the variant
uses the ASHRAE LiBr routines (Dühring relation, McNeely enthalpy) plus
CoolProp water, where the original uses the Yuan & Herold 2005 LiBrSSC
formulation plus EES water. The energy balance closes in the variant
(`err_energy` ≈ −3e-10 W) and in the stored solution (2.0e-13 kW).

**ASHRAE validity at the absorber** (heat transformers run hotter than
chillers): the quoted ranges of the ASHRAE routines are X 45…75 % for the
Dühring relation (`T_LIBR`), X 40…70 % and T 15.6…165.6 °C for the enthalpy
(`H_LIBR`), documented but not enforced (CoolSolve Language Reference,
*LiBr-H2O solutions*). At the absorber: `T[3]` = 153.5 °C at x = 59.4 % and
the adiabatic estimate `T[20]` = 164.5 °C at x = 63.6 % — all inside the
ranges, `T[20]` being 1.1 K below the 165.6 °C upper limit of the enthalpy
fit (states 4–6 at 111–153 °C, 59–65 % are well inside). No state is outside
a validity range in the shipped solution.

## Source and attribution

- File: `Case_Study/ex6_3.ees`, [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex6_3.ees)
  (MIT, commit 5c703d0), EES X11.926; the stored `.eez` solution was used as
  reference. The same example is the section 6.3 exercise distributed with
  the textbook.
- Textbook: K. E. Herold, R. Radermacher, S. A. Klein, *Absorption Chillers
  and Heat Pumps*, 2nd ed., CRC Press, 2015, section 6.3 (single-stage heat
  transformer). The book text is copyrighted; nothing of it is reproduced here.
- File credits: S. A. Klein / F-Chart Software. No personal data.

## Conversion log

- **2026-11-21 — import**: extracted from the `.eez` companion of the
  ees-examples row with `tools/ees_extract.py` (EES X11.926, RTF equations
  decoded; the decoded equations match the plain-text `.ees` of the
  repository). Unit system `SI C kPa kJ mass` converted by hand to
  SI-°C-Pa-J: the input `P=101.3 [kPa]` of the `cp` call became 101300 Pa and
  the four UA values 25/10/15/10 kW/K became 25000/10000/15000/10000 W/K;
  every other equation is homogeneous (pressures ×1000, enthalpies and heat
  rates ×1000 drop out of the balances). `$Tabstops`, the `{Press F2 to
  solve.}` line and the download-URL comment dropped. The trailing
  `{$NC$UA_d=Q_dot_d/LMTD_dUA_e=Q_dot_e/LMTD_e}` no-calculate directive was
  dropped: it re-disabled two equations that their sections already state
  (dead lines, no effect on the solution). The licence tag `{$ID$…}` and the
  display tags `{$PX$144}`, `{$ST$ON}` were removed by the extractor. The
  lower-case `p[3]` of the original was normalized to `P[3]` (EES and
  CoolSolve are case-insensitive). Typo comments fixed ("wate" → water);
  unit annotations updated (kg/sec → kg/s, kW/K → W/K) with the original
  values kept in the comments.
- **2026-11-21 — `_coolsolve` variant** (only what CS-GAP-LIBR-PK forces):
  `h_LiBrSSC(T,X)` → `H_LIBR('SI',T,X*100)*1000` at the six solution
  enthalpies `h[2]`, `h[3]`, `h[4]`, `h[5]`, `h[6]`, `h[20]`;
  `TSat_LiBrSSC(P,x)` → `T_LIBR('SI',P/1000,x*100)` at `T[3]`, `T[6]`, `T[20]`
  and the diagnostic `T4f`; `v_LiBrSSC(T,X)` →
  `1/density(LiBr,T=T,C=X*100)` (CoolProp INCOMP::LiBr density; the stored
  `v[6]` agrees to 4.1e-03); `CALL Flash_LIBRSSC(h[1],P_low,x[1]:Q[1],T[1])` →
  four equations: liquid concentration `x_liq_1 = x[1]/(1-Q[1])` (the flashed
  liquid is richer than the feed), equilibrium temperature
  `T[1] = T_LIBR(P_low, x_liq_1)`, saturated-liquid enthalpy `h_liq_1`, and
  energy balance `h[1] = (1-Q[1])*h_liq_1 + Q[1]*h_vap_1` with the
  saturated-water-vapour enthalpy at `P_low` (this reproduces the stored
  `Q[1]` = 0.0138 to 2.0e-02). Valid EES syntax; no CoolSolve-only construct.
- **2026-11-21 — guesses**: the `.initials` of the variant are the solution of
  a bootstrap solve (same equations, `P_low`/`P_high` fixed at the stored
  values); from the stored EES values themselves the solver escapes to an
  unphysical branch (see How to run). The native file ships no `.initials`
  (it cannot run).
- **2026-11-21 — level**: score 7 (equations 106 → 1; largest block 61 → 2;
  indexed state arrays → 1; ≥ 3 coupled components → 1; UA/effectiveness
  semi-empirical closures → 1; needs bootstrap guesses → 1) → 4, moved down
  one level to 3 (single-operating-point textbook exercise of moderate size;
  the card level) — docs/taxonomy.md §3 allows ±1.
- No source file enters the library; the work folder was deleted.

## Limitations and CoolSolve gaps

- Physical: one operating point with fixed UA and effectiveness values (no
  off-design); the LiBrSSC-based results are the reference, the shipped
  variant differs by the property formulation (up to ~3 % on the SHX duty,
  see Verification); the equations admit a second, unphysical root, so the
  shipped guesses matter (see How to run).
- CoolSolve gap blocking the **native file** (and hence listed in
  `missing_features`): **CS-GAP-LIBR-PK** — the EES LiBr-H2O solution
  libraries (`LiBrH2O` of Pátek & Klomfar; `LiBrSSC` of Yuan & Herold 2005)
  are not implemented; `h_LiBrSSC`/`v_LiBrSSC`/`Flash_LIBRSSC` fail with
  *Unknown or unsupported function*. The ASHRAE routines `H_LIBR`/`T_LIBR`
  are available and used by the variant.

## Related models

- `CSL-0043` *libr_water_absorption_chiller*: the single-effect LiBr-H2O
  absorption **chiller** (ASHRAE routines, same working pair); this model inverts
  the pressure roles: the desorber sits at the low pressure and the
  absorber/evaporator pair at the high one (see Niche).
- `CSL-0368` *libr_double_effect_parallel_flow*: the double-effect chiller of
  the same source collection; same ASHRAE-routine rewrite pattern for the
  blocked LiBrSSC calls (reused here) and the same flash-equation treatment.

## Niche

A **cycle class absent from the library so far**: the heat transformer
(absorption heat pump type II), i.e. the temperature-lift machine. Compared
with `CSL-0043` (single-effect chiller, fixed temperatures) and `CSL-0368`
(double-effect chiller), this model swaps the pressure roles — desorber at
`P_low` on waste heat, absorber and evaporator together at `P_high`, so the
absorber delivers heat at the highest temperature (153 °C from a 120 °C
source) — and its COP is about 0.5, referenced to both `Q_dot_e + Q_dot_d`.
It adds the absorber-side UA closure against the adiabatic-absorber maximum
temperature (state 20) and a solution valve that flashes at the desorber
inlet (`Q[1]` > 0), the mirror image of the chiller's pump inlet.
