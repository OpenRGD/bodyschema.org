# The Difference Between a Robot's Body and Its Knowledge of the Body

> Editorial draft · BS-E02 · Programme working framework. Prepared 18 December 2026. Not an approved portal publication; attribution, rights and release review pending.

A robot's physical body and its knowledge of that body are not the same object. The first includes the actual links, joints, actuators, sensors, attachments and material properties of the machine. The second consists of representations that describe, measure or predict aspects of that physical system.

A correct design file can become an outdated description. A sensor can produce a valid reading that is inappropriate for a particular inference. A prediction can be accurate under one load but unsuitable under another. Body knowledge therefore needs an explicit scope as well as a value.

## Five kinds of body knowledge

BodySchema.org uses the following distinctions as a research vocabulary. They describe the origin and use of information rather than a universal ontology or a sequence of mandatory processing stages.

| Kind | Illustrative meaning | Question to ask |
| --- | --- | --- |
| Declared | A design or owner statement about a joint or link | Which body and revision does this describe? |
| Observed | A record emitted by an identified sensing source | What quantity was observed, when, and in what frame? |
| Calibrated | A quantity interpreted using an applicable calibration model | Which calibration and assumptions support the interpretation? |
| Estimated | An inferred state or parameter obtained from available evidence | Which observations and model constrain the inference? |
| Predicted | An expected response under a specified input and context | Which model, conditions and applicability limits govern it? |

The categories need not be mutually exclusive at every processing stage. A calibrated observation may supply an estimator; an estimated parameter may become an input to a predictor. None of these transformations should erase the source or silently convert a prediction into an observation.

## One joint, several statements

Consider a hypothetical robot with a rotary joint. The design describes its axis; a sensor emits a reading; a calibrated conversion expresses it in radians; an estimator relates it to other observations; and a response model predicts the angular displacement under a specified input.

These statements differ in meaning. A reading can identify the sensor and its timestamp without establishing the actual joint's displacement. Calibration can be appropriate for a particular revision while becoming inapplicable after a replacement. A predicted displacement is a model output, not proof that the corresponding motion occurred.

An explanatory data flow is:

**Physical body → observation → calibrated interpretation → estimate → prediction**

A separate line of information supplies the declared morphology, model assumptions and context. This diagram is conceptual. Actual systems may use different processing orders or combine stages.

## Validity is more than numerical consistency

For a body-state claim, the relevant scope can include the subject, hardware revision, joint, coordinate frame, measurement method, calibration, controller, load and time. Comparing two records requires checking whether their quantities and contexts are comparable. Matching names or numerical values does not establish that relationship.

A revision-bound representation preserves information about when and to which embodiment a claim applies. An older model may still be informative for historical interpretation, without being a valid current prediction model. Missing applicability should remain unknown, not be silently replaced by the latest available description.

There is also a separate question of authority. Evidence that supports an estimate does not itself grant permission to move a robot, alter a calibration, or activate a new operational model. These decisions involve other components and responsible owners.

## Relation to OpenRGD

The research uses existing OpenRGD component responsibilities. The [evidence-contract crosswalk](../../../researches/BS-RQ-001/BS-01C-evidence-contracts.md) distinguishes declared morphology and history, proprioceptive estimation, calibration, native observation and temporal applicability. BodySchema.org studies how those distinctions affect knowledge and inference; it is not a competing runtime, calibration service or source of actuation authority.

This is a research-side framework. The historical crosswalk describes component boundaries and outstanding dependencies, not a live positive admission of physical evidence.

## Why this distinction matters

If the robot's model disagrees with a sensor, there are several possibilities: a physical change, a changed context, a measurement error, or an inappropriate representation. Treating every discrepancy as a body change can make the model learn the measurement error instead of the body.

The following articles examine how to distinguish those explanations and how to represent uncertainty when they cannot be separated.

## Continue reading

[When a robot's body changes](BS-E03.md) · [Proprioception is not ground truth](BS-E04.md) · [Methodology](methodology.md)

## Source basis

- BodySchema.org: [research charter](../../../researches/BS-RQ-001/BS-01A-research-charter.md), [evidence contracts](../../../researches/BS-RQ-001/BS-01C-evidence-contracts.md), [research scope](../../../RESEARCH-SCOPE.md).

The five categories are working programme terminology, not a claim of a universal or independently validated taxonomy. The joint example is illustrative, not robot data.
