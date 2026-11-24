# Bent-beam electrothermal actuator, steady (analytic fin solution)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0380`

A Joule-heated bent-beam (V-beam) electrothermal actuator: each half-beam is a
fin with uniform Joule generation whose steady temperature profile is solved
in closed form from two boundary conditions (pillar temperature, insulated
apex). The thermal elongation of the beam gives the sideways displacement of
the apex, and the voltage across the beam structure follows from its
electrical resistance. This is the steady analytic counterpart of the
discretised transient model `CSL-0353` (example 3.8-1 of the same book).

| | |
|---|---|
| **Category** | Heat transfer › Conduction, fins and radiation |
| **Fluids** | none (solid conduction, Joule generation, surface convection) |
| **Size** | 28 equations (largest block: 2 — the constants C_1, C_2) |
| **Source** | Nellis & Klein, *Heat Transfer*, Cambridge University Press, 2009, example 1.7-1 ([EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.7-1_bent-beam_actuator.ees)) |
| **Authors** | G. F. Nellis and S. A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-NAME-PRIME`; the runnable variant is verified (see *Verification*) |

## Problem statement

A bent-beam actuator has its anchors 1 mm apart; each half-beam (length
L = L_a/(2·cos θ), θ = 0.5 rad) is 10 micron wide, 5 micron thick, made of
silicon (k = 80 W/m-K, electrical resistivity 1e-5 ohm-m, CTE 3.5e-6 1/K). A
current of 0.010 A heats it by Joule generation; it convects to air at 20 °C
with h_bar = 100 W/m²-K, and the pillars stay at 20 °C. Compute the steady
temperature profile, the elongation and apex displacement, and the voltage.
The base case evaluates the temperature at the pillar (s_bar = 0); the
original file also swept s_bar with a parametric table.

## Model

Fin with uniform volumetric generation per half-beam, position s from the
pillar (0) to the apex (L):

- fin parameter m = √(h_bar·per/(k·A_c)), per = 2(w+th), A_c = w·th; Biot
  number Bi = th·h_bar/k ≪ 1 (thin beam, lumped across the thickness);
- electrical resistance of the structure R_e = ρ_e·2L/A_c (two half-beams),
  volumetric generation g```_dot = I²·R_e/(2L·A_c);
- closed-form profile T(s) = T_infinity + C_1·exp(m·s) + C_2·exp(−m·s) +
  g```_dot·A_c/(h_bar·per), the constants following from T(0) = T_a (pillar)
  and T'(L) = 0 (no heat leaving the insulated apex);
- elongation DELTAL = CTE·∫₀ᴸ(T−T_a)ds (closed form), apex displacement
  DELTAy = √((L+DELTAL)²−(L_a/2)²) − √(L²−(L_a/2)²), and V = I·R_e.

The original stored temperatures in kelvin (RAD trigonometric setting); the
shipped variant uses °C and degrees like every library model.

| Inputs | Value | Outputs (base case) | Value |
|---|---|---|---|
| L_a / w / th | 1 mm / 10 / 5 micron | C_1 / C_2 | −1810.3 / −4856.4 K |
| θ | 0.5 rad | T(s_bar = 0) = T_C | 20 °C (the pillar) |
| I | 0.010 A | DELTAL | 9.832e-07 m |
| T_a = T_infinity | 20 °C | DELTAy_micron | 2.045 micron |
| h_bar / k / rho_e / CTE | 100 W/m²-K / 80 W/m-K / 1e-5 ohm-m / 3.5e-6 1/K | V | 2.279 V |

The profile rises monotonically from the pillar to the apex (756.6 °C); the
apex displacement of the steady solution (2.045 micron) is the asymptote the
transient twin `CSL-0353` approaches (2.023 micron at t = 25 ms).

![Steady temperature profile along one half-beam](figures/bent_beam_actuator_steady_profile.png)
*Temperature profile T(s) from the CoolSolve-solved constants C_1, C_2 (I = 0.010 A); the markers sit at the node positions of the transient twin CSL-0353.*

## How to run

The native file `bent_beam_actuator_steady.eescode` keeps the original EES
text (backticked name `g```_dot`, `Convert(micron,…)`); CoolSolve cannot
parse it (see *Limitations and CoolSolve gaps*). Run the runnable variant:

```bash
coolsolve ./bent_beam_actuator_steady_coolsolve.eescode
```

No `.initials` needed: it converges from the default guesses (SUCCESS, all
equations satisfied). The variant is regression-tested as
`CSL-0380:coolsolve` against its `.sol` baseline.

## Verification

The verification concerns the **runnable variant** (the native file does not
parse in CoolSolve). Reference: the solution stored in the binary example
`ees-examples-raw/Case_Study/example_1.7-1_bent-beam_actuator.eez`,
extracted with `tools/ees_extract.py` (EES X11.908, 28 records). The stored
values of the seven unknowns (C_1, C_2, T, T_C, DELTAL, DELTAy,
DELTAy_micron) are **stale**: all are stored as 1 (T as 1 K), i.e. the .eez
was saved before a solve; the other 20 records (inputs, m, R_e, V, L, per,
A_c, Bi, s, s_bar, temperatures) are valid.

`compare_solution.py bent_beam_actuator_steady_coolsolve.sol reference/ees_variables.csv --ees-units`:

```
27 common variables, 7 differ (rtol=0.001); only in EES: 1; only in CoolSolve: 2
Only in EES reference: Biot
```

The seven differences are exactly the stale records (rel. diff 1.00e+00,
T 1.07e+00); the 20 valid ones agree (max ≈ 2e-11, on `m` and `V`). The seven
unknowns are verified instead by:

