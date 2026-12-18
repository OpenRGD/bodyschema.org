# BS-RQ-001-EXP-04 — Assumption qualification and information-seeking: exploratory results

Date: 2026-12-18. **Executed synthetic exploratory research, not independently reviewed or preregistered.** [Fixed design](BS-RQ-001-EXP-04-design.md) committed at [786a4d5](https://github.com/OpenRGD/bodyschema.org/commit/786a4d521234fc4e177de61d1cf8715fa3d2ba18) before execution. [Exact log-derived summaries](BS-RQ-001-EXP-04-results.json), all 128 case summaries [lambda 0](BS-RQ-001-EXP-04-cases-lambda-0.json), [lambda 1/2](BS-RQ-001-EXP-04-cases-lambda-half.json), [lambda 1](BS-RQ-001-EXP-04-cases-lambda-1.json), [challenge cases](BS-RQ-001-EXP-04-challenge-cases.json). No real robot data, no scientific or operational acceptance.

## Scope

128 deterministic blocks: 108 factorial, 16 qualification challenges, 2 counter-drift, 2 observational aliases. 4,352 original synthetic rows, 1,024 FINAL queries, 6,144 displayed-policy slots; seven original native arms account for 7,168 raw query slots, 4,080 additional derived native query slots (255 candidate-policy blocks, 16 each). Acquired records and derived rows are not independent samples. B1 conventional, B2 two-witness, B3 three-witness screen, B4 immediate trust of declared lambda=0, B5 fixed acquisition Q,T,A,R, B6 structural information-seeking. Same four-credit maximum for B5/B6, same available store, actual returned records only, transcript verification, separate oracle. The direct reference A is assigned an artificial zero-coupling/bounded-error premise, not independently certified real metrology. The finite lambda set and model are declared; all values and costs synthetic. B6 is a simple heuristic, not globally optimal active diagnosis.

## Factorial comparison (108 blocks; 864 FINAL opportunities)

| Policy | Coverage | Conditional MAE mrad | Decision loss mrad (a=40) | Credits/block | Correct proposals | Incorrect | Missed change | No unnecessary proposal |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B1 | 1 | 709/24 | 709/24 | 0 | 24 | 72 | 0 | 12 |
| B2 | 1 | 709/24 | 709/24 | 0 | 24 | 72 | 0 | 12 |
| B3 | 5/18 | 719/40 | 4879/144 | 0 | 12 | 12 | 52 | 32 |
| B4 | 1/2 | 1081/72 | 3961/144 | 0 | 20 | 20 | 40 | 28 |
| B5 | 3/4 | 5/8 | 335/32 | 2 | 54 | 0 | 18 | 36 |
| B6 | 5/6 | 5/8 | 115/16 | 11/6 | 60 | 0 | 12 | 36 |

B5 accepts 81/108 blocks (648 predictions), B6 90/108 (720 predictions), +9 blocks/+72 opportunities, +8.33 percentage points. Both have MAE 0.625 mrad on accepted predictions and exactly zero paired MAE gain on their 648 common opportunities; the B6 advantage is additional successful coverage and request allocation, not an improved estimator. Mean decision loss B5-B6 = 105/32 = 3.28125 mrad at fixed abstention cost 40 (31.34% relative to B5). B2-B6 gain 1073/48 mrad. Coverage differs, so do not equate conditional MAE differences with a population effect. At the artificial exchange rate 2 mrad per credit, cost-adjusted loss B5 = 463/32, B6 = 521/48; all declared abstention costs and exchange rates retained in exact JSON.

### Evidence requests and correct invalidation

| Record | B5 reads | B6 reads |
| --- | ---: | ---: |
| Q coupling qualification | 108 | 108 |
| T third witness | 54 | 36 |
| A direct reference | 9 | 18 |
| R redundant repeat | 27 | 0 |
| Total reads | 198 | 162 |
| Total credits | 216 | 198 |

B6 reads 36 fewer records (18.18%) and spends 18 fewer credits (8.33%) in the factorial mixture. With fresh valid Q, B5/B6 correctly invalidate the wrong declared singleton in 72/108 cases and retain supported declaration in 36. Both retain true tuple in joint set in 108/108 under valid synthetic assumptions; no wrong decisive state and no accepted block excluding the true tuple. B4 instead accepts 54 blocks, 36 accepted with true full tuple excluded (some may nevertheless have accurate response if bias is zero), 16 wrong decisive REVIEW states and 20 incorrect proposals. Do not equate tuple exclusion with prediction error in every case. With actual change, B6 makes 60/72 correct proposals vs B5 54/72; 12 vs 18 missed. Neither applies a revision.

### Resource-dependent effect

| Catalog | B5 coverage | B6 coverage | B5 mean credits | B6 mean credits | B5 minus B6 decision loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rich: A available (54 blocks) | 5/6 | 1 | 13/6 | 7/3 | 105/16 |
| Scarce: A unavailable (54 blocks) | 2/3 | 2/3 | 11/6 | 4/3 | 0 |

B6 uses slightly more credits when useful direct A is available, achieving complete coverage in this designed rich catalog. When A is unavailable, no coverage gain but lower acquisition cost. Specifically true lambda=1, initial third absent, rich catalog (9 blocks): B5 spends 3 credits on Q,T,R and cannot afford A, abstains in all 9; B6 spends 4 on Q,A and predicts all 9. With lambda=0 or 1/2, both policies have full coverage whether initial t present or must be consulted. With lambda=1 and scarce catalog both remain unresolved. These are designed comparisons against one plausible fixed ordering, not a proof of universal information-seeking superiority.

## Negative, missing and stale qualification controls

| Challenge | B5 | B6 | Interpretation |
| --- | --- | --- | --- |
| Stale Q, prior scope (4 blocks) | 0 coverage, 3 credits/block | 100% coverage, 4 credits/block, MAE 5/8 | Reject stale Q; B6 reserves budget for A, retains all lambda alternatives. No qualification of obsolete record. |
| Missing Q (4 blocks) | 100% coverage, 4 credits/block | 100% coverage, 3 credits/block, MAE 5/8 | A bounds response without claiming coupling uniquely known. |
| Contradictory Q (4 blocks) | 4/4 qualification model inconsistent | 4/4 qualification model inconsistent, no prediction | Stop instead of selecting convenient calibration reading. Target feasible set remains broad; no admission. |
| Deceptive Q, same scope (4 blocks) | 4/4 accepted, 4 wrong decisive states | 4/4 accepted, 4 wrong decisive states, 44 mrad MAE | Local scope/digest and assumed Q model insufficient; true tuple excluded in all four, four incorrect proposals. |
| Bias drift (2 blocks) | 2/2 joint model inconsistent | 2/2 joint model inconsistent, zero requests | Constructed violation detected before acquisition. Not a general detection guarantee. |
| Observational alias, scarce catalog (2 blocks) | Both unresolved, 2 credits/block | Both unresolved, 1 credit/block | Same numeric input/policy signatures; cannot distinguish actual change from common bias. Q resolves coupling=1, not body change. |

The decisive negative result is the deceptive Q condition: the calibration-like response looks coherent and applies to the declared scope, yet falsely supports lambda=0 when true lambda=1. B6 stops once its conditional criterion is met, without requesting additional A; all four false conclusions survive. Thus the new qualification layer does not solve the epistemic problem by itself. A also assumes trustworthy zero coupling and has not been subjected to deception in this design. We must distinguish integrity, applicability, information content, qualification-model validity, and justified adaptation. Total requests across all 128 blocks B5 230 vs B6 184 (20% fewer); repeated CI runs are software regressions, not independent samples.

## Interpretation and follow-on

The result supports a narrow design insight: targeted selection can preserve budget for discriminating evidence under explicit assumptions. It is not a new active diagnosis theorem, optimal policy, general intelligence, physical efficacy or independently qualified calibration. A full scientific comparison would need varied observation/dependence models, alternative adaptive baselines, independent data and true acquisition constraints; the finite deterministic grid deliberately constructs informative and deceptive mechanisms. Do not change SYN-01 after seeing exploratory results without versioned amendment and disclosure.

**EXP-05 — Qualification Chains, Common-Cause Challenges & Risk-Adaptive Verification.** Examine whether independent-looking qualification records share a hidden cause, whether direct references can also be corrupted, and when a second independent qualification route is worth its cost. Compare first-consistent acceptance, fixed additional verification and risk-adaptive verification under matched budgets. Explicitly preserve unresolved assumptions and stop when no discriminating evidence is available. Simulation only; no new CAL, RI or physical authority.

## Reproducibility

Exact-head [readiness CI 50299443423](https://github.com/OpenRGD/bodyschema.org/actions/runs/50299443423) and [smoke regression 50299443418](https://github.com/OpenRGD/bodyschema.org/actions/runs/50299443418) SUCCESS, 3/3 jobs. 511 distinct methods (428 owner, 20 smoke, 10 readiness, 14 qualification, 9 EXP-01, 9 EXP-02, 10 EXP-03, 11 EXP-04); 2,775 method executions across both current-head workflows. Existing smoke, qualification, EXP-01, EXP-02 and EXP-03 semantic hashes unchanged; committed wheel lock matched. EXP-04 semantic SHA256 `c82fdd32a600d6ce34d7e00b7dd41680a3a67e76fcb92e1ad11b331f123858a5`. No independent replication inferred.

All 12 strata and 128 case summaries persisted from actual job logs. [Full receipt artifact](https://github.com/OpenRGD/bodyschema.org/actions/runs/50299443423/artifacts/17228536742) retains original visible packets, synthetic store, requested evidence transcripts, oracle, exact feasible sets, derived lineage, native predictions and scores until 25 December UTC; ZIP not independently downloaded/rehashed. Reproduce from tested source and pinned environment. [PR #5](https://github.com/OpenRGD/bodyschema.org/pull/5) merged at [2bc0f60](https://github.com/OpenRGD/bodyschema.org/commit/2bc0f6039680c7823d4716d6c039e945eecf0d7b), verified identical source tree, no post-merge run claimed. SYN-01 generated/fitted/evaluated observations zero; independent review and full execution HOLD. No real sensor/device access, robot actions, upstream repo changes, CMS or deployment.
