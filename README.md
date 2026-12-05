# DESE71019 Modelling and Simulation: Planet 2

Water, seasons and a Vegetation–Bug–Bird food chain, written up as a (fictional) Magrathea Ltd planet-design commission.

## Notebook map

Run each notebook top to bottom in a fresh kernel. The `v2` notebooks write their figures to `Notebooks/v2/figures/`.

| Report section | Notebook | What it does |
| --- | --- | --- |
| 3. Budget prototype | `v2/00_Planet_0_Prototype_Vegetation_Bug.nb` | Two-species model, non-dimensionalisation, equilibria, Bug-invasion transcritical, phase plane, Lyapunov check |
| 4. Planet 1 | `v2/01_Planet_1_Global_Stability.nb` | Three-species model, scaled groups, Bird threshold q*, eigenvalues and timescales, Lyapunov proof of global stability, 3D trajectory |
| 5.1 Water limitation | `final_v1/Planet_2_Alpha_Final.nb` | Capped water response, constant-water transcritical at W = 0.4 |
| 5.2 Seasons | `final_v1/Planet_2_Beta_Final.nb` | Seasonal reference response (mean 0.7, A = 0.2, T = 20) |
| 5.3, 6. The dials | `v2/02_Planet_2_Bird_Invasion_Threshold.nb` | Bird invasion rate (Floquet exponent), seasonal threshold, verification against the full model, Poincaré map, amplitude × mean-water map, interactive explorer, GIF |
| 7. Year length | `v2/03_Planet_2_Year_Length.nb` | Threshold against year length, resonance with the 15.4-month natural period |
| 8, 9. Intervention and robustness | `v2/04_Intervention_and_Robustness.nb` | Minimum redistribution by root-finding, design options, parameter and initial-condition sensitivity |
| 9. Numerics | `v2/05_Numerical_Methods_and_Cost.nb` | Hand-coded Euler and RK4 on Planet 1: order of accuracy, Euler stability limit from the eigenvalues, evaluation cost, and the cost of the invasion test against direct simulation |

`final_v1/` holds the earlier submission-candidate notebooks (Gamma, Delta, Epsilon, Omega and the sensitivity check), which v2 supersedes. They are kept for the audit trail.

## Independent cross-check

`verification/` contains a Python (SciPy) re-implementation of the same model, used to cross-check every number in the report. Run the scripts from inside `verification/`:

```
pip install numpy scipy matplotlib
python thresholds_and_year_length.py   # writes res3.json
python heatmap.py                      # writes heat.npz
python sensitivity.py
python intervention_options.py
python preview_figures.py              # needs res3.json and heat.npz
```

## Units and status

Time is in Planet 2 months, and the Planet 2 year is 20 months. Biomass is in arbitrary density units. All parameters are illustrative, not calibrated: results are model projections, not ecological forecasts.

## AI use

GitHub Copilot and Claude were used as coding and writing assistants. Claude wrote the v2 notebooks and the Python cross-check. The student is responsible for running, checking and interpreting all of it.
