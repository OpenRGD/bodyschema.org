# BS-02A.0.1 — Source integration and review readiness

Date: 2026-12-17. **Source integration PASS; reviewer packet READY FOR NOMINATION, independent scientific acceptance HOLD.** Smoke-only software. No SYN-01 study run, no physical evidence or operational authority.

## Integrated source

[PR #1](https://github.com/OpenRGD/bodyschema.org/pull/1) was merged by an ordinary ancestry-preserving merge after exact-head CI and base/head reconciliation. The user's requested source integration is not a scientific approval or a release authorization.

| Item | Exact value |
| --- | --- |
| Previous main | `aaf110b4e0dbdc884253f6a9fa55adf32a29730e` |
| Tested head | `a445af32837e092914dc572ff06581738c6cd2ee` |
| Merge | [`46fe16abcfa8d83713c2a05737f616a0de6a609e`](https://github.com/OpenRGD/bodyschema.org/commit/46fe16abcfa8d83713c2a05737f616a0de6a609e) |
| Tested and merged tree | `5ecd9f6ff0023b5df5cb3cc6e588f5ae50d731fc` |
| CI | [50174972599](https://github.com/OpenRGD/bodyschema.org/actions/runs/50174972599), SUCCESS, 2/2 jobs |
| Source comparison | Two original commits ahead of old main; 0 behind. Merged tree equal to tested head; 0 changed files from head to merge. |

Both original PR commits retained; no squash/rebase/force push. All BS-01A–D.1 historical documents and candidate protocol constants are unchanged. Existing [smoke-only laboratory](lab/README.md) is integrated. The workflow is PR-triggered and has no scientific run or deployment trigger. No post-merge test run is inferred from tree parity; the tested source is identical.

## Durable evidence record

[CI log-derived receipt summary](BS-02A.0.1-smoke-receipt-summary.json) preserves observed job environment, test counts, reported raw JSON digests, normalized semantic digest, provider artifact metadata and the five exact compact case outputs from both job logs. This is a derived public checkpoint, not a reconstruction of raw receipt bytes. Both logs were re-read and the compact case summaries and semantic digests matched.

- 428 upstream methods and 20 BodySchema methods; 448 distinct, 1,792 executions across Python 3.10/3.12 normal/-O, all passing.
- Four standalone receipts report five smoke cases, ten scheduled queries, 60 arm-query slots per receipt. No full-grid generator/run mode.
- Identical semantic SHA256 across both Python versions and optimization modes: `4684310c276731b03c312ea18272bab5f82f08ebfcf2543bd6636389eaffe175`.
- Actual artifact pairs are [Python 3.10](https://github.com/OpenRGD/bodyschema.org/actions/runs/50174972599/artifacts/17172770501) and [Python 3.12](https://github.com/OpenRGD/bodyschema.org/actions/runs/50174972599/artifacts/17172800448), temporary retention through 24 December 2026 UTC. Provider ZIP digests are recorded but ZIP bytes not independently downloaded/rehashed in this increment. Reproduce from tested commit after expiry.
- Original detailed [acceptance comment](https://github.com/OpenRGD/bodyschema.org/pull/1#issuecomment-7823494463) remains part of the provenance.

Do not confuse the 1,792 test executions with the separately planned 1,792 FINAL opportunities. Smoke cases were authored to exercise known paths and cannot establish generalizable effect size, statistical significance, superiority or a physical result. A C-withheld native prediction and a missing reference are retained as such; uncertain comparison bounds are not numerical zeros.

## Remaining engineering and scientific gates

| Gate | State / next requirement |
| --- | --- |
| Source integration | PASS, exact tree parity |
| Bounded upstream and smoke conformance | PASS on exact tested head |
| Independent-review dossier | READY FOR NOMINATION; [review packet](BS-02A.0.1-independent-review-packet.md) |
| Full-study implementation | NOT_IMPLEMENTED: generator, manifest, complete fixed-grid aggregation, planned contrasts and integrity checks not present |
| Environment freeze | HOLD: exact Python/OS, complete per-platform dependency lock with verified hashes, action revisions and toolchain must be reviewed before full run. Observed versions are not a lock. |
| CI maintenance | Open: v4 checkout/upload and v5 setup-python emitted Node20 deprecation warnings (runner used Node24); choose tested supported action revisions in separate change, do not repin owner code here. |
| Independent protocol review | HOLD: no eligible independent reviewer nominated, no return signed or accepted |
| Full implementation review and execution decision | HOLD: require exact approved protocol, implementation, dependency/data commitments and scoped go decision |
| Positive native evidence / physical experiment / CMS | HOLD, unchanged under BS-01C and PROP D.5.2B/G1–G6 |

No additional raw data, hardware, private reference or external reviewer contact. The source integration and document readiness do not confer license approval, independent acceptance, safety, publication or research novelty. A public deterministic grid is not blind or externally preregistered. Use the independent-review packet for nomination and scoped disposition; prepare the full-study design and implementation freeze only under those gates. 
