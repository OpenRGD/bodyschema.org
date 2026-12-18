# How robots know their own bodies

> Editorial draft · HOME · Portal introduction. Prepared 18 December 2026. Not an approved portal publication; attribution, rights and release review pending.

**BodySchema.org explores robotic body representation, perception and adaptation through the lens of evidence-grounded knowledge.**

A robot needs more than a description of its shape. It must relate observations to its physical configuration, predict how its body responds, and recognize when the assumptions behind those predictions no longer apply.

BodySchema.org is a research initiative within the Italia Robotica / OpenRGD ecosystem. It brings together established literature, explanatory articles, documented research protocols and reproducible computational explorations.

## Explore the field

[**Knowledge**](knowledge.md) introduces what a body schema is, how bodily information differs from the physical body, and why sensor agreement is not necessarily a reliable reference.

[**Research**](research.md) presents the first research question and five completed exploratory synthetic studies, including results that challenge the proposed methods.

[**Methodology**](methodology.md) explains how observations, predictions, abstentions, uncertainty and evidence quality are distinguished, and how the computational results can be inspected.

## The research question

Can a robot improve its body-state predictions after an embodiment change using independently validated, revision-bound sensory evidence?

The first exploratory corpus examines a restricted version of that question: a single conditional joint response in constructed deterministic settings. Its five studies contain 629 blocks and 5,032 scheduled FINAL opportunities, with 5,016 synthetic references available. These are counts of the research inventory, not pooled statistical samples or measurements of physical robots.

The results highlight both possibilities and limits. A useful reference can help distinguish errors; a shared bias can make different states appear identical; a mathematically consistent explanation can be based on a false premise. Additional verification may improve a decision or cause unnecessary abstention. The research therefore reports failures and missing information alongside favorable outcomes.

[Read the research synthesis](BS-E06.md).

## Research status

| Evidence | Status |
| --- | --- |
| Selected established literature | Documented with source citations |
| Five synthetic exploratory studies | Executed, recorded and arithmetically audited |
| Original SYN-01 protocol | Candidate; not executed |
| Independent scientific review of the programme | Not completed |
| Qualified physical adaptation experiment | Not established |

The programme does not claim that its methods are generally superior, that sensor independence has been verified physically, or that a robot possesses consciousness. It does not provide operational control or safety certification.

## About the initiative

[About BodySchema.org](about.md) describes the project, its relationship to OpenRGD and its approach to transparent research. The [public source repository](https://github.com/OpenRGD/bodyschema.org) contains the research history and computational material. Availability of source material does not imply a redistribution license or formal scientific publication.
