# BS-01B — Literature review and scientific claim mapping

Date: 2026-12-17 · Status: preliminary targeted bibliography and abstract-level review, not a systematic review or proof of novelty. No new empirical result.

## Starting corpus

| Work | Relevance to BS-RQ-001 |
| --- | --- |
| Bongard, Zykov & Lipson (2006), [Resilient machines through continuous self-modeling](https://doi.org/10.1126/science.1133687), Science | Self-model adaptation after structural damage and compensation in locomotion. |
| Nabeshima, Kuniyoshi & Lungarella (2006), [Adaptive body schema for robotic tool-use](https://doi.org/10.1163/156855306778522550), Advanced Robotics | Tool assimilation and multisensory integration. |
| Sturm, Plagemann & Burgard (2009), [Body schema learning for robotic manipulators from visual self-perception](https://doi.org/10.1016/j.jphysparis.2009.08.005), Journal of Physiology-Paris | Learning kinematics, monitoring prediction quality and adapting to physical changes. |
| Hoffmann et al. (2010), [Body Schema in Robotics: A Review](https://doi.org/10.1109/TAMD.2010.2086454), IEEE TAMD | Foundational review of body representations and adaptive mechanisms. |
| Vicente, Jamone & Bernardino (2016), [Online body schema adaptation based on internal mental simulation and multisensory feedback](https://doi.org/10.3389/frobt.2016.00007), Frontiers in Robotics and AI | Comparing visual predictions with observations and updating kinematic parameters on iCub. |
| Kwiatkowski & Lipson (2019), [Task-agnostic self-modeling machines](https://doi.org/10.1126/scirobotics.aau9354), Science Robotics | Self-model learning and damage detection. |
| Kumar et al. (2021), [RMA: Rapid Motor Adaptation for Legged Robots](https://doi.org/10.15607/RSS.2021.XVII.011), RSS | Behavioral adaptation comparator; not equivalent to explicit body knowledge. |
| Stepanova et al. (2022), [Automatic self-contained calibration of an industrial dual-arm robot with cameras using self-contact, planar constraints, and self-observation](https://doi.org/10.1016/j.rcim.2021.102250), Robotics and Computer-Integrated Manufacturing | Complementary calibration methods and comparison against external metrology. |
| Chen et al. (2022), [Full-body visual self-modeling of robot morphologies](https://doi.org/10.1126/scirobotics.abn1944), Science Robotics | Visual body-occupancy modeling; relevant to geometry and damage adaptation. |
| Díaz Ledezma & Haddadin (2023), [Machine learning-driven self-discovery of the robot body morphology](https://doi.org/10.1126/scirobotics.adh0972), Science Robotics | Proprioceptive information graphs and morphology inference. |
| Jiang, Zhang & Wong (2024), [Robot Body Schema Learning from Full-body Extero/Proprioception Sensors](https://arxiv.org/abs/2402.18675), preprint version consulted | Sensor-based topology inference, simulated and real robot evaluation. |
| Hu, Chen & Lipson (2025), [Egocentric visual self-modeling for autonomous robot dynamics prediction and adaptation](https://doi.org/10.1038/s44182-025-00031-6), npj Robotics | Egocentric visual learning of robot dynamics and adaptation. |
| Chen et al. (2026), [Proprioceptive-visual correspondence enables self-other distinction in humanoid robots](https://arxiv.org/abs/2606.13222), preprint version consulted | Self-instance distinction and predictive occupancy from visual/proprioceptive correspondence. |
| Manneschi et al. (2026), [Scaffolded acquisition of a robot self-world distinction in a layered architecture model of the developing self](https://doi.org/10.1098/rstb.2025.0153), Philosophical Transactions B | Simulated humanoid and hierarchical progression from self-world distinction to prediction. |

Bibliographic identifiers checked against publisher, indexing, conference or preprint records. The review does not yet include a systematic screening log, full-text extraction of comparator methods, or verification of every experimental claim. Preprint status refers to the version examined.

## Claim map

The broad claims that a robot can learn its body, adapt after a change, integrate tools, combine sensor modalities or infer aspects of its morphology are established areas of research. We make no priority claim for them.

The incremental research question concerns the comparative impact of revision-bound evidence qualification, independent reference and counterevidence. Whether this is an original contribution, and whether it improves prediction, remain unresolved.

| Hypothesis | Candidate test |
| --- | --- |
| H01: Qualified adaptation lowers post-change prediction error | Compare on reserved independently assessed observations. |
| H02: Revision applicability reduces incompatible updates | Challenge models with outdated and mismatched body scopes. |
| H03: Counterevidence reduces erroneous model acceptance | Use contradictory observations and alternative explanations. |
| H04: Explicit uncertainty improves abstention | Evaluate prediction risk jointly with coverage; report missingness. |

## Proposed comparison

B0: frozen pre-change model. B1: conventional adaptation. B2: same estimator with qualified, revision-bound evidence. Match data and model budgets, distinguish qualification from revision gating through ablations, use unchanged-body and confounded controls, and compare held-out performance at comparable coverage. Define material effect, uncertainty, sample plan and failure criteria before acquisition. None of these comparisons has been run for BS-RQ-001.

## Next

BS-01D: targeted full-text comparison of closest methods, search/screening record, precise estimand and preregistration preparation. BS-01C records the separate technology dependencies. No claim of scientific novelty or physical validation is made.
