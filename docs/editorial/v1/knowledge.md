# Knowledge — Understanding Robotic Body Schemas

> Editorial draft · KNOWLEDGE · Reading guide. Prepared 18 December 2026. Not an approved portal publication; attribution, rights and release review pending.

Robotic body schemas connect information about the body with perception, prediction and action. The term encompasses a range of representations and learning approaches; this guide introduces the concepts used in BodySchema.org without imposing a universal ontology.

Start with the foundational articles, then explore evidence quality and adaptation. Each article distinguishes established literature, working definitions and exploratory examples.

## Five pillars

| Pillar | Central question | Reading |
| --- | --- | --- |
| Body representation | What does a robot represent about its own structure and configuration? | [What is a robot body schema?](BS-E01.md) |
| Body perception | What can a sensor tell us, and how does its meaning depend on context? | [Proprioception is not ground truth](BS-E04.md) |
| Body knowledge | How do declarations, observations, estimates and predictions differ? | [The body and its knowledge](BS-E02.md) |
| Body adaptation | What happens when the robot or its effective response changes? | [When a robot's body changes](BS-E03.md) |
| Body knowledge validation | How can competing explanations be preserved and evaluated? | [Learning when body knowledge is no longer valid](BS-E05.md) |

## Suggested reading path

Begin with representation and the difference between physical embodiment and its description. Continue with changes in structure or response, then examine measurement uncertainty and common-mode error. The final article discusses conditional correction, abstention and the role of qualification.

Readers looking for the programme's original computational results can go directly to the [research synthesis](BS-E06.md). The broader literature remains important: self-model learning, adaptation, calibration and model discrimination are established fields, not concepts introduced by this initiative.

## Short glossary

**Embodiment.** The physical body and relevant configuration through which a robot interacts with its environment.

**Body schema.** Here, a functional representation of aspects of the robot's body that supports perception, prediction and action. Other research uses different or more specific definitions.

**Proprioception.** Information from sources related to the robot's own configuration or motion. A reading requires interpretation, not automatic acceptance as truth.

**Body revision.** A reference to the version of an embodiment description for which a claim or model applies. It is not by itself proof of a physical change.

**Common-mode error.** An error affecting multiple observations through a shared cause.

**Identifiability.** Whether the available information and model assumptions distinguish parameters or explanations. In the simplified studies, compatible parameters may form a set rather than a unique point.

**Coverage.** The fraction of scheduled prediction opportunities on which a policy produces an accepted numeric prediction.

**Abstention.** An explicit withholding of a prediction under a defined rule. It is not equivalent to a correct answer or a zero error.

**Qualification.** A scoped process for assessing whether evidence or an assumption supports a particular inference. The current studies use artificial qualification mechanisms; they do not establish qualified physical evidence.

The glossary is an explanatory working vocabulary, not a normative schema or safety standard.

## Continue exploring

[Research programme](research.md) · [Methodology](methodology.md) · [About](about.md)
