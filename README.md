# CoolSolve Library

An open, curated library of **thermodynamic and energy-system models written in
the EES language**, documented, verified and ready to run in
[CoolSolve](https://github.com/CoolProp/CoolSolve) — the open-source,
EES-compatible equation solver built on [CoolProp](https://github.com/CoolProp/CoolProp).

**[Browse the library online](https://coolsolve.squoilin.eu/library/)**: more than 400 models, each with a page that
shows its equations, its results and its sources, and more than 140 with an
[interactive dashboard](https://coolsolve.squoilin.eu/library/dashboards/). Any model opens in CoolSolve in the browser.

> **Status:** models are added one by one following the [roadmap](roadmap.md). The dashboard
> [`library.html`](library.html) lists the content of this checkout, without network access.

## Why this library

Decades of teaching and research in thermodynamics produced hundreds of
equation-based models — exercises, component models, cycles, research case
studies — scattered over personal folders, course websites and software
libraries, often redundant, in several languages and for proprietary tools.
This library gathers them in one place and makes them:

- **organised** — a flexible taxonomy (by physical system) with facets for the
  model kind, complexity level and CoolSolve status;
- **harmonised** — EES language, SI units (°C, Pa, J), English comments, a
  standard header and a standard README for every model;
- **verified** — each import is compared with the results of the original tool
  (e.g. the solution stored in the EES file) and every runnable model has a
  regression baseline;
- **attributed** — every model states its source, authors, link and license;
- **built into CoolSolve** — each CoolSolve build fetches the latest library
  (the `main` branch of this repository) and embeds it: the *Library* button of
  the GUI follows the taxonomy and opens a whole model folder in one click
  (verified models), and the dashboard served at `/library/` lists every model,
  blocked ones included, each with an *Open in CoolSolve* link. Any model
  imports the functions and procedures of a library model with
  `$INCLUDE <name>` (e.g. `$INCLUDE hx_ees_function` for the EES `HX` function;
  the *Library* menu and each model page have a button that copies the line), see
  [CoolSolve support](https://github.com/CoolProp/CoolSolve/blob/main/docs/model_library_support.md).

The library covers the whole range from introductory exercises to
research-grade models, and steady-state, dynamic, optimisation and
function-library models — each clearly labelled.

## Organisation

```
CoolSolve_Library/
├── models/                 one folder per model, organised by category (see below);
│                           some have an HTML dashboard in `dashboards/`
├── sources/                inventories of the source collections (the backlog)
├── docs/
│   ├── taxonomy.md         categories, kinds, complexity levels, status, naming rules
│   ├── model_workflow.md   how models are triaged, imported, verified and documented
│   ├── dashboards.md       how the HTML dashboards are written and checked
│   ├── dashboard_backlog.md  what to draw for each model, done or not
│   ├── dashboard_run.md    batches of dashboards: done, waiting (tools/dashboard_run.py)
│   └── dashboard_notes.md  what the authors of the pages found in the models
├── templates/model/        README, model.json and .eescode header templates
├── templates/dashboard/    drawing helpers copied into the dashboards
├── tools/
│   ├── build_index.py      validates the library, regenerates the index files
│   ├── dashboard_tool.py   checks, pictures and slider tests of the dashboards
│   ├── dashboard_run.py    batches of dashboards given to agents
│   ├── library_dashboard.html  template of library.html
│   ├── move_model.py       moves/renames models by ID (taxonomy changes: git mv,
│   │                        previous_paths, link rewrites, new categories, rebuild)
│   └── test_models.py      solves the models with CoolSolve, compares with baselines
├── taxonomy.json           declared categories (machine-readable)
├── library.html            dashboard: models, functions, gaps       (generated)
├── library.json            the index, read by CoolSolve             (generated)
├── redirects.csv           old paths of moved/renamed models        (generated)
└── roadmap.md              work programme and progress log
```

Categories (taxonomy v0.3, 12 top categories, 57 subcategories of 2–7 models, see [docs/taxonomy.md](docs/taxonomy.md)):

```
models/
├── fundamentals/      properties · property_libraries · tanks_vessels ·
│                      piston_cylinders · steady_flow · second_law · combustion
├── heat_transfer/     conduction_radiation · internal_convection ·
│                      external_convection · natural_convection · two_phase ·
│                      pressure_drop
├── heat_exchangers/   methods · effectiveness_lmtd · plate · zoned_discretised ·
│                      condensers_evaporators
├── machines/          reciprocating_compressors · rotary_compressors ·
│                      compressor_maps · turbocompressors · turbomachine_design ·
│                      steam_turbines · expanders · pumps · fans
├── components/        boilers_burners · nozzles_ejectors · piping_valves · storage
├── power_cycles/      steam_basic · steam_advanced · orc_design ·
│                      orc_applications · gas_turbine_design ·
│                      gas_turbine_offdesign · jet_propulsion ·
│                      supercritical_combined
├── engines/           air_standard_cycles · engine_models · sizing · performance
├── refrigeration_heat_pumps/
│                      refrigeration_cycles · refrigeration_systems · absorption ·
│                      heat_pump_cycles · heat_pump_systems · high_temperature
├── hvac/              psychrometrics · cooling_coils · air_handling ·
│                      cooling_towers · evaporative_coolers
├── buildings/          zone models · greenhouses
├── renewables/
└── energy_systems/
```

The taxonomy can evolve: models are identified by a permanent ID (`CSL-0001`),
never by their path, and all index files are regenerated from the folders, so
categories can be split, renamed or re-organised without breaking references.

## Reading the badges

Every model README starts with three badges:

| Complexity level | Kind | Status in CoolSolve |
|---|---|---|
| 🟢 **Level 1 · Introductory** — first courses, textbook exercises | ⚙️ **Steady-state** — algebraic, one operating point | ✅ **Verified** — runs in CoolSolve and its results were checked; the `verification` field of each model says how (agreement with an EES file, a re-run of the source code, a publication, balance and plausibility checks…) |
| 🔵 **Level 2 · Intermediate** — complete cycles, components with correlations | ⏱️ **Dynamic** — time integration (`INTEGRAL`) |
| 🟠 **Level 3 · Advanced** — semi-empirical, multi-zone, off-design | 🎯 **Optimisation** — needs Min/Max (not yet in CoolSolve) | ⚠️ **Runs (modified)** — runs after documented simplifications |
| 🔴 **Level 4 · Research** — calibrated, large research models | 🧩 **Function library** — reusable functions/procedures | ⛔ **Blocked** — needs a missing CoolSolve feature · ❌ **Failing** · 📄 **Documented only** |

Levels 1–2 form the educational part of the library, levels 3–4 the
engineering and research part. The rating rubric is in
[docs/taxonomy.md §3](docs/taxonomy.md#3-level--complexity-rating).

## A model folder

Each model folder is a self-contained CoolSolve project:

| File | Content |
|---|---|
| `README.md` | Description, problem statement, model equations, how to run, results (tables and a diagram or plot), verification, source and attribution, conversion log, limitations |
| `model.json` | Metadata: ID, title, kind, level, status, fluids, tags, origin (source, authors, link, license), verification (how the results were checked), CoolSolve gaps |
| `<name>.eescode` | The model in EES language, starting with a commented introduction and with English comments on the equations |
| `<name>.initials`, `coolsolve.conf`, `<name>-<table>.csv` | Guess values, solver settings, lookup tables (when needed) |
| `<name>.sol` | CoolSolve solution, also used as regression baseline |
| `<name>_<variant>.eescode` (+ `.sol`) | Variants; for a `blocked` model, `<name>_coolsolve.eescode` is the verified runnable variant of the native file; each variant with a `.sol` is regression-tested |
| `figures/` | Thermodynamic diagram or plot made with CoolSolve, shown in the README |

Pick the model in the *Library* menu of the CoolSolve GUI (the whole folder is
loaded: initial values, tables, configuration), open `<name>.eescode` from a
checkout (companion files are picked up automatically), or run
`coolsolve ./<name>.eescode`.

## The model table

The `model.json` of each model folder is the single source of truth.
`tools/build_index.py` derives two files from them — never edit them by hand:

- [`library.html`](library.html), the **dashboard** (open it in a browser, it
  works from disk; CoolSolve serves the same page at `/library/` and then adds
  an *Open in CoolSolve* button — and one per variant file — to every model, and
  a link to its page, `/library/models/<category>/<name>/`, with the README, the
  dashboard and the code). Its landing page, *Explore*, follows the taxonomy and the
  `models/` folders: one section per category, one card per subcategory with its
  models, and links to the table. The other views are sortable and filterable
  tables of the models (ID, title, category, kind, level, status, fluids, size,
  verification, with or without an HTML dashboard), of every function and procedure of the library (to find
  reusable building blocks), and of the CoolSolve gaps with the models they
  block; every view and filter has its own address (`library.html#/models?category=components/storage&status=blocked`,
  `library.html#CSL-0012`), so links can be shared. A click on a model shows its
  summary, origin, verification, functions, related models, links to its README,
  and — for a blocked model — the description of each gap, taken from the
  CoolSolve register (`../CoolSolve/docs/model_library_support.md`, or
  `--register PATH`);
- [`library.json`](library.json), the same index for tools and for CoolSolve,
  which embeds the library at compile time. Its files must be regenerated and
  pushed for CoolSolve to see a change: the allow-list of what CoolSolve embeds
  is `EMBED_FILES` in `tools/build_index.py` (mirrored in CoolSolve's
  `cmake/embed_library.cmake`; the CoolSolve build warns when the file counts
  differ).

## Sources

| Source | Content | Inventory |
|---|---|---|
| ULiège thermodynamics collection (S. Quoilin) | 552 EES files (incl. archived copies), **341 distinct models** after de-duplication: teaching (applied thermodynamics, thermal machines, internal-combustion engines, HVAC) and research/reference models (ORC, heat pumps, components, ULiège model bank, Laborelec toolkit), 2002–2023 | [sources/thermo_models](sources/thermo_models/) |
| CoolSolve examples | 47 models of the CoolSolve test suite (they stay in CoolSolve and are classified here) — MIT | [sources/coolsolve_examples](sources/coolsolve_examples/) |
| [LaboThapPy](https://github.com/PyLaboThap/LaboThapPy) | 74 candidates: Python components, correlations and cycles of the ULiège/UCLouvain/UMONS thermodynamics labs — Apache-2.0 | [sources/labothappy](sources/labothappy/) |
| [TESPy](https://github.com/oemof/tespy) | 52 candidates: component equations, tutorials and validated example plants (CGAM, SEGS, sCO2…) — MIT | [sources/tespy](sources/tespy/) |
| [EES examples](https://github.com/EES-Community/ees-examples) | The F-Chart EES example collection (S. A. Klein / F-Chart Software, with the textbook examples of Nellis & Klein, Klein & Nellis, Herold, Radermacher & Klein, Barron & Nellis): 122 files of the local EES example library and 479 files of the EES-Community repository, triaged; textbook statements paraphrased — MIT | [sources/ees_library](sources/ees_library/), [sources/ees_examples](sources/ees_examples/) |
| [ThermoCycle](https://github.com/thermocycle/Thermocycle-library) | Modelica library of the ULiège Thermodynamics Laboratory (665 files, mostly dynamic): 7 steady-state candidates kept — solar collector receiver and loss correlations, empirical expander/pump maps, flow-boiling and in-cylinder heat-transfer correlations — MIT | [sources/thermocycle](sources/thermocycle/) |
| [Upheat-INES HTHP framework](https://hdl.handle.net/2268/298552) (Abedini et al. 2023) | Python/CoolProp single-stage heat-pump model on pure fluids and binary mixtures (process-integrated streams, internal heat exchanger, pinch search, optimiser, screening of 1346 mixtures) of the publication *Energy Convers. Manag.* 277 (2023) 116652 — KU Leuven et al.; the maintainer is a co-author; no LICENSE file in the copy (credited and linked) | [sources/upheat_hthp](sources/upheat_hthp/) |

Source files are not copied into the library: each model references its
source by path, URL or library name, and credits the authors of the original
model (README and `model.json`). Models translated from other libraries are
published under the library license with full credits to the original
authors.

## Contributing

Read the [model workflow](docs/model_workflow.md) and pick a task from the
[roadmap](roadmap.md). Importing an EES file relies on the CoolSolve tools
`tools/ees_extract.py` and `tools/compare_solution.py`, documented in
[CoolSolve docs/ees_import.md](https://github.com/CoolProp/CoolSolve/blob/main/docs/ees_import.md).
Before committing, run:

```bash
python3 tools/build_index.py
python3 tools/backlog_stats.py          # inventories well-formed
python3 tools/test_models.py --coolsolve ../CoolSolve/build/coolsolve   # main files and variants
```

CoolSolve aims to read native EES code: when a model needs a feature CoolSolve
lacks, the model keeps its EES syntax (a runnable variant may ship beside it) and the gap is reported in the
[CoolSolve gap register](https://github.com/CoolProp/CoolSolve/blob/main/docs/model_library_support.md).

## License

[MIT](LICENSE). Models translated or adapted from third-party sources credit
the authors of the original models in their README and `model.json`.

**Maintainer:** [Sylvain Quoilin](https://www.uliege.be/cms/c_9054334/en/directory?uid=U203754) —
[ISES Research Group](https://www.ises.uliege.be/), Université de Liège.
