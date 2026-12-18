# What Is a Robot Body Schema?

> Editorial draft · BS-E01 · Literature-based introduction. Prepared 18 December 2026. Not an approved portal publication; attribution, rights and release review pending.

A robot must relate the information it receives to the body through which it acts. The angle reported by a joint sensor is useful because the system can associate that value with a joint, a coordinate convention and a physical configuration. Without those relationships, a number is not yet a useful description of the robot.

In robotics, a **body schema** can be understood as a functional representation of the robot's own body that supports perception, prediction and action. This is a working definition for BodySchema.org, rather than a claim that the field has agreed on a single formal representation.

## From biological inspiration to computational representation

The term has roots in research on human and animal body representation. Robotics borrows a functional question from that work: how can a system coordinate its body, integrate sensory information and remain useful when its embodiment changes? It does not follow that a computational body schema possesses subjective awareness or reproduces the biological mechanisms of a human brain.

The review by [Hoffmann and colleagues (2010)](https://doi.org/10.1109/TAMD.2010.2086454) examines biological and robotic perspectives, including explicit and implicit representations and their role in adaptation. It is an important starting point for understanding the diversity of approaches rather than treating body schema as a single algorithm.

## What might a body schema represent?

A representation may include some or all of the following aspects, depending on the robot and its tasks.

| Aspect | Example | Why it matters |
| --- | --- | --- |
| Structure | Links and joints | Identifying which parts belong to the robot and how they connect |
| Configuration | Joint coordinates and pose | Estimating where body parts are relative to one another |
| Geometry | Link dimensions and coordinate frames | Relating local motion to spatial position |
| Response | A model of motion under a specified input and context | Predicting consequences rather than merely recording a current state |
| Applicability | The body revision and conditions for which knowledge is valid | Avoiding reuse of a model after a relevant change |

This is an explanatory taxonomy, not a standardized schema. A model can be explicit, such as a kinematic chain with estimated parameters, or implicit, such as a learned mapping from sensorimotor observations to predicted consequences. A useful representation need not cover every aspect of the body.

Consider an illustrative two-link arm. A configuration can be represented by angles at the shoulder and elbow; link lengths and a forward kinematic relation help predict the hand position. A dynamic model may additionally describe how the arm responds under load. A representation that works for the unloaded arm may not predict the response with an attached tool. These examples distinguish the physical system, its representation and the conditions of use.

## Why learning the body matters

A body model may be supplied by an engineer, estimated from observations, or maintained through successive revisions. [Sturm, Plagemann and Burgard (2009)](https://doi.org/10.1016/j.jphysparis.2009.08.005) investigated visual learning of manipulator kinematics and monitoring model prediction quality. [Díaz Ledezma and Haddadin (2023)](https://doi.org/10.1126/scirobotics.adh0972) studied inference of morphology from relationships among proprioceptive signals. These are examples of established research into acquiring bodily knowledge rather than assuming that all useful parameters are known in advance.

A body schema is also distinct from a controller. The representation can inform a controller, but representing a configuration does not itself authorize a movement or guarantee that it is safe. Prediction quality, control performance and safety require their own evaluation.

## The question BodySchema.org investigates

The programme focuses on how a robot can maintain and revise bodily knowledge while preserving the distinction between an observation, an assumption and a supported conclusion. Its first research question asks whether independently validated, revision-bound sensory evidence can improve body-state predictions after an embodiment change.

The current research consists of a documented candidate protocol and separate computational exploratory studies. No independent physical adaptation result is claimed. The foundational concepts on this page precede the programme; it does not claim to have originated robotic body schemas.

## Continue reading

[The difference between a robot's body and its knowledge](BS-E02.md) · [When a robot's body changes](BS-E03.md) · [Research programme](BS-E06.md)

## Sources and reading

- Hoffmann et al. (2010). *Body Schema in Robotics: A Review*. IEEE Transactions on Autonomous Mental Development 2(4), 304–324. [DOI](https://doi.org/10.1109/TAMD.2010.2086454).
- Sturm, Plagemann & Burgard (2009). *Body schema learning for robotic manipulators from visual self-perception*. Journal of Physiology-Paris 103, 220–231. [DOI](https://doi.org/10.1016/j.jphysparis.2009.08.005).
- Díaz Ledezma & Haddadin (2023). *Machine learning-driven self-discovery of the robot body morphology*. Science Robotics 8, eadh0972. [DOI](https://doi.org/10.1126/scirobotics.adh0972).
- BodySchema.org: [research charter](../../../researches/BS-RQ-001/BS-01A-research-charter.md), [comparative prior art](../../../researches/BS-RQ-001/BS-01D-comparative-prior-art.md).

Literature coverage is selective. This introduction does not establish a systematic survey, scientific priority or human neurological equivalence.
