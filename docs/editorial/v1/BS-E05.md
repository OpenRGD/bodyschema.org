# Learning When Body Knowledge Is No Longer Valid

> Editorial draft · BS-E05 · Conceptual synthesis and synthetic exploratory results. Prepared 18 December 2026. Not an approved portal publication; attribution, rights and release review pending.

Learning a model of the body is not enough. A robot also needs a way to determine when that model has ceased to be applicable. The difficult part is deciding what a discrepancy means, rather than detecting that two numbers differ.

This article examines a research-side approach in which the robot retains multiple explanations, admits a correction only under explicit conditions, and can request additional already available synthetic evidence. It does not describe an operational robot safety or control system.

## Invalidation is not diagnosis

Suppose a model predicts the response of a joint and the available observations disagree. At least four explanations can be represented in a simplified model of body change δ and common measurement bias c:

| Explanation family | Interpretation |
| --- | --- |
| H0 | Neither parameter changes materially |
| H1 | Material body-response change, without material bias |
| H2 | Material bias, without material body-response change |
| H3 | Both body-response change and bias |

These families are not exhaustive explanations of real robot behavior. A changed load, a fault outside the modeled measurement path or an incorrect coordinate assumption may lie outside them. An inconsistent model should therefore be rejected without pretending to identify an omitted cause.

## From a point estimate to a set of explanations

Set-membership identification and bounded-error fault diagnosis already investigate parameters that remain compatible with observations and stated error limits. [Jauberthie, Verdière and Travé-Massuyès (2013)](https://doi.org/10.1016/j.arcontrol.2013.04.002) study identifiability for fault detection; [Scott and colleagues (2014)](https://doi.org/10.1016/j.automatica.2014.03.016) investigate selecting inputs that separate candidate fault models. Our examples are narrower synthetic applications, not reproductions or inventions of those methods.

EXP-03 builds an exact feasible set over δ and c for a finite set of possible coupling values. A narrow projection of this set can support a conditional correction. A broad set preserves ambiguity. An empty set indicates that the retained constraints have no solution under the model. In none of these cases does mathematical feasibility establish that the model assumptions are true.

The policy constructs a distinct derived synthetic packet when correction is justified under its rule. The native PROPRIO estimator operates on that packet, while original observations and their lineage remain unchanged. The reserved counterevidence is used to check the candidate, not to refit it.

## Accuracy must be interpreted with coverage

In EXP-03, the 18 blocks with correct known coupling of 0 or 1/2 and a third reference available have 144 final opportunities. B4 (conditional correction) and B2 (two-witness screening) both predict all opportunities. Their MAEs are 5/8 and 581/24 mrad, respectively. B4 receives useful additional model information; this is not an equal-information comparison of estimator algorithms.

Across all 108 factorial blocks, however, B4 predicts only 1/6 of opportunities. Its conditional MAE remains 0.625 mrad, but at the prescribed abstention cost of 40 mrad its mean decision loss is 33.4375 mrad, compared with about 24.2083 for B2. It misses 60 of 72 actual changed blocks. The stricter method is worse overall on that mixture. All four wrong-coupling challenges produce wrong decisive body states despite mathematically consistent certificates.

The lesson is not that every robot should abstain more often. A useful decision must consider the cost of an unsupported estimate and the cost of having no estimate. See [EXP-03](EXP-03.md) for all strata and challenge outcomes.

## Searching for information instead of accumulating agreement

EXP-04 compares acquisition orders under the same four-credit maximum. A fixed sequence B5 and a structural heuristic B6 consult calibration-like records, a third reference, a direct reference or a redundant repeat. B6 chooses according to current ambiguity and budget; it never consults an unrequested record value.

On the 108 factorial blocks, B6 accepts 90 versus 81 for B5 and spends 198 versus 216 credits. Both have 0.625 mrad conditional MAE; on their common accepted opportunities, the error gain is zero. The advantage comes from resource allocation, not from a new estimator. Yet all four misleading qualification challenges are accepted by B6 with an MAE of 44 mrad. A formally valid record can support a false premise. [EXP-04](EXP-04.md).

## Can a qualification chain itself be trusted?

The final exploratory study, EXP-05, represents declared dependencies between verification routes. Two different records may have a shared upstream root. A root-deletion check removes all records depending on one root and recomputes the conclusion. This is a robustness test for the disclosed graph, not a certificate of real independence.

Under an identical robustness rule, the adaptive P3 accepts 90/108 valid-model factorial blocks compared with P2's 72/108, at 324 versus 360 credits. However, the simpler first-consistent and two-record policies outperform P3 in decision loss on that valid-model mixture at cost 40. In the separate 30 challenge and alias blocks, P3 makes nine false robust acceptances, compared with four for P2. Hidden shared causes defeat the disclosed-root guarantee. This counterexample is essential, not a footnote.

The argument for a conditional bound is narrow: if the graph is complete for the modeled qualification faults, at most one disclosed root is faulty, the retained constraints and raw observation model are valid, and the true parameter lies in the relevant deletion set, the accepted full-set candidate and the true parameter lie in the same bounded deletion set. That is a nominal response bound under those assumptions, not a safety bound or guarantee for future observations. See [EXP-05](EXP-05.md).

## A research vocabulary for knowledge maintenance

The studies motivate a distinction among:

- **Integrity:** the record has the expected identity and contents.
- **Consistency:** the record is compatible with a specified mathematical model.
- **Robustness:** the conclusion survives a defined perturbation or removal of evidence.
- **Justification:** the interpretation is supported by appropriately qualified premises and references.

These properties are different. A consistent and robust result may still be wrong if the premises exclude reality. BodySchema.org investigates this difference using constructed synthetic cases, not conscious self-awareness, physical diagnostic certification or general intelligence.

## Sources

- Jauberthie, Verdière & Travé-Massuyès (2013). *Fault detection and identification relying on set-membership identifiability*. Annual Reviews in Control 37, 129–136. [DOI](https://doi.org/10.1016/j.arcontrol.2013.04.002).
- Scott, Findeisen, Braatz & Raimondo (2014). *Input design for guaranteed fault diagnosis using zonotopes*. Automatica 50, 1580–1589. [DOI](https://doi.org/10.1016/j.automatica.2014.03.016).
- Littlewood, Popov & Strigini (1999). [DOI](https://doi.org/10.1016/S0951-8320(99)00014-9).
- BodySchema.org: [research methodology](methodology.md), [EXP-01](EXP-01.md), [EXP-02](EXP-02.md), [EXP-03](EXP-03.md), [EXP-04](EXP-04.md), [EXP-05](EXP-05.md).

All programme results are exploratory synthetic work without independent scientific review. No physical model revision was applied.
