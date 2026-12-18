# BS-RQ-001-EXP-02 — Third-witness dependence and identifiability: exploratory results

Date: 2026-12-18. **Executed synthetic exploratory research, not independently reviewed or preregistered.** [Fixed design](BS-RQ-001-EXP-02-design.md) committed at [1d481a9](https://github.com/OpenRGD/bodyschema.org/commit/1d481a9a85f7c92e42013de2d921103800aa2b69) before execution. [Exact compact result summary](BS-RQ-001-EXP-02-results.json), all factorial strata [24 mrad](BS-RQ-001-EXP-02-strata-24mrad.json) and [48 mrad](BS-RQ-001-EXP-02-strata-48mrad.json). No real robot data or operational acceptance.

## Scope

227 deterministic blocks: 216 factorial, 9 unbiased controls, 2 observational-alias cases; 7,718 synthetic records; 1,816 scheduled FINAL opportunities, seven arms, 12,712 final arm-query slots. Actual pinned native PROPRIO estimator. B1 conventional (A000), B2 pairwise Q/R/C (A111), B3 additional third-witness Q/R/C (A111T). Other arms retained in exact JSON summaries. Loss cap 100 mrad, abstention cost 40 mrad, five predeclared sensitivity costs. FINAL reference available by construction for every row in EXP-02. Conditional MAE excludes abstentions, paired common-support gain uses the same evaluable rows, positive loss gain B2 minus B3 favors B3. Equal fixed block weights. No population inference. Marginals exclude the clean and alias controls.

## Main outcomes

| Common-bias transmission to t (lambda) | B2 MAE mrad | B3 conditional MAE mrad | B3 coverage | B3 biased REVIEW rows retained | Paired common-support MAE gain | B2 minus B3 loss (cost 40 mrad) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 35.5 | 2.25 | 1/3 | 0/720 | 32.75 | +97/12 |
| 1/2 | 35.5 | 83/6 | 1/2 | 135/720 | 17.5 | +103/12 |
| 1 | 35.5 | 237/7 | 7/12 | 420/720 | 0 | -11/12 |
| All 216 factorial blocks | 35.5 | 329/17 | 17/36 | 555/2160 | 236/17 | +21/4 |

B1 and B2 give the same conditional estimates in this deliberately common-mode construction. Both predict all 1,728 factorial FINAL opportunities. B3 predicts 816/1,728 (102/216 blocks), withholds 114 blocks, retains 555/2160 biased development rows and 252/432 unbiased development rows. The marginal improvement in B3's conditional MAE is **not** a same-coverage comparison. At lambda=1, paired common-support MAE gain is exactly zero; the apparent marginal change from 35.5 to 33.857 mrad is selection, not correction. Lambda=0 means no transmission of the injected common bias, not demonstrated stochastic/physical independence.

### Conditional findings

- Detection is not reconstruction. At 48 mrad bias, full t availability, unchanged body and mixed contamination, lambda=0 or 1/2, B3 removes all 16 biased rows from the two-block stratum, retains 8 clean rows, achieves 100% coverage and reduces MAE from 47 to 1.75 mrad. With uniform contamination, it refuses all outputs; B2 MAE is 48 mrad, B3 MAE undefined. The third witness screens z, does not replace it or perform inversion.
- At 24 mrad, lambda=1/2 and full availability, mixed contamination leaves 30/48 biased development rows across changed and unchanged states; B3 has full coverage and MAE 17.5 vs B2 23 mrad. Uniform contamination at the same parameters leaves 48/72 biased rows, and both methods have 24 mrad MAE. Small deterministic perturbations matter at the 12 mrad screen boundary.
- With t absent, B3 abstains on every opportunity. Across factorial blocks, at 40 mrad abstention cost decision loss B2 35.5 vs B3 30.25; at 60 mrad cost B3 is worse by 191/36 mrad. Sensitivity gain B2-B3: at 0/20/40/60/100 mrad, 949/36, 569/36, 21/4, -191/36, -317/12. Crossover derived from the fixed receipts (949/19, about 49.95 mrad) is descriptive, not a new threshold or tuning instruction. No universal superiority claim.

### Body-revision proposal outcomes

| Factorial target state | Policy | Correct proposals | Incorrect proposals | Missed changes | No unnecessary proposal |
| --- | --- | ---: | ---: | ---: | ---: |
| Unchanged (72 blocks) | B2 | 0 | 72 | 0 | 0 |
| Unchanged (72 blocks) | B3 | 0 | 20 | 0 | 52 |
| Changed (144 blocks) | B2 | 0 | 72 | 72 | 0 |
| Changed (144 blocks) | B3 | 28 | 20 | 96 | 0 |

B3 reduces erroneous proposals in unchanged controls from 72/72 to 20/72, a 72.22% relative reduction, but 38/72 unchanged blocks are withheld. In changed cases, 28 correct proposals coexist with 96 missed changes (66.67%), versus 72 missed for B2. Refusing is not proof of correct diagnosis. No revision is applied.

### Clean controls

All three full-witness clean blocks: B1/B2/B3 MAE 1.25, 100% coverage. Partial t: B3 MAE 1.5 vs B2 1.25, 100% coverage. Absent t: B3 total abstention even though B2 remains accurate; cost gain -38.75 mrad at cost 40. Additional witness requirement can harm a clean case.

## Exact observational alias

| Actual state | True nominal (mrad) | Common bias (mrad) | Declared target | B2 / B3 estimate | Proposal |
| --- | ---: | ---: | --- | --- | --- |
| e225 changed | 186 | 0 | R1 | 186 mrad | Correct |
| e226 unchanged | 150 | +36 | R1 | 186 mrad | Incorrect |

Numerically identical visible FIT/REVIEW/COUNTER/query sequences (excluding provenance identity) and different hidden references. Actual native outputs and policy decisions match excluding provenance, for all seven arms. With z=w=y+c, t=y+lambda*c, at lambda=1 the mapping from (y,c) to readings has rank one. No measurement-only decision distinguishes the constructed alternatives; identically biased sensors cannot resolve the ambiguity. With known lambda != 1 and noiseless complete observations, y=(t-lambda*z)/(1-lambda). Unknown lambda or missing t changes identifiability; the study does not implement inversion or certify lambda. This is a designed mathematical counterexample and reproducible software observation, not a new theorem or physical experiment.

## Interpretation and follow-on

Numerical agreement is not independently informative evidence. A valid scope and low residual are insufficient to establish the physical cause of a discrepancy. Extra witnesses can help when they carry different information, but stricter acceptance can suppress useful adaptation. **EXP-03 — Competing Explanations, Identifiability Certificates & Selective Adaptation**: distinguish body change, shared measurement bias and unresolved alternatives; explicitly represent dependency assumptions and admissible evidence, compare withholding versus justified correction under known coupling on separate synthetic cases. Reuse CAL/RI/PROP contracts without creating a second metrology or proprioceptive authority. Do not tune SYN-01 based on these results without an explicit versioned protocol amendment and disclosure.

## Reproducibility

Exact-head [readiness CI 50280882855](https://github.com/OpenRGD/bodyschema.org/actions/runs/50280882855) and [smoke regression 50280882961](https://github.com/OpenRGD/bodyschema.org/actions/runs/50280882961) SUCCESS, three jobs. 490 distinct methods (428 owner, 20 smoke, 10 readiness, 14 qualification, 9 EXP-01, 9 EXP-02), 2,754 method executions across both current-head workflows. Existing smoke, qualification and EXP-01 semantic hashes unchanged; committed wheel lock matched. EXP-02 actual semantic SHA256 `802075a444a6abcd33793d58df3a421ee2f8ec98f9b18d2ce36b199aed25b722`. No claim of independent replication or scientific sample size from tests.

All 72 strata and seven arms persisted as compact exact summaries from actual job logs. [Full receipt artifact](https://github.com/OpenRGD/bodyschema.org/actions/runs/50280882855/artifacts/17220330630) retains original packets, oracle, predictions and scores until 25 December UTC; ZIP not independently downloaded/rehashed. Reproduce from exact tested commit in pinned environment. [PR #3](https://github.com/OpenRGD/bodyschema.org/pull/3) merged at [2ba246a](https://github.com/OpenRGD/bodyschema.org/commit/2ba246a449bf1d4bd14975120d766f1d3d52b8d8), verified identical source tree, no post-merge run claimed. SYN-01 generated/fitted/evaluated observations zero; its independent review and full execution HOLD. No real sensor/device access, robot actions, upstream repo changes, CMS or deployment.
