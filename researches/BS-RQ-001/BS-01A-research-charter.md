# BS-01A — Research charter

Date: 2026-12-17 · Status: research design baseline, not a validated result.

## Mission

Investigate how a robotic agent can acquire, maintain, verify and revise knowledge of its own body through qualified sensory evidence.

## BS-RQ-001

Can a robot improve its body-state predictions after an embodiment change using independently validated, revision-bound sensory evidence?

The candidate contribution is not the invention of a body schema, self-modeling or adaptive robotics. We investigate whether explicit evidence qualification, revision applicability and counterevidence yield measurable improvements in prediction and reduce incorrect updates at comparable coverage and data/model budgets.

## Working distinctions

| Representation | Meaning |
| --- | --- |
| Declared body | Nominal structure, topology, geometry and component declarations |
| Observed body | Actual source observations, with native meaning and provenance |
| Calibrated body | Parameters assessed against qualified methods, reference and uncertainty |
| Estimated body | Derived state, conditional on evidence, algorithm and uncertainty |
| Predicted body | Conditional future state or response under a stated model and horizon |

These are research distinctions, not new normative wire schemas. Unknown, unavailable, stale or incompatible evidence remains explicit. A sensor output is not necessarily a physical ground truth. Historical evidence may remain authentic while becoming inapplicable to a later embodiment revision.

## Reuse and scope

Reuse OpenRGD's declared body representation, EVOL historical applicability, PROPRIO predictive/revision laboratory, CAL metrology, RI evidence, PERIPH resource ownership, Chronograf temporal qualification, and existing History/Memory and Console projections. Research does not independently grant actuation, calibration, operational authority or publication authority.

## Evidence policy

Literature claims, hypotheses, synthetic fixtures, operator reports and independently qualified observations are separate. No original physical result has been established. Initial physical qualification should be narrowly scoped to an independently authorized passive supplied observation; SO-101 is a candidate platform, not an admitted experiment. Maintain negative results and uncertainty.
