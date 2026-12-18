# Evidence-Grounded Body Schema Adaptation: An Exploratory Research Programme

> Editorial draft · BS-E06 · Executed synthetic exploratory research synthesis. Prepared 18 December 2026. Not an approved portal publication; attribution, rights and release review pending.

## Abstract

Body-model adaptation becomes difficult when a discrepancy may be explained by changes in embodiment, measurement errors, or both. This programme investigates the relationship between qualified evidence, conditional prediction and justified revision of robotic body knowledge. Five deterministic synthetic studies examine witness screening, common-mode bias, conditional identifiability, selection of evidence and robustness to declared qualification dependencies. Under constructed favorable conditions, additional information supports lower error or broader prediction coverage. Under shared errors, incorrect assumptions and hidden dependencies, the same policies may fail or abstain excessively. The results are descriptive within their respective finite grids. They do not establish physical adaptation, statistical generalization, scientific priority or independent validation of the proposed research question.

## Research question and relation to existing work

BS-RQ-001 asks: **Can a robot improve its body-state predictions after an embodiment change using independently validated, revision-bound sensory evidence?**

Research into adaptive body representations and calibration substantially precedes this question. Bounded-error identifiability and discriminating information have established precedents in fault diagnosis ([Jauberthie et al., 2013](https://doi.org/10.1016/j.arcontrol.2013.04.002); [Scott et al., 2014](https://doi.org/10.1016/j.automatica.2014.03.016)). Work on functionally diverse systems cautions against assuming independent failures merely because verification routes differ ([Littlewood et al., 1999](https://doi.org/10.1016/S0951-8320(99)00014-9)). The [comparative prior-art note](../../../researches/BS-RQ-001/BS-01D-comparative-prior-art.md) identifies additional closely related robotics work.

The original SYN-01 protocol is a separate, unexecuted candidate design. The studies summarized here are an exploratory programme motivated by narrower questions; they are not the execution of SYN-01 or an answer that establishes the full research hypothesis.

## Methods and corpus

Each block contains eight FIT, twelve REVIEW, six COUNTER and eight FINAL records. The experiments use an existing pinned native PROPRIO directional endpoint estimator rather than an alternative estimator. Research-side policies vary screening, correction or evidence selection. FINAL queries contain specified input and context, while the reference used to score them is retained separately. The actual supplied synthetic input is known; this is conditional response replay, not an independently validated forecast of a real action.

| Study | Blocks | Original synthetic rows | Scheduled FINAL opportunities | Reference available |
| --- | ---: | ---: | ---: | ---: |
| [EXP-01](EXP-01.md) | 20 | 680 | 160 | 144 |
| [EXP-02](EXP-02.md) | 227 | 7,718 | 1,816 | 1,816 |
| [EXP-03](EXP-03.md) | 116 | 3,944 | 928 | 928 |
| [EXP-04](EXP-04.md) | 128 | 4,352 | 1,024 | 1,024 |
| [EXP-05](EXP-05.md) | 138 | 4,692 | 1,104 | 1,104 |
| Inventory total | 629 | 21,386 | 5,032 | 5,016 |

These counts describe distinct designed experiments, not an independent sample. Derived observations, repeated software tests and qualification requests are not additional original records. No population inference or pooled performance estimate is made.

MAE is conditional on numeric predictions and available references. Coverage counts numeric predictions against all scheduled opportunities. Decision loss includes abstentions and uses a 100 mrad cap with a main artificial abstention cost of 40 mrad; sensitivity costs are 0, 20, 40, 60 and 100. Missing references are represented by loss bounds, not imputed errors. Revision proposals are scored against synthetic truth; no proposal is enacted. Details and reproduction boundaries are in [Methodology](methodology.md).

## Results: five steps, five limitations

### EXP-01 — Witness screening

Within the four-block mixed independent-error mechanism, B2 reduces MAE from 44 to 1.75 mrad compared with B1, both at full coverage. Under shared bias, both have 45 mrad MAE and both issue four incorrect proposals in the separate unchanged-body group. With missing witnesses, B2 abstains on all 32 opportunities; B1 has 16 available references. The B1–B2 loss gain interval at cost 40 includes zero. Screening helps when the additional information distinguishes the introduced error, but agreement can be misleading.

### EXP-02 — Third-witness dependence

At full common-bias transmission the paired error gain on shared evaluable rows is zero. B3 predicts 17/36 of factorial opportunities compared with B2's full coverage. It reduces incorrect proposals among 72 unchanged blocks from 72 to 20, but increases missed changes among 144 changed blocks from 72 to 96. Two deliberately aliased cases have numerically identical visible inputs despite different true nominal responses. More agreement cannot resolve an ambiguity that leaves all observations unchanged.

### EXP-03 — Conditional correction

Under correct known coupling 0 or 1/2 with a third witness available, B4 achieves 0.625 mrad MAE compared with about 24.208 mrad for B2, both at full coverage across 18 blocks. Across the 108-block factorial mixture, B4 has only 1/6 coverage and a higher decision loss (33.4375 versus about 24.208 mrad at cost 40). Four false coupling declarations produce four wrong decisive states. Conditional feasible-set computations are only as trustworthy as their model assumptions.

### EXP-04 — Information seeking

Fixed-order B5 and structural B6 share a four-credit maximum and the same catalog in each block. B6 accepts 90 of 108 valid-model blocks versus 81 for B5, with 198 versus 216 credits. Their common-support error gain is zero. The 108-block comparison gives mean decision losses of 7.1875 versus 10.46875 mrad at cost 40. In four deceptive-qualification challenges, B6 accepts all and has 44 mrad MAE. Better selection cannot guarantee the validity of the information selected.

### EXP-05 — Robustness to disclosed dependencies

P2 and P3 share a leave-one-declared-root-out acceptance rule and five-credit maximum. P3 accepts 90 of 108 valid-model blocks compared with P2's 72, at 324 versus 360 credits. Their shared-support MAE gain is zero. Simpler P0 and P1 achieve lower loss on the same valid-model mixture at cost 40. In 30 separately designed challenge and alias blocks, P3 has nine false robust acceptances, compared with four for P2. Disclosed-root robustness is conditional on graph completeness and the retained observation model. It does not guarantee resistance to hidden shared causes.

## Discussion

The progression suggests a research distinction: an observation may be internally consistent yet not independently informative; a feasible explanation may be mathematically valid yet based on a false premise; a robust conclusion may survive declared evidence removal while excluding the actual state. The negative controls are as informative as favorable conditions. No single result justifies a general ranking of all body-model adaptation policies.

The study settings are deliberately restricted: one conditional joint response, constructed deterministic observations, finite coupling choices, known artificial bounds, fixed costs and supplied references. The same known measurement mechanism can be present in more than one information condition. The benchmark does not establish stochastic independence, physical metrology, superiority over stronger adaptive methods, or safety.

The next research phase may investigate uncertainty in dependency graphs and qualified physical evidence. It is not a prerequisite for a truthful informational account of this corpus. Independent review, a separately accepted full implementation of SYN-01 and physical feasibility remain open. No result from those future activities is claimed here.

## Reproducibility and evidence availability

The [corpus freeze](../BS-CLOSE-01A-corpus-freeze.md) identifies exact study source commits and CI runs. A read-only arithmetic audit of the recovered cumulative archive reconciles five semantic commitments, 21,386 original identities and 29,048 scored policy slots. The original source and recorded summaries are versioned; the cumulative raw ZIP was recovered and checked, with external durable custody not independently confirmed at the freeze. This is software and numerical traceability, not an independent scientific replication or peer review. See the [manifest](../BS-CLOSE-01A-corpus-manifest.json) and [methodology](methodology.md).

The programme reuses existing OpenRGD responsibilities and has no physical operation or calibration authority. For the scope of source ownership, see [About](about.md) and the [evidence-contract crosswalk](../../../researches/BS-RQ-001/BS-01C-evidence-contracts.md).

## References and supporting records

- Jauberthie, Verdière & Travé-Massuyès (2013), Annual Reviews in Control 37, 129–136. [DOI](https://doi.org/10.1016/j.arcontrol.2013.04.002).
- Scott, Findeisen, Braatz & Raimondo (2014), Automatica 50, 1580–1589. [DOI](https://doi.org/10.1016/j.automatica.2014.03.016).
- Littlewood, Popov & Strigini (1999), Reliability Engineering & System Safety 66, 93–95. [DOI](https://doi.org/10.1016/S0951-8320(99)00014-9).
- BodySchema.org: [charter](../../../researches/BS-RQ-001/BS-01A-research-charter.md), [candidate SYN-01 protocol](../../../researches/BS-RQ-001/BS-01D.1-synthetic-study-freeze.md), [editorial evidence map](../BS-CLOSE-01A-editorial-evidence-map.md).

Status: internally prepared research synthesis of executed synthetic exploratory work. No independent review, preregistration, formal scientific publication or physical validation.
