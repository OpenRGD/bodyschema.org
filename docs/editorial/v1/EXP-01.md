# EXP-01 — Evidence Qualification and the Limits of Agreement

> Editorial draft · EXP-01 · Executed synthetic exploratory study, not independently reviewed or preregistered. Prepared 18 December 2026. No physical validation or approved portal publication.

## Research question

When does screening observations against a witness, revision context and counterevidence improve a conditional body-response estimate, and when does agreement conceal error?

## Design

Twenty deterministic blocks, four per condition; 680 original synthetic records and 160 scheduled FINAL opportunities, with 144 synthetic references available. Each block contains 8 FIT, 12 REVIEW, 6 COUNTER and 8 FINAL rows. The hypothetical applied input is 325 mrad, the nominal historical response 110 mrad, and the changed nominal response differs by ±35 mrad. The introduced bias magnitude is 45 mrad where applicable. These are fixture values, not operating thresholds.

B1 (A000) uses the native median with ordinary context checks. B2 (A111) adds Q, R and C: witness agreement, revision evidence and counterevidence screening. The other four arms (the frozen B0 and A100, A010, A110) preserve baseline and ablation comparisons in the full receipt. The estimator is not replaced. The final reference is available only to the scorer. Conditions deliberately include a useful witness, a witness sharing the bias, and unavailable witnesses.

## Results

Each row below represents four blocks and 32 scheduled FINAL opportunities. MAE is conditional on available references and accepted numeric predictions. Positive gain favors B2 under the specified loss.

| Condition | B1 MAE (mrad) | B2 MAE (mrad) | B1 coverage | B2 coverage | B1−B2 loss gain (mrad) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Clean | 1.25 | 1.25 | 100% | 100% | 0 |
| Mixed independent error mechanism | 44 | 1.75 | 100% | 100% | 42.25 |
| Shared error | 45 | 45 | 100% | 100% | 0 |
| Missing witnesses | 1 | Not estimable | 100% | 0% | [-39.5, 10.5] |
| Unchanged body, shared error | 45 | 45 | 100% | 100% | 0 |

Under the mixed independent-error mechanism, B2 retains 16 of 48 REVIEW rows, predicts all 32 opportunities and makes four correct proposals. B1 makes two incorrect proposals and misses two changes. In the clean case both are equally accurate. In the shared-error group both remain wrong by 45 mrad MAE. In the separate unchanged-body group both make four incorrect proposals. No real revision is applied.

## Missing information and the cost of abstention

For the missing-witness group, only 16 of 32 FINAL references are available. B1 produces 32 predictions and has 1 mrad MAE on the 16 comparable rows. B2 abstains on every opportunity. Its MAE cannot be computed. The following intervals are the exact paired decision-loss bounds with a 100 mrad cap:

| Abstention cost a (mrad) | B1−B2 gain interval (mrad) |
| ---: | ---: |
| 0 | [0.5, 50.5] |
| 20 | [-19.5, 30.5] |
| 40 | [-39.5, 10.5] |
| 60 | [-59.5, -9.5] |
| 100 | [-99.5, -49.5] |

The interval at cost 40 contains zero. Missing references are not treated as zero error, and abstention is not counted as a correct diagnosis.

## Interpretation and limitations

The favorable condition is explicitly constructed so a witness can discriminate the injected error. This does not establish stochastic independence or universal improvement. The shared-bias counterexample is equally important: even correct screening software may accept a wrong measurement interpretation. These 20 deterministic blocks are not independent physical observations or a random sample. The study motivates a third-witness experiment that distinguishes information content from numerical agreement.

## Reproduce and inspect

- [Design](../../../researches/BS-RQ-001/BS-02A.2-implementation-and-exploratory-probe.md) and [original results report](../../../researches/BS-RQ-001/BS-RQ-001-EXP-01-results.md).
- [Exact structured summary](../../../researches/BS-RQ-001/BS-RQ-001-EXP-01-results.json) and [tested source commit](https://github.com/OpenRGD/bodyschema.org/commit/00d48a9d5d082591f8bda57d4d1c7ac975fcb7fd).
- [Original CI execution](https://github.com/OpenRGD/bodyschema.org/actions/runs/50255668732); [corpus manifest](../BS-CLOSE-01A-corpus-manifest.json) and [arithmetic audit](../BS-CLOSE-01A-corpus-freeze.md).

Semantic SHA-256: `faa7f07d74ac936958de89b5c0f2afeff1c1af8bb0d6513896c41c3dab0055d8`. The fixed corpus records exact upstream and environment pins and reproduction instructions. A matching software execution is not an independent experiment. Original-row counts exclude derived copies, evidence requests and repeated tests. No SYN-01 run, operational revision or physical evidence is claimed.

[Research programme](BS-E06.md) · [Methodology](methodology.md)
