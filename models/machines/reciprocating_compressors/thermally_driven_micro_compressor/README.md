# Thermally-driven micro compressor

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; ⚙️ **Steady-state** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0383`

Thermodynamic-concept model of a **thermally-driven micro compressor**: instead of a piston, the
pressure rise is produced by heating a fixed charge of air confined in a tiny (100 micron³)
cavity between two check valves. The gas is heated in the closed cavity (pressure rises at
constant volume), then heated further while discharging through the high-pressure valve,
cooled back down with the valves closed, and refilled through the low-pressure valve. The
model computes the four ideal-gas states and the average mass flow rate delivered at the
operating frequency (10 kHz).

| | |
|---|---|
| **Category** | Machines › Reciprocating compressors |
| **Fluids** | Air (ideal gas) |
| **Size** | 31 equations (largest block: 1) |
| **Source** | EES example of Klein & Nellis, *Thermodynamics* (2011), ex. 2.5-1 — [ees-examples@5c703d0](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_2.5-1.ees) |
| **Authors** | S. A. Klein, G. F. Nellis (F-Chart Software) |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — verified (see verification field) |

## Problem statement

As in the original (Klein & Nellis, *Thermodynamics*, Cambridge University Press, 2011,
example 2.5-1, paraphrased): a miniature compressor is driven entirely by heat. A cavity of
volume `Vol = 100 micron³` contains air (ideal gas, `R = 287 J/kg-K`) and cycles between the
low pressure `P_low = 100 kPa` and `P_low + DELTAP = 150 kPa`. The gas enters at ambient
temperature (20 °C) and is heated up to 700 °C. The cavity operates at 10 kHz. Determine the
mass in the cavity at each of the four states, the mass exchanged per cycle through each
check valve and the average mass flow rate.

## Model

Four ideal-gas states of the fixed cavity volume `Vol` (all relations written with absolute
temperatures `T + 273.15`, `T` being in °C):

| State | Given | Equations | Meaning |
|---|---|---|---|
| 1 | `P[1]=P_low`, `T[1]=T_amb` | `v[1]=R*(T[1]+273.15)/P[1]`, `m[1]=Vol/v[1]` | end of intake |
| 2 | `P[2]=P_low+DELTAP`, `m[2]=m[1]` | `v[2]=Vol/m[2]`, `T[2]=P[2]*v[2]/R-273.15` | constant-volume heating done, high-pressure valve about to open |
| 3 | `T[3]=T_high`, `P[3]=P_low+DELTAP` | `v[3]=R*(T[3]+273.15)/P[3]`, `m[3]=Vol/v[3]`, `0=m_out+m[3]-m[2]` | end of heating, discharge through the high-pressure valve done |
| 4 | `P[4]=P_low`, `m[4]=m[3]` | `v[4]=Vol/m[4]`, `T[4]=P[4]*v[4]/R-273.15`, `m_in=m[1]-m[4]` | constant-volume cooling done, low-pressure valve about to open |

Then `t_cycle=1/f`, `m_dot_avg=m_in/t_cycle` and a reporting conversion to microgram/hr. Two
check variables of the original are kept: `v_1_check=Volume(Air,T=T[1],P=P[1])` (ideal-gas
property call) and `R_check=R#/MolarMass(Air)` (EES gas constant).

Inputs: `T_amb = 20 °C`, `T_high = 700 °C`, `f = 10 kHz`, `P_low = 100 kPa`,
`DELTAP_kPa = 50 kPa`, `Vol = 1e-16 m³`.

## How to run

```bash
coolsolve ./thermally_driven_micro_compressor.eescode
```

Guesses in `thermally_driven_micro_compressor.initials` (values stored by EES, temperatures
converted to °C); the model also solves without them (3 iterations).

## Results

| State | P [kPa] | T [°C] | v [m³/kg] | m [kg] |
|---|---:|---:|---:|---:|
| 1 | 100 | 20.0 | 0.84134 | 1.1886e-16 |
| 2 | 150 | 166.6 | 0.84134 | 1.1886e-16 |
| 3 | 150 | 700.0 | 1.86196 | 5.3707e-17 |
| 4 | 100 | 375.6 | 1.86196 | 5.3707e-17 |

