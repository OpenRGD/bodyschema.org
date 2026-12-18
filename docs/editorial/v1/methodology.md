# Methodology — Evidence, Evaluation and Reproducibility

> Editorial draft · METHODOLOGY · Research methodology guide. Prepared 18 December 2026. Not an approved portal publication; attribution, rights and release review pending.

The first BodySchema.org corpus studies conditional body-response prediction with explicitly constructed synthetic observations. It separates the observations used by a predictor, the references used to evaluate it, the assumptions needed to interpret those observations, and the decision about whether a prediction is warranted.

This page describes the implemented exploratory evaluation, not an accepted protocol for physical experiments.

## Quantity and experimental structure

The illustrative target is signed angular displacement of one joint, expressed in radians or milliradians (1 mrad = 0.001 rad), under a supplied input and a declared context. The input is known by construction. The result is a conditional replay of the response, not evidence that an action will be safely executed or that the applied input can be known in advance.

The existing pinned PROPRIO estimator uses a directional median of included signed response observations under native context checks. Research policies screen inputs, construct explicitly derived synthetic records or select additional pre-existing synthetic evidence. They do not replace the native estimator.

Every exploratory block has four roles:

| Partition | Rows per block | Use |
| --- | ---: | --- |
| FIT | 8 | Historical reference model |
| REVIEW | 12 | Candidate adaptation and evidence interpretation |
| COUNTER | 6 | Check the candidate and model assumptions without fitting on FINAL |
| FINAL | 8 | Scheduled evaluation opportunities, with separate scorer-only reference |

The records are deterministic fixtures. Partition identity is checked, but different fixture groups are not independent physical experiments. Public source formulas mean the design is reconstructible by authors; the studies are not independently blinded or preregistered.

## What is measured?

Let N be the number of scheduled opportunities, p_i a numeric accepted prediction when present, and y_i the corresponding reference when available.

**Coverage** is the number of accepted numeric predictions divided by N, including opportunities for which no evaluation reference is available.

**Conditional MAE** is the mean absolute error over opportunities with both an accepted prediction and an available reference. It is undefined when there are no comparable opportunities. Comparing two conditional MAEs with different coverage can be misleading. A paired common-support error compares only the same evaluable opportunities, with its denominator reported.

**Decision loss** incorporates the decision to withhold. In the recorded main comparisons, the cap M is 100 mrad and the abstention cost a is 40 mrad. For a numeric prediction with available reference, loss is min(|p_i−y_i|, M). For an abstention, loss is a. If a numeric prediction has no reference, the loss lies in [0,M]. Identical decisions with a shared missing reference have zero paired loss difference. Otherwise the paired bound follows interval subtraction. Costs 0, 20, 40, 60 and 100 mrad are retained for sensitivity. These values are research constants, not physical or economic penalties.

Loss is averaged within the fixed block and over the specified blocks or strata. Conditional error on comparable rows is reported separately from the decision loss over the scheduled denominator. The exact source defines the weighting of each group. No population inference is performed.

**Revision proposal outcome** distinguishes a correct proposed update, incorrect proposal, missed change and no unnecessary proposal under synthetic truth. The common exploratory proposal magnitude is 15 mrad, with a 20 mrad target-error margin for a correctly directed material change. These do not authorize any physical or operational revision.

## Assumptions and selective correction

The later studies use finite sets of possible coupling parameters and artificial bounded errors. A feasible set describes parameters consistent with those premises; it is not a probability distribution or metrological certificate. A wide set can preserve ambiguity, and an empty set can expose a modeled contradiction. Neither proves the underlying physical cause.

Evidence requests in EXP-04 and EXP-05 consult already generated records. Their credits are artificial resource units. Scope, identity and digest checks support auditability, not independent truth. A disclosed root-deletion test is conditional on the graph and fixed observation model; hidden shared causes may defeat it.

## Evidence maturity

| Class | Meaning |
| --- | --- |
| Published literature | Cited external work; the programme has not reproduced all of it |
| Working framework | Explanatory definitions used by the programme |
| Conditional mathematics | A statement under explicitly specified premises |
| Executed synthetic exploratory study | Recorded computational outcomes in a fixed constructed design |
| Software conformance | Integrity, regression and arithmetic checks, not scientific validation |
| Proposed protocol | A design or hypothesis not yet established by execution |
| Qualified physical result | Would require separately admitted observations, reference and procedure; absent here |

The candidate [SYN-01 protocol](../../../researches/BS-RQ-001/BS-01D.1-synthetic-study-freeze.md) is not part of the executed exploratory corpus. The [research methodology](../../../researches/BS-RQ-001/BS-01D-research-methodology.md) describes the original question and the separate planned physical considerations.

## Reproducibility

The [corpus manifest](../BS-CLOSE-01A-corpus-manifest.json) pins the original five tested heads, study documents, evidence summaries, CI runs and owner-module revisions. The [corpus freeze](../BS-CLOSE-01A-corpus-freeze.md) describes recovery and verification of the cumulative archive, original-record and semantic hashes, exact re-computation of recorded policy metrics, and the pinned reproduction environment.

The [arithmetic audit script](../bs-close-01a-audit.py) and [audit report](../BS-CLOSE-01A-arithmetic-audit.json) are versioned. The archive was recovered and checked; its durable external custody was not independently confirmed at the freeze. Reproduction from exact source is possible under the recorded dependency pins; a newly generated archive must not be relabeled as the original bytes. Archive availability and redistribution rights are separate matters.

The audit covers 29,048 scored policy slots, not all native internal invocations or independent experimental replications. It does not independently refit the estimator, validate every acquisition choice or certify the underlying assumptions. No physical experiment or independent scientific review is inferred from a green CI result.

## Further reading

[Research synthesis](BS-E06.md) · [Research index](research.md) · [Evidence contracts](../../../researches/BS-RQ-001/BS-01C-evidence-contracts.md)
