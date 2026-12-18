# BodySchema.org — Research scope and first public edition

Date: 2026-12-18. **Proposed programme boundary and release-planning baseline v1.0.** This document scopes the first public informational edition. It does not amend the original research question, approve a scientific hypothesis, confer peer review, or authorize publication, hosting, database changes or physical operation. The owner can revise this plan through a dated decision.

## Mission and editorial identity

Investigate how robotic agents acquire, maintain, verify and revise knowledge of their own bodies through qualified sensory evidence. BodySchema.org is a research and knowledge portal within the Italia Robotica / OpenRGD ecosystem, not a second robotics runtime or scientific publishing system. The first public edition explains what a body schema is, maps established work, and presents the programme's methods, exploratory observations, limitations and open questions.

Five editorial pillars:
1. Body representation — declared morphology, topology, geometry, coordinates and configuration.
2. Body perception — proprioception, exteroceptive observations relevant to the body, source meaning and uncertainty.
3. Body knowledge — declared, observed, calibrated, estimated and predicted representations; validity and revision applicability.
4. Body adaptation — conditional prediction, learning and revision after embodiment change; retention, invalidation and counterevidence.
5. Body knowledge validation — evidence quality, common-mode error, competing explanations, conditional identifiability, abstention and bounded information seeking specifically about body knowledge.

These are editorial themes, not a claim that the initial study solves all five, and not a new ontology or normative owner schema.

## Bound the first research question

[BS-RQ-001](researches/BS-RQ-001/BS-01A-research-charter.md) is unchanged: Can a robot improve its body-state predictions after an embodiment change using independently validated, revision-bound sensory evidence?

The original estimand and [candidate SYN-01 protocol](researches/BS-RQ-001/BS-01D.1-synthetic-study-freeze.md) remain frozen and unexecuted. EXP-01–05 address narrower exploratory mechanisms, not a definitive answer to BS-RQ-001. Their one-joint signed displacement setting, deterministic invented measurements, conditional known/declared models, finite coupling choices, conditional replay and synthetic evidence acquisition do not establish unsupervised morphology discovery, general body learning or physical adaptation.

### Corpus v1: research cutoff

| Study | Blocks | Original synthetic rows | Scheduled FINAL opportunities | Topic |
| --- | ---: | ---: | ---: | --- |
| [EXP-01](researches/BS-RQ-001/BS-RQ-001-EXP-01-results.md) | 20 | 680 | 160 | Qualification and limits of agreement |
| [EXP-02](researches/BS-RQ-001/BS-RQ-001-EXP-02-results.md) | 227 | 7718 | 1816 | Shared bias and witness dependence |
| [EXP-03](researches/BS-RQ-001/BS-RQ-001-EXP-03-results.md) | 116 | 3944 | 928 | Conditional identifiability and selective correction |
| [EXP-04](researches/BS-RQ-001/BS-RQ-001-EXP-04-results.md) | 128 | 4352 | 1024 | Assumption qualification and information selection |
| [EXP-05](researches/BS-RQ-001/BS-RQ-001-EXP-05-results.md) | 138 | 4692 | 1104 | Declared root-deletion robustness and hidden dependency failures |
| Total | 629 | 21386 | 5032 | Five distinct designs, descriptive inventory only |

Totals are an inventory, not a pooled sample, common effect, statistical power, or count of independent physical measurements. FINAL opportunities include abstention and missing reference. Exclude derived copies, repeated tests, qualification requests and prior smoke fixtures from original-row totals. Different policies and denominators prevent casual comparison of aggregate percentages across studies.

**Stop rule:** no new exploratory experiment is required before the first portal release. EXP-06 (dependency graph uncertainty and bounded trust) is deferred to the post-launch backlog; no new model, robot, sensor, benchmark, CMS or platform is needed for the initial informational corpus. Only material corrections, source verification, reproducibility/custody recovery and claim reconciliation may enter the pre-launch research path. If an issue requires an entirely new experiment, withdraw or limit that claim in v1 instead of quietly expanding the scope. New experiments require a separate question, deliverable and decision to reopen research.

