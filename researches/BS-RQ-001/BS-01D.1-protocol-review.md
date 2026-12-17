# BS-01D.1 — Critical protocol review and independent-review preparation

Date: 2026-12-17. **Internal critical review, not independent review or preregistration.** Parent protocol [BS-01D v0.1](BS-01D-research-methodology.md), immutable source commit 7cca048e14c434a2e94c4a43acf44d62ca760a18, blob 8c9466c7ba90ea698691a6e6253e6dbc969e8c9e. Companion [candidate synthetic freeze](BS-01D.1-synthetic-study-freeze.md). Preserve the earlier protocol and its physical gates.

## Review basis

The assistant contributed to both design and review, so this is not an independent disposition. No human reviewer has been appointed or accepted; no external custodian or data reservation exists. Public versioning proves document identity, not unbiased review, secrecy or registration.

Use the simulation-study planning approach of Morris TP, White IR, Crowther MJ (2019), [Using simulation studies to evaluate statistical methods](https://doi.org/10.1002/sim.8086), Statistics in Medicine 38:2074–2102 (methods and reporting, [open text](https://pmc.ncbi.nlm.nih.gov/articles/PMC6492164/)). The first BodySchema study is a bounded proof-of-concept and stress test. Its deterministic, exhaustively enumerated design has no random-sampling confidence interval or Monte Carlo uncertainty. A later stochastic study must specify distributions, independent repetition streams, power/Monte Carlo precision and uncertainty in advance.

## Critical review register

| ID | Failure risk | Disposition in candidate freeze |
| --- | --- | --- |
| R01 | Selective prediction makes apparent accuracy improve as coverage falls. | Fixed scheduled denominator, bounded decision loss, conditional common-row MAE and coverage guardrails; missing reference loss bounds, no imputation. |
| R02 | Weak baseline or unequal information budget. | B1 shares exact native checks, target context, robust median estimator and candidate rows. Q/R/C arms differ only in optional synthetic policies; same supplied synthetic witness pool, log admitted rows and information used. No physical policy disablement. |
| R03 | Generator oracle or true scenario labels leak to estimator, or witness is assumed perfect. | Predictor sees only declared context, candidate observations, optional imperfect witness fields and input-only queries; oracle reserved for score. Include correlated bias and missing/incorrect lineage witness, ambiguous cases and clean negative controls. |
| R04 | Pseudoreplication of rows, shared parameters or hashes. | One complete simulation block is aggregation unit. Within-block phase groups are disjoint synthetic source sets but share a data-generating condition; do not claim independent physical groups or sampling uncertainty. |
| R05 | Post-hoc thresholds, hidden exclusions, rerun shopping. | Fix finite enumerated design, exact arithmetic, scenario weights, policy thresholds, decision criteria, denominator and sensitivity costs before main evaluation. Changes need a versioned amendment; report every failure and original result. No seed search. |
| R06 | Existing PROPRIO exact-context guards prevent literal cross-revision pooling. | B0 remains frozen and abstains out of domain; B1/B2 fit same declared target stratum. Only generated misleading lineage declarations challenge optional R. Actual declared incompatible input rejected or withheld for all arms; no relabelling or guard removal. |
| R07 | Software conformance or toy mechanism presented as physical, independent or novel result. | Explicit SYNTHETIC_ONLY and non-authoritative output. No physics simulator, calibrated distribution, causal identification, morphology generalization, accepted calibration or motion. |
| R08 | Counterevidence policy selects using FINAL or always refuses. | C gate evaluates frozen candidate on separate COUNTER rows before FINAL; no endpoint-driven tuning or fallback. Report correct, incorrect and unresolved recommendations, coverage and C-specific contrast. |
| R09 | Known realized input used to imply prospective forecasting. | Positive fixed applied input is provided by generator, independent of observed output. Study is conditional replay, not an online action-response forecast. |
| R10 | Finite-grid mean or thousands of rows presented as powered statistical evidence. | Descriptive complete-grid estimand and interval bounds only. No p-values, CI, significance, empirical effect-size or physical sample-size claim. |
| R11 | Research wrapper duplicates metrology, evidence authority or estimator. | Call pinned public PROPRIO fit and predict APIs; external analytic score and simulated policy only. Preserve all upstream false authority flags; if a comparison is not representable, NOT_IMPLEMENTED. |
| R12 | Capped loss conceals large errors or study optimizes cost after outcomes. | Report uncapped error and tails, fixed a/M and predeclared sensitivity values. Do not select the favorable sensitivity as primary. |

## Direct source review

PROPRIO main confirmed unchanged at 348f86fd97fa19fd911e0ca4a6bc82079416e16a. Reviewed:
- [expected_response.py](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/src/rgd_proprioception/expected_response.py), blob 56d6ce5ea9a84f6d815b0f461e31615fa781ff40: median endpoint per direction, at least two included rows, exact context/input/baseline, PredictionQuery has no outcome.
- [directional_response.py](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/src/rgd_proprioception/directional_response.py), blob b88133f1ec105367abce2452dbc1f640c281b321: bounded decimal inputs, exact arithmetic, MAX_TRIALS 64, missing/incomplete outcomes excluded not zero.
- [conditional_response.py](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/src/rgd_proprioception/conditional_response.py), blob 0163ff16f39384fbe1d1b9eb22ad4c3fc438fb31: MAX_COHORTS 16 and MAX_TOTAL_TRIALS 256; mixed body/method/calibration not pooled.
- [predictive_replay.py](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/src/rgd_proprioception/predictive_replay.py), blob 964d63a38864819b32cec9b5edc5bcb989c799d1: exact catalog and declared partition overlap guards.
- [knowledge_validation.py](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/src/rgd_proprioception/knowledge_validation.py), blob 1e85c3e1579fb21555bbdbe0d82168983f9e1993: same-context challenger; all target rows must compare for preference. No trusted external reservation, physical independence or significance.

The proposed factorial policies, finite-grid losses, reference intervals and optional C screen are new research analysis, not existing PROPRIO features. They do not replace native validation, and no new native knowledge recommendation is implied. BS-02A must verify actual APIs, report unsupported arms without altering owner semantics and separately check the reserved-validation path on its existing synthetic examples. Reuse unchanged test pins and preserve prior owner evidence; no tests rerun here.

## Independent reviewer packet

Request a reviewer with competence in robotics estimation, experimental design and measurement uncertainty, who did not design these policies and is able to challenge the favored approach. Declare contribution, conflicts, affiliations and scope; a different model run or author reviewing their own work is not independent. A reviewer of the synthetic study need not approve physical metrology; CAL, source owners and physical safety owners retain separate authority.

Return ACCEPT / CHANGE / HOLD on the exact commit and document blobs for:
1. scope and scientific question, choice of active baseline, fitness of one-direction estimator;
2. finite-grid target, generator favorability, severity choices, correlated-error/ambiguous negative controls;
3. information separation, lineage witness fallibility, source and phase splits, absence of oracle leakage;
4. fixed loss, bounds, coverage, recommendation metrics, decision margins, sensitivity and interpretation;
5. exact API feasibility, native guard preservation, report of unsupported comparisons;
6. reviewer independence, execution and change-control procedure, public evidence classification.

Provide findings, required amendments, remaining unresolved conditions and exact accepted revision, with explicit independence declaration. No approval inferred from this checklist. Separate future custodian review is needed before claiming blind independent validation or preregistration. A public deterministic grid is reconstructible by anyone, including authors; never call it blind. Do not publish a private reviewer identity without consent.

## Closure

Internal documentary review: complete for this bounded scope. Candidate design lock: published for review, not external acceptance. Independent review, execution, empirical findings, scientific novelty and all physical/CMS gates: HOLD or NOT_ESTABLISHED. No external reviewer contacted, no hardware or experiment accessed, no tests run, no upstream code changed. Next: BS-02A.0 offline harness and conformance preparation, with exact study execution held until review disposition and implementation freeze. Design-only/smoke tests may proceed separately and must not score the full grid.
