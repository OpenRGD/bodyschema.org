# BS-02A.1 — Independent protocol review & full-study implementation readiness

Date: 2026-12-18. **Internal review and implementation preparation; independent disposition HOLD.** Parent main 97b2355e7baf19bfc535a08ad60e1c469697445e. No actual SYN-01 row generation, model fitting or full-grid evaluation. No reviewer nominated or contacted. [Existing independent review packet](BS-02A.0.1-independent-review-packet.md) remains the review basis; this document is a proposed clarification supplement, not an amended accepted protocol.

## Internal review: new findings requiring a disposition before freeze

| ID | Finding | Proposed clarification, not accepted amendment |
| --- | --- | --- |
| IR03-A | Original text says integer mrad; S3 scale (1 ± 1/4) times an even integer endpoint can yield a half mrad. | Represent all numeric values as exact rationals in mrad; convert losslessly to bounded native decimal radians. No rounding, tolerance adjustment or changed severity. |
| IR03-B | S6 public fixture identities disclose scenario/block; identical visible numerical sequences are required including FIT. | Retain IDs solely for provenance; no model/policy branching on IDs. Use b mod 16 for noise in FIT/REVIEW/COUNTER, original b for FINAL truth. Audit this on exact implementation before execution. Public deterministic design is not blind. |
| IR04-A | An oracle-dependent digest or availability flag could indirectly leak truth. | Source commitment covers canonical visible original fields only; scorer-only oracle commitments separate. Independent access and phase groups are not proven by a hash. |
| IR05-A | Primary estimand is fixed finite-grid decision loss, conditional common-row error is different. | Keep eight scheduled FINAL opportunities per block, fixed 96 primary blocks, equal weights and full missing-reference intervals. A contrast on unequal coverage cannot establish matched-coverage superiority. |
| IR06-A | Original decision prose may be ambiguous when a guardrail fails and bounds straddle the margin. | Proposed priority: integrity violation HOLD; coverage/proposal guardrail failure or upper bound <=5 NOT_SUPPORTED; otherwise straddling margin INCONCLUSIVE; if lower bound >5 but common MAE gain is inadequate NOT_SUPPORTED; else SYNTHETIC_DESIGN_SIGNAL only. Reviewer must accept or amend before full implementation. |
| IR07-A | Existing smoke validator accepts only five named tiny cases with <=6 rows per phase and integer mrad. | Do not enlarge its scope or feed study records into smoke code. Extract/reuse a shared native policy adapter in a separately reviewed increment, with exact study-specific closed packet checks and rational inputs. No context forgery or replacement estimator. |
| IR08-A | Prior observed environment has different rpds-py versions in Python 3.10/3.12 and floating action tags. | Candidate single run environment: Linux x86_64, Ubuntu 24.04, Python 3.12.16, six observed 3.12 pins. Verify wheel hashes and offline installation; pin actual Node24 action commits, capture runtime/image metadata. A runner label is not an immutable OS image. |

No thresholds, weights, scenario distribution or native authority changed. Exact historical freeze and JSON config blobs preserved. Before any claim of independent protocol acceptance, require reviewer-authored ACCEPT/CHANGE/HOLD on IR01–IR09 and this supplement, exact reviewed revision and scope, independence declaration and consent. The authors (owner and assistant) cannot fill that role. A signed return may be private with consented public summary.

## Structural schedule (identities only)

| Phase | Per block | Total |
| --- | ---: | ---: |
| FIT | 8 | 1,792 |
| REVIEW | 12 | 2,688 |
| COUNTER | 6 | 1,344 |
| FINAL | 8 | 1,792 |
| Total | 34 | 7,616 |

224 blocks; 96 primary S1/S2/S4 blocks and 768 primary FINAL opportunities. Six arms produce 10,752 planned FINAL arm-query slots (4,608 primary). C can additionally evaluate up to 1,344 COUNTER query slots in A111. These counts describe the schedule, not measurements, statistical power or executed queries. B0 is descriptive only and natively refuses out-of-context requests.

## Engineering preparation

See [study directory](study/README.md). Draft formula translation and bounded aggregation primitives are review material, not execution admission. The mechanism has no orchestration/CLI and is not invoked on actual grid coordinates. The preflight builds identifiers only, validates exact frozen blobs and cardinalities, and reports zero generated observations/fits/scored queries. Unit tests use disjoint tiny arithmetic fixtures. The existing lab remains byte-for-byte unchanged. No full-run entry point, scoring of main outcomes or hidden exploratory run.

CI candidate: observed CPython 3.12.16 with pinned six dependency versions, wheel hash candidate derived and installed offline from exact acquired wheels, actual action refs verified to specify Node24. The exact action source commits are checkout d23441a48e516b6c34aea4fa41551a30e30af803, setup-python ece7cb06caefa5fff74198d8649806c4678c61a1, upload-artifact b7c566a772e6b6bfb58ed0dc250532a479d7789f. Historical workflow unchanged. CI PASS must be checked from exact-head logs, not inferred from definitions. Scope: upstream conformance, retained original smoke digest, structural preflight, disjoint primitive tests and environment qualification only.

## Reviewer nomination and next gates

1. Owner nominates an eligible independent reviewer (robot estimation and experimental design, no prior design/implementation contribution). Use existing packet plus this supplement. Do not claim contact, consent or review until real response exists.
2. Resolve clarifications through versioned protocol amendment if necessary. Then complete shared policy adapter, packet generator, independent validation of exact formulas (including S6 equivalence), complete manifest/score/contrast aggregation and bounded error/receipt reporting on disjoint test data. Freeze actual implementation and a reviewed environment lock. Verify exact source and execution admission separately.
3. Only after independent protocol disposition, exact implementation acceptance and scoped owner authorization may a single planned deterministic study be run. Report all outcomes including null or unfavorable ones. No physical or editorial authority follows.

Status: **readiness candidate; full implementation NOT_READY; independent review HOLD; full SYN-01 execution HOLD; physical/CMS HOLD.** No new normative schemas or owner module changes.
