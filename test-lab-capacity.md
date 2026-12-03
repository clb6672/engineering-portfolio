# Can the test lab meet Friday's demand?

**Decision.** A fictional engineering lab must decide whether to extend a shift or defer work. On Friday, the test bench has 10 staffed hours, but calibration takes 30 minutes. Twelve acceptance checks require 40 minutes each and four characterization checks require 30 minutes each. There is one test bench and no parallel work. Assume setup is included in each check time; additional staffing requires approval. Characterization work may be deferred only with the work owner's approval.

**Baseline.** Demand is 600 bench-minutes: 480 for acceptance plus 120 for characterization. Usable capacity is 570 bench-minutes, so the plan is short by 30 minutes. This is a capacity check, not a schedule or a probability-of-completion forecast.

| Option | Baseline result | What could change the decision |
| --- | --- | --- |
| Extend the shift by 30 minutes | Completes all planned work with zero margin | Staffing approval and any test overruns |
| Defer one 30-minute characterization check | Completes the remaining work with zero margin | Work owner's approval and the downstream impact of deferral |
| Extend the shift by 60 minutes | Completes all planned work with 30 minutes of margin | Staffing approval and whether this much buffer is needed |

**Recommendation.** If all checks must finish Friday, request the 60-minute extension. If a characterization check can wait, confirm the impact with its owner before deferring it. Do not assume that a zero-margin plan will absorb rework. If each acceptance check takes five minutes longer, demand rises to 660 minutes, leaving even the 60-minute extension 30 minutes short.

**Verification cases for the Python version (not implemented yet):**
- Baseline: 570 capacity, 600 demand, −30 minutes remaining.
- 30-minute extension: 600 capacity, 600 demand, zero margin.
- Defer one characterization check: 570 capacity, 570 demand, zero margin.
- 60-minute extension with five minutes of added time per acceptance check: 630 capacity, 660 demand, −30 minutes remaining.
- Reject negative inputs; mark a zero-margin plan as feasible but without buffer.

**Next build.** Add a small Python calculator, automated tests that reproduce these cases, and a one-page decision memo. Later add a requirements-to-test matrix to show how evidence is traced from a requirement to an acceptance decision.


