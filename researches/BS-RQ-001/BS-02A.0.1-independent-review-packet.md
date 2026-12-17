# BS-RQ-001-SYN-01 — Independent review packet

BS-02A.0.1 · 2026-12-17 · **Ready for nomination; not reviewed or accepted.** No external reviewer has been appointed or contacted. All documents are public, and the proposed deterministic grid is reconstructible by authors and reviewers. This packet does not request physical operation, live data access, a publication endorsement or trusted preregistration.

## 1. Review request

Research question: Can a robot improve its body-state predictions after an embodiment change using independently validated, revision-bound sensory evidence?

The first offline study is deliberately narrower: compare a fixed synthetic directional endpoint median under different optional evidence-screening policies, holding the candidate information pool and native guards constant. Assess error, abstention, missing-reference bounds, false revision recommendations and failure cases. No prior-art priority or effectiveness claim. The study is a bounded proof-of-concept, not a model of robot mechanics or a sample of physical robot behavior.

The reviewer should have relevant competence in robot estimation, experimental design and measurement/uncertainty; be independent of protocol design and policy implementation; declare contributions, affiliations, funding and relevant conflicts; and be able to request changes or HOLD. Separate technical, statistical and metrological reviewers may contribute in their own competence scopes. The programme owner and assistant are contributors, not independent reviewers. Do not equate another assistant session, code review, a green CI run or a GitHub approval with independent scientific assessment. Obtain consent before making the reviewer's identity/report public. No reviewer identity or sign-off is invented.

## 2. Fixed material for review

Use the following immutable source links rather than a moving main reference.

