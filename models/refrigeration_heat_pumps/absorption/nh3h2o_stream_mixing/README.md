# Mixing of a pure-water and a pure-ammonia stream (Herold et al., Example 4.1 ammonia/water)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0402`

Adiabatic mixing of two streams at the same temperature (20 °C): a pure-water
stream and a pure-ammonia stream, each 1 kg/s, at the saturation pressure of
pure ammonia at that temperature, so that all states stay subcooled liquid.
The mass and ammonia balances give the mixed flow (2 kg/s) and composition
(x = 0.5); the energy balance and the NH3H2O property relation give the mixed
temperature `T3`, well above 20 °C because of the large exothermic heat of
mixing of ammonia and water. A minimal demonstration of that heat of mixing
with the EES `NH3H2O` fluid, and the property-level exercise behind the
absorption-cycle models.

| | |
|---|---|
| **Category** | Refrigeration and heat pumps › Absorption chillers |
| **Fluids** | NH3H2O (ammonia mass fraction `x`, quality `q`) |
| **Size** | 12 equations, all explicit (largest block: 1) |
| **Source** | EES example `ex4_1_nh3h2o.ees` (F-Chart Software) — textbook Example 4.1 (ammonia/water version) of Herold et al. (2015) |
| **Authors** | S. A. Klein (F-Chart Software); book example by K. E. Herold, R. Radermacher and S. A. Klein |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — native file blocked by `CS-BUG-NH3H2O-PURE`; runnable variant verified (see [Verification](#verification)) |

## Problem statement

Example 4.1 (ammonia/water version) of Herold, Radermacher and Klein,
*Absorption Chillers and Heat Pumps* (CRC Press, 2015): "Mixing of two
streams at different concentration and same temperature". Both inlet streams
are at 20 °C; the pressure is the saturation pressure of pure ammonia at that
temperature (857.5144 kPa in EES), a choice that guarantees that all states
are subcooled liquid (comment of the original). Stream 1 is pure water
(`x[1] = 0`), stream 2 pure ammonia (`x[2] = 1`), each 1 kg/s. Determine the
mixed flow, composition and temperature.

## Model

Pressure `P = Pressure(NH3H2O, T=20, x=1, q=0)` (saturation call at the pure
limit); enthalpies of both inlets `h[1..2] = Enthalpy(NH3H2O, T, x, P)`;
overall mass balance `m_dot[3] = m_dot[1] + m_dot[2]`, ammonia balance
`m_dot[3]*x[3] = m_dot[1]*x[1] + m_dot[2]*x[2]`, energy balance
`h[3] = (m_dot[1]*h[1] + m_dot[2]*h[2])/m_dot[3]`, and the property relation
`h[3] = Enthalpy(NH3H2O, T=T3, x=x[3], P=P)` that inverts the mixed enthalpy
into the mixed temperature `T3`. All equations explicit; no iterations
beyond the property calls.

## How to run

```bash
coolsolve ./nh3h2o_stream_mixing.eescode            # native file: blocked, fails
coolsolve ./nh3h2o_stream_mixing_coolsolve.eescode  # runnable variant
```

The native file fails on the saturation call at the pure-composition limit
(`CS-BUG-NH3H2O-PURE`). The runnable variant
`nh3h2o_stream_mixing_coolsolve.eescode` (its `.sol` baseline is tested as
`CSL-0402:coolsolve`) replaces that one call by its original value as a
constant input; every other equation is unchanged and the syntax is valid
EES. No `.initials` needed (all blocks explicit).

## Results (variant, CoolSolve 0.5.0; EES stored solution in parentheses)

| Quantity | CoolSolve | EES |
|---|---:|---:|
| `P` pressure [Pa] | 857 514.36 (857.5144 kPa × 1000) | 857 514.36 |
| `x[3]` mixed mass fraction [kg/kg] | 0.5 | 0.5 |
| `m_dot[3]` mixed flow [kg/s] | 2 | 2 |
| `T3` mixed temperature [°C] | 60.587 | 61.465 |
| `h[1]` (pure water) [J/kg] | 84 720 | 84 611 (stored as 84.6111 J/g) |
| `h[2]` (pure ammonia) [J/kg] | 436 929 | 93 629 (stored as 93.6286 J/g) |
| `h[3]` (mixture) [J/kg] | 260 824 | 89 120 (stored as 89.1199 J/g) |

The mixing raises the temperature by 40.6 K in CoolSolve against 41.5 K in
EES: the exothermic heat of mixing, the point of the exercise. The energy
balance closes in both tools (`(h[1]+h[2])/2 = h[3]` exactly, hand-checked).
`h[2]` and `h[3]` are absolute enthalpies of NH3H2O, whose reference state
differs between the two property models (+109 J/kg on the water side,
+343.3 kJ/kg on the ammonia side): they are **not comparable**; `T3`, `x[3]`
and `P` are.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): e.g. a
     parametric plot of T3 against the water mass fraction or the mixing
     temperature rise, figures/nh3h2o_stream_mixing_t3.png -->

## Verification

The runnable variant was solved in CoolSolve and compared with the solution
stored in the original binary EES file (`Ex4_1_NH3H2O.EES` inside
`ex4_1_nh3h2o.eez`, EES 11.925) with `tools/compare_solution.py
nh3h2o_stream_mixing_coolsolve.sol reference/ees_variables.csv --ees-units`.
Its printed table:

```
Converted EES reference values: P (kPa x1000)

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| h[1] | 84.6111 | 84719.8 | 9.99e-01 | **DIFF** |
| h[2] | 93.6286 | 436929 | 1.00e+00 | **DIFF** |
| h[3] | 89.1199 | 260824 | 1.00e+00 | **DIFF** |
| T3 | 61.4646 | 60.5868 | 1.43e-02 | **DIFF** |

12 common variables, 4 differ (rtol=0.001); only in EES: 2; only in CoolSolve: 0
Only in EES reference: q[1], q[2]
```

Judgement: `T3` agrees within 1.43e-02 (1.43 %, the documented difference
between the two NH3H2O formulations — EES uses Ibrahim & Klein (1993),
CoolSolve implements IAPWS G4-01 (Tillner-Roth & Friend 1998); the same level
as the sibling model `CSL-0362`, temperatures 0.9–3.1 %). `x[3]`, `m_dot[3]`,
`P`, `T`, `x[1]`, `x[2]` agree exactly (`P` by construction, see the
conversion log). The three `h` lines are **excluded from the comparison**:
the EES file stores them in J/g (not converted by `--ees-units`, factor
1000) *and* the NH3H2O absolute enthalpies carry the reference-state offset
described above. The `q[1]`, `q[2]` records of the EES file are stale records
of variables the equations do not define. No independent reference beyond
the EES stored solution.

## Source and attribution

EES example `ex4_1_nh3h2o.ees` distributed by F-Chart Software with
*Absorption Chillers and Heat Pumps* (K. E. Herold, R. Radermacher,
S. A. Klein, CRC Press, 2nd ed., 2015), Example 4.1 ammonia/water version;
the text copy carries the download link of the original `.eez`. Distributed
by the EES-Community/ees-examples repository:
<https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ex4_1_nh3h2o.ees>
(inventory candidate `EEX-093`). Credit: (c) F-Chart Software / S. A. Klein,
MIT via EES-Community/ees-examples.

## Conversion log

- **2026-11-25 — import**: the binary `Ex4_1_NH3H2O.EES` extracted from the
  companion zip `ex4_1_nh3h2o.eez`, then `tools/ees_extract.py`: EES 11.925,
  unit system `SI MASS DEG KPA C KJ`, 14 variable records, no lookup or
  parametric tables, no library functions; `$ID$`, `$PX$`, `$ST$`,
  `$TabStops` tags/directives removed. The `ees_extract.py` warning
  "unsupported fluids (NH3H2O)" is a false positive: the fluid is supported
  by CoolSolve.
- **Unit conversion (kPa → Pa, kJ → J)**: no numeric pressure or energy
  constant appears in the equations of the original — `P` is a property
  result and the balances are homogeneous — so no equation changed value;
  the property results are read in Pa and J/kg. Temperatures stay in °C.
  The pressure constant of the *variant* is hand-converted (below).
- **`q=0` kept**: the lowercase quality keyword of the original saturation
  call is accepted by CoolSolve (no rewrite of the input name needed).
- **Native file blocked** (`CS-BUG-NH3H2O-PURE`, registered 2026-11-25):
  `P=Pressure(NH3H2O,T=T,x=1,q=0)` — the NH3H2O saturation flash does not
  converge at the pure-composition limits (same at `x=0`); it converges only
  to ~1e-6 mole fraction from pure (`x=0.999999` → 857 475.6 Pa, 4.52e-05
  below the EES pure-ammonia value), and that value falls below the G4-01
  saturation pressure of pure ammonia at 20 °C, so a subsequent
  `Enthalpy(NH3H2O, T=20, x=1, P=P)` call lands on the vapour branch
  (1 623.3 kJ/kg instead of the liquid 436.9 kJ/kg) and corrupts the mixing
  temperature. The near-pure flash is therefore **not** usable in the
  variant.
- **Variant `nh3h2o_stream_mixing_coolsolve`** (one gap-forced change): the
  saturation call is replaced by its original value as a constant input,
  `P=857514.3605 [Pa]` ("857.5143605 kPa × 1000 in the original", hand
  conversion; EES stored value, the only faithful value available since no
  CoolSolve call can compute the pure limit). Every other equation unchanged;
  variable names unchanged; valid EES (no CoolSolve-only construct). The
  variant is exact at the default run `T = 20 °C`; it loses the parametric
  dependence of `P` on `T` that the native file has.
- Comments kept as in the original (already English); quantities annotated in
  SI units (mass fractions `[kg/kg]`); no `[-]` units; state indexes `[1]`,
  `[2]`, `[3]` are the literal stream/state numbers of the original.
- Property input pairs used: saturation (T, x, q) and single-phase
  (T, x, P) — no (T, H) rewrite (decision D11) needed.
- **Level**: score of taxonomy.md §3 — equations 12 (< 50) 0; largest block 1
  (≤ 5) 0; functions/arrays: arrays present 1; multi-zone/discretised: no 0;
  semi-empirical/off-design/dynamics: no 0; curated guesses: no 0 → total 1 →
  level 1 (one of the simplest NH3H2O property exercises, as the level guess
  of the inventory).

## Limitations and CoolSolve gaps

- `CS-BUG-NH3H2O-PURE` (registered): NH3H2O saturation property calls at the
  pure-composition limits (`x=0`, `x=1`) do not converge; blocks the native
  file (the pressure definition). The remainder of `CS-GAP-NH3H2O`
  (transport properties) does not concern this model.
- The verification relies on the EES stored solution only.
- The variant is exact only at the default run (constant `P`); sweeping `T`
  in the variant would sweep the inlet temperature at a fixed pressure, not
  reproduce the original parametric behaviour (which recomputes `P`).

## Related models

- `CSL-0362` (*nh3h2o_evaporator_glide*): the neighbouring textbook property
  exercise of the same F-Chart collection (Herold Example 9.1), saturation
  states of ammonia-water at fixed composition. (`model.json` `related`
  stays empty per the task card; mentioned here for context only.)
