# ARI/Copeland catalogue polynomial for scroll compressors (function library)

🟢 **Level 1 · Introductory** &nbsp;|&nbsp; 🧩 **Function library** &nbsp;|&nbsp; ✅ **Verified** &nbsp;|&nbsp; `CSL-0123`

`FUNCTION copeland_ari(table$, coef$, T_ev, T_cd)` evaluates the ARI 10-coefficient
third-order catalogue polynomial of a Copeland scroll compressor. It is the
compressor correlation that the Vitocal 300-G heat pump model `CSL-0116` calls
in its `'ari'` mode. Five catalogue tables recovered from the source file ship
with the library: ZH15K4E-TFD, ZH21K4E-TFD, ZH38K4E-TFD, ZH45K4E-TFD and
ZRD42KCE-TFD_copy, each with the columns `W` (electrical power [W]), `A`
(a second power column [W], meaning not stated in the source), `M` (refrigerant
mass flow [lbm/hr]) and `Vs` (swept volume per revolution, read at row 1
[cm³]).

| | |
|---|---|
| **Category** | Components › Compressors |
| **Kind / level** | Function library (one FUNCTION + demonstration program), level 1 |
| **Fluids** | R134a (demonstration only; the correlation itself is fluid-independent) |
| **Size** | 19 equations, all explicit (largest block: 1); 1 FUNCTION |
| **Source** | ULiège Thermodynamics Laboratory — `ARI compressor correlation.EES` (procedures EES folder) |
| **Authors** | Sylvain Quoilin (ULiège Thermodynamics Laboratory) — folder convention of the collection; the `{$ID$}` tag names the EES licence (Laboratoire de Thermodynamique, ULiège), not the author |
| **License** | MIT |
| **CoolSolve** | v0.3.0@d5d6b37 — verified (see *Verification*) |

## Problem statement

Evaluate the ARI 10-coefficient third-order catalogue polynomial of a Copeland
scroll compressor (electrical power, refrigerant mass flow, …) from the
evaporation and condensation temperatures, with the catalogue tables shipped
as companion CSVs, so that cycle models can call it as a compressor
correlation (as `CSL-0116` does in its `'ari'` mode).

## Model

- Inputs: `table$` catalogue name (one of the five tables below), `coef$`
  column name (`'W'`, `'M'`, …), `T_ev`, `T_cd` evaporation/condensation
  temperatures [°C].
- The function converts the temperatures to Fahrenheit, reads the ten
  coefficients C0…C9 from rows 1…10 of the column, and returns
  `C0 + C1·TevF + C2·TcdF + C3·TevF² + C4·TevF·TcdF + C5·TcdF² + C6·TevF³ +
  C7·TcdF·TevF² + C8·TevF·TcdF² + C9·TcdF³` — the ARI rating polynomial.
- Catalogue tables (companion CSVs of this model, 10 rows each):

| Table | `Vs` row 1 [cm³] | File |
|---|---:|---|
| ZH15K4E-TFD | 180.09 | `copeland_catalogue_correlation-ZH15K4E-TFD.csv` |
| ZH21K4E-TFD | 139.85 | `copeland_catalogue_correlation-ZH21K4E-TFD.csv` |
| ZH38K4E-TFD | 211.22 | `copeland_catalogue_correlation-ZH38K4E-TFD.csv` |
| ZH45K4E-TFD | 227.04 | `copeland_catalogue_correlation-ZH45K4E-TFD.csv` |
| ZRD42KCE-TFD_copy | 268.30 | `copeland_catalogue_correlation-ZRD42KCE-TFD_copy.csv` |

## Demonstration program

The main program of the source file, at its operating point: R134a,
evaporation at 3 bar (superheating 5 K), condensation at 20 bar. The exhaust
state equations of the original (`h_ex_cp = h_su_cp + W_dot/M_dot` and the
`(p,h)` temperature call) are not part of the demonstration: with the
catalogues embedded in the source file the catalogue power is ≈ 3× the power
of the stored run and `W/M` leaves the range of the fluid (next section).

| Variable | Value | Variable | Value |
|---|---:|---|---:|
| `T_ev` | 0.672 °C | `W_dot` (catalogue, ZH38K4E-TFD) | 11 270.1 W |
| `T_cd` | 67.481 °C | `M_lbmhr` / `M_dot` | 4.283 lbm/hr / 5.397e-4 kg/s |
| `Vs` | 211.22 cm³ | `epsilon_v` | 3.549e-3 |
| `W_dot_zh45` (ZH45K4E-TFD) | 20 631.9 W | `W_err` (self-check) | 0 |

