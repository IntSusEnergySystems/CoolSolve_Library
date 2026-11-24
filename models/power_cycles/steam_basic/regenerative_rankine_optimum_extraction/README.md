# Ideal regenerative Rankine cycle at the optimum extraction pressure

🔵 **Level 2 · Intermediate** &nbsp;|&nbsp; 🎯 **Optimisation** &nbsp;|&nbsp; ⛔ **Blocked** &nbsp;|&nbsp; `CSL-0385`

An ideal-component steam Rankine cycle with one **open (mixing) feedwater
heater**: part of the turbine flow is extracted at pressure `P[2]` and mixes
with the feedwater, which leaves the heater as saturated liquid at the
extraction pressure. The pumps and turbines are ideal (isentropic; pump work
`v·dP`). The extraction fraction `x` follows from the heater energy balance,
and the **extraction pressure `P[2]` is the decision variable** whose value
maximises the thermal efficiency: in EES the model is solved with the
*Min/Max* command (maximise `eta_thermal` with respect to `P[2]`). CoolSolve
has no optimiser (`CS-GAP-OPTIM`), so the native file is blocked and a
runnable variant fixes `P[2]` at the optimum found by EES.

| | |
|---|---|
| **Category** | Power cycles › Steam power plants |
| **Fluids** | Water |
| **Size** | 44 equations (largest block 1, fully explicit); 45 variables in the native file — the free `P[2]` is the decision variable |
| **Source** | EES example `Arrays/rankine.ees` (F-Chart Software, EES distribution) — [ees-examples @5c703d0](https://github.com/EES-Community/ees-examples/blob/5c703d0/Arrays/rankine.ees); same file as `~/Nextcloud/thermo_models/EES_library/Rankine.ees` (row EEL-094) |
| **Authors** | S. A. Klein / F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0 — native file blocked by `CS-GAP-OPTIM`; runnable variant verified (see *Verification*) |

## Problem statement

Find the optimum extraction pressure `P[2]` in a regenerative Rankine cycle
having one open feedwater heater. Condenser at 1 psia (6 894.8 Pa), boiler at
600 psia (4 136 854 Pa), live steam at 800 °F (426.67 °C); pumps and
turbines operate ideally. As in the original (an EES distribution example
showing arrays and property plots): solve the cycle for a given `P[2]`,
then maximise `eta_thermal` with respect to `P[2]` with *Min/Max* (F4) and
plot the efficiency and net work as functions of the extraction pressure.

## Model

Steady cycle, per unit boiler mass flow, kinetic and potential energy
neglected. Seven states in arrays (as in the original): 1 condenser outlet
(saturated liquid), 2 LP-pump outlet, 3 feedwater-heater outlet (saturated
liquid at `P[2]`), 4 HP-pump outlet, 5 boiler outlet, 6 extraction /
HP-turbine outlet (isentropic), 7 LP-turbine outlet (isentropic).

- **Pumps** (ideal): `W_p2 = v[1]·(P[1] − P[2])`, `W_p1 = −v[3]·(P[4] − P[3])`
  (both negative, as in the original); `h_out = h_in − W_p`.
- **Turbines** (ideal): `s[6] = s[5]`, `s[7] = s[6]`; `W_t = h_in − h_out`.
- **Open feedwater heater**: `x·h[6] + (1 − x)·h[2] = h[3]` with `h[3]`
  saturated liquid at `P[3] = P[2]`.
- **Cycle**: `Q = h[5] − h[4]`,
  `W_net = W_t1 + (1 − x)·(W_t2 + W_p2) + W_p1`, `eta_thermal = W_net/Q`.

| Inputs | Value | Outputs (variant at the EES optimum) | Value |
|---|---|---|---|
| `P[1]` condenser pressure | 6 894.8 Pa (1 psia) | `eta_thermal` thermal efficiency | 0.39122 |
| `P[4]` boiler pressure | 4 136 854 Pa (600 psia) | `P[2]` optimum extraction pressure (EES Min/Max) | 620 528 Pa (90 psia) |
| `T[5]` live-steam temperature | 426.67 °C (800 °F) | `x` extraction fraction | 0.1948 |
| `P[2]` extraction pressure (decision variable) | free / 620 528 Pa in the variant | `Q` heat input | 2 594 980 J/kg |
| | | `W_net` net work | 1 015 217 J/kg |

## How to run

The **native file** `regenerative_rankine_optimum_extraction.eescode` keeps
the original system with `P[2]` free (44 equations, 45 variables): EES solves
it only under its Min/Max setup; CoolSolve refuses it ("The system is not
square and cannot be solved") — that is the blocked state, documented as
`CS-GAP-OPTIM`.

The **runnable variant** `regenerative_rankine_optimum_extraction_coolsolve.eescode`
adds one line, `P[2]=620528` (the optimum found by EES), making the system
square; it solves in 2 iterations from default guesses (no `.initials`
needed):

```bash
coolsolve ./regenerative_rankine_optimum_extraction_coolsolve.eescode
```

## Results

State points of the optimum cycle (variant `.sol` baseline; EES agrees
within the tolerances of *Verification*):

| Point | T [°C] | p [Pa] | h [J/kg] | s [J/kg-K] |
|---|---:|---:|---:|---:|
| 1 — condenser outlet / LP-pump inlet | 38.72 | 6 894.8 | 162 173 | 555.3 |
| 2 — LP-pump outlet / heater inlet | 38.74 | 620 528 | 162 792 | 555.3 |
| 3 — heater outlet / HP-pump inlet | 160.15 | 620 528 | 676 106 | 1 944.0 |
| 4 — HP-pump outlet / boiler inlet | 160.57 | 4 136 854 | 679 982 | 1 944.0 |
| 5 — boiler outlet / HP-turbine inlet | 426.67 | 4 136 854 | 3 274 962 | 6 844.8 |
| 6 — extraction / LP-turbine inlet | 178.15 | 620 528 | 2 800 430 | 6 844.8 |
| 7 — LP-turbine outlet / condenser inlet | 38.72 | 6 894.8 | 2 123 666 | 6 844.8 |

Work terms (J/kg): `W_t1` = 474 532, `W_t2` = 676 764, `W_p1` = −3 875.6,
`W_p2` = −618.2.

### Sweep of the extraction pressure (optimum)

23 CoolSolve runs of the variant with `P[2]` from 10 to 95 psia
(refined runs at 56–64 psia) give the efficiency curve below. The maximum
is `eta_thermal = 0.391653` at **60 psia** (413 685 Pa); the curve is very
flat (η = 0.391590 at 50 psia, 0.391643 at 64 psia). This agrees with the
classic rule of thumb — feedwater temperature = mean of the condenser
saturation temperature (38.72 °C) and the boiler saturation temperature
(252.34 °C) → 145.5 °C, i.e. 61.2 psia.

The EES *Min/Max* run stored in the source file stopped at **90 psia**
(`eta_thermal` = 0.391273, only **0.110 %** below the sweep maximum): on
this flat curve the EES optimiser did not settle at the true maximum, and
the library copy's own 5-run parametric table already showed
η(70 psia) > η(90 psia). The variant keeps the EES optimum (90 psia) as its
default operating point so that it is directly comparable with the stored
solution; the sweep documents where the actual maximum lies.

![Thermal efficiency vs extraction pressure: CoolSolve sweep (22 runs) and EES parametric table](figures/regenerative_rankine_optimum_extraction_eta.png)

## Verification

**The runnable variant was verified** (the native file cannot run without an
optimiser). The source file ships its own stored solution (the Min/Max
optimum run, 45 variables) and a 5-run parametric table — both from the
library copy `~/Nextcloud/thermo_models/EES_library/Rankine.ees` (row
EEL-094, EES 8.807), hand-converted from psia / °F / Btu/lb_m to SI
(1 psia = 6 894.757 Pa, T[°C] = (T[°F] − 32)·5/9, 1 Btu/lb_m = 2 326 J/kg,
1 Btu/(lb_m·R) = 4 186.8 J/(kg·K), 1 ft³/lb_m = 0.062428 m³/kg):

- **Stored solution** (`compare_solution.py` against the converted
  `ees_variables.csv`): `45 common variables, 0 differ (rtol=0.001)`; at
  `rtol=1e-9` the maximum relative deviation is **8.0e-4 on `x`** (7.3e-4 on
  `v[6]`, 6.8e-4 on `T[6]`), typical of the EES 8 vs CoolProp water-property
  formulations (both IAPWS-based).
- **Parametric table** (η at 10/30/50/70/90 psia, EES vs CoolSolve):
  0.386302/0.386276, 0.390785/0.390746, 0.391637/0.391590, 0.391643/0.391597,
  0.391273/0.391223 — maximum relative difference **1.27e-4**.
- **Analytical cross-check**: the sweep maximum (60 psia) matches the
  mean-saturation-temperature rule (61.2 psia) within 1 psia.

## Source and attribution

EES distribution example `Arrays/rankine.ees` by **S. A. Klein /
F-Chart Software**, MIT licence, cited from the
[ees-examples repository @5c703d0](https://github.com/EES-Community/ees-examples/blob/5c703d0/Arrays/rankine.ees)
(inventory row EEX-437). The identical file circulates as
`~/Nextcloud/thermo_models/EES_library/Rankine.ees` (inventory row EEL-094,
EES 8.807, `{$ID$}` stamp: EES licence #0001, S. A. Klein, University of
Wisconsin–Madison); that copy carries the stored solution and the parametric
table used above and is **merged into this model**. The original's Diagram
window (cycle schematic, "Find Optimum" button) and its two plot windows are
not part of the equations and are not imported; the efficiency-vs-pressure
plot is re-created here from the CoolSolve sweep.

## Conversion log

- **2026-11-22 — import** (`tools/ees_extract.py` on the EES_library copy;
  the ees-examples file is the same text without stored solution): unit
  system converted **by hand** from English (psia, °F, Btu/lb_m via
  `Convert((ft^3/lb_m)*(psia), Btu/lb_m)`) to SI: `P[1] = 6894.76` Pa
  (1 psia), `P[4] = 4136854` Pa (600 psia), `T[5] = 426.67` °C (800 °F);
  the two `Convert(...)` factors disappear (v·dP is J/kg in SI); entropies
  scale by ×4 186.8 (Btu/lb_m-R → J/kg-K), enthalpies ×2 326. Fluid name
  `STEAM` → `Water` (real fluid). EES GUI tags (`{$NC$…}`), `$Tabstops`,
  Diagram-window references and the `{##…##}` help hyperlinks dropped
  (noted here, as the card requires); the original's instructions to run
  *Min/Max* (F4) are paraphrased in the header. No `$UnitSystem` directive.
- **2026-11-22 — optimisation policy** (as for CSL-0010): `kind =
  optimization`; the native file keeps the free decision variable `P[2]`
  (44 equations / 45 variables, valid EES; in EES it is solved under the
  Min/Max setup maximising `eta_thermal` w.r.t. `P[2]`); status `blocked`
  by `CS-GAP-OPTIM` (registered gap, referenced not re-reported). The
  runnable variant `_coolsolve.eescode` adds exactly one line,
  `P[2]=620528` [Pa] — the optimum found by EES (90 psia, stored solution),
  following the import rule "ship at the EES optimum" — and is verified
  against the stored solution and the parametric table. A 22-run CoolSolve
  sweep (10–95 psia, refined 56–64 psia) locates the actual maximum of the
  flat efficiency curve at 60 psia, η = 0.391653 (the EES Min/Max run at
  90 psia is 0.110 % below it); the figure shows the curve with the EES
  parametric points.
- **2026-11-22 — triage of the two rows.** EEX-437 (ees-examples copy) and
  EEL-094 (EES_library copy) carry the same 44 equations (diff of the
  extracted texts: only comments, `$Tabstops` and GUI-only differences) —
  one model, CSL-0385; EEL-094 is `merged` and supplies the stored solution
  and parametric table used for verification. Nearest library model:
  CSL-0029 (non-ideal fixed-extraction cycle, different closure — see
  *Niche*).
- **Level**: equations 44 (0), largest block 1 (0), arrays (1), ≥3 coupled
  components — 6-component cycle (1), no calibration/off-design (0), no
  curated guesses (0) → score 2 → level 2 (as guessed in the inventory).

## Niche

CSL-0029 `rankine_cycle_regenerative_extraction` is the nearest library
model: also a one-extraction regenerative Rankine cycle with an open FWH,
but **non-ideal** (turbine η = 0.83, pump η = 0.85, boiler pressure drop,
60 MW rating, extraction pressure *given*). This model is the **ideal**
closure (isentropic machines, v·dP pumps, no losses) and treats the
extraction pressure as a **decision variable optimised by Min/Max** — the
first optimisation-kind model of the steam categories. Its verified sweep
quantifies the flatness of the efficiency optimum (0.110 % between the
sweep maximum at 60 psia and EES's 90 psia) and reproduces the textbook
mean-saturation-temperature rule. No other library model optimises an
extraction pressure (`grep -ril 'feedwater\|regenerat' models/power_cycles`
finds only fixed-extraction cycles: CSL-0029, the two-extraction cycle,
SEGS).

## Limitations and CoolSolve gaps

- Ideal components only: isentropic turbines and pumps (v·dP), no pressure
  drops, saturated-liquid heater outlet; no reheat. Results are upper
  bounds for the real cycle.
- `CS-GAP-OPTIM`: no Min/Max optimiser in CoolSolve. This blocks the native
  file (free decision variable, non-square system); the runnable variant
  ships the model at the EES optimum. The gap is registered in the CoolSolve
  gap register (referenced, not re-reported here).

## Related models

- `CSL-0029` *rankine_cycle_regenerative_extraction*: the non-ideal,
  fixed-extraction counterpart (60 MW plant, extraction at 25 bar) —
  different level of detail and closure; linked both ways.
