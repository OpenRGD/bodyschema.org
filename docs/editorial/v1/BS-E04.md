# Proprioception Is Not Ground Truth

> Editorial draft · BS-E04 · Literature and synthetic exploratory illustration. Prepared 18 December 2026. Not an approved portal publication; attribution, rights and release review pending.

Proprioception gives a robot information about its own configuration and response. But a proprioceptive reading is a measurement, not an infallible statement about physical reality. Its meaning depends on the sensor, conversion, coordinate system, calibration, timing and the conditions under which it is used.

A second source may help interpret the first. The central question is whether the additional source supplies information that can actually distinguish the competing explanations of a discrepancy.

## Measurement, reference and uncertainty

An encoder reading and a camera-derived estimate may describe a related quantity, but they are not automatically comparable. Before comparison, the quantities, frames, units, context and measurement methods must be reconciled. A reference measurement has its own uncertainty and may share sources of error with the system being evaluated.

[Stepanova and colleagues (2022)](https://doi.org/10.1016/j.rcim.2021.102250) compare complementary robot calibration constraints with an external laser-tracker reference. Their study is an established example of using a separate measurement route to assess kinematic calibration. It is not evidence that an external reference is always error-free. The [JCGM Guide to the Expression of Uncertainty in Measurement, 2008 edition](https://doi.org/10.59161/JCGM100-2008E) provides a general framework for expressing measurement uncertainty; this article does not select or adopt a particular physical calibration procedure.

For two measurement quantities X and Y with finite variances, the variance of their difference is

$$
\operatorname{Var}(Y-X)=\operatorname{Var}(Y)+\operatorname{Var}(X)-2\operatorname{Cov}(X,Y).
$$

The covariance term matters. If both observations share a common error, their difference can be small while both remain inaccurate. A probabilistic uncertainty statement and a deterministic error bound are different objects. Neither should be inferred solely from agreement.

## When additional observations do not add information

Consider an intentionally simplified noiseless model:

$$
z=y+c,\qquad w=y+c,\qquad t=y+\lambda c.
$$

Here y is the response of interest, c is a common additive bias, and the parameter λ controls transmission of that bias to the third reference. It is not a statistical correlation coefficient.

If λ equals 1, all three measurements are identical. A physical response of 150 mrad with a bias of 36 mrad gives the same readings as a response of 186 mrad with no bias. With a known λ different from 1, complete noiseless observations instead allow the algebraic expression

$$
y=\frac{t-\lambda z}{1-\lambda}.
$$

That expression is conditional on the model and the known coupling. Unknown coupling, missing observations and measurement errors change what can be inferred. Diversity of sensing or qualification routes is not itself proof of independence; [Littlewood, Popov and Strigini (1999)](https://doi.org/10.1016/S0951-8320(99)00014-9) discuss an analogous dependence problem in diverse engineered systems.

## An example from the BodySchema exploratory corpus

EXP-01 uses five constructed conditions, four blocks per condition and eight final opportunities per block. B1 is conventional adaptation with the native endpoint estimator; B2 adds witness, revision and counterevidence screening.

| Condition | B1 MAE (mrad) | B2 MAE (mrad) | Coverage B1 / B2 |
| --- | ---: | ---: | --- |
| Clean | 1.25 | 1.25 | 100% / 100% |
| Mixed independent error mechanism | 44 | 1.75 | 100% / 100% |
| Shared error | 45 | 45 | 100% / 100% |
| Missing witnesses and partial reference | 1 | Not estimable | 100% / 0% |
| Unchanged body, shared error | 45 | 45 | 100% / 100% |

Source: [EXP-01 results](EXP-01.md). In the favorable independent-error construction, screening improves error at equal coverage. In the shared-error condition, the same screening does not help. Both policies make four incorrect revision proposals in the separate unchanged-body group.

The missing-witness group is equally informative. B1 predicts all 32 opportunities but only 16 references are available. B2 predicts none. Its MAE is undefined, not zero. At an artificial abstention cost of 40 mrad and loss cap of 100 mrad, the paired loss gain B1 minus B2 lies between −39.5 and 10.5 mrad, so the comparison remains unresolved. [The study record](EXP-01.md) gives all five sensitivity costs.

EXP-02 extends the common-bias mechanism to three sources. At full bias transmission, the paired common-support error gain of B3 over B2 is zero, even though B3 has a lower marginal MAE and lower coverage. This is a selection effect, not correction of shared bias. [Study record](EXP-02.md).

## What a qualified comparison needs

A useful comparison must identify the quantity, the measurement context and reference, the applicable conversion and uncertainty model, the dependency assumptions, and the observations that remain unavailable. A missing reference should remain missing. A residual should not be presented as a proof of its physical cause.

The examples above are deterministic artificial mechanisms. They show why evidence qualification is a meaningful research question, not that any physical sensor, robot or calibration chain has been qualified by BodySchema.org.

## Sources

- Stepanova et al. (2022). *Automatic self-contained calibration of an industrial dual-arm robot with cameras using self-contact, planar constraints, and self-observation*. Robotics and Computer-Integrated Manufacturing 73, 102250. [DOI](https://doi.org/10.1016/j.rcim.2021.102250).
- JCGM 100:2008(E). *Evaluation of measurement data — Guide to the expression of uncertainty in measurement*. [BIPM edition record](https://www.bipm.org/en/doi/10.59161/jcgm100-2008e).
- Littlewood, Popov & Strigini (1999). *A note on reliability estimation of functionally diverse systems*. Reliability Engineering & System Safety 66, 93–95. [DOI](https://doi.org/10.1016/S0951-8320(99)00014-9).
- BodySchema.org: [EXP-01](../../../researches/BS-RQ-001/BS-RQ-001-EXP-01-results.json), [EXP-02](../../../researches/BS-RQ-001/BS-RQ-001-EXP-02-results.json), [evidence-contract crosswalk](../../../researches/BS-RQ-001/BS-01C-evidence-contracts.md).

[Next: learning when body knowledge is no longer valid](BS-E05.md).
