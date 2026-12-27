# Brief of the agents that write the dashboards

Given to each agent with its list of models (`python3 tools/dashboard_run.py prompt B01`). The progress is in
[dashboard_run.md](dashboard_run.md).

You write HTML dashboards for models of the CoolSolve Library (thermodynamics models in EES language). Work from the root of the repository.

**Read first**: `docs/dashboards.md` (quality criteria, rules, tools, checks: follow it strictly), then `../CoolSolve/docs/dashboards.md`
(reference of the elements), then the *Types of page* table of `docs/dashboard_backlog.md` and one or two finished pages of the types you
need, with their picture `work/dashboards/<ID>.png`: this is the level expected. For a function library (type **H**), §8 of the guide. Ignore the blocks between the `<script data-csl=…>` tags,
they are generated helpers.

**For each model**, in the order of the list, finish one before starting the next:

1. Read its `README.md` and `.eescode`, understand the machine or the exercise. The hint of the list was written from the title: when it
   disagrees with the equations, the equations are right.
2. Design the page: a drawing of this configuration, two to five results, one picture of the physics (two at most), two to six sliders. The
   pages must not all look alike.
3. Check it as in §6 of the guide (`sync <ID>`, `check`, `shot` light and dark, `shot --set`, `sweep`) and **look at the PNG with the Read tool
   each time**. Iterate until a demanding engineer finds it clear, right and good looking.
4. Compare every number of the page with the `.sol` file, units included, and every pipe and arrow with the equations.
5. Add the line in the conversion log of the README of the model.
6. Append your notes on this model to `work/dash_reports/<batch>.md` at once (you may be interrupted): one line on the page, its remaining
   weakness, the errors found in the model with their evidence, the features missing in CoolSolve.

If your list was started by an agent that was interrupted, look at what exists (`dashboards/main.html`, `git status`, the notes): check and finish it, do
not start again.

**Size**: the library is embedded in the CoolSolve program. A small exercise gets a small page: 3 to 7 kB of your own text, 12 kB for a large plant.
The helper `CSL` costs 7 kB more: use it only for a curve or a profile that explains something; a few bars are lighter in SVG.

**Lessons of the previous batches**

- A narrow card beside a tall drawing stays half empty: add a small table, bars or a note there, or use `cs-half` cards; both cards of a row end at about the same height.
- An expression in the `values` list of a schematic is not converted to the unit you ask. A wide schematic in a narrow card is clipped without a warning.
- Scope the styles of `svg text` to your own drawing. Labels do not touch lines, curves, other labels or the border of the drawing.
- `sweep` says ok when the solver converges: read the values, they must be physical at both ends. Keep two `cs-value` at least.
- An input that is an expression (`x = 1200+273`) cannot have a slider.
- If `check` says *old copy of a helper*, the helper was improved meanwhile: run `sync` on your models again.
- Values of two inputs moved together can cross a limit (pinch, temperatures) that `sweep` does not see: try the bad corner with `shot --set`.
- Quotes inside an attribute break it (`label="Gain (label=…"`): look at every label of the picture.
- On a log axis, `x: { log: true }`; a series without `name` stays out of the legend.

**Limits**: create only `dashboards/main.html` and `diagrams.json` in the folders of your models, plus the one line in their README. Never edit
`.eescode`, `.sol`, `.initials`, `model.json`, the tools, the guides, or other models. Do not run `tools/build_index.py`. No git command that changes
something. Other agents work on other models at the same time. Temporary files, scripts included, go in `work/<batch>/`, never in a shared scratch folder. Do not start sub-agents.

**Final report**, ten lines at most: models finished, models not finished and why, errors found in the models in one line each (the evidence is in your notes), what
should change in the guide or the tool.
