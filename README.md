# DESE71019 Modelling and Simulation: Planet 2

Water, seasons and a Vegetation–Bug–Bird food chain, written up as a (fictional) Magrathea Ltd planet-design commission.

## Notebooks

Run each notebook from top to bottom in a fresh kernel. Figures are saved to `Notebooks/figures/`.

| Report section | Notebook | Contents |
| --- | --- | --- |
| 3. Budget prototype | `00_Planet_0_Prototype_Vegetation_Bug.nb` | Two-species model, scaling, equilibria, Bug-invasion transcritical, phase plane, interactive phase plane |
| 4. Planet 1 | `01_Planet_1_Global_Stability.nb` | Adds Birds, scaled groups, Bird threshold, eigenvalues and timescales, Lyapunov proof of global stability |
| 5.1 Water limitation | `Planet_2_Alpha_Water_Limitation.nb` | Capped water response, constant-water transcritical at W = 0.4 |
| 5.2 Seasons | `Planet_2_Beta_Seasonal_Reference.nb` | Seasonal reference response (mean water 0.7, A = 0.2, T = 20) |
| 5.3, 6. The dials | `02_Planet_2_Bird_Invasion_Threshold.nb` | Bird invasion rate, seasonal threshold, Poincaré map, amplitude × mean-water map, interactive explorer, GIF |
| 7. Year length | `03_Planet_2_Year_Length.nb` | Threshold against year length, resonance with the natural period |
| 8, 9. Intervention and robustness | `04_Intervention_and_Robustness.nb` | Minimum redistribution, design options, sensitivity |
| 9. Numerics | `05_Numerical_Methods_and_Cost.nb` | Euler and RK4, order of accuracy, Euler stability limit, computational cost |

## Units and status

Time is measured in Planet 2 months; a Planet 2 year is 20 months. Biomass is in arbitrary density units. All parameters are illustrative, so results are model projections, not ecological forecasts.

## AI use

GitHub Copilot and Claude were used as coding assistants. All ideas, decisions, interpretations and checks are the authors own.
