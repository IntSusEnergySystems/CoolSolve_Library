# ANSI/AHRI 540-2004 compressor map procedure

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; 🧩 **Function library** &nbsp;|&nbsp; ⛔ **Blocked** (runnable variant) &nbsp;|&nbsp; `CSL-0389`

`PROCEDURE ansi540(Type$, Units$, T_S, T_D : COP, Capacity)` evaluates the
ten-coefficient third-order ANSI/AHRI 540-2004 catalog polynomials of a
refrigeration compressor: cooling capacity and EER (returned as COP) at the
suction and discharge saturation temperatures `T_S` and `T_D`. Three
coefficient sets (`'A'`, `'B'`, `'C'`) are embedded and selected with the EES
`CASE` statement on `Type$`. The polynomials are fitted in °F and Btu/hr; the
procedure converts internally (`ConvertTemp`, `CONVERT`) and accepts °C/kW
(`Units$='SI'`) or °F/Btu/hr (`Units$='Eng'`) on both sides.

| | |
|---|---|
| **Category** | Machines › Compressor catalogues and maps |
| **Kind / level** | Function library (one PROCEDURE + demonstration program), level 1 |
| **Fluids** | none (fluid-independent catalog correlation) |
| **Size** | 1 `PROCEDURE` (~50 equations in the body, 60 coefficient assignments in three branches) + 14-equation demonstration; largest block 2 |
| **Source** | [EES-Community/ees-examples](https://github.com/EES-Community/ees-examples) commit `5c703d0`, `Case_Study/ansi540.ees` (an F-Chart EES example) |
| **Authors** | S. A. Klein / F-Chart Software |
| **License** | MIT |
| **CoolSolve** | 0.5.0@b90fef3 — native file blocked (`CS-GAP-CASE`, `CS-GAP-CONVERT-DASH`, `CS-GAP-ARRAY-RANGE-ASSIGN`); runnable variant `ahri540_compressor_map_coolsolve.eescode` verified against a hand evaluation of the polynomials (see *Verification*) |

## Problem statement

Represent the performance map of a reciprocating compressor the way the
ANSI/AHRI 540-2004 standard prescribes for manufacturer rating data: capacity
and EER as third-order polynomials (10 coefficients) of the suction and
discharge saturated temperatures,

```
X = C1 + C2·Ts + C3·Td + C4·Ts² + C5·Ts·Td + C6·Td² + C7·Ts³ + C8·Td·Ts² + C9·Ts·Td² + C10·Td³
```

with `Ts`, `Td` in °F, capacity in Btu/hr and EER in Btu/W-hr, and
`COP = EER·Convert(Btu/W-hr,'-')` (EER/3.4121416). The procedure wraps the
polynomial with the unit-system handling, so cycle models can call it with SI
inputs. In this shipped file the sets `'A'`, `'B'` and `'C'` are illustrative
coefficients of the standard's format (as in the original example file).

## Model

- `IF (Units$='SI')` selects the local unit strings `T$`, `Cap$`;
  `ConvertTemp(T$,F,T_S)` brings the temperatures to °F for the coefficients;
  `Capacity=Cap*Convert(Btu/hr,Cap$)` brings Btu/hr back to the user unit.
  `T` in the calls and `Convert(Btu/hr,Cap$)` are runtime strings — supported
  by CoolSolve.
- `CASE Type$` selects the coefficient sets; the else branch raises
  `CALL Error('ANSI/AHRI 540-2004 coefficients are not available…', Type$)`.
- `$CheckUnits Off/On` brackets the empirical equations (as in the original).
- Demonstration program: the shipped inputs of the original converted to SI
  (`T_S` = 20 °F = −6.6667 °C, `T_D` = 110 °F = 43.3333 °C), the three
  coefficient sets at that point, and the original English-unit run
  (`'B'`, `'Eng'`, 20/110 °F) as a check of the internal conversion. The
  additional calls pass string literals (`CALL ansi540('A', Units$, …)`),
  so each string variable of the main program is assigned exactly once, as in
  the original.

## How to run

```bash
coolsolve ./ahri540_compressor_map_coolsolve.eescode   # the runnable variant
coolsolve ./ahri540_compressor_map.eescode             # native file: parse errors (CASE, below)
```

No `.initials` or `coolsolve.conf` is needed: everything is explicit.

**`$INCLUDE`**: other models can pull the procedure in with
`$INCLUDE ahri540_compressor_map` (or `$INCLUDE CSL-0389`) once `$INCLUDE` of
library models resolves for them (`CS-FEAT-IMPORT`); CoolSolve imports all
functions and procedures of the file and ignores its demonstration program.
Until then, copy the procedure (use the variant body) into the model and say
so in its README, as `CSL-0116` does for `copeland_ari`.

## Results

Demonstration program of the variant (`SUCCESS`, 8 iterations):

| Call | `Type$` / `Units$` | `T_S` / `T_D` | COP [-] | Capacity |
|---|---|---|---:|---:|
| 1 | B / SI | −6.6667 / 43.3333 °C | 2.677080964925 | 6.861609531197 kW |
| 2 | A / SI | −6.6667 / 43.3333 °C | 2.604811587558 | 7.505116234373 kW |
| 3 | C / SI | −6.6667 / 43.3333 °C | 2.604811587558 | 7.304518946840 kW |
| 4 | B / Eng | 20 / 110 °F | 2.677081422597 | 23 412.806 Btu/hr |

COP of set `'C'` equals COP of `'A'` at the same point because the shipped
`EERCoef` of `'C'` is identical to that of `'A'` (as in the original file);
its capacity differs. The internal unit conversion is exact: call 4 (°F/Btu/hr)
reproduces the original demonstration inputs, and call 1 (−6.6667 °C
= 19.99994 °F) matches it to 1.7·10⁻⁷ in relative terms on the COP.

![ANSI/AHRI 540-2004 capacity and COP vs suction saturated temperature, coefficient sets A/B/C, at T_D = 43.3333 °C](figures/ahri540_compressor_map_sweep.png)

Figure: capacity (left axis) and COP (right axis) of the three coefficient
sets over `T_S` = −20…20 °C at `T_D` = 43.3333 °C, computed with the procedure
of this model (a sweep run in a temporary work file, matplotlib of the CoolSolve
`.sol`). Capacity and COP rise monotonically with `T_S` on this grid, as a
compressor map should; the figure illustrates the map shape, it is not
manufacturer data (the coefficient sets of the example are illustrative).

## Verification

No stored solution exists (plain-text source, no `.eez` companion): the card
prescribes verification by hand evaluation of the polynomials. All eight
results of the demonstration program were recomputed in Python with the same
coefficients and conversion factors (1055.05585 J/Btu; °F = °C·9/5+32):

| Variable | Python | CoolSolve | rel. diff |
|---|---:|---:|---:|
| `COP` (B, SI) | 2.6770809649254 | 2.6770809649250 | 1.4·10⁻¹³ |
| `Capacity` (B, SI) | 6.8616095311968 kW | 6.8616095311970 kW | 3.1·10⁻¹⁴ |
| `COP_A` / `Capacity_A` | 2.6048115875578 / 7.5051162343728 | 2.6048115875580 / 7.5051162343730 | 6.9·10⁻¹⁴ / 2.4·10⁻¹⁴ |
| `COP_C` / `Capacity_C` | 2.6048115875578 / 7.3045189468399 | 2.6048115875580 / 7.3045189468400 | 6.9·10⁻¹⁴ / 1.5·10⁻¹⁴ |
| `COP_Eng` (B, 20/110 °F) | 2.6770814225969 | 2.6770814225970 | 3.6·10⁻¹⁴ |
| `Capacity_Btuhr` | 23 412.806 Btu/hr | 23 412.806 Btu/hr | 0 |

Maximum relative difference **1.4·10⁻¹³** — the `.sol` prints 13 significant
digits, so the agreement is exact at the printed precision. This checks the
transcription (coefficient digits, term order, unit conversions); it cannot
check the coefficients themselves, which the example file gives without a
catalogue reference. The sweep of the figure was spot-checked against the same
polynomials (e.g. set B at `T_S` = 0 °C: 8.838304 kW, COP 3.357188).

## Niche

The library already has two compressor catalog maps, but neither is the
ANSI/AHRI 540-2004 procedure:

- `CSL-0136` *polynomial_compressor_en12900* — the EN 12900 map (same ten
  monomials, evaluated in °C) of a screw compressor, fitted to catalogue data
  for the isentropic and volumetric efficiencies inside a compressor component
  model with mass flow and heat dissipation. Different standard, different
  outputs (efficiencies instead of capacity/EER-COP), no unit-system handling.
- `CSL-0123` *copeland_catalogue_correlation* — the ARI 10-coefficient
  polynomial of Copeland scroll catalogues, read coefficient-by-coefficient
  from five companion tables and returning a raw column (power, mass flow);
  no COP, no embedded coefficient sets, no unit conversion. The ANSI/AHRI 540
  form is the same ARI family (that model's README already notes "°F instead
  of °C"), but the standard procedure with capacity/EER-COP outputs, the
  `Type$`/`Units$` selection and the SI/Eng interface of this model are not in
  the library.

What this model adds: the standard's own procedure as a reusable, unit-aware
`PROCEDURE` that cycle models can `$INCLUDE` and call with either unit system.

## Source and attribution

`Case_Study/ansi540.ees` of
[EES-Community/ees-examples](https://github.com/EES-Community/ees-examples/blob/5c703d0/Case_Study/ansi540.ees)
(commit `5c703d0`, MIT), an example of the F-Chart EES example library
(https://fchartsoftware.com/ees/examples/ansi540.ees). Authors: S. A. Klein /
F-Chart Software. The file names no book. The correlation follows
ANSI/AHRI 540-2004, *Performance Rating of Positive-Displacement Refrigerant
Compressors and Compressor Units* (the standard defines the 10-coefficient
polynomial form and the rating conditions).

## Conversion log

- **2026-11-22 — import** (card C-519, candidate EEX-057): the source is a
  plain-text `.ees` (no binary extraction needed; `ees_extract.py` not
  applicable). Procedure, coefficients, comments and `$CheckUnits` kept as in
  the original (already English).
- **Inputs converted to SI by hand** (CoolSolve `docs/ees_import.md` §6): the
  shipped demonstration inputs `T_S=20 [F]`, `T_D=110 [F]`,
  `Units$='Eng'` became `T_S=-6.6667 [C]` ("20 degF in the original"),
  `T_D=43.3333 [C]` ("110 degF in the original"), `Units$='SI'`. The °F→Btu/hr
  demonstration run of the original is kept as call 4 with literals
  (`'B'`, `'Eng'`), so the internal English handling stays exercised and
  checked. The AHRI polynomials stay in °F and Btu/hr **inside** the procedure
  (`ConvertTemp`, `Convert(Btu/hr,Cap$)` kept on purpose — they are the point
  of the procedure); the card instruction "keep the internal unit conversion
  inside the procedure" is followed.
- **`$ifnot ParametricTable`** kept around the shipped inputs (CoolSolve
  always keeps such blocks; no parametric table exists in CoolSolve,
  `CS-GAP-PARAMETRIC`).
- **Demonstration extended**: calls for sets `'A'` and `'C'` added (a function
  library demonstrates each branch); strings passed as literals so that no
  string variable is assigned twice.
- **No Diagram-window/animation lines to drop**: the source has none (no
  `$ShowWindow`, no `$TabStops`).
- **Level**: taxonomy §3 score — 14 analysed equations (< 50) → 0; largest
  block 2 → 0; a `PROCEDURE` definition → 1; no discretised structure → 0;
  explicit catalog correlation, no calibration inside the model (as
  `CSL-0123`) → 0; no guesses → 0. Total 1 → **level 1**.
- **Variant** `ahri540_compressor_map_coolsolve.eescode` — three changes, each
  forced by a gap (the variant stays valid EES, no CoolSolve-only syntax):
  1. `CASE Type$ … ENDCASE` → nested `IF (Type$=…) THEN / ELSE … ENDIF`
     (`CS-GAP-CASE`);
  2. the array-range assignments `CapCoef[1..10]=[…]`/`EERCoef[1..10]=[…]` →
     element-wise assignments `CapCoef[1]=…; … CapCoef[10]=…`
     (`CS-GAP-ARRAY-RANGE-ASSIGN`);
  3. `COP=EER*Convert(Btu/W-hr,'-')` → `COP=EER*Convert(Btu/hr,W)` — the same
     factor 1055.05585/3600, since Btu/W-hr ≡ (Btu/hr)/W
     (`CS-GAP-CONVERT-DASH`).

## Limitations and CoolSolve gaps

- The **native file** `ahri540_compressor_map.eescode` is the faithful EES
  transcription and is **blocked**: three parse errors, one per gap
  - `CS-GAP-CASE` — the `CASE Type$ … 'A':: … ENDCASE` select statement is not
    implemented (*Could not parse line; Unexpected text ':: CapCoef[1..10]'
    after the string 'A'*); documented in `ees_vs_coolsolve.csv` (row `CASE`),
    here registered with the EES-help reference the file itself cites;
  - `CS-GAP-CONVERT-DASH` — `CONVERT` with the dimensionless target `'-'`
    (*CONVERT('Btu/W-hr','-'): invalid unit '-'*); valid EES per the original
    file;
  - `CS-GAP-ARRAY-RANGE-ASSIGN` — the array-range assignment
    `X[1..10]=[…]` (*Could not parse line*); the EES help
    [Array Range Notation](https://fchartsoftware.com/ees/eeshelp/array_range_notation.htm)
    documents exactly this form (`A[1..N]=[33,X,Y^2]`), which resolves the
    "choices of the implementers, to confirm in EES" open point of the
    register §9.
- **Unverified suggestion (not registered)**: CoolSolve silently drops a
  `PROCEDURE` whose string input variable is *assigned more than once* in the
  main program (then the structural analysis fails with "not square",
  misleadingly). Whether reassigning a string variable in the main program is
  legal EES is not documented in the EES help (string_vars.htm); the original
  file never reassigns one, so no gap was registered. This model avoids the
  pattern by passing literals. Reproducer kept in the work notes: a 12-line
  `PROCEDURE q(f$ : y)` with two `CALL q(f$ : …)` around `f$='A'`/`f$='B'`.
- The coefficient sets of the example are illustrative (the file demonstrates
  the standard's format); do not use them as manufacturer data. The map is
  valid only inside the range of the catalogue a coefficient set was fitted on.
- `EERCoef` of set `'C'` equals that of `'A'` in the source (capacity differs).

## Related models

- `CSL-0136` *polynomial_compressor_en12900*: the EN 12900 catalog map of the
  library (°C polynomials, efficiency outputs, component model) — the closest
  model, different standard and purpose.
- `CSL-0123` *copeland_catalogue_correlation*: the ARI/Copeland polynomial
  function (table-driven, power/mass-flow columns) — same ARI polynomial
  family in °F.
