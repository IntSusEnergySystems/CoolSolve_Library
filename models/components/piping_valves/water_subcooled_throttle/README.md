# Subcooled-water throttle (Herold et al. example 4.7)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0394`

Outlet state of a throttling valve: liquid water is throttled from a condenser
at 10 kPa to an evaporator at 1 kPa. The throttle conserves enthalpy, so the
exit state follows from `h[2] = h[1]`. At the task point `T[1] = 30 °C` the
inlet is subcooled liquid (saturation at 10 kPa is 45.8 °C) and the exit
flashes: two-phase at 6.97 °C with a quality of 0.0388. The original example
sweeps `T[1]` from the saturation temperature down to sufficient subcooling
for the exit to stay subcooled with a parametric table (not reproduced here).

| | |
|---|---|
| **Category** | Components › Pipes, valves and flow meters |
| **Fluids** | Water |
| **Size** | 8 equations, all explicit (largest block: 1) |
| **Source** | *Absorption Chillers and Heat Pumps* (Herold, Radermacher, Klein, CRC Press, 2nd ed., 2015), example 4.7 — EES file `ex4_7.ees` of the MIT-licensed [ees-examples](https://github.com/EES-Community/ees-examples) repository |
| **Authors** | K.E. Herold, R. Radermacher, S.A. Klein (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | v0.5.0 — verified (see *Verification*) |

## Problem statement

Determine the outlet state from a throttling valve where water is throttled
from a condenser to an evaporator. The pressures are fixed at 10 kPa and
1 kPa, and the inlet temperature ranges from the saturation temperature down
to sufficient subcooling to ensure that the outlet state is still subcooled.
This import keeps one inlet temperature, `T[1] = 30 °C`.

## Model

States are numbered `[1]` (valve inlet) and `[2]` (valve exit), literal
indexes as in the original:

- pressures: `P[1] = 10000 Pa`, `P[2] = 1000 Pa`;
- saturation temperature at the inlet pressure:
  $T_{sat,1} = T(P[1], x=1)$;
- inlet enthalpy of the (generally subcooled) liquid: $h_1 = h(T_1, P_1)$;
- throttle energy balance: $h_2 = h_1$;
- exit quality and temperature at `P[2]`: $Q_2 = Q(h_2, P_2)$,
  $T_2 = T(h_2, P_2)$.

| Inputs | Value | Outputs | Value |
|---|---|---|---|
| `P[1]` high pressure | 10000 Pa | `T_sat[1]` | 45.81 °C |
| `P[2]` low pressure | 1000 Pa | `h[1]` = `h[2]` | 125 739 J/kg |
| `T[1]` inlet temperature | 30 °C | `Q[2]` exit quality | 0.0388 |
| | | `T[2]` exit temperature | 6.970 °C |

At the stored EES operating point `T[1] = 5 °C` the exit is still subcooled
liquid and `Q[2] = -100` (both EES and CoolSolve return −100 for `Quality`
outside the two-phase dome): the sweep of the original exercises exactly this
transition from flashing to full subcooling.

## How to run

```bash
coolsolve ./water_subcooled_throttle.eescode
```

No guesses needed (fully explicit system, 0 iterations). Change `T[1]`
between the saturation temperature (45.8 °C) and about 6.9 °C to reproduce
the sweep of the original.

## Results

At the shipped point `T[1] = 30 °C` (`.sol` baseline): `T_sat[1] = 45.806 °C`,
`h[1] = h[2] = 125 739 J/kg`, `Q[2] = 0.03882`, `T[2] = 6.970 °C` — the exit
is two-phase at the saturation temperature of 1 kPa.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): T[2] and Q[2] vs T[1] sweep plot,
     figures/water_subcooled_throttle_sweep.png -->

## Verification

The solution stored in the source `.eez` companion (`ees-examples-raw.zip`)
corresponds to `T[1] = 5 °C` (a run of the original parametric sweep; the
equation window of the file says `T[1] = 30`, hence the *stale* warning of
`ees_extract.py`). The same equations were therefore solved at `T[1] = 5 °C`
in a temporary copy and compared with the stored values, units converted
(`--ees-units`; kPa → Pa, kJ → J):

| Variable | EES | CoolSolve | rel. diff | |
|---|---:|---:|---:|---|
| h[1] | 21029 | 21029 | 1.10e-08 | ok |
| h[2] | 21029 | 21029 | 1.10e-08 | ok |
| P[1] | 10000 | 10000 | 0.00e+00 | ok |
| P[2] | 1000 | 1000 | 0.00e+00 | ok |
| Q[2] | -100 | -100 | 0.00e+00 | ok |
| T[1] | 5 | 5 | 0.00e+00 | ok |
| T[2] | 5.00213 | 5.00213 | 2.12e-08 | ok |
| T_sat[1] | 45.8056 | 45.8063 | 1.64e-05 | ok |

8 common variables, 0 differ (rtol=0.001); only in EES: 0; only in
CoolSolve: 0. Maximum relative difference 1.6e-05 on `T_sat[1]`, within the
real-fluid property tolerance (EES vs CoolProp water properties).

## Source and attribution

Example 4.7 of **K.E. Herold, R. Radermacher and S.A. Klein**, *Absorption
Chillers and Heat Pumps*, CRC Press, 2nd edition, 2015; the EES file ships in
the book's example set (download page fchartsoftware.com, `examples_achp_2015`)
and its plain-text mirror is published under MIT by the
EES-Community/ees-examples repository (commit `5c703d0`). The binary `.eez`
companion in `ees-examples-raw.zip` (inventory candidate `EEX-100`) provided
the stored solution used as verification reference.

## Conversion log

- **2026-11-25 — import** (`tools/ees_extract.py` on the `Ex4_7.EES` member of
  `ex4_7.eez`): unit system `SI C kPa kJ mass` converted by hand to
  SI-°C-Pa-J: `P[1] = 10 kPa` → `10000 Pa`, `P[2] = 1 kPa` → `1000 Pa`
  (original values kept in the comments); the property results (h in J/kg)
  need no factor. Temperatures stay in °C.
- **2026-11-25 — single point**: the `$ifnot Parametrictable … $endif` block
  was dropped and `T[1] = 30` kept as a plain equation (the task imports one
  operating point; the parametric sweep is not reproduced).
- Comments kept as in the original (translated none, they are English
  already); standard header added; the `$TabStops` and EES GUI tags
  (`{$ID$…}`, `{$PX$…}`, `{$ST$ON}`) removed by the extractor.
- **Level**: 8 equations (< 50) → 0; largest block 1 (≤ 5) → 0; no
  functions/arrays structures → 0; no multi-zone → 0; no calibration/off-design
  → 0; no curated guesses → 0. Score 0 → level 1.
- **2026-12-27 — dashboard** `dashboards/main.html`: the valve with the flashed outlet, the p-h path, the liquid and vapour shares and the table of the two states (with `diagrams.json`). The model is unchanged. Needs a CoolSolve newer than 0.6.

## Limitations and CoolSolve gaps

None. The model is fully explicit and uses only built-in property calls on
the real fluid `Water`. At `T[1] = 30 °C` the exit is two-phase (the
statement's "outlet still subcooled" holds only for deeper subcooling,
T[1] ≲ 7 °C at these pressures); this is the chosen task point, kept as is.

## Related models

None (`related` stays empty): the closest library model,
`CSL-0345` *r134a_isenthalpic_throttle*, is a different system — an R134a
throttle whose energy balance keeps the stagnation enthalpy h + Vel²/2 with
an equal-area mass-flow relation, not a pure-water isenthalpic throttle.
