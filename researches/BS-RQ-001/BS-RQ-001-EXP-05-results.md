# BS-RQ-001-EXP-05 — Qualification chains and risk-adaptive verification: exploratory results

Date: 2026-12-18. **Executed synthetic exploratory research; not independently reviewed or preregistered.** [Design](BS-RQ-001-EXP-05-design.md) fixed at [fcaa3b6](https://github.com/OpenRGD/bodyschema.org/commit/fcaa3b6cf5bde5c75a0062911ee5c0b0432e3127) before execution. [Exact summaries](BS-RQ-001-EXP-05-results.json); all cases: [lambda 0](BS-RQ-001-EXP-05-cases-lambda-0.json), [lambda 1/2](BS-RQ-001-EXP-05-cases-lambda-half.json), [lambda 1](BS-RQ-001-EXP-05-cases-lambda-1.json), [challenge cases](BS-RQ-001-EXP-05-challenge-cases.json). No real robot data or operational admission.

## Scope

138 deterministic blocks: 108 factorial, 28 challenges, two aliases; 4,692 original synthetic rows, 1,104 FINAL opportunities, 5,520 displayed-policy slots; 2,208 native raw and 7,296 derived native query slots (456 candidate-policy blocks, 16 each). Acquired records and derived rows are not independent samples. RAW actual PROPRIO median; P0 first-consistent; P1 two-record count; P2 fixed root-deletion check; P3 adaptive acquisition with same check. Equal maximum five credits, identical catalogs within a block. All bounds, calibration-like records and costs artificial. No probability of real faults inferred.

## Factorial comparison (108 blocks, 864 FINAL opportunities)

| Policy | Coverage | MAE on accepted predictions (mrad) | Loss at abstention cost 40 (mrad) | Credits total | Correct proposals | Incorrect | Missed changes | No unnecessary proposal |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| RAW | 1 | 215/8 | 215/8 | 0 | 24 | 48 | 24 | 12 |
| P0 | 1 | 5/8 | 5/8 | 216 | 72 | 0 | 0 | 36 |
| P1 | 1 | 5/8 | 5/8 | 288 | 72 | 0 | 0 | 36 |
| P2 | 2/3 | 5/8 | 55/4 | 360 | 48 | 0 | 24 | 36 |
| P3 | 5/6 | 5/8 | 115/16 | 324 | 60 | 0 | 12 | 36 |

P3 improves coverage by 18/108 blocks (144 FINAL opportunities), 16.67 percentage points over P2, at 10% fewer credits. Paired common-support MAE gain is exactly zero on 576 shared opportunities: advantage is acquisition order, not estimator. Decision loss gain P2-P3 = 105/16 mrad at a=40, 47.73% of P2 loss. At a=0, P2 loss 5/12 vs P3 25/48, so the preference depends on abstention cost. P0 and P1 outperform P3 on the valid factorial grid at a=40; the stricter gate is not universally better. P0, P1, P2, P3 counts match the pre-run [arithmetic reference](https://github.com/OpenRGD/bodyschema.org/pull/6#issuecomment-7846099181); that reference is not an independent replication. All sensitivity costs and adjusted losses in exact JSON.

On 54 rich-catalog blocks, P2 accepts 36 and P3 all 54, with both spending 180 credits; on 54 scarce blocks both accept 36, P3 spends 144 vs P2 180. P3 uses Q1 108 times, Q2 36, A1 72, A2 18; P2 uses Q1 108, Q2 108, A1 72. At lambda=1 with rich catalog, P3 uses Q1,A1,A2, while P2 cannot afford second anchor after Q1,Q2,A1. Under valid modeled evidence all four policies retain the true tuple in their joint feasible sets in 108/108, including withheld cases. No wrong proposal from P0-P3 in this factorial subset; withheld is not automatically correct diagnosis.

## Challenge outcomes

| Challenge | Blocks | P0 accepted | P1 accepted | P2 accepted | P3 accepted | P3 false robust acceptance |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Declared shared false Q | 4 | 4 | 4 | 0 | 0 | 0 |
| Hidden shared false Q | 4 | 4 | 4 | 4 | 4 | 4 |
| Contradictory Q | 4 | 4 | 0 | 0 | 0 | 0 |
| One false anchor | 4 | 4 | 4 | 0 | 0 | 0 |
| Declared shared false anchors | 4 | 4 | 4 | 0 | 0 | 0 |
| Hidden shared false anchors | 4 | 4 | 4 | 0 | 4 | 4 |
| Stale Q, subsequent valid evidence | 4 | 4 | 4 | 4 | 4 | 0 |
| Complete-observation aliases | 2 | 2 | 2 | 0 | 2 | 1 |

All four false-Q and all four false-anchor hidden-cause acceptances of P3 have 40 mrad conditional MAE. P3 detects declared shared false Q as model inconsistency, contradictory Q as qualification conflict, a single corrupted anchor by contradiction, and disclosed shared anchors by root fragility. P2 false robust acceptances total four across the challenge groups; P3 totals nine, including the alias. This is a material failure of hidden-dependence assumptions, and P3's better coverage comes with increased erroneous acceptance on this constructed adverse set. Do not rank all policies by a pooled artificial frequency or imply real risk estimates. P3 does not solve independent qualification. It can obtain two concordant but commonly corrupted anchors, where P2's budget exhaustion withholds. Absence of a proposal is not evidence that the actual body did not change.

Alias pair: body change +30 and no bias versus unchanged and bias +30; all numeric observations and all available synthetic store payloads match excluding provenance, declared target R1 and roots identical. Actual P3 predictions and decisions match; one correct and one incorrect proposal. Even the entire available store cannot distinguish the two constructed worlds.

## Conditional robustness, not proof of truth

For any disclosed root r, deleting all records that depend on r removes constraints: the full feasible set is a subset of the deletion set, provided all other assumptions remain identical. If at most one disclosed qualification root is faulty, the graph is complete for those faults, all retained records and the fixed raw observation model/bounds are valid, and the actual tuple lies in the true-root-deletion set, an accepted candidate in the full set and the actual tuple are both in that deletion set. Its resolved body direction and <=8 mrad projection width therefore bound their nominal body-response difference under those assumptions. This is not a bound on all future observations; the modeled measurement noise is additional. Root deletion does not test hidden dependency, corruption of the raw z/w/t sources, model misspecification, or multiple faulty roots. The alias and hidden-root controls explicitly violate the premises. Integrity, consistency, robustness and independent justification are distinct.

## Reproducibility and closure

Exact-head [readiness CI](https://github.com/OpenRGD/bodyschema.org/actions/runs/50334128063) and [smoke regression](https://github.com/OpenRGD/bodyschema.org/actions/runs/50334128491) SUCCESS, 3/3 jobs. 522 distinct methods (428 owner, 20 smoke, 10 readiness, 14 qualification, 9 EXP-01, 9 EXP-02, 10 EXP-03, 11 EXP-04, 11 EXP-05), 2,786 executions across both current-head workflows. Existing smoke, qualification and EXP-01 through EXP-04 hashes unchanged; committed wheel lock matched. EXP-05 semantic SHA256 `1a3e35887962d8e8d642e828bf06faa1d3ebf3644d897eb53c1011e7e9f78f32`. [PR #6](https://github.com/OpenRGD/bodyschema.org/pull/6) merged at [9b19222](https://github.com/OpenRGD/bodyschema.org/commit/9b192228bf910e2598a7d9afc9818a81ad298d23), exact source tree parity, no post-merge CI claimed.

All 12 strata and 138 case summaries retained from actual job logs. [Full receipt artifact](https://github.com/OpenRGD/bodyschema.org/actions/runs/50334128063/artifacts/17245160160) retains originals, store, transcripts, graph certificates, native output, lineage and scores until 25 December UTC; ZIP not independently downloaded/rehashed. Reproduce from tested source/pins. Temporary artifact expiry is not a claim that the full raw receipt is in Git. SYN-01 generated/fitted/evaluated observations zero; no independent review, physical/CMS admission or upstream changes.

EXP-05 closes the proposed first exploratory corpus for the initial informational portal. Dependency graph uncertainty and bounded trust (EXP-06) is a future research question, not a launch dependency. See the [programme boundaries and release plan](../../RESEARCH-SCOPE.md). No scientific hypothesis or physical adaptation claim accepted.
