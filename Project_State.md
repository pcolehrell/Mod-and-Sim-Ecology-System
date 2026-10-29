Project State
Last updated: 29 October 2026
Project status: Autonomous baseline definition
Current model stage: M0 planning
Source of truth: This file records the current project scope, decisions and unresolved issues.

1. Status labels
Information in this file is classified as:

CONFIRMED: Supported by the assessment brief, module material or direct module-lead feedback.
PROVISIONAL: Current working decision that may change when better evidence becomes available.
INFERRED: Reasonable interpretation of available evidence, but not an explicit requirement.
UNRESOLVED: Decision or evidence gap that still needs to be addressed.
REJECTED: Alternative that has been considered and ruled out.
DEFERRED: Possible later addition that is not currently justified.
2. Assessment requirements
PROVISIONAL: Approximately 3,000-word assessed report.
PROVISIONAL: Reproducible Wolfram Mathematica notebook.
PROVISIONAL: Supporting figures and references.
PROVISIONAL: Organised GitHub repository.
UNRESOLVED: Exact published assessment criteria.
UNRESOLVED: Exact submission requirements.
UNRESOLVED: Current module-specific AI-use and acknowledgement requirements.
The actual assessment brief will take priority when it becomes available.

3. Confirmed module-lead feedback
CONFIRMED: A vegetation–herbivorous insect–insectivorous bird system is an appropriate ecological baseline.
CONFIRMED: The baseline should first be established as a stable and interpretable ecological system.
CONFIRMED: It is interesting and appropriate to investigate two distinct changes in water availability:
substantially increased seasonal variation;
declining overall mean water availability.
CONFIRMED: These two water-forcing scenarios should be distinguished rather than treated as the same physical problem.
CONFIRMED: The engineering contribution can later translate mathematical findings into a useful practical recommendation.
CONFIRMED: The engineering recommendation may be guided by a collapse point, viability threshold or another important system result.
CONFIRMED: Engineering intervention development is not the immediate task.
4. Provisional research question
PROVISIONAL: How do increased seasonal variation and declining mean water availability affect the stability and viability of a vegetation–herbivorous insect–insectivorous bird ecosystem?
This question remains provisional because the following are not yet fixed:

geographic context;
species or functional groups;
definition of ecological viability;
definition of collapse;
water-forcing representation;
final engineering recommendation.
5. System boundary
5.1 Ecological states
PROVISIONAL: Vegetation biomass or abundance.
PROVISIONAL: Herbivorous insect abundance.
PROVISIONAL: Insectivorous bird abundance.
5.2 Intended ecological relationships
PROVISIONAL: Vegetation supports herbivorous insects through food or habitat availability.
PROVISIONAL: Herbivorous insects reduce vegetation through consumption.
PROVISIONAL: Herbivorous insects support insectivorous birds through prey availability.
PROVISIONAL: Insectivorous birds reduce insect abundance through predation.
PROVISIONAL: Birds may indirectly benefit vegetation by limiting herbivory.
These mechanisms require evidence from the selected ecological context.

A direct bird–vegetation interaction will not be added unless it is justified by evidence and affects the model conclusion.

5.3 Environmental input
PROVISIONAL: Water availability is an environmental input rather than an ecological population.
PROVISIONAL: Water availability will be constant in M0.
PROVISIONAL: Water availability will become an external time-dependent forcing after the baseline is understood.
UNRESOLVED: Which vegetation process is affected by water availability.
UNRESOLVED: Whether evidence supports direct water effects on insects or birds.
5.4 Outside the current system boundary
DEFERRED: Managed reservoir or storage state.
DEFERRED: Explicit soil-water state.
DEFERRED: Weather as an additional dynamic state.
DEFERRED: Spatial structure.
DEFERRED: Migration or dispersal.
DEFERRED: Stochastic forcing.
DEFERRED: Multiple vegetation, insect or bird species.
6. Model-development sequence
M0: Autonomous ecological baseline
CONFIRMED IN PRINCIPLE: M0 will contain vegetation, herbivorous insects and insectivorous birds.
CONFIRMED IN PRINCIPLE: Water availability will be held constant.
IMMEDIATE OBJECTIVE: Establish a feasible, stable and interpretable ecological baseline.
UNRESOLVED: Final mathematical interaction functions.
UNRESOLVED: Final notation.
UNRESOLVED: Parameter values and ranges.
UNRESOLVED: Initial conditions.
UNRESOLVED: Whether non-dimensionalisation will improve the analysis.
Potentially appropriate M0 analysis includes:

dimensional consistency;
variables, parameters and units;
feasible stationary states;
nullclines where useful;
Jacobian;
eigenvalues;
local stability;
phase-space behaviour;
characteristic timescales;
threshold conditions;
numerical confirmation of analytical results.
No equation or analysis method will be included merely for sophistication.

M1: Historical seasonal water forcing
PROVISIONAL: Introduce periodic water availability after M0 has been understood.
OBJECTIVE: Establish a stable recurring ecological response under a historical seasonal regime.
Potentially appropriate M1 analysis includes:

ecological time histories after sufficient spin-up;
annual means;
annual minima and maxima;
phase lags;
convergence to a recurring annual response;
annual Poincaré sampling where useful.
A forced periodic response will not automatically be described as an autonomous limit cycle.

M2a: Increased seasonal variation
CONFIRMED IN PRINCIPLE: Increase the amplitude of seasonal water variation.
PROVISIONAL: Initially hold mean water availability constant.
OBJECTIVE: Test whether more severe wet and dry periods threaten ecological viability because of seasonal distribution rather than insufficient total supply.
M2b: Declining mean water availability
CONFIRMED IN PRINCIPLE: Reduce mean water availability.
PROVISIONAL: Initially control seasonal amplitude.
OBJECTIVE: Test whether long-term decline in water supply threatens ecological viability.
Later engineering stage
DEFERRED: Engineering intervention model.
UNRESOLVED: Whether the eventual recommendation will involve storage capacity, water-release guidance, habitat management or another intervention.
PROVISIONAL: The engineering recommendation should be derived from the ecological findings.
PROVISIONAL: A collapse point, viability threshold or critical forcing condition may provide the basis for the recommendation.
7. Variables and notation
No final notation has been selected.

Before notation is confirmed, each state variable must have:

a clear ecological meaning;
appropriate units;
a defined domain;
a non-negative interpretation;
a consistent name in the report and notebook.
Notation must not be changed silently. Any change must be recorded in the change log.

8. Assumptions register
No ecological assumptions are yet confirmed.

Each future assumption should record:

the assumption;
the model version affected;
why it is needed;
evidence or justification;
expected consequence;
limitation introduced;
whether sensitivity analysis is required.
Assumptions must not be presented as measured facts.

9. Parameter register
No parameter values have been selected.

Each future parameter should record:

symbol;
meaning;
units;
model version;
nominal value or range;
evidence source;
confidence level;
sensitivity treatment.
Arbitrary percentage variation will not be used without justification.

10. Evidence status
CONFIRMED: The two supplied past reports were very high-scoring examples, based on direct information from the student.
INFERRED: The reports support staged model development, analytical baseline characterisation and the use of each extension to address an identified limitation.
NOT CONFIRMED: Every equation, parameter choice or advanced mathematical claim in the examples is correct.
NOT CONFIRMED: Every method used in the examples is compulsory for this project.
UNRESOLVED: Geographic context.
UNRESOLVED: Functional groups or named species.
UNRESOLVED: Evidence for vegetation–insect–bird interactions.
UNRESOLVED: Seasonal water data.
UNRESOLVED: Ecological parameter ranges.
UNRESOLVED: Relevant ecological timescales.
UNRESOLVED: Ecological viability criteria.
UNRESOLVED: Relevant material from Danby.
UNRESOLVED: Full assessment brief and criteria.
11. Collapse and viability
UNRESOLVED: Which ecological function the project must protect.
UNRESOLVED: Whether success requires persistence of all three ecological states.
UNRESOLVED: Whether predator loss alone constitutes collapse.
UNRESOLVED: Positive viability threshold.
UNRESOLVED: Permitted duration below a threshold.
UNRESOLVED: Required recovery period.
UNRESOLVED: Design horizon.
Potential distinctions include:

