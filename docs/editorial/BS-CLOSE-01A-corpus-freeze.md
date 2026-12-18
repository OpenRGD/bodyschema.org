# BS-CLOSE-01A — Research corpus freeze and editorial evidence map

Date: 2026-12-18 · **PASS: first-edition corpus fixed for editorial drafting.** Independent scientific review, formal scientific publication, license/attribution, CMS admission and public portal release remain separate. No new experiment, estimator fit, hardware, provider or database write.

## Frozen source

Corpus ID BS-CORPUS-V1. Exact baseline [14dcbac55df68eb96d33b91662645ed3dc22b656](https://github.com/OpenRGD/bodyschema.org/commit/14dcbac55df68eb96d33b91662645ed3dc22b656), tree 5aab234fe6301c9a69be66ee08e41714d55d9043. The [manifest](BS-CLOSE-01A-corpus-manifest.json) pins 109 source/design/result/configuration/workflow files and their Git blobs, original tested study heads, original CI runs and available artifact references. The initial scope and SYN-01 protocol are preserved. Indexes and editorial working documents may evolve; changes to pinned source or substantive conclusions require a documented amendment, never a silent rewrite. EXP-06 is not a launch dependency.

| Study | Blocks | Original rows | FINAL opportunities | Reference available | Scored policy slots audited |
| --- | ---: | ---: | ---: | ---: | ---: |
| EXP-01 | 20 | 680 | 160 | 144 | 960 |
| EXP-02 | 227 | 7,718 | 1,816 | 1,816 | 12,712 |
| EXP-03 | 116 | 3,944 | 928 | 928 | 3,712 |
| EXP-04 | 128 | 4,352 | 1,024 | 1,024 | 6,144 |
| EXP-05 | 138 | 4,692 | 1,104 | 1,104 | 5,520 |
| Total | 629 | 21,386 | 5,032 | 5,016 | 29,048 |

No pooled scientific effect, independent observations, actual measurements, physical validation or statistical power inferred. The slot count covers all raw displayed arms of EXP-01/02 and displayed research policies EXP-03/04/05, not every internal native invocation or repeated CI test. All 16 missing FINAL references occur in EXP-01.

## Original receipt recovery and actual checks

Downloaded the [cumulative CI ZIP](https://github.com/OpenRGD/bodyschema.org/actions/runs/50334128063/artifacts/17245160160) from exact tested head fcaa3b6cf5bde5c75a0062911ee5c0b0432e3127. Actual ZIP bytes 6,738,006; computed SHA-256 `4e01cc6ddce5233c302f68ce70c404f81872d11af84728cbf8981ee3d4445c6f` equals provider digest; ZIP CRC passed. Twelve members recorded with independently computed byte hashes, including probe.json and exp02.json through exp05.json, smoke/interface/preflight and wheel lock. This latest cumulative run reproduces previous semantic commitments; it is not five newly independent experiments. Original per-study archives 1–4 were not separately downloaded/rehashed; they remain identified in the manifest, not represented as byte-identical copies.

[Audit script](bs-close-01a-audit.py) executed on the actual retrieved archive, output [arithmetic audit JSON](BS-CLOSE-01A-arithmetic-audit.json). Script and output byte-identical to local executed files (Git blobs in manifest). All five semantic commitments recomputed from block objects and matched recorded historical digests. Audit validates original visible commitments, 21,386 unique trial identities and phase/ledger inventories, FINAL/native query references, selected native non-authority flags, accepted/refused values, exact error arrays and MAE, prediction/reference denominators, bounded loss at 40 and recorded five-cost sensitivities in EXP-04/05, and proposal classification from original predictions and separate synthetic truth. Other sensitivity/contrast tables retained and reconciled; acquisition credits aggregated from recorded metrics. Scope does not include refitting, verifying every certificate constraint or independently recomputing every policy choice or contrast. Source integrity is not scientific or physical validity.

All five original tested workflow heads read back SUCCESS. Latest cumulative logs compared structurally (order-independent object keys) with stored receipts and summary JSON: EXP-01 five condition summaries; EXP-02 all 72 strata, marginals, clean/alias and factorial summaries; EXP-03–05 all 12 strata per study, group summaries and all 116+128+138 = 382 individual case summaries. All matched. No numerical correction required in the selected audited claims. This is not a claim that every historical prose statement, DOI or theoretical result has undergone independent review.

The owner was supplied the original cumulative ZIP via the conversation, with exact checksums. The binary archive is **not committed to Git** or placed on a public download service; receipt expiry 2026-12-25 16:16:23 UTC. Durable external archive custody is not confirmed until the owner saves/verifies a copy; before that, reproduce from the exact code if CI artifacts expire. Public data distribution and licensing require separate owner clearance. The source manifest, exact summaries, script and audit output remain versioned in Git.

## Reproduce the arithmetic audit (no experimental execution)

Use Python 3.10+ standard library, no network or upstream owner code execution:
```bash
python docs/editorial/bs-close-01a-audit.py /path/to/bodyschema-exp01-05-cumulative-receipts.zip --output /path/to/new-audit.json
```
New output must not exist. Verify the SHA-256 before opening; script is specific to the recovered original archive, not a generic trust verifier. The expected report SHA-256 is `720d514a449e60a8b724fcfd6f982ed70d4fda9ff41c11d35b21f00f7cc45eb4`.

## Reproduce previously executed exploratory sources if archive is unavailable

Use an isolated clean checkout of the exact latest tested head [fcaa3b6](https://github.com/OpenRGD/bodyschema.org/commit/fcaa3b6cf5bde5c75a0062911ee5c0b0432e3127) or the individual study heads in the manifest. Use Linux x86_64, CPython 3.12.16 and the committed six-wheel hash lock, verified against the actual environment; Ubuntu 24.04 runner family is not an immutable OS image. The exact workflow is [here](https://github.com/OpenRGD/bodyschema.org/blob/fcaa3b6cf5bde5c75a0062911ee5c0b0432e3127/.github/workflows/bs-02a1-readiness.yml). Its owner checkouts are PROPRIO 348f86fd97fa19fd911e0ca4a6bc82079416e16a, CAL 466a3e1fb24648a6d75d91435a0e439883af0ce0 and RI 5372f758df79c93fc887f3858d878635447f4a4d. Retain the unchanged owner verification, exact schema pins and direct source checks. Acquire the lock-qualified wheels and install offline under --require-hashes, as in the pinned workflow. In a separate reproduction, using that verified environment and clean pinned PROPRIO checkout:
```bash
STUDY=researches/BS-RQ-001/study
python -I -B "$STUDY/probe_run.py" --prop /path/to/pinned/prop --output /path/to/new/probe.json
python -I -B "$STUDY/exp02_run.py" --prop /path/to/pinned/prop --output /path/to/new/exp02.json
python -I -B "$STUDY/exp03_run.py" --prop /path/to/pinned/prop --output /path/to/new/exp03.json
python -I -B "$STUDY/exp04_run.py" --prop /path/to/pinned/prop --output /path/to/new/exp04.json
python -I -B "$STUDY/exp05_run.py" --prop /path/to/pinned/prop --output /path/to/new/exp05.json
```
Compare five semantic digests against manifest. Archive packaging and byte hashes can differ in a new ZIP even when semantics match; do not relabel it as the original archive. No SYN-01 execution: preflight is identity-only; original protocol remains held. No rerun occurred in BS-CLOSE-01A.

## Editorial handoff

[Editorial evidence map](BS-CLOSE-01A-editorial-evidence-map.md) and [JSON](BS-CLOSE-01A-editorial-evidence-map.json): 25 scoped claims, 11 rechecked literature records, seven withheld claim categories, six commissioning briefs. [BS-04A commissioning](BS-04A-commissioning.md): six English article briefs and five study records, with page-level caveats and evidence requirements. Drafting may begin without new experiments. Full article wording, additional bibliography and all figure/table claims require final internal editorial checks; independently reviewed science, authorship, rights, funding/conflicts/AI disclosure and release approval must not be inferred.

## Acceptance

| Gate | State |
| --- | --- |
| Corpus/source freeze v1, receipt integrity and arithmetic check | PASS |
| Historical log-derived summaries reconciled | PASS |
| Evidence map and six article briefs | READY FOR DRAFTING |
| Durable external binary archive custody | OWNER COPY NOT CONFIRMED |
| Article drafting, citation/figure/rights disposition | NEXT / PENDING |
| Independent scientific review, SYN-01, physical trial | HOLD; not launch-critical for an explicitly informational scope |
| CMS/domain/public portal release | HOLD; no provider or owner mutation |

Next: **BS-04A — Scientific Editorial Foundation**, with BS-PUBLIC-01A visual identity in parallel. No additional study in the launch critical path.
