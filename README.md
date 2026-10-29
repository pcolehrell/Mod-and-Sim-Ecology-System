DESE71019 Modelling and Simulation
Project title
Provisional: Water forcing in a vegetation–herbivorous insect–insectivorous bird ecosystem

Project status
This repository contains work in progress for the DESE71019 Modelling and Simulation coursework at Imperial College London.

The project is currently developing an autonomous ecological baseline comprising:

vegetation;
herbivorous insects;
insectivorous birds.
Water availability will initially be held constant so that the behaviour and stability of the ecological system can be understood before environmental forcing is introduced.

Following discussion with Professor Freddie Page, two changes in water availability will subsequently be investigated separately:

increased seasonal variation in water availability while initially controlling mean availability;
declining mean water availability while initially controlling seasonal variation.
The engineering recommendation is deferred until the ecological response and a defensible viability, collapse or critical-transition criterion have been identified.

Provisional research question
How do increased seasonal variation and declining mean water availability affect the stability and viability of a vegetation–herbivorous insect–insectivorous bird ecosystem?

The final question may be refined after the ecological context, model assumptions and viability criteria have been established.

Model-development sequence
M0: Autonomous ecological baseline
The first model will contain:

vegetation;
herbivorous insects;
insectivorous birds;
constant water availability.
The intended analysis includes:

variables, parameters and units;
model assumptions;
feasible stationary states;
nullclines where useful;
Jacobian and eigenvalue analysis;
local stability;
phase-space behaviour;
characteristic ecological timescales;
numerical confirmation of analytical results.
M1: Historical seasonal water forcing
After the autonomous baseline has been understood, periodic water availability will be introduced to represent a historical seasonal regime.

The intended investigation includes:

ecological time histories after sufficient spin-up;
annual means, minima and maxima;
phase lags between vegetation, insects and birds;
convergence to a recurring annual response;
annual Poincaré sampling where useful.
M2a: Increased seasonal variation
The amplitude of seasonal water variation will be increased while mean water availability is initially controlled.

This stage will investigate whether more severe wet and dry periods can threaten ecological viability even when overall annual water availability remains similar.

M2b: Declining mean water availability
Mean water availability will be reduced while seasonal amplitude is initially controlled.

This stage will investigate how long-term reduction in water supply affects ecological stability and viability.

Later engineering interpretation
The engineering response is not yet fixed.

A later engineering recommendation should translate the ecological findings into a useful and defensible practical suggestion. It may be guided by an identified collapse point, viability threshold or other critical model result.

Reservoir dynamics and other interventions will not be introduced until the ecological baseline and water-forcing results justify them.

Repository contents
README.md: public overview of the project and repository.
PROJECT_STATE.md: current decisions, assumptions, evidence gaps and unresolved questions.
DESE71019_Model.nb: reproducible Wolfram Mathematica notebook.
Additional folders will be added only when required for data, figures or other project outputs.

Software
Wolfram Mathematica, version to be recorded.
Microsoft Word for the assessed report.
GitHub for version control and remote access.
Reproducibility
The Mathematica notebook should run from top to bottom where practical.

The notebook will:

define variables, parameters and units clearly;
centralise parameter definitions;
distinguish symbolic analysis from numerical simulation;
record parameter sources and assumptions;
label figures with variables, units and relevant parameter values;
document numerical solver settings;
include appropriate numerical verification;
generate important figures reproducibly.
Interpretation
The project is currently intended as a scenario-based modelling investigation.

Results should be described as model projections or results under the assumed parameter regime. They should not be presented as calibrated ecological forecasts unless sufficient calibration and validation are later completed.

Repository visibility
This repository is public so that the module lead can inspect the project remotely.

The repository must not contain:

passwords or access tokens;
personal or confidential information;
restricted datasets;
copyrighted books or journal articles;
copies of other students’ coursework without permission;
material prohibited by Imperial College London assessment rules.