regime shift;

degradation;

loss of trophic coexistence;

quasi-extinction;

persistent low-biomass state;

ecological collapse.

REJECTED: Defining collapse solely as exact mathematical or numerical zero.

REJECTED: Assuming predator loss necessarily causes insect outbreak or vegetation collapse.

12. Numerical quality requirements
When numerical implementation begins:

the notebook should run from top to bottom where practical;
parameters should be defined centrally;
symbolic analysis should be separated from numerical simulation;
important numerical results should be verified;
positivity and boundedness should be checked;
analytical special cases should be used where available;
solver settings should be recorded;
sensitivity to numerical settings should be tested where relevant;
unexecuted behaviour must not be described as verified.
The project must distinguish:

numerical error;
structural model uncertainty;
parameter uncertainty;
initial-condition sensitivity.
13. Rejected or deferred complexity
Rejected at the current stage
REJECTED: Adding complexity solely to appear sophisticated.
REJECTED: Treating water, weather, vegetation, insects, birds and engineering storage as simultaneous initial states.
REJECTED: Assuming all three ecological entities must interact directly with both of the others.
REJECTED: Forcing bifurcations, limit cycles or chaos into the project.
REJECTED: Treating finite-time numerical convergence alone as proof of stability.
REJECTED: Treating numerical underflow as ecological extinction.
Deferred
DEFERRED: Reservoir dynamics.
DEFERRED: Explicit soil-water dynamics.
DEFERRED: Spatial structure.
DEFERRED: Stochastic climate forcing.
DEFERRED: Migration.
DEFERRED: Multiple species within each trophic group.
DEFERRED: Formal optimisation.
DEFERRED: Comparison of multiple engineering interventions.
14. Current risks
RISK: Selecting a mathematically convenient ecological structure without sufficient ecological evidence.
RISK: Introducing too many mechanisms before the baseline is understood.
RISK: Using parameter values that cannot be justified.
RISK: Defining collapse only after observing the desired simulation result.
RISK: Confusing seasonal redistribution with decline in total water supply.
RISK: Allowing the engineering recommendation to become disconnected from the mathematical findings.
RISK: Making stronger predictive claims than the evidence and calibration permit.
15. Immediate actions
Define the purpose and minimum ecological mechanisms of M0.
Identify an evidence-rich vegetation–herbivorous insect–insectivorous bird context.
Prepare the M0 variables, interactions, units and assumptions register.
Identify what evidence would be required for each interaction.
Obtain and review the actual assessment brief and criteria.
Confirm current module-specific AI-use requirements.
16. Questions for Professor Freddie Page
No immediate scope question is required following the latest discussion.

Future questions should be added only when the answer would materially affect the next project stage.

Possible later questions include:

expected numerical verification depth;
whether non-dimensionalisation is expected where useful;
acceptable ecological viability definitions;
expectations for the eventual engineering recommendation.
17. Change log
29 October 2026
Confirmed vegetation, herbivorous insects and insectivorous birds as the baseline system direction.
Confirmed constant water availability for the autonomous baseline.
Confirmed increased seasonal variation and declining mean availability as separate later investigations.
Deferred reservoir modelling and the engineering intervention.
Recorded the engineering contribution as a later practical interpretation of ecological results.
Recorded both supplied past reports as very high-scoring comparative evidence.
