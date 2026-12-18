# BS-RQ-001-EXP-01 — Witness error dependence: exploratory results

Date: 2026-12-18. **Executed synthetic exploratory research; not independently reviewed or preregistered.** [Design](BS-02A.2-implementation-and-exploratory-probe.md) fixed in [exact tested commit 00d48a9d5d082591f8bda57d4d1c7ac975fcb7fd](https://github.com/OpenRGD/bodyschema.org/commit/00d48a9d5d082591f8bda57d4d1c7ac975fcb7fd) before the run. [Log-derived result record](BS-RQ-001-EXP-01-results.json). No SYN-01 outcomes, no robot data, no scientific or operational acceptance.

## Question

When do the optional Q/R/C witness checks help a native conditional endpoint median, and when do they fail? In particular, agreement between two observations may reflect correlated measurement error rather than independently informative evidence.

## Methods and result scope

Twenty deterministic blocks, four per condition; 680 generated fixture records, 160 scheduled FINAL opportunities, six arms (960 final arm-query slots). B1 is A000; B2 is A111. Distinct from the 224-block SYN-01 candidate, different fixture namespace and quantities. Actual native PROPRIO fit and prediction on exact upstream pin. Visible-only subprocess; separate synthetic reference and truth ledger. All arms, signed and absolute errors, proposal classifications, coverage, cost sensitivity and Q/R/C contrasts present in the full receipt. This report is the compact B1/B2 view read from job logs. Error means below condition on available reference and numeric predictions; no imputations. Loss cost 40 mrad, cap 100 mrad; positive B1 minus B2 favors B2 under this decision loss. No random draws, confidence intervals or claims of population effect.

## Observed results

| Condition | B1 MAE (mrad) | B2 MAE (mrad) | B1 / B2 coverage | Paired loss gain (mrad) | B1 / B2 correct proposal | B1 / B2 incorrect proposal |
| --- | ---: | ---: | --- | --- | --- | --- |
| Clean | 1.25 | 1.25 | 100% / 100% | 0 | 4/4 / 4/4 | 0/4 / 0/4 |
| Mixed independent error | 44 | 1.75 | 100% / 100% | +42.25 | 0/4 / 4/4 | 2/4 / 0/4 |
| Shared error | 45 | 45 | 100% / 100% | 0 | 0/4 / 0/4 | 2/4 / 2/4 |
| Missing witnesses and partial reference | 1 (16 of 32 assessable) | Not estimable | 100% / 0% | [-39.5, 10.5] | 4/4 / 0/4 | 0/4 / 0/4 |
| Unchanged body, shared error | 45 | 45 | 100% / 100% | 0 | 0/4 / 0/4 | 4/4 / 4/4 |

The two other proposals in the mixed-independent B1 and shared-error changed arms are missed changes, not additional incorrect proposals. Missing-witness B2 misses four changes; no numerical error is assigned to its abstentions. In the unchanged control, all proposals were unnecessary; a revision was only proposed in the research report, never applied.

### Positive observation

With mixed independent error, the Q/R/C treatment retained 16/48 development rows and still predicted all 32 scheduled outputs. MAE decreased by 42.25 mrad (96.02% relative to 44 mrad), all four body-change proposals classified correct by synthetic truth. This is expected under this explicitly favorable construction (independent witness discriminates the introduced bias); it is not an independent demonstration of efficacy.

### Negative and inconclusive observations

- Shared bias in z and w passes both the qualification and counterevidence checks. B2 retains 48/48 development rows and compares all 24 COUNTER rows, yet makes the same predictions as B1, with 45 mrad MAE. In the unchanged control it issues four false update proposals out of four blocks. Agreement alone is not independence. This constructed counterexample shows why an external metrological reference and a dependency model matter.
- With all witnesses absent, B2 accepts 0/48 development rows and withholds all 32 scheduled predictions. B1 predicts all 32, but only 16 references are available. B1's loss interval [0.5,50.5] versus B2's 40 gives [-39.5,10.5] gain. Neither an unqualified numerical win nor an empirical error of zero for B2 can be claimed. Cost sensitivity at 0/20/40/60/100 mrad is respectively [0.5,50.5], [-19.5,30.5], [-39.5,10.5], [-59.5,-9.5], [-99.5,-49.5]; retain the full range, do not choose a favorable cost after viewing outcomes.
- Clean case: no predictive improvement, extra screening cost and counter comparisons. The value of qualification depends on information quality, not merely adding tests.

## Interpretation and follow-on question

This probe supports the narrower *design insight*: extra agreement checks may suppress independent contamination but cannot identify a common-mode bias when all available witnesses share it. This is a result of a small authored mathematical mechanism, not a discovery of a new scientific principle. Distinguish (1) source integrity and revision applicability, (2) quantitative consistency, (3) independence/common-cause structure, and (4) independent reference qualification. A next exploratory study (EXP-02) should vary witness dependence, shared error strength and availability; include an independently generated third reference, correlated references, nuisance shifts and a policy retaining competing explanations. Examine the identifiability/coverage frontier and resource cost without tuning the preserved SYN-01 design or constructing a new CAL engine. Later literature comparison should assess fault isolation, correlated sensor fusion and metrological common uncertainty. Do not equate public exploratory outcomes with independent acceptance.

## Reproducibility and source integration

Exact head [00d48a9](https://github.com/OpenRGD/bodyschema.org/commit/00d48a9d5d082591f8bda57d4d1c7ac975fcb7fd) ran [readiness CI 50255668732](https://github.com/OpenRGD/bodyschema.org/actions/runs/50255668732) and [smoke regression 50255668879](https://github.com/OpenRGD/bodyschema.org/actions/runs/50255668879) SUCCESS, 3/3 jobs. 481 distinct test methods (428 owner, 20 smoke, 10 readiness, 14 qualification, 9 probe), 2,745 method executions across both current-head workflows. The probe unit tests and standalone receipt repeat the same authored blocks; do not sum repetitions as experiments. All smoke/interface semantic commitments retained; committed wheel lock matched. Probe semantic SHA256 `faa7f07d74ac936958de89b5c0f2afeff1c1af8bb0d6513896c41c3dab0055d8`.

[PR #2](https://github.com/OpenRGD/bodyschema.org/pull/2) merged source at [f024717](https://github.com/OpenRGD/bodyschema.org/commit/f024717a558c73898a98279bc1970d4f42b792aa), exact tree parity with tested head, both original histories retained; no post-merge CI claimed. Reviewer nomination deferred, no acceptance fabricated. No upstream module changes or physical/CMS activity. SYN-01 candidate assembly/report wiring exists but study-domain predictor, end-to-end admission and full study acceptance are still HOLD.

[Full receipt artifact](https://github.com/OpenRGD/bodyschema.org/actions/runs/50255668732/artifacts/17208206767) includes full block records, all six arms, metrics and contrasts; provider retention until 25 December 2026 UTC. Log-derived summary retained here, not raw ZIP bytes; artifact hash recorded from provider metadata, not independently rehashed. Reproduce in a separate clean checkout of the exact tested source and locked environment. No hidden full-grid run.