`m_in = m_out = 6.515e-17 kg` per cycle (≈ 55 % of the charge `m[1]`), `t_cycle = 1e-4 s`,
`m_dot_avg = 6.515e-13 kg/s` = 2.3454 microgram/hr.

![P-v diagram of the thermally-driven compressor cycle](figures/thermally_driven_micro_compressor_pv.png)

P-v diagram of the cycle (matplotlib plot of the CoolSolve results): constant-volume heating
1→2 and cooling 3→4 (valves closed), isobaric discharge 2→3 and intake 4→1 (valves open).

## Verification

Compared with the EES solution stored in the `.eez` companion of the source file
(31 common variables) with `tools/compare_solution.py`: **0 differ at rtol=0.001**, maximum
relative difference **4.92e-06** (on `v_1_check`, the EES vs CoolProp molar mass of Air;
all other variables agree to 8.9e-11). The reference temperatures stored in K were converted
to °C by hand before the comparison (`--ees-units` was not used: it would over-convert the
deliberately-kPa variable `DELTAP_kPa`, reported below). `R#`, the built-in gas constant
echoed in the `.sol`, is not in the EES reference.

## Niche

No thermally-driven compressor exists in the library. The six other models of
`machines/reciprocating_compressors` (CSL-0021, CSL-0022, CSL-0067, CSL-0167, CSL-0217,
CSL-0268) are mechanical displacement machines described by semi-empirical efficiency or
polynomial laws; here the pressure rise is produced purely by heating a fixed charge between
check valves, on ideal-gas states with no mechanical sub-model — a thermodynamic concept
model useful as a teaching example of the ideal-gas law applied four times around a cycle.

## Source and attribution

EES example `Case_Study/example_2.5-1.ees` of
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/example_2.5-1.ees)
(MIT, © F-Chart Software), companion of example 2.5-1 of Klein & Nellis, *Thermodynamics*,
Cambridge University Press, 2011. The binary `.eez` companion (EES 11.912) carries the
stored solution used as verification reference.

## Conversion log

- **2026-11-22 — import**: extracted from the `.eez` companion with `tools/ees_extract.py`
  (EES 11.912, 31 variables, no tables). Unit system `SI MASS RAD PA K J` converted by hand
  to SI-°C-Pa-J: temperatures in K → °C, and every ideal-gas relation rewritten with
  `T + 273.15` (`v[i]=R*(T[i]+273.15)/P[i]`, `T[i]=P[i]*v[i]/R-273.15`); the `ConvertTemp`
  and `Convert` calls of the original are replaced by converted values with the original in
  the comment (`Convert(Hz,cycles/s)` = 1 dropped, `Convert(kPa,Pa)` → `*1000`,
  `Convert(micron^3,m^3)` → `1e-16`, `Convert(kg/s,microgram/hr)` → `*3.6e12`). Dropped
  directives: `$TabStops`, `$ShowWindow Plot` and the `$ifnot ParametricTable … $elseif …
  $endif` conditional (no parametric table exists in the file; `DELTAP_kPa=50` kept
  unconditionally — the CoolSolve branch would be kept anyway; the original's bare `$elseif`
  line would be a CoolSolve parse error). Comments kept (English in the original), standard
  header added. No equation otherwise changed: solve unmodified is square (31×31, largest
  block 1).
- **2026-11-22 — comparison note**: `compare_solution.py --ees-units` converts any
  kPa-stored reference variable ×1000; `DELTAP_kPa` is deliberately in kPa (the model runs in
  Pa), so the comparison was done on a hand-converted reference instead of flagging a false
  `**DIFF**` (50 → 50000).
- **Level**: 31 equations → 0; largest block 1 → 0; arrays present → 1; no discretisation → 0;
  no calibration/off-design → 0; no curated guesses → 0. Score 1 → **level 1**.

## Limitations and CoolSolve gaps

No CoolSolve gap blocks this model (`missing_features` empty). Physical limitations: pure
ideal-gas bookkeeping of the four states — no valve dynamics, no heat-transfer rates, no
clearance or mechanical losses; the mass flows are the per-cycle exchanged masses divided by
the cycle time.

## Related models

Neighbours in the same subcategory (mechanical displacement compressors): CSL-0021, CSL-0022,
CSL-0067, CSL-0167, CSL-0217, CSL-0268 (no `related` links set: no shared equations).