`W_err` is the difference between `W_dot`
and the same polynomial recomputed in the main program: 0 exactly, so the
function and its table read are exact.

## How to run

```bash
coolsolve ./copeland_catalogue_correlation.eescode
```

The five catalogue tables ship as the companion CSVs of the model folder; no
`.initials` and no `coolsolve.conf` are needed (the native file solves as
written, `SUCCESS`, 0 iterations). Models that call the function copy its
definition until `$INCLUDE library:<name>` works (`CS-FEAT-IMPORT`), using
the name `copeland_ari` (see *Conversion log*).

## Results

The values above are what the catalogues embedded in the source file give at
the demonstration point. They are **not** the values of the EES stored
solution of the source file — see the next section.

<!-- FIGURE (added by the maintainer, docs/model_workflow.md §7): catalogue power vs condensing
     temperature (parametric sweep calling copeland_ari); function library - add if useful -->

## Verification

**The stored EES solution cannot be reproduced, by construction of the
collection: the catalogue table it used is not in it.** Hand decoding of the
binary (80-bit Extended runs between the variable records and the plot data —
the embedded-table heuristic of `ees_extract.py` reports five spurious
242×2 "M/index" tables for this file and finds no lookup table) recovered six
catalogue blocks, five of them named. All five named tables have `Vs` row 1 =
139–335 cm³, while **both** stored runs that call this correlation (this file
and TM-0596/CSL-0116) read `Vs` = **82.61 cm³**, and their catalogue powers
(3449.9 W / 3004.2 W) are a factor ≈ 3–4 below what the embedded tables give
at the same points (11 266 W / 12 100 W for ZH38K4E-TFD). The stored runs
therefore used an older, external version of the `ZH38K4E-TFD` table (an
external `.lkt` resolved by name; none exists anywhere in
`~/Nextcloud/thermo_models/`), which the file does not embed and the
collection does not keep. The same conclusion was reached independently for
TM-0596 at import (CSL-0116 README, *How to run*); the four coefficient sets
embedded there evaluate to the same values as the ZH15/21/38/45 tables
recovered here (5.84 / 3.98 / 2.70 / 4.73 at its stored point).

What **is** compared with the stored solution of the source file
(`compare_solution.py` on the native file; 12 common variables):

| Variable | EES stored | CoolSolve | Deviation | Explanation |
|---|---:|---:|---|---|
| `T_ev` | 0.6527 °C | 0.6721 °C | 0.019 K | saturation pressure call, EES 9 vs CoolProp R134a (absolute difference, 2.9 % relative near 0 °C) |
| `T_cd` | 67.452 °C | 67.481 °C | 0.028 K | same |
| `T_su_cp` | 5.653 °C | 5.672 °C | 0.019 K | follows from `T_ev` |
| `v_su_cp` | 0.069445 m³/kg | 0.069453 m³/kg | 0.011 % | within the property tolerance |
| `h_su_cp` | 255 313 J/kg | 403 477 J/kg | 148.16 kJ/kg | reference-state offset of R134a between EES 9 and CoolProp (enthalpy differences and derived results unaffected; the original exhaust-state equations are excluded from the demo, see above) |
| `W_dot`, `M_lbmhr`, `Vs`, `epsilon_v` | 3449.9 W, 437.70 lbm/hr, 82.61 cm³, 0.9272 | 11 270.1 W, 4.283 lbm/hr, 211.22 cm³, 3.549e-3 | factor 3–4 / 102 | catalogue vintage: the stored run's table version is absent (see above) |

The native file solves as written
(`SUCCESS`, 0 iterations, 20 equations in 20 blocks of size 1). The function is exact where an exact
reference exists (`W_err` = 0; the recovered tables reproduce the coefficients
bit-for-bit from the binary; the `M` polynomial recomputed in Python from the
shipped CSV agrees to the last digit) and the property calls agree within the
property tolerances; but the catalogue-dependent outputs (`W_dot`, `M_dot`,
`Vs`, `epsilon_v`: the purpose of the model) differ from the EES stored
solution by the factor 3–4 / 102 explained above and cannot be checked against
an independent reference, because the reference table is lost. As for the other
models of the library whose stored solution cannot be reproduced for a
documented reason (`CSL-0067`, `CSL-0112`, `CSL-0114`), the `verification` field of
`model.json` records exactly what was and was not compared (status `verified` since
the merge of `runs` into `verified` on 2026-10-14).