1. **Hand calculation** of the closed-form solution from the boundary
   conditions: C_1 = −1810.3 K, C_2 = −4856.4 K, DELTAL = 9.83e-07 m,
   DELTAy = 2.04 micron — all agree with the CoolSolve values above.
2. **Energy balance**: generation I²·R_e = 2.27898785e-02 W equals the heat
   leaving the two half-beams, conduction into the two pillars
   (2·k·A_c·m·(C_2−C_1) = 2.11044e-02 W) plus convection
   (2·h_bar·per·∫₀ᴸ(T−T∞)ds = 1.68551e-03 W) to 3.8e-14 relative.
3. **Cross-model**: the same profile evaluated at the node positions of
   `CSL-0353` gives T_an[2]/T_an[4]/T_an[6] = 288.6/640.8/756.6 °C, identical
   to the analytical block stored in that model's `.sol` (288.604 / 640.752 /
   756.625 °C) — the steady asymptote of its transient solution.

## Source and attribution

Example 1.7-1 of **G. F. Nellis and S. A. Klein**, *Heat Transfer*,
Cambridge University Press, 2009, distributed as an EES example by F-Chart
Software. The plain-text mirror of the file is published under MIT by
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_1.7-1_bent-beam_actuator.ees)
(commit 5c703d0, file `Case_Study/example_1.7-1_bent-beam_actuator.ees`, also
the inventory candidate `EEX-381`); the binary `.eez` with the stored
solution is `ees-examples-raw/Case_Study/example_1.7-1_bent-beam_actuator.eez`
of the same repository (licence tag `{$ID$ … S.A. Klein, F-Chart Software}`:
licence holder, not authorship).

## Conversion log

- **2026-11-22 — import** (`tools/ees_extract.py` on the inner EES X11.908
  file of the `.eez`): unit system `SI MASS RAD PA C J` — the model stores
  temperatures in kelvin through `ConvertTemp` calls and uses θ in rad in
  `Cos` (RAD setting). The extractor removed the `{$ID$}`, `{$PX$}`, `{$ST$}`
  tags and the trailing `{$NC$…}` commented block (an older form of the T
  equations with the names `T_air`, `gvol`, `h`, `p` — dead code). The
  display directives `$Tabstops` and `$UnitSystem` were dropped (CoolSolve
  fixes the unit system; the RAD setting is documented in the headers). One
  dead variable record without equation (`Biot`, a former name of `Bi`) is
  listed by `compare_solution.py` as *only in EES*.
- **2026-11-22 — base case shipped.** The `$ifnot ParametricTable='…'`
  guards are valid EES and kept in both files: CoolSolve resolves them and
  includes the guarded equations, which is the base case the model ships
  (I = 0.010 A, s_bar = 0 — temperature at the pillar). The original also
  swept s_bar (table *T vs s*) and re-ran with other currents (table
  *Elongation*); no tables are stored in the .eez.
- **2026-11-22 — stored solution stale**: the seven unknowns are stored as 1
  (the .eez was saved before a solve); verified instead by hand calculation,
  energy balance and cross-model comparison (see *Verification*).
- **2026-11-22 — native file blocked** by the registered gap
  `CS-GAP-NAME-PRIME`: the backtick in the name `g```_dot` (EES accepts any
  keyboard character except `( ) * / + - ^ { } ;` in a name; backticks mark
  superscripts) is refused by CoolSolve. `Convert(micron,…)` is a second
  parse failure: `micron` is not a unit CoolSolve knows (an omission of its
  unit table, not registered: no card for it, same decision as `CSL-0353`).
- **2026-11-22 — runnable variant** `bent_beam_actuator_steady_coolsolve.eescode`,
  changes forced by CoolSolve, equations and physics unchanged (valid EES, no
  CoolSolve-only syntax): `g```_dot` renamed `g_dot` (`CS-GAP-NAME-PRIME`);
  `w = 1e-05`, `th = 5e-06`, `DELTAy_micron = DELTAy*1e6` (micron
  hand-converted); `Cos(theta*180/pi)` (trigonometry in degrees, original
  RAD); `ConvertTemp(C,K,20 [C])` replaced by `20 [C]` and
  `T_C = T` (identity: the original stored kelvin, the variant stores °C);
  `W` unified to `w` (EES names are case-insensitive, CoolSolve keeps one
  name). Unit-system repairs, results unchanged. Solved with CoolSolve
  0.5.0: SUCCESS.
- **Level**: 28 equations → 0; largest block 2 → 0; no functions, arrays or
  discretisation → 0; no calibration/off-design/dynamics → 0; converges from
  default guesses → 0. Score 0 → **level 1** (the inventory guess 3 followed
  the transient twin; the steady closed-form example is chapter-1
  introductory material).

## Limitations and CoolSolve gaps

- `CS-GAP-NAME-PRIME`: the backticked variable name `g```_dot` does not
  parse; the native file keeps it, the variant renames it `g_dot`.
- `Convert(micron, …)` is a parse error in CoolSolve ("unknown unit
  'micron'", valid EES unit name): hand-converted in the variant. Not
  registered (no card for it, decision of task C-519, as in `CSL-0353`).
- Steady state, 1-D fin, constant properties, constant h_bar, radiation
  neglected — as in the original.

## Related models

- `CSL-0353` *bent_beam_actuator*: the transient discretised twin (example
  3.8-1 of the same book, N = 6 nodes, 25 ms) — its analytical fin block is
  the same closed-form solution as this model; the apex displacement here is
  its steady asymptote.
- `CSL-0109` *fin_efficiency_and_wall_factors*: fin function library
  (efficiency and wall factors), the nearest other fin model of the category.
- `CSL-0348` *fuel_element_sphere*: another Nellis & Klein example imported
  in the same category (50-node steady sphere), with the same
  `CS-GAP-NAME-PRIME` and line-continuation gaps.
