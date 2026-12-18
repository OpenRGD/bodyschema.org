# EXP-04 — Assumption Qualification, Model Invalidation and Information Seeking

> Editorial draft · EXP-04 · Executed synthetic exploratory study, not independently reviewed or preregistered. Prepared 18 December 2026. No physical validation or approved portal publication.

## Research question

Does choosing a discriminating evidence route improve coverage and reduce acquisition cost compared with a fixed route order, and can erroneous qualification still mislead the resulting estimate?

## Design

128 blocks: 108 factorial, 16 qualification challenges, two drift cases and two aliases; 4,352 original synthetic rows and 1,024 referenced FINAL opportunities. Historical nominal response 160 mrad, applied fixture input 425 mrad, change {-28,0,28}, common bias {-44,0,44} mrad. The three actual couplings are 0, 1/2 and 1. Initial third-witness availability and rich/scarce catalog availability are crossed. The initial coupling hint is always 0; a separate synthetic qualification can contradict it.

| Record | Purpose | Credits |
| --- | --- | ---: |
| Q | Separate calibration-like reading of a declared 32 mrad stimulus | 1 |
| T | Missing third witness | 1 |
| A | Direct synthetic reference, assumed zero coupling | 3 |
| R | Redundant repeat of existing observations | 1 |

The fixed-order B5 and structural heuristic B6 share a four-credit maximum, the same catalog and conditional correction rule. B6 tries to preserve budget for information that can narrow ambiguity. Requests retrieve pre-existing synthetic records; no physical action or real calibration is performed. B4 trusts the declared hint without requests. B1–B3 are earlier comparators.

## Factorial results

108 blocks, 864 scheduled opportunities. Mean decision loss uses a=40 and cap=100 mrad.

| Policy | Coverage | Conditional MAE (mrad) | Mean loss, a=40 (mrad) | Total credits |
| --- | ---: | ---: | ---: | ---: |
| B1 | 100% | 29.5417 | 29.5417 | 0 |
| B2 | 100% | 29.5417 | 29.5417 | 0 |
| B3 | 27.78% | 17.975 | 33.8819 | 0 |
| B4 | 50% | 15.0139 | 27.5069 | 0 |
| B5 | 75% | 0.625 | 10.4688 | 216 |
| B6 | 83.33% | 0.625 | 7.1875 | 198 |

B5 and B6 have equal MAE on their 648 common accepted opportunities. B6 covers 72 additional opportunities, reduces credits from 216 to 198 and reduces mean loss from 10.46875 to 7.1875 mrad. It correctly proposes change in 60/72 changed blocks, versus 54/72 for B5. No incorrect proposals occur under these modeled valid assumptions.

| Requests | B5 | B6 |
| --- | ---: | ---: |
| Q | 108 | 108 |
| T | 54 | 36 |
| A | 9 | 18 |
| R | 27 | 0 |

Both invalidate the incorrect initial coupling hint in 72 of 108 factorial blocks. In the rich catalog B6 achieves full coverage versus 5/6 for B5, with slightly higher credits per block; in the scarce catalog both cover 2/3 and B6 spends fewer credits. The gain is request allocation, not an improved estimator. Credits are artificial, not measured hardware costs.

## Challenge outcomes

| Challenge | B6 coverage | B6 MAE (mrad) | Main interpretation |
| --- | ---: | ---: | --- |
| stale | 100% | 0.625 | Obsolete qualification excluded; direct reference used |
| missing | 100% | 0.625 | Direct reference bounds the response |
| conflict | 0% | Not estimable | Contradictory qualification stops correction |
| deceptive | 100% | 44 | All four false qualifications accepted |
| drift | 0% | Not estimable | Joint model inconsistent |
| alias | 0% | Not estimable | Ambiguity retained |

The deceptive cases have valid-looking scope and commitments, but false qualification values: B6 accepts all four, MAE 44 mrad and four incorrect proposals. The assumed direct reference is not independently qualified physical metrology either. A policy that seeks information can still be deceived by its own qualification assumptions.

## Interpretation and limitations

The comparison tests one deterministic heuristic against one plausible order on a constructed catalog. It does not show global optimality, active diagnosis on real hardware or measured acquisition costs. The [case records](../../../researches/BS-RQ-001/BS-RQ-001-EXP-04-challenge-cases.json) and all sensitivity values remain available in the source. EXP-05 examines the dependence of qualification routes themselves.

## Reproduce and inspect

- [Design](../../../researches/BS-RQ-001/BS-RQ-001-EXP-04-design.md) and [original results report](../../../researches/BS-RQ-001/BS-RQ-001-EXP-04-results.md).
- [Exact structured summary](../../../researches/BS-RQ-001/BS-RQ-001-EXP-04-results.json) and [tested source commit](https://github.com/OpenRGD/bodyschema.org/commit/786a4d521234fc4e177de61d1cf8715fa3d2ba18).
- [Original CI execution](https://github.com/OpenRGD/bodyschema.org/actions/runs/50299443423); [corpus manifest](../BS-CLOSE-01A-corpus-manifest.json) and [arithmetic audit](../BS-CLOSE-01A-corpus-freeze.md).

Semantic SHA-256: `c82fdd32a600d6ce34d7e00b7dd41680a3a67e76fcb92e1ad11b331f123858a5`. The fixed corpus records exact upstream and environment pins and reproduction instructions. A matching software execution is not an independent experiment. Original-row counts exclude derived copies, evidence requests and repeated tests. No SYN-01 run, operational revision or physical evidence is claimed.

[Research programme](BS-E06.md) · [Methodology](methodology.md)
