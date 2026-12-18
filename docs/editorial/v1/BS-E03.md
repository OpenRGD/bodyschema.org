# When a Robot's Body Changes

> Editorial draft · BS-E03 · Literature-based introduction. Prepared 18 December 2026. Not an approved portal publication; attribution, rights and release review pending.

A representation of a robot can lose applicability without the software that contains it failing. A component may have been replaced, an end effector attached, a structure deformed or the effective response changed. The representation still exists, but its predictions may no longer correspond to the current embodiment.

This makes body knowledge a maintenance problem as well as a learning problem.

## Different kinds of change

The following examples are conceptual categories, not a list of faults detected by BodySchema.org.

| Change or disturbance | Example | What may become unreliable |
| --- | --- | --- |
| Geometry or topology | Replaced link or altered connection | Kinematic relationships |
| Attachment | Tool or payload added | Effective geometry, dynamics or reachable configurations |
| Material or mechanical response | Wear or altered compliance | Response under a specified input |
| Context | A different load or posture | Applicability of an otherwise correct conditional model |
| Controller or sensing | Changed feedback mapping or sensor bias | Interpretation or prediction, even when the structure is unchanged |

The last two rows are deliberately included. A mismatch in prediction is not necessarily a change of morphology. Changes in environment, sensing and control can create comparable residuals.

## Research precedents

Body adaptation is an established research topic. [Bongard, Zykov and Lipson (2006)](https://doi.org/10.1126/science.1133687) report a four-legged robot that revised self-models and generated alternative gaits after a structural alteration. That work concerns self-model-based recovery and should not be equated with an independent metrological assessment of every body-state prediction.

[Sturm, Plagemann and Burgard (2009)](https://doi.org/10.1016/j.jphysparis.2009.08.005) describe learning manipulator kinematics from visual observations and monitoring the quality of model predictions. Their results on simulated and physical manipulators are relevant to the question of when an existing representation ceases to be useful.

[Vicente, Jamone and Bernardino (2016)](https://doi.org/10.3389/frobt.2016.00007) investigate online adaptation by combining internal predictions with multisensory feedback. More recently, [Hu, Chen and Lipson (2025)](https://doi.org/10.1038/s44182-025-00031-6) study visual learning of robot dynamics from an egocentric camera and adaptation after hardware damage. These studies illustrate different targets of adaptation: structure, kinematic mappings and dynamic response. BodySchema.org has not replicated their experiments.

## Revising knowledge without rewriting history

A model that becomes unsuitable for a new embodiment may remain a useful description of a previous one. For research purposes, it is valuable to preserve the original model and its scope, describe the evidence that challenges it, and record a candidate successor separately.

This suggests a distinction between the following events: a discrepancy is observed; an old model is found to be inapplicable; a candidate explanation is proposed; that explanation is evaluated against counterevidence; and a decision is made about whether the candidate is appropriate for a particular use. These events should not be conflated into an automatic update.

Suppose a manipulator predicts a smaller displacement than a sensor reports. A changed response of the joint is one explanation, but a shifted sensor scale or changed controller behavior may yield the same discrepancy. Additional information is needed to distinguish these possibilities. Even repeated measurements may remain ambiguous when they depend on the same error source.

## The bounded BodySchema question

Our initial programme investigates a deliberately narrower case than autonomous morphology reconstruction: a conditional signed displacement of one joint under a specified synthetic input and context. The candidate SYN-01 protocol is not executed. Separate exploratory studies test how evidence screening, competing explanations and conditional correction behave in constructed cases.

The results do not demonstrate damage recovery or real robot adaptation. Their value is to make the limits of a proposed inference explicit and reproducible before qualified physical evaluation.

## Continue reading

[Proprioception is not ground truth](BS-E04.md) · [Learning when body knowledge is no longer valid](BS-E05.md)

## References

- Bongard, Zykov & Lipson (2006). *Resilient machines through continuous self-modeling*. Science 314, 1118–1121. [DOI](https://doi.org/10.1126/science.1133687).
- Sturm, Plagemann & Burgard (2009). *Body schema learning for robotic manipulators from visual self-perception*. [DOI](https://doi.org/10.1016/j.jphysparis.2009.08.005).
- Vicente, Jamone & Bernardino (2016). *Online Body Schema Adaptation Based on Internal Mental Simulation and Multisensory Feedback*. Frontiers in Robotics and AI 3, 7. [DOI](https://doi.org/10.3389/frobt.2016.00007).
- Hu, Chen & Lipson (2025). *Egocentric visual self-modeling for autonomous robot dynamics prediction and adaptation*. npj Robotics 3, 14. [DOI](https://doi.org/10.1038/s44182-025-00031-6).
- BodySchema.org: [comparative prior art](../../../researches/BS-RQ-001/BS-01D-comparative-prior-art.md), [candidate methodology](../../../researches/BS-RQ-001/BS-01D-research-methodology.md).

These examples are a targeted literature synthesis, not a comprehensive or independent novelty assessment.
