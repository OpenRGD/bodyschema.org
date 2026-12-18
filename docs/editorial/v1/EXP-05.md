# EXP-05 — Qualification Chains, Common Causes and Risk-Adaptive Verification

> Editorial draft · EXP-05 · Executed synthetic exploratory study, not independently reviewed or preregistered. Prepared 18 December 2026. No physical validation or approved portal publication.

## Research question

Does explicitly accounting for declared transitive source dependencies improve verification, and can a policy choose informative routes under a finite budget without mistaking disclosed robustness for truth?

## Design

138 deterministic blocks: 108 factorial, 28 challenges and two aliases; 4,692 original synthetic rows, 1,104 scheduled FINAL opportunities with references. Historical nominal response 160 mrad, synthetic applied input 450 mrad. Change {-30,0,30} and bias {-40,0,40} mrad, true coupling 0, 1/2 or 1; disclosed shared/separate Q roots and rich/scarce catalogs. All factorial records are valid under the artificial model.

The visible dependency graph links qualification records to declared roots. Q1 and Q2 each cost one credit, Q3 two, and direct references A1 and A2 two each. Every acquisition policy has a five-credit maximum. P0 accepts the first sufficiently supported candidate; P1 requires two current records. P2 and P3 share a stronger gate: remove all records depending on each declared root in turn and require the remaining model to stay narrow and support the same body-state direction. P2 follows a fixed order; P3 chooses according to current ambiguity and fragile roots. Both use the same native estimator and research-side correction. RAW is the conventional comparator.

## Factorial results

108 blocks, 864 scheduled opportunities. Decision loss includes abstentions at 40 mrad, with a 100 mrad cap.

| Policy | Coverage | Conditional MAE (mrad) | Mean loss, a=40 (mrad) | Total credits |
| --- | ---: | ---: | ---: | ---: |
| RAW | 100% | 26.875 | 26.875 | 0 |
| P0 | 100% | 0.625 | 0.625 | 216 |
| P1 | 100% | 0.625 | 0.625 | 288 |
| P2 | 66.67% | 0.625 | 13.75 | 360 |
| P3 | 83.33% | 0.625 | 7.1875 | 324 |

| Policy | Correct | Incorrect | Missed change | No unnecessary proposal |
| --- | ---: | ---: | ---: | ---: |
| RAW | 24 | 48 | 24 | 12 |
| P0 | 72 | 0 | 0 | 36 |
| P1 | 72 | 0 | 0 | 36 |
| P2 | 48 | 0 | 24 | 36 |
| P3 | 60 | 0 | 12 | 36 |

P3 covers 18 additional blocks (144 opportunities) relative to P2, at 10% fewer credits. The common-support MAE gain is zero across their 576 shared opportunities. At cost 40, P2 minus P3 loss is 105/16 mrad. P0 and P1 nevertheless outperform P3 on the valid factorial grid at that cost. Stronger verification is not universally preferable.

## Challenges: when declared robustness fails

The following cases are separate from the 108 factorial blocks. An acceptance is a numeric prediction admitted by the policy. False robust acceptance means an accepted root-robust candidate whose joint set excludes the actual synthetic tuple.

| Challenge | Blocks | P2 accepted | P3 accepted | P2 false robust acceptances | P3 false robust acceptances |
| --- | ---: | ---: | ---: | ---: | ---: |
| Disclosed shared false Q | 4 | 0 | 0 | 0 | 0 |
| Hidden shared false Q | 4 | 4 | 4 | 4 | 4 |
| Contradictory Q | 4 | 0 | 0 | 0 | 0 |
| One false direct anchor | 4 | 0 | 0 | 0 | 0 |
| Disclosed shared false anchors | 4 | 0 | 0 | 0 | 0 |
| Hidden shared false anchors | 4 | 0 | 4 | 0 | 4 |
| Stale Q, subsequent valid evidence | 4 | 4 | 4 | 0 | 0 |
| Complete-observation aliases | 2 | 0 | 2 | 0 | 1 |

P3 makes nine false robust acceptances in these 30 constructed cases, compared with four for P2. In the hidden-common-cause Q and anchor groups, all four cases per group are accepted by P3 with 40 mrad MAE. It withholds disclosed shared failures, but the disclosed graph may omit the cause. The alias pair has identical numerical observations and all available store payloads, with changed versus unchanged truth. P3 accepts both, giving one correct and one incorrect proposal.

## What the conditional bound means

Deleting a root removes its dependent constraints. With a correct fixed raw observation model, a complete declared qualification graph for the modeled faults, at most one faulty disclosed root, and valid retained constraints, the true tuple and accepted full-set candidate lie in the relevant deletion set. If its nominal body-response projection has width at most 8 mrad, the two nominal responses differ by at most that width under those assumptions. Measurement noise is additional. The deletion check does not challenge the original raw observation model, hidden dependencies or multiple faults.

## Interpretation and limitations

The experiment distinguishes consistency from robustness under an explicit removal operation, and both from justification of underlying assumptions. P3 trades improved information allocation for greater exposure to unmodeled dependencies in the challenge set. No artificial challenge frequency should be treated as a physical risk estimate. The [challenge records](../../../researches/BS-RQ-001/BS-RQ-001-EXP-05-challenge-cases.json), all factorial strata and all costs remain linked in the source. Uncertain dependency graphs are a future research question, not a condition for publishing a truthful exploratory account.

## Reproduce and inspect

- [Design](../../../researches/BS-RQ-001/BS-RQ-001-EXP-05-design.md) and [original results report](../../../researches/BS-RQ-001/BS-RQ-001-EXP-05-results.md).
- [Exact structured summary](../../../researches/BS-RQ-001/BS-RQ-001-EXP-05-results.json) and [tested source commit](https://github.com/OpenRGD/bodyschema.org/commit/fcaa3b6cf5bde5c75a0062911ee5c0b0432e3127).
- [Original CI execution](https://github.com/OpenRGD/bodyschema.org/actions/runs/50334128063); [corpus manifest](../BS-CLOSE-01A-corpus-manifest.json) and [arithmetic audit](../BS-CLOSE-01A-corpus-freeze.md).

Semantic SHA-256: `1a3e35887962d8e8d642e828bf06faa1d3ebf3644d897eb53c1011e7e9f78f32`. The fixed corpus records exact upstream and environment pins and reproduction instructions. A matching software execution is not an independent experiment. Original-row counts exclude derived copies, evidence requests and repeated tests. No SYN-01 run, operational revision or physical evidence is claimed.

[Research programme](BS-E06.md) · [Methodology](methodology.md)