## What we can responsibly report

- Published prior art on robotic body representations, self-modeling, estimation, calibration and adaptation, with verified primary-source references and a non-exhaustive review label.
- Original computational exploratory outcomes within each exact artificial design, including failure, abstention, missingness and conditional assumptions. In EXP-05 P3 vs P2 covers 90 vs 72 out of 108 valid-model factorial blocks at 324 vs 360 credits; P0/P1 outperform P3 on that subset at the stated cost. P3 has nine false robust acceptances in the constructed challenge/alias set; hidden dependence remains unresolved. Do not select only favorable strata.
- Theoretical illustrations conditional on explicit premises, not novel theorems or certified real-world independence. Separate software conformance from scientific evidence.
- Open questions and future physical feasibility, clearly labeled as proposed or unmeasured.

Not established: scientific priority, a generally superior body-schema model, real robot adaptation, statistically calibrated uncertainty, safety, consciousness/self-awareness, independently validated physical references, or a peer-reviewed result. Do not rebrand epistemic mechanisms as consciousness. Independent review remains deferred; not waived, fabricated, or substituted by CI/editorial approval. SYN-01 and physical studies remain gated separately.

## Ownership and exclusions

| Boundary | Primary owner / treatment |
| --- | --- |
| Morphology declarations, robot semantics, runtime effect authority | OpenRGD Core and EVOL; link rather than create a competing description or runtime |
| Proprioceptive estimation, model comparison and native policy | PROPRIO; research wrappers only, no second estimator |
| Calibration, uncertainty and native observations | CAL, Reality Ingress and PERIPH; do not infer calibration from synthetic residuals or duplicate evidence admission |
| Temporal applicability and durable history | EVOL, Chronograf, Physics/History; no parallel chronology or ledger |
| Actual robotics platform and physical trial report | Italia Robotica and responsible component/safety owners; separate admitted evidence required |
| Predictive action selection, generic active sensing or next-best-view | WAM Research / appropriate owner; BodySchema studies body-specific selection of already supplied synthetic evidence only, not camera/motor planning |
| General metacognition, cognitive architecture, human shared autonomy | OpenRGD cognition/interaction research; may be related, not this portal's general remit |
| Scene fidelity, digital twins, simulation-to-real transfer | SimToReal / existing owners; link only |
| Safety certification, legal/regulatory guidance, clinical/human neuroscience | Excluded from v1; refer to competent authorities or scholarly sources as relevant |

See [historical owner boundary](researches/BS-RQ-001/BS-01C-evidence-contracts.md). No positive physical gate is opened here. Use public owner references and existing canonical identity conventions; do not create a second catalog, entity register, CMS or publication authority.

## Public evidence maturity

A portal page must distinguish: established literature (with source and publication type); explanatory synthesis; proposed method/protocol; executed synthetic exploratory result; independently reviewed result (only with actual scoped return); qualified physical result (only after owner and experiment admission). Store review type, evidence class, source revision/date, limitations and release status separately. Editorial approval is not independent scientific review; software PASS is not experimental success; public informational visibility is not journal publication or operational authority.

## First edition delivery boundary

English-first, public read-only informational edition. The proposed release plan is [here](docs/portal/BS-PUBLIC-01-PORTAL-PLAN.md), and the ordered critical path is in [ROADMAP.md](ROADMAP.md). No user accounts, robot control, new interactive runtime, separate editor/admin or monetization features for v1. Public downloads and code reuse only after rights/license decisions; upstream licenses untouched. Use existing scientific CMS governance, with a possible separately approved read-only informational projection of reviewed immutable source material if CMS admission is not ready. No automatic fallback or permission bypass.

Initial portal readiness depends on editorial accuracy, public-source rights, owner-approved projection, technical/hosting acceptance and explicit release approval, not on completion of SYN-01, external peer review or physical research. If owner policy requires a stronger review for a particular claim or content class, withhold that material or obtain the review; never relabel it to bypass the gate.
