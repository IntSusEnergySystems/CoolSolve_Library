# Combined LiBr-H2O + NH3-H2O triple-effect absorption cycle (Herold ex 10.2b)

🔴 **Level 4 · Research** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0373`

<!-- Badges (copy exactly, see docs/taxonomy.md):
  🟢 **Level 1 · Introductory** | 🔵 **Level 2 · Intermediate** | 🟠 **Level 3 · Advanced** | 🔴 **Level 4 · Research**
  ⚙️ **Steady-state** | ⏱️ **Dynamic** | 🎯 **Optimisation** | 🧩 **Function library**
  ✅ **Verified** | ⚠️ **Runs (modified)** | ⛔ **Blocked** | ❌ **Failing** | 📄 **Documented only**
-->

Two working pairs in one triple-effect cycle (Herold, Radermacher & Klein 2015,
example 10.2b): a **single-effect LiBr-H2O top stage** whose desorber heat
`Q_dot_d` is supplied externally and whose whole rejected heat
(condenser + absorber + rectifier of the bottom stage: `Q_dot_cond + Q_dot_abs
+ Q_dot_rect`) is **internally coupled to a single-stage NH3-H2O bottom
stage**, so the driving heat is used twice and refrigeration is produced at two
temperature levels (LiBr evaporator at 4 °C, NH3 evaporator at 0 °C). The
coupling closes through the temperatures: both NH3-H2O heat-rejection states
(`T[30]` condenser, `T[21]` absorber) sit at the LiBr desorber temperature
`T[4]` = 80 °C. The overall coefficient of performance is
`COP_triple = (Q_dot_e + Q_dot_evap)/Q_dot_des` ≈ 1.25.

The native file calls the EES **LiBrSSC** solution-property library (Yuan &
Herold 2005) and the EES fluid **Steam_NBS**, neither of which CoolSolve
implements: it is blocked. A faithful runnable variant
(`libr_nh3_combined_triple_effect_coolsolve.eescode`) substitutes the ASHRAE
LiBr routines, the CoolProp LiBr density and Water, and keeps the NH3-H2O
calls unchanged.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | Water and LiBr-H2O solution (top stage), NH3-H2O (bottom stage) |
| **Size** | 190 equations (largest block: 36) |
| **Source** | [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex10_2_mixed.ees), case study `ex10_2_mixed.ees` |
| **Authors** | S. A. Klein / F-Chart Software (file); textbook: K. E. Herold, R. Radermacher, S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@e7e814d — blocked by CS-GAP-LIBR-PK and CS-GAP-FLUIDS-STEAM-NBS; the `_coolsolve` variant is verified against the EES stored solution (see `verification` field) |

## Problem statement

Textbook example 10.2b (end of chapter 10 of *Absorption Chillers and Heat
Pumps*, Herold, Radermacher & Klein, CRC Press, 2nd ed. 2015): combine the
chapter 7 LiBr-H2O single-effect cycle with the chapter 9 NH3-H2O single-stage
cycle so that the heat rejected by the NH3-H2O stage drives nothing and the
LiBr-H2O desorber receives the external driving heat once, while the NH3-H2O
condenser, absorber and rectifier reject their heat inside the LiBr-H2O
desorber. Paraphrased; the problem text is copyrighted.

Inputs (design values of the example):

| Input | Value | Meaning |
|---|---|---|
| `m_dot[1]` | 1 kg/s | LiBr weak-solution flow at the pump inlet |
| `Eff_Hx` | 0.64 | effectiveness of the LiBr solution heat exchanger |
| `T[10]`, `T[1]`, `T[8]`, `T[4]` | 4/35/35/80 °C | LiBr evaporator, absorber, condenser, desorber temperatures |
| `T[33]` | 0 °C | NH3 evaporator exit temperature |
| `x[29]` | 0.9996 | NH3 mass fraction at the rectifier exit |
| `DELTAx` | 0.1 | NH3 mass-fraction difference across the generator |
| `eta_pump`, `epsilon_shx`, `epsilon_sc` | 1.0/0.8/0.8 | NH3 pump efficiency, solution-HX and condensate-precooler effectiveness |

Outputs: the LiBr pressure levels (`Phigh` ≈ 5.63 kPa, `Plow` ≈ 0.81 kPa), the
NH3 pressure levels (`P_high` ≈ 4.14 MPa, `P_low` ≈ 0.42 MPa), all state
points, the component heat rates and the three COPs (`COP` of the LiBr stage,
`COP_1`/`COP_2` of the NH3 stage, `COP_triple` of the combined cycle).

## Model

One operating point, solved as a simultaneous algebraic system (190 equations,
largest block 36). The LiBr stage (states 1–10): mass and LiBr balances,
energy balances on every component, an effectiveness solution heat exchanger
(with `Lmtds`/`UAs` computed), isenthalpic valves, an ideal pump; the pressure
levels are fixed simultaneously by the water saturation states and by the
solution equilibria `LiBrSSCp(T[4],x[4])`, `LiBrSSCp(T[1],x[1])`. The state-5→6
flash after the solution valve is a `CALL LiBrSSCflash` procedure in the
original. The NH3 stage (states 21–34): mass and ammonia balances, energy
balances, effectiveness solution HX (`Min()` = smaller of the two capacitance
rates) and condensate precooler, a rectifier, two isenthalpic valves, one
pump; each state point is fixed by three NH3H2O properties. The two stages are
coupled by `Q_dot_d = Q_dot_cond + Q_dot_abs + Q_dot_rect` and
`T[30] = T[21] = T[4]`.

Solution properties in the native file are the EES LiBrSSC library functions
`LiBrSSCh`, `LiBrSSCp`, `LiBrSSCT`, `LiBrSSCv` and the procedure
`LiBrSSCflash` (Yuan & Herold 2005 formulation; the solution concentration
`x[...]` is a **mass percentage** and the LiBrSSC calls divide it by 100), the
EES fluid `Steam_NBS` for one refrigerant quality call, and the EES NH3H2O
mixture (mass fraction 0–1) for the bottom stage.

## How to run

The native file is **blocked**: CoolSolve does not implement the LiBrSSC
library (`LiBrSSCp` fails with *Unknown or unsupported function*, register
CS-GAP-LIBR-PK) nor the EES fluid `Steam_NBS` (*Unknown fluid*, register
CS-GAP-FLUIDS-STEAM-NBS).

The runnable variant is tested in the regression:

```bash
coolsolve ./libr_nh3_combined_triple_effect_coolsolve.eescode
```

The variant needs guesses near the solution: its `.initials` file carries the
stored EES solution values (converted to SI). With the solver default guesses
the LiBr flash block does not start (`Xl6b = x[6]/(1-q6b)/100` divides by
`1-q6b` = 0 at the default guess `q6b = 1`). Solve time ≈ 25 s (the NH3H2O
property calls dominate). The flash state adds five auxiliary variables to the
variant (`Xl6b`, `hl6b`, `hv6b`, plus `q6b`/`T6b`, which the original already
has as procedure outputs), not present in the original.

## Results

CoolSolve solution of the `_coolsolve` variant (SI units):

| Quantity | CoolSolve | EES stored | rel. diff |
|---|---:|---:|---:|
| `Phigh` (LiBr condenser/desorber) | 5.6290 kPa | 5.6291 kPa | 7.3e-06 |
| `Plow` (LiBr evaporator) | 0.8135 kPa | 0.8135 kPa | 4.4e-05 |
| `x[1]` (weak solution) | 56.30 % | 56.13 % | 3.1e-03 |
| `x[4]` (strong solution) | 60.80 % | 60.70 % | 1.6e-03 |
| `Q_dot_d` (driving heat) | 237.4 kW | 239.8 kW | 1.0e-02 |
| `Q_dot_e` (LiBr evaporator) | 174.7 kW | 178.0 kW | 1.9e-02 |
| `COP` (LiBr stage) | 0.7359 | 0.7422 | 8.5e-03 |
| `P_high` / `P_low` (NH3 stage) | 4.140 / 0.4226 MPa | 4.172 / 0.4230 MPa | 7.8e-03 / 1.1e-03 |
| `Q_dot_des` (NH3 desorber) | 184.6 kW | 185.2 kW | 3.2e-03 |
| `Q_dot_evap` (NH3 evaporator) | 51.0 kW | 52.8 kW | 3.4e-02 |
| `m_dot[21]` (NH3 solution flow) | 0.425 kg/s | 0.434 kg/s | 2.1e-02 |
| `COP_2` (NH3 stage) | 0.2762 | 0.2851 | 3.1e-02 |
| `COP_triple` (combined) | 1.2226 | 1.2464 | 1.9e-02 |

![State points of the combined cycle: LiBr top stage in Dühring coordinates, NH3 bottom stage in T-x](figures/libr_nh3_combined_triple_effect_states.png)

Left: the LiBr top stage — the weak solution (56.3 %) is pumped from the
absorber (35 °C) to the desorber outlet (80 °C, 60.8 %) and flashed to 44.4 °C
at the absorber pressure; the refrigerant (water) states at x = 0: desorber
vapour 70.3 °C, condenser 35 °C, evaporator 4 °C. Right: the NH3 bottom stage —
the rich solution (25.0 % ammonia) is pumped, preheated in the solution HX to
172.7 °C and desorbed; the generator vapour (73.0 %) is rectified to 99.96 %
ammonia, condensed at 80 °C (the LiBr desorber temperature), subcooled in the
precooler and evaporated at 0 °C; the poor solution (15.0 %) returns through
the solution HX and the valve to the absorber.

## Verification

The comparison concerns the **runnable variant** (the native file cannot run).
`compare_solution.py` against the EES stored solution of the original file
(reference values hand-converted to SI; the `J/g` and `kW/C` units are not
converted by the tool's `--ees-units`, bug CS-BUG-COMPARE-JGK): **190 common
variables, 125 differ (rtol=0.001); only in EES: 20; only in CoolSolve: 0**.
The 20 EES-only entries are stale Variable-Information records of the original
(`T`/`h`/`m_dot` 11–18, left over from an earlier state numbering; no equation
uses them).

As printed, the two largest differences are non-physical: `checkQ` 1.00e+00
(4.1e-4 W against 2.9e-11 W — both residuals of the whole-cycle balance on
≈2.4e5 W, i.e. closed to 1.4e-9 relative) and `v1` 9.99e-01 (the original
stores the pump-inlet specific volume ×1000 in cc/g, the variant keeps m³/kg:
0.6117 against 6.108e-4, a factor exactly 1000; the densities themselves agree
to 3.5e-03). Excluding those two variables and the absolute enthalpies that
carry a property reference-state offset (`h[1]`–`h[6]`, `hl6b`: ASHRAE/McNeely
vs LiBrSSC solution enthalpy; `hv6b`: the LiBrSSC library's internal water
formulation; `h[21]`–`h[34]`: the NH3H2O reference-state difference, see
`CSL-0372`), the maximum relative difference over the common variables is
**6.61e-02** on `T[32]`/`DELTAt_glide` (−0.414 against −0.387 °C, i.e. 0.027 K
on the evaporator temperature glide). The main results are in the table above:
COPs 0.85e-02–3.1e-02, heat rates 3.2e-03–3.4e-02, concentrations 1.6e-03–5.1e-02
(`Q[6]`/`q6b` 6.3e-02, the small flash quality 0.00479 vs 0.00449), pressures
7.8e-03 max (the known NH3H2O bubble-pressure difference, ≈4 % in EES, shows
here as 0.78 % on `P_high`), the state-point temperatures 5.4e-03 max
(`T[32]`/`DELTAt_glide` 6.6e-02 relative being the quoted maximum: 0.027 K
absolute).

All differences are attributed to the **property backend**: the variant uses
the ASHRAE LiBr routines (Dühring relation, vapour pressure, McNeely enthalpy)
plus CoolProp water where the original uses the Yuan & Herold 2005 LiBrSSC
formulation plus EES water, and CoolProp's IAPWS G4-01 NH3H2O where the
original uses EES's Ibrahim & Klein formulation (the same deviations as the
library models `CSL-0368` and `CSL-0372`, imported from the sibling examples
of the same chapter). The whole-cycle energy balance closes in CoolSolve
(`checkQ` ≈ 4e-4 W) and in the stored solution (2.9e-11 W).

## Source and attribution

- File: `Case_Study/ex10_2_mixed.ees`, [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex10_2_mixed.ees)
  (MIT, commit 5c703d0), EES X11.926; the stored `.eez` solution was used as
  reference. The same example is the example 10.2b of the textbook case
  studies distributed with the book.
- Textbook: K. E. Herold, R. Radermacher, S. A. Klein, *Absorption Chillers
  and Heat Pumps*, 2nd ed., CRC Press, 2015, example 10.2b (combined
  LiBr/NH3 triple effect). The book text is copyrighted; nothing of it is
  reproduced here.
- File credits: S. A. Klein / F-Chart Software. No personal data.

## Conversion log

- **2026-11-21 — import**: extracted from the `.eez` companion of the
  ees-examples row with `tools/ees_extract.py` (EES X11.926, plain-text
  equations, 211 variable records of which 20 are stale, no lookup/parametric
  tables). Unit system `SI C kPa kJ mass` converted by hand to SI-°C-Pa-J:
  pressures ×1000 (kPa → Pa), enthalpies and heat rates ×1000 (kJ → J, the
  stored `J/g` and `kW/C` reference values likewise — tool bug
  CS-BUG-COMPARE-JGK). The pump-work equation
  `P_dot_work=m_dot[1]*v1*(Phigh-Plow)/1000[W/kW]` loses its `/1000` (kPa
  pressures → Pa; `v1` keeps its cc/g value in the original, m³/kg in the
  variant). `$UnitSystem`, `$TabStops 0.2 4 in` and the `{Press F2 to solve
  this problem.}` line dropped; no Diagram-window/animation lines beyond the
  removed tags (`{$ID$…}`, `{$PX$144}`, `{$ST$ON}`).
- **2026-11-21 — comments**: English as in the original; comment typos fixed
  (*eficency* → efficiency, *efectiveness* → effectiveness, *equlibrium* →
  equilibrium); the rectifier ammonia balance, labelled "energy balance" in
  the original, is annotated as ammonia balance; the state-27 comment
  ("assumed to be saturated liquid" with `Q[27]=1`) annotated as saturated
  vapour.
- **2026-11-21 — native file kept blocked**: the `LiBrSSC*` call lines are
  kept exactly as in the original (the LiBrSSC library functions return kPa,
  kJ/kg and m³/kg in the EES library convention and are not evaluated by
  CoolSolve; as in `CSL-0368`/`CSL-0371`), including
  `Q[9]=Quality(Steam_NBS,h=h[9],P=Plow)`.
- **2026-11-21 — new gap register row**: the EES fluid `Steam_NBS` is not
  implemented in CoolSolve (*Unknown fluid*), registered as
  CS-GAP-FLUIDS-STEAM-NBS with a one-line reproducer; evidence: the source
  file itself calls `Quality(Steam_NBS,…)` and the EES help page
  `steam_nbs.htm` (already cited by CS-GAP-ICE in the register).
- **2026-11-21 — `_coolsolve` variant** (only what the gaps force):
  `LiBrSSCh(T,x/100)` → `H_LIBR('SI',T,x)*1000` (ASHRAE/McNeely enthalpy,
  mass % in, kJ/kg out — `x[...]` is already a percentage in this file);
  `LiBrSSCp(T,x/100)` → `P_LIBR('SI',T,x)*1000` (kPa → Pa);
  `LiBrSSCT(P,x/100)` → `T_LIBR('SI',P/1000,x)`;
  `LiBrSSCv(T,x/100)*1000` → `1/density(LiBr,T=T,C=x)` (CoolProp
  INCOMP::LiBr density, m³/kg; the cc/g factor of the original is dropped,
  see `v1` in the verification); `CALL
  LiBrSSCflash(h[6],Plow,x[6]/100:q6b,T6b,Xl6b,hl6b,hv6b)` → five equations:
  liquid concentration `Xl6b=x[6]/(1-q6b)/100` (kept as a mass fraction, as
  the LiBrSSCflash output, while `x[6]` is a percentage; the flashed liquid
  is richer than the feed), equilibrium temperature
  `T6b=T_LIBR('SI',Plow/1000,Xl6b*100)`, liquid enthalpy
  `hl6b=H_LIBR('SI',T6b,Xl6b*100)*1000`, vapour enthalpy
  `hv6b=Enthalpy(Water,P=Plow,x=1)`, and the flash energy balance
  `h[6]=(1-q6b)*hl6b+q6b*hv6b`; `Quality(Steam_NBS,h=h[9],P=Plow)` →
  `Quality(Water,h=h[9],P=Plow)` (same substance, CoolProp IAPWS-95
  formulation instead of the NBS/NRC tables). All NH3H2O calls unchanged.
  Valid EES syntax; no CoolSolve-only construct. No (T, H) or other
  unsupported property input pair in this file; decisions D11/D12 not needed.
- **2026-11-21 — initial values**: `.initials` from the stored solution,
  kPa/kJ/kW/J-g values ×1000 (CS-BUG-COMPARE-JGK handled by hand); the 20
  stale records (states 11–18 of an earlier numbering) are not carried over.
- **2026-11-21 — level**: score 7 (equations 190 → 1; largest block 36 → 2;
  indexed state arrays → 1; ≥ 3 coupled components → 1; effectiveness
  closures on the solution HX and precooler → 1; needs stored-solution
  guesses → 1) → **level 4**, as the card directs (the score of
  docs/taxonomy.md §3 says so).
- No source file enters the library; the work folder was deleted.

## Limitations and CoolSolve gaps

- Physical: one operating point with fixed effectiveness values (no
  off-design); the shipped variant differs from the LiBrSSC reference by the
  property formulation (1–3 % on the COPs and heat rates, see Verification).
  `m_dot[21]` is commented out in the original (design value 0.534 kg/s) and
  solved by the model.
- CoolSolve gaps blocking the **native file** (all listed in
  `missing_features`):
  **CS-GAP-LIBR-PK** — the EES LiBr-H2O solution libraries (`LiBrH2O` of
  Pátek & Klomfar; `LiBrSSC` of Yuan & Herold 2005) are not implemented;
  `LiBrSSCp` fails with *Unknown or unsupported function*. The ASHRAE
  routines `X_LIBR`/`H_LIBR`/`T_LIBR`/`P_LIBR` are available and used by the
  variant.
  **CS-GAP-FLUIDS-STEAM-NBS** (new) — the EES fluid `Steam_NBS` is not
  registered (*Unknown fluid*); the variant substitutes `Water`.
- Tool bug noted (not blocking): `compare_solution.py --ees-units` does not
  convert `J/g` units (CS-BUG-COMPARE-JGK, worked around by hand).

## Related models

- `CSL-0372` *nh3h2o_two_stage_triple_effect*: the two-stage NH3-H2O
  triple-effect cycle of example 10.2 (the sibling file `ex10_2.ees` of the
  same case study); this model borrows its NH3 stage behaviour and its
  documented NH3H2O reference-state deviations.
- `CSL-0368` *libr_double_effect_parallel_flow*: the LiBr double-effect case
  study of chapter 7 (the sibling file `dbl_effect_p.ees`); this model reuses
  its ASHRAE-routine rewrite pattern for the blocked LiBrSSC calls and the
  same flash-equation treatment.
- `CSL-0043` *libr_water_absorption_chiller* and `CSL-0249`
  *nh3h2o_absorption_chiller*: the single-effect baselines of the two working
  pairs this model combines.

## Niche

The **only combined two-working-pair cycle of the library**: every other
absorption model is on LiBr-H2O or NH3-H2O alone. It adds the internal heat
coupling between the two pairs (`Q_dot_d = Q_dot_cond + Q_dot_abs +
Q_dot_rect`, the rejected heat of the NH3 stage driving the LiBr desorber in
reverse cascade), the shared heat-rejection temperature (`T[30] = T[21] =
T[4]`), a two-pressure-level cascade on both pairs, and a `COP_triple` over
two evaporators (≈1.25, against ≈0.74 for the LiBr stage alone and ≈0.28 for
the NH3 stage alone). Compared with its closest library models (`CSL-0368`,
same LiBr equations at the same temperatures but no NH3 stage; `CSL-0372`,
NH3-H2O only, two stages, COP 1.15), neither has a two-pair coupling.