| Material | Exact source |
| --- | --- |
| Charter / prior art | [Charter](https://github.com/OpenRGD/bodyschema.org/blob/a445af32837e092914dc572ff06581738c6cd2ee/researches/BS-RQ-001/BS-01A-research-charter.md), [comparative prior art](https://github.com/OpenRGD/bodyschema.org/blob/a445af32837e092914dc572ff06581738c6cd2ee/researches/BS-RQ-001/BS-01D-comparative-prior-art.md) |
| Scientific question and original methodology | [BS-01D](https://github.com/OpenRGD/bodyschema.org/blob/a445af32837e092914dc572ff06581738c6cd2ee/researches/BS-RQ-001/BS-01D-research-methodology.md), blob `8c9466c7ba90ea698691a6e6253e6dbc969e8c9e` |
| Internal critical review | [BS-01D.1](https://github.com/OpenRGD/bodyschema.org/blob/a445af32837e092914dc572ff06581738c6cd2ee/researches/BS-RQ-001/BS-01D.1-protocol-review.md), blob `6bae904947195cf63f0170f3ce89e014ebf519b3` |
| Candidate design freeze | [Synthetic freeze](https://github.com/OpenRGD/bodyschema.org/blob/a445af32837e092914dc572ff06581738c6cd2ee/researches/BS-RQ-001/BS-01D.1-synthetic-study-freeze.md), blob `69458fcbb3e228dceb9db54c28e6950954f109a7`; [config](https://github.com/OpenRGD/bodyschema.org/blob/a445af32837e092914dc572ff06581738c6cd2ee/researches/BS-RQ-001/BS-01D.1-synthetic-config.json), blob `34466c229ef51b6d26de7742d9aca2f3aea62861` |
| Existing owner limits | [BS-01C](https://github.com/OpenRGD/bodyschema.org/blob/a445af32837e092914dc572ff06581738c6cd2ee/researches/BS-RQ-001/BS-01C-evidence-contracts.md); [PROPRIO owner closure](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/docs/PROP-01D5-2A1-OWNER-CLOSURE.md) |
| Smoke-only implementation | [Lab at tested head](https://github.com/OpenRGD/bodyschema.org/tree/a445af32837e092914dc572ff06581738c6cd2ee/researches/BS-RQ-001/lab); [CI workflow](https://github.com/OpenRGD/bodyschema.org/blob/a445af32837e092914dc572ff06581738c6cd2ee/.github/workflows/bs-02a0-smoke.yml) |
| Software conformance | [Source integration](BS-02A.0.1-source-integration.md); [log-derived receipt](BS-02A.0.1-smoke-receipt-summary.json); [CI](https://github.com/OpenRGD/bodyschema.org/actions/runs/50174972599) |

The smoke source review can verify engineering properties but cannot attest a full generator or full-grid result. No full-grid executable is provided. If the design and configuration differ, STOP for amendment, not silent choice.

## 3. Questions requiring a reviewer disposition

| ID | Review scope | Specific challenge |
| --- | --- | --- |
| IR01 | Scientific aim and prior art | Is a one-joint signed displacement enough for the narrowly stated outcome? Distinguish replay from forecast, audit prior-art limitations, avoid stronger body-schema claims. |
| IR02 | Fair comparator and information | Is B1 a defensible robust baseline with the same candidate pool, mandatory checks and budget? Are Q/R/C comparisons policy comparisons rather than extra information claimed as algorithmic gain? |
| IR03 | Generator and identifiability | Does the synthetic grid overfavor the optional witness rules? Check correlated errors, stale lineage, noisy/missing witnesses, S6 observational ambiguity (including FIT), clean and harmful controls. Request neutral/adverse alternatives before results if needed. |
| IR04 | Partitions and leakage | Audit FIT/REVIEW/COUNTER/FINAL identifiers, source grouping, predictor visible fields, scorer-only truth and source dependence. Check that no case label or public formula acts as an oracle. Public design is not independently blind. |
| IR05 | Estimand and score | Check equal fixed scenario/block weights, all scheduled opportunities, missing-reference interval arithmetic, shared identical prediction cancellation, loss cap and abstention cost, uncapped error and conditional common support. Challenge cutoff choices and distinguish comparable coverage from conditional accuracy. |
| IR06 | Decision and false updates | Check correct/incorrect/missed recommendations, unknown cause, guardrails, main contrast and Q/R factorial/C ablation. A policy that always refuses cannot be declared superior. No significance inference from deterministic grid or software tests. |
| IR07 | Owner implementation boundary | Check exact native context/refusal and flags, absence of cross-revision retyping and duplicate estimator, smoke-to-full design differences. Unexpected native error must remain ERROR/NOT_IMPLEMENTED, not favorable abstention. |
| IR08 | Reproducibility and execution gate | Request exact full implementation, manifest, pinned environment, bounded preflight and receipt plan before full run. Inspect source and hashes; no run admission merely from protocol review. |
| IR09 | Conflict, independence and claims | Confirm reviewer role/scope and any conflicts; decide what report may be published. No physical, metrological or CMS approval from this review. |

Reviewers may reproduce the existing fixed smoke cases using the [lab instructions](lab/README.md) and exact owner pins. Do not run or implement the full grid merely to decide thresholds; amendments after exposure to full outcomes would require an explicitly distinct version and exploratory treatment.

## 4. Response template (not an actual response)

- Reviewer identity/affiliation (public only with permission):
- Competence and scope:
- Contribution to original design or implementation; other relevant conflicts:
- Exact protocol commit/blob and exact implementation reviewed:
- Date:
- Disposition per IR01–IR09: ACCEPT / CHANGE / HOLD / OUT_OF_SCOPE, with reasons and requested amendments:
- Remaining limitations and missing information:
- Permitted scope of subsequent work (e.g. revise protocol; prepare full implementation for review; no execution authorization):
- Overall protocol disposition: ACCEPT / CHANGE / HOLD:
- Consent for publication of report/name:
- Reviewer-authored dated return or independently verifiable receipt reference:

No default answers. An incomplete, conflicted or absent return is not an ACCEPT. Technical/owner gates are assessed separately by the relevant owners. Preserve amendments and dissent; do not overwrite the original design or rewrite previous findings.

## 5. Subsequent gates

1. Programme owner nominates eligible reviewer(s); obtain consent and an exact-version independent protocol disposition. Amend design as needed, with version history.
2. Build full synthetic harness and freeze implementation/environment on approved design; do not expose main study outcomes during design acceptance. Preserve smoke code and source boundary; use a separate review increment. Include exact generator, case/arm manifest, aggregation, failure, missingness and semantic receipts, full-mode admission control, hashes and dependency lock.
3. Reconcile reviewer findings against exact successor code and confirm pre-execution implementation review, owner go decision and bounded one-run plan. Any unapproved change or unresolved gate yields HOLD.
4. Only then consider the separately authorized SYN-01 deterministic run, report all outcomes including negative results. Label it synthetic, unblinded public design, not generalizable physical validation or externally registered confirmatory experiment.

No review has been performed by an independent person. Readiness is an administrative/documentary milestone only.
