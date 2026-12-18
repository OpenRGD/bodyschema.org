# EXP-03 — Competing Explanations, Identifiability and Selective Adaptation

> Editorial draft · EXP-03 · Executed synthetic exploratory study, not independently reviewed or preregistered. Prepared 18 December 2026. No physical validation or approved portal publication.

## Research question

Can conditional feasible sets support correction instead of only rejecting observations? How sensitive is that correction to the validity of the assumed observation model?

## Design

116 deterministic blocks: 108 factorial, four wrong-coupling, two counter-drift and two alias cases; 3,944 original rows and 928 scheduled FINAL opportunities, all referenced. Historical nominal response 160 mrad, synthetic applied input 375 mrad, body change and common bias each in {-36, 0, 36} mrad in the factorial grid. The true coupling is 0, 1/2 or 1, with the third witness fully available or absent and the declared coupling either a correct singleton or the finite three-value set. The declared bounded-error model assumes errors no greater than 2 mrad and body-change/bias parameters in [-80, 80] mrad.

The exact feasible region is the union, over declared coupling values, of the parameter sets satisfying the measurement strips. It preserves H0 (no material change or bias), H1 (change), H2 (bias) and H3 (both). B4 derives a synthetic REVIEW correction only if both parameter projections are sufficiently narrow (width at most 8 mrad) and the body direction is resolved; the body material threshold is 8 mrad. It retains original records, subtracts the REVIEW bias midpoint in derived copies, calls the pinned PROPRIO estimator, and checks the candidate against the REVIEW+COUNTER intersection. COUNTER does not refit the candidate. B1–B3 are the earlier comparators. These constants are artificial research thresholds.

## Factorial results

108 blocks and 864 scheduled final opportunities; challenge cases are separate.

| Policy | Coverage | Conditional MAE (mrad) | Mean loss, a=40 (mrad) |
| --- | ---: | ---: | ---: |
| B1 | 100% | 24.2083 | 24.2083 |
| B2 | 100% | 24.2083 | 24.2083 |
| B3 | 27.78% | 14.775 | 32.9931 |
| B4 | 16.67% | 0.625 | 33.4375 |

| Policy | Correct | Incorrect | Missed change | No unnecessary proposal |
| --- | ---: | ---: | ---: | ---: |
| B1 | 24 | 48 | 24 | 12 |
| B2 | 24 | 48 | 24 | 12 |
| B3 | 12 | 8 | 56 | 32 |
| B4 | 12 | 0 | 60 | 36 |

With correct known coupling 0 or 1/2 and t available, the 18-block subset has 144 opportunities. Both B2 and B4 predict all: B2 MAE 581/24 mrad versus B4 5/8 mrad. Correct model information makes correction possible under this design. Across the complete factorial mixture B4 has higher decision loss than B2 at abstention cost 40, despite low conditional MAE, and misses 60/72 changed blocks. The subset result is not an equal-information estimator comparison.

## Challenge outcomes

| Condition | Blocks | B4 outcome |
| --- | ---: | --- |
| Wrong coupling | 4 | Four accepted wrong decisive states, MAE 36 mrad; two incorrect proposals and two missed changes |
| Counter drift | 2 | Joint feasible set empty, both withheld |
| Aliases | 2 | Identical visible numerical inputs and conditional sets; both withheld |

For example, case x109 has true change zero and bias +36 with λ=1; the false assumption λ=0 yields a narrow positive change projection [35,37] mrad. The exact mathematics does not detect this false premise. x096 and x097 demonstrate how the same numerical observations admit different feasible sets under different supplied coupling knowledge; an interval projection is not a statement that every point within it is feasible.

## Interpretation and limitations

The method distinguishes model inconsistency, wide ambiguity and a narrow conditional candidate. None constitutes proof of physical cause or certified uncertainty. The artificial known baseline, bounded noise and finite coupling set provide information not independently qualified on a robot. The 12 strata and [all challenge cases](../../../researches/BS-RQ-001/BS-RQ-001-EXP-03-challenge-cases.json) preserve failure evidence. No general improvement claim is made; review of the model assumptions motivates EXP-04.

## Reproduce and inspect

- [Design](../../../researches/BS-RQ-001/BS-RQ-001-EXP-03-design.md) and [original results report](../../../researches/BS-RQ-001/BS-RQ-001-EXP-03-results.md).
- [Exact structured summary](../../../researches/BS-RQ-001/BS-RQ-001-EXP-03-results.json) and [tested source commit](https://github.com/OpenRGD/bodyschema.org/commit/06502bc277eab4b39691c8b74b9480be1399707d).
- [Original CI execution](https://github.com/OpenRGD/bodyschema.org/actions/runs/50294566322); [corpus manifest](../BS-CLOSE-01A-corpus-manifest.json) and [arithmetic audit](../BS-CLOSE-01A-corpus-freeze.md).

Semantic SHA-256: `fba1c6d50b588fd639fadbe9d617fb059fb05d2ed07d1cdf8a652ae8dad19442`. The fixed corpus records exact upstream and environment pins and reproduction instructions. A matching software execution is not an independent experiment. Original-row counts exclude derived copies, evidence requests and repeated tests. No SYN-01 run, operational revision or physical evidence is claimed.

[Research programme](BS-E06.md) · [Methodology](methodology.md)