## Source and attribution

`~/Nextcloud/thermo_models/procedures EES/ARI compressor correlation.EES`
(EES 9.493, comments in English, inventory candidate `TM-0560`), ULiège
Thermodynamics Laboratory collection of S. Quoilin, published under the
library licence (MIT). The catalogue correlation follows the ARI rating
polynomial of the Copeland ZH scroll-compressor data sheets; the file names
no author (initials `SQ` by the folder convention of the collection).

## Conversion log

- **Function name**: the function is shipped as `copeland_ari` (the unique-function-name
  rule, docs/model_workflow.md §4.4): `CSL-0116` carries a copied `copeland` block
  until `CS-FEAT-IMPORT` exists; models that copy this function should use
  `copeland_ari` or rename it locally.
- **2026-10-07 — import** (`tools/ees_extract.py`, CoolSolve repository):
  unit system already SI-C-Pa-J; decimal comma in the stored text converted
  by the extractor; `{$ID$}` licence tag removed. Function, main program and
  comments kept (already English).
- **Tables recovered by hand** (the extractor's embedded-table heuristic
  finds none): six blocks of five 10-value Extended-float columns between the
  variable records and the plot data, five with their table names
  (ZH15K4E-TFD, ZH21K4E-TFD, ZH38K4E-TFD, ZH45K4E-TFD, "ZRD42KCE-TFD(copy)")
  in short-string form after each block; the sixth block has no name, no
  index column and no descriptor and was **not** shipped (noted here for the
  record). Each table = columns W, A, M, Vs × 10 rows, plus a string column
  `index` ("1"…"10") that the function does not use and the companion CSVs
  omit. `ZRD42KCE-TFD(copy)` renamed `ZRD42KCE-TFD_copy` (file-name-safe
  table name).
- **`until i>9`**: kept as in the original (no parentheses).
- **`convert(lbm/hr,kg/s)`**: the demonstration converts the `M` column with
  `convert(lbm/hr,kg/s)` as the original does (1 lbm/hr = 1.259978805556e-4
  kg/s).
- **Exhaust-state equations of the original demo omitted** (see
  *Demonstration program*): with the embedded catalogues `W_dot/M_dot` ≈
  20.9 MJ/kg and the `(p,h)` call leaves the fluid range — a consequence of
  the catalogue vintage, not of the function.
- **Level**: score of docs/taxonomy.md §3 — equations 19 (< 50) → 0;
  largest block 1 → 0; a FUNCTION definition → 1; no multi-zone/discretised
  structure → 0; explicit catalogue correlation, no calibration inside the
  model → 0; no curated guesses (0 iterations) → 0. Total 1 → level 1.

## Limitations

- The catalogues embedded in the file are another vintage than the table of
  the stored run (see *Verification*): the stored `W_dot`, `M` and `Vs` are
  not reproduced.

## Related models

- `CSL-0116` *heat_pump_vitocal_300g*: the heat-pump model that calls this
  correlation in its `'ari'` compressor mode (its native file is still blocked;
  see its README).
- `CSL-0007` *scroll_compressor_semi_empirical*: the Winandy et al. (2002)
  semi-empirical scroll compressor identified on catalogue data (the other
  compressor model of the same heat-pump studies).
- `CSL-0157` *reciprocating_catalogue_r717*: the same catalogue-data approach
  (effectiveness maps from manufacturer rows) for the R717 reciprocating
  member of the same 2002 Laborelec 5-file family, as a `DUPLICATE` array
  model instead of a correlation function.
- `CSL-0136` *polynomial_compressor_en12900*: the other catalogue polynomial of
  the library — the EN 12900 map of a screw compressor (translation of the
  TESPy `PolynomialCompressor`, Cecchinato et al. 2010). Same ten monomials in
  the same order (°C instead of °F) but evaluated for the isentropic and the
  volumetric efficiency instead of power and mass flow; its README cross-checks
  the two at a shared operating point.
- `CSL-0389` *ahri540_compressor_map*: the ANSI/AHRI 540-2004 rating
  procedure — the same ARI 10-coefficient polynomial family (°F), but as the
  standard's own unit-aware procedure returning capacity and COP from embedded
  coefficient sets instead of reading catalogue tables.
