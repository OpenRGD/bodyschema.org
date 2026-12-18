# EXP-02 — Witness Dependence, Common-Mode Error and Identifiability

> Editorial draft · EXP-02 · Executed synthetic exploratory study, not independently reviewed or preregistered. Prepared 18 December 2026. No physical validation or approved portal publication.

## Research question

Can a third reference improve adaptation when two measurements share a bias? When do added agreement checks merely suppress predictions?

## Design

The 227 blocks comprise 216 factorial blocks, nine clean controls and two observational aliases. They contain 7,718 original synthetic rows and 1,816 scheduled FINAL opportunities, all with references. The 216-block grid crosses bias magnitude (24 or 48 mrad), deterministic transmission λ (0, 1/2 or 1), mixed or uniform contamination, full/partial/absent third-witness availability and six body-change/bias-sign states. Each block has eight FIT, twelve REVIEW, six COUNTER and eight FINAL records. Witness screening is applied in the development partitions, REVIEW and COUNTER. The synthetic input is 350 mrad, historical nominal response 150 mrad and actual change ±36 mrad or zero.

B2 uses the original pairwise Q/R/C checks. B3 adds a third witness with a 12 mrad inclusive agreement threshold and requires both witness residual checks on the reserved counterevidence. B3 uses the same native fit and does not replace z with a third-witness estimate. B1, B0 and the original ablations remain in the seven-arm receipt.

## Results by bias transmission

Each λ marginal below contains 72 factorial blocks and 576 FINAL opportunities. Clean and alias controls are excluded. The common-support gain compares only opportunities evaluated by both policies.

| λ | B2 MAE | B3 conditional MAE | B3 coverage | B2−B3 common-support MAE gain | B2−B3 loss gain, a=40 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 35.5 | 2.25 | 33.33% | 32.75 | 8.0833 |
| 1/2 | 35.5 | 13.8333 | 50% | 17.5 | 8.5833 |
| 1 | 35.5 | 33.8571 | 58.33% | 0 | -0.9167 |

All errors and gains are in mrad; B2 coverage is 100%. At λ=1, the common-support gain is zero: a lower marginal MAE reflects selection. Under full availability, a useful third witness can reject corrupted REVIEW observations when enough uncorrupted rows remain. If every z observation is corrupted, screening may abstain rather than recover the nominal response.

Across the factorial set B3 predicts 816/1,728 opportunities (17/36), with conditional MAE 329/17 mrad. B2 predicts all with MAE 35.5 mrad. In unchanged controls incorrect proposals fall from 72/72 to 20/72. In changed cases missed changes rise from 72/144 to 96/144. At full third-witness availability in the clean controls all three displayed policies have MAE 1.25 mrad and full coverage; absent t causes B3 to abstain even in clean cases.

## Observational alias

In the alias pair e225/e226 the nominal responses are 186 and 150 mrad, while a common bias of 36 mrad in the unchanged case makes the visible numerical sequences match. Both B2 and B3 estimate 186 mrad. One proposal is correct, the other incorrect. The native signatures agree apart from provenance.

For the simplified noiseless equations z=w=y+c and t=y+λc, λ=1 makes the two parameters indistinguishable from these readings. Known λ different from 1 may make inversion possible, but the experiment does not perform that inversion or qualify real metrology. λ is not a correlation coefficient.

## Interpretation and limitations

Additional information is useful only to the extent it constrains competing explanations. Screening is not reconstruction. A stricter rule trades coverage against errors and missed changes. At abstention cost 40, B2 minus B3 decision loss is 5.25 mrad across the fixed factorial mixture; at cost 60 the sign reverses (−191/36 mrad). The five sensitivity costs and all 72 strata are retained in the [exact summaries](../../../researches/BS-RQ-001/BS-RQ-001-EXP-02-results.json), including the [24 mrad strata](../../../researches/BS-RQ-001/BS-RQ-001-EXP-02-strata-24mrad.json) and [48 mrad strata](../../../researches/BS-RQ-001/BS-RQ-001-EXP-02-strata-48mrad.json). This is not a safety claim or a measured real-world fault probability.

## Reproduce and inspect

- [Design](../../../researches/BS-RQ-001/BS-RQ-001-EXP-02-design.md) and [original results report](../../../researches/BS-RQ-001/BS-RQ-001-EXP-02-results.md).
- [Exact structured summary](../../../researches/BS-RQ-001/BS-RQ-001-EXP-02-results.json) and [tested source commit](https://github.com/OpenRGD/bodyschema.org/commit/1d481a9a85f7c92e42013de2d921103800aa2b69).
- [Original CI execution](https://github.com/OpenRGD/bodyschema.org/actions/runs/50280882855); [corpus manifest](../BS-CLOSE-01A-corpus-manifest.json) and [arithmetic audit](../BS-CLOSE-01A-corpus-freeze.md).

Semantic SHA-256: `802075a444a6abcd33793d58df3a421ee2f8ec98f9b18d2ce36b199aed25b722`. The fixed corpus records exact upstream and environment pins and reproduction instructions. A matching software execution is not an independent experiment. Original-row counts exclude derived copies, evidence requests and repeated tests. No SYN-01 run, operational revision or physical evidence is claimed.

[Research programme](BS-E06.md) · [Methodology](methodology.md)
