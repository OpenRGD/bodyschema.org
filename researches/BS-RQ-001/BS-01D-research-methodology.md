# BS-01D — Research methodology

Date: 2026-12-17 · Version 0.1 · **Candidate protocol for independent review. Not preregistered, not executed, not a physical or operational authorization.** No new empirical observations. Companion: [comparative prior art](BS-01D-comparative-prior-art.md), [charter](BS-01A-research-charter.md), [evidence dependencies](BS-01C-evidence-contracts.md).

## 1. Research question and scope

BS-RQ-001 (unchanged): Can a robot improve its body-state predictions after an embodiment change using independently validated, revision-bound sensory evidence?

Operational refinement: on a bounded body-response domain, does an evidence qualification and revision-applicability policy improve out-of-sample predictive performance compared with an otherwise matched adaptive estimator, while preserving adequate coverage and avoiding unjustified revision recommendations?

This first study is conditional on a supplied, independently qualified body revision, not a demonstration of unsupervised morphology discovery or robot self-awareness. Distinguish a persistent installed-body change from a calibration/measurement change, transient pose/load condition, and software/controller version. All five body knowledge representations remain distinct.

**Proposed first target:** signed angular endpoint displacement of one selected joint, in radians, within a predeclared matched direction, applied-input magnitude, initial state, posture, load, controller, coordinate/frame and horizon. Let Y* = q*(t1) - q*(t0) be the actual joint-output displacement over the qualified observation interval, and Y_ref an independently assessed estimate of Y* with uncertainty. Use unwrapped values only when the owner has qualified the native coordinate and wrap semantics. The prediction is conditional on an independently known applied input and starting state, not inferred from the endpoint. If realized input is only available after the trial, label the result retrospective conditional replay, not an online forecast. Forecasting prospective unknown applied inputs is outside this increment.

A future physical scenario could be an owner-approved reversible embodiment change affecting the selected joint's mechanical response. Its exact component, feasibility, safety, reference instrument and change protocol are not selected here. A constant encoder-zero bias cancels in a simple displacement; scale drift, varying bias, timing or coordinate errors need separate treatment. A geometrical change that does not alter this joint response may yield a valid null result. SO-101 remains a candidate; no physical action, acquisition or installation is authorized.

## 2. Identifiability and counterevidence

A prediction mismatch is not a diagnosis. In a toy noiseless model z = g*d, with d the actual angular displacement and g a dimensionless sensor scale, z = 0.10 rad is compatible with (d = 0.08 rad, g = 1.25) and (d = 0.10 rad, g = 1). Sensor data alone cannot distinguish the two explanations. An independent reference and its uncertainty may distinguish them; when the intervals overlap, the conclusion remains unresolved. This is an algebraic example, not measured data, a selected physical stimulus or calibration instruction.

Candidate alternatives: real body change, sensor/calibration error, stale/mismatched revision, changed load/controller/environment, time or coordinate mismatch, noise/missing data, or mixtures. Freeze alternative explanations and the admissible evidence required to distinguish them before validation. A record can be authentic yet inappropriate for the current model. No assumed preference for vision over encoder, no inference of causal change from a revision label, and no fabricated zero for unknown.

## 3. Comparators and experimental factors

Use a paired offline comparison across the same reserved opportunity set. The proposed first estimator is the existing PROPRIO constant median signed endpoint displacement within an exact declared stratum, not a new inference engine. More expressive models and external paper implementations are later comparisons; no claim of state-of-the-art performance.

| Arm | Candidate policy | Purpose |
| --- | --- | --- |
| B0 | Frozen pre-change model; outside its admitted context abstains | Descriptive no-adaptation control, not the primary comparator |
| B1 | Conventional current-window adaptation, same robust estimator and predefined local quality checks; respects all mandatory admission controls | Main active baseline |
| B2 | Same estimator/window and candidate input pool, with additional independently evidenced qualification, explicit revision-applicability checks and predeclared counterevidence policy | Research treatment |

B1 must not be a knowingly weak or unsafe baseline: same fixed prior information, model family, update cadence, candidate record budget, query information and hyperparameter search budget. B1 also gets lawful declared revision information and shared mandatory checks. B2 may select fewer rows, refuse a recommendation or request additional evidence; log attempted and accepted records, compute/time, sensing and reference costs. If B2 receives extra information or observations, report that as a different intervention rather than attribute its advantage to the algorithm alone. Main comparison holds the supplied candidate pool fixed; secondary comparison equalizes usable development rows where feasible and shows the cost needed to reach that count. No borrowing reserved data.

Ablations, with all mandatory safety/access checks intact: within synthetic fixtures compare the 2×2 factors Q (additional evidence qualification off/on) and R (explicit evidence-backed revision applicability off/on); keep the estimator, data pool, ordinary quality checks and counterevidence decision policy constant. Then compare a predeclared counterevidence ablation with Q/R held on. Do not infer interactions from unpaired or noncomparable groups. Deliberately incompatible rows and false metadata are synthetic challenges only. In physical research, no arm disables a real authority, release, calibration or access restriction; ablations that require it are NOT_RUN. Compare lawful research policies on the same permitted data or report that the contrast is not identifiable. Never retype real inputs as SyntheticTrial, manipulate authority flags or relabel a real historical body.

Existing PROPRIO exact-stratum checks are not optional. B0 will normally abstain on a different revision. A cross-revision numerical counterfactual, if needed, must be a separately labelled offline analysis of synthetic frozen parameters, not a falsely matching PredictionQuery or a live predictor. B1 and B2 may be compared numerically in the same declared target stratum only under their permitted scope. The native challenger in D.4C/D.4D is a same-context synthetic directional revision, not evidence of hardware mutation. Confirm implementability of the proposed Q/R evaluation at BS-02A; missing seams remain HOLD rather than weakening upstream checks.

## 4. Scenario and data design

The future target population is a predeclared collection of independent change sessions of the selected embodiment and response domain; not arbitrary robots. Separate scenarios:

| Scenario | Body | Evidence issue | Intended scientific question |
| --- | --- | --- | --- |
| S0 | unchanged | clean | Unnecessary updates and baseline stability |
| S1 | changed | clean, applicable | Adaptation on valid evidence |
| S2 | changed | mixed old/new applicability | Effect of revision qualification |
| S3 | unchanged | measurement-scale/drift or time/frame confounder | False bodily-change attribution |
| S4 | changed | correlated sensor error or contradictory evidence | Distinguish hypotheses or retain uncertainty |
| S5 | either | missing/withheld/expired or invalid reference | Abstention, coverage and missingness |
| S6 | either | ambiguous change labels or nonidentifiable evidence | Do not force a cause |

Specify scenario generation and severity distribution in simulation before a confirmatory run. Treat test-label ground truth as hidden from the predictors; the generator's truth does not count as an input or as real-world ground truth. Equal weights across predeclared post-change sessions are proposed, with predeclared scenario weights/target mixture; no post-hoc reweighting to make a policy win. Unchanged-body and other negative controls are reported separately. Synthetic fault injection does not justify physical damage or operational fault injection.

Use four disjoint development/evaluation partitions at the independent-group level, matching existing PROPRIO semantics:
1. FIT: establish the initial predictive catalog.
2. REVIEW: collect target/change development observations and form a candidate explanation.
3. COUNTEREVIDENCE: reserved within development for testing competing explanations and choosing a candidate.
4. FINAL: externally reserved, held-out assessment, with references and outcomes concealed from model development until policies, models and comparison are frozen.

Any tuning/calibration of abstention or thresholds uses development groups only. Split by entire sessions, shared acquisition/reference calibration blocks and shared raw observations where dependence requires; no adjacent-frame random split, derivative leakage, repeated-episode hashing as independent evidence, or same reference data reused as an independent assessment. Within an episode the methods see the same allowed pre-outcome inputs; log predictions before release of outcomes (or explicitly call it offline replay). Separate adaptation evidence from the independent qualification evidence and final independent assessment samples. Different instruments alone do not ensure metrological independence; common systematic uncertainties must be modeled. A reviewer independent of the model designer cannot substitute for an independent measurement reference, and vice versa.

## 5. Estimand and primary endpoint

Index independent session groups by g and prescheduled eligible evaluation opportunities by i = 1,...,n_g. Eligibility is defined by the locked evaluation domain and scenario before observing a method's output; a method cannot remove a difficult opportunity from the denominator. Preserve the same opportunity set for all arms, including abstentions and missing-reference rows.

Let A_mgi = 1 if arm m returns an in-scope numeric prediction under its research policy, otherwise 0. A return not meeting mandatory admission is a protocol violation, not a valid accepted prediction; report violations separately and halt physical evaluation if applicable. Define e_mgi = |prediction_mgi - Y_ref,gi| in rad where the reference is available and qualified. The *target* is error to physical Y*, estimated with reference uncertainty, not fidelity to an encoder or another learned label.

Define bounded decision loss in rad with cap M > 0 and abstention cost a in [0,M], both proposed for independent selection before FINAL:

    L_mgi = min(e_mgi, M), if A_mgi = 1 and e is assessable
          = a,            if A_mgi = 0
          = [0,M],        if A_mgi = 1 but the independent reference is unavailable

The last line is an interval for partial identification, not an imputed loss. If a valid reference interval is available, obtain error bounds from that interval instead; account for correlated reference error. Define group and target mean:

    D_g = (1/n_g) sum_i (L_B1,gi - L_B2,gi)
    Delta = E_target[D_g]

Estimate Delta with equal session weights (or predeclared stratified weights). Positive values favor B2. When references are missing, use paired interval arithmetic and report bounds on Delta; if both losses are bounded and reference is shared, use tighter joint bounds only if justified. Do not discard these rows in the primary analysis. A capped loss can obscure severe tails, so report uncapped errors and exceedance counts on assessable predictions separately.

For a **prediction-accuracy** conclusion (not just decision utility), additionally require a preregistered common-support/common-coverage comparison on the same qualified target opportunities. Compare paired absolute errors in groups eligible under both policies and risk–coverage behavior with thresholds chosen on development groups. This secondary estimate is conditional on the jointly evaluated subset; it does not identify the full-population error. Compare comparable coverage operating points when attainable without overriding holds. If common support or coverage is insufficient, report the limitation and no predictive-accuracy superiority claim. No endpoint selection after viewing results.

Report for each arm and scenario:
- coverage = count of in-scope predictions / count of scheduled eligible opportunities; distinguish observed reference coverage, paired comparability, and method abstention;
- MAE (rad), error quantiles, signed bias, and reference uncertainty on evaluable predictions; per-group and paired summaries;
- false revision recommendation rate on independently established incompatible/unchanged cases and correct recommendation rate on independently established applicable changed cases. Distinguish a proposal from actual acceptance/activation; do not use model output as the truth label;
- unresolved-cause rate, abstention reasons, out-of-context and severe error counts, reference missingness and protocol violations;
- source records attempted/accepted, acquisition burden and computation. Abstention utility is research policy, not a safety limit or effect authorization.

**Arithmetic illustration only:** with M = 0.10 rad and a = 0.04 rad, four assessable opportunities yield B1 errors [0.02,0.06,0.08,0.04] and B2 errors [0.01,0.03,ABSTAIN,0.02]. Mean decision losses are 0.05 and 0.025 rad, difference +0.025 rad; coverage 1 and 0.75. On the common three predicted rows the mean absolute errors are 0.04 and 0.02 rad, difference +0.02 rad. If abstention cost is instead M, B2 mean loss is 0.04 rad, difference +0.01 rad. These numbers illustrate why the cost, coverage and common subset matter. They are not selected thresholds or experimental results.

## 6. Hypotheses, uncertainty and falsification

| Hypothesis | Candidate endpoint and criterion | Counterexample / failure |
| --- | --- | --- |
| H01 qualified adaptation improves prediction | B2 versus B1: positive material Delta and improvement in paired error at predeclared comparable coverage | Null/negative benefit, missing-reference bounds too wide, inadequate coverage, or gains solely due to selective exclusion |
| H02 revision applicability reduces wrong updates | R-on vs R-off in synthetic factorial: lower wrong-revision recommendation rate, preserve valid update rate/coverage within margins | No reduction, or systematic refusal of valid changes |
| H03 counterevidence improves review | With vs without the optional counterevidence policy: lower incorrect challenger recommendation rate in labelled controls; report correct and unresolved rates | Rejects informative evidence, accepts wrong causes, or always refuses |
| H04 uncertainty improves abstention | Evaluate predeclared loss/coverage and error exceedance at matched coverage; qualified interval calibration if a probabilistic model is available | Failure to improve risk, inadequate coverage or uncalibrated intervals; no claim of calibrated uncertainty from median/MAD |

The existing estimator supplies a median, not a calibrated predictive distribution. H04 is a policy-evaluation target; empirical coverage of stated uncertainty intervals requires an owner-qualified interval method. Report heterogeneity by scenario and physical conditions, not just aggregates.

Predefine minimum meaningful benefit delta_min, coverage floor C_min and maximum acceptable coverage loss versus B1, tolerable false recommendation rates and legitimate-update noninferiority margin, abstention cost a, cap M, error exceedance level, primary scenario mixture, and reference qualification uncertainty. Select these with CAL, scientific reviewer and physical scope before FINAL; no numeric physical thresholds are adopted here. The synthetic illustrative constants above do not transfer to hardware. Sensitivity analyses over a predeclared range of abstention costs and uncertainty assumptions must not replace the primary choice.

Proposed confirmatory decision: require a lower confidence bound (including missing-reference and metrology uncertainty) for Delta greater than delta_min, coverage and wrong-update guardrails satisfied, and the common-coverage predictive error criterion for an accuracy claim. If the upper bound is at or below delta_min, the proposed materially useful improvement is not supported under the scoped design; if the upper bound is below zero, evidence favors worse decision loss. If interval straddles the relevant margin, classify as inconclusive, not success or proof of equivalence. Equivalence would require a separately locked equivalence interval and test. H02–H04 secondary; adjust for multiple confirmatory tests (e.g. Holm within the declared family) or label exploratory. No automatic knowledge promotion from a favorable test.

The measurement model must distinguish observation error, calibration uncertainty, clock/association error, process variability and predictive uncertainty. For two correlated measurements, Var(Y-X) = Var(Y) + Var(X) - 2 Cov(X,Y); propagate the appropriate shared uncertainties under an independently reviewed method. Report uncertainty of the reference and sensitivity to systematic offsets; do not equate repeated trials, MAD, covariance validity or sample spacing with certified precision. Consult [JCGM guidance](https://www.bipm.org/en/committees/jc/jcgm/publications) with CAL. No assumed true independence from distinct sensor identifiers or hashes.

## 7. Sampling, analysis and preregistration preparation

Experimental unit is the independent session/replication block, not frames, commands, repeated calculations, code tests or multiple observations within a session. Use paired group-level effects; where groups share robot, fixture, reference calibration or session lineage, define the highest defensible independent unit or a hierarchical/block analysis. Randomize/counterbalance scenario order and session assignment as permitted; fix nuisance conditions and document exceptions. A single robot study cannot establish population generalization to other morphologies.

Plan sample size after a separate development pilot estimates the group-level effect variability, not by treating 428 existing software tests as data. For an approximate paired normal design against a material margin, n ≈ [(z_(1-alpha/2) + z_(1-beta)) s_D / (Delta_plan - delta_min)]² for Delta_plan > delta_min, where s_D is SD of independent group effects. This approximation assumes independent groups and suitable large-sample behavior; round up, allow for expected missingness, and verify via predeclared simulation/power analysis for the actual clustered/interval design. Set alpha, power, planned effect, sample size, random seeds, resampling method, multiplicity family and stopping rules in the independent-review protocol. No numerical n or power is claimed. Use a paired cluster bootstrap or justified randomization/hierarchical method at the independent unit, with reference-error and missingness sensitivity; if too few independent groups for credible inference report descriptive/interval results only. Keep failures, aborts, withdrawals, protocol deviations and missing outcomes in denominators where defined; do not repeat until significance.

Before final evaluation, freeze the exact code, estimator and policies, scenario definitions and weights, eligibility and independent-unit rules, target and comparisons, margin and cost choices, sample plan, prediction timing, references and uncertainty treatment, data partition commitments, analysis plan and roles. Independent custodian controls FINAL, logs access, retains immutable original records and records any unblinding. A Git commit is reproducibility metadata, not trusted preregistration or proof of untampered/blind evaluation. Use an independently verified reservation/issuance record before any claim of preregistration; if unavailable, label exploratory. Separate review of protocol, source admission, physical safety and publication. A negative result is a valid outcome.

## 8. Reuse and implementability assessment

Pinned existing PROPRIO source: commit 348f86fd97fa19fd911e0ca4a6bc82079416e16a.

| Existing component | Reuse | Limit |
| --- | --- | --- |
| [expected_response.py](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/src/rgd_proprioception/expected_response.py) | Directional median; input-only prediction; matched magnitude, baseline, context, posture and load | Synthetic only; refuses out-of-context queries, no extrapolation or calibrated interval. Two included rows is a local fit minimum, not a scientific sample-size rule. |
| [predictive_replay.py](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/src/rgd_proprioception/predictive_replay.py) | Exact declared provenance and domain, held-out replay | Requires SyntheticTrial and declared common-coordinate assumption. Matching refs are not physical proof. |
| [knowledge_validation.py](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/src/rgd_proprioception/knowledge_validation.py) | Reserved paired absolute errors, equal-group means, comparison margin and review-only recommendation | All-target completeness required for existing preference; incomplete evidence produces HOLD-like status. Does not implement the proposed bounded decision loss, reference intervals, statistical inference, factorial study or external preregistration. Do not alter native statuses to compute a favorable result. |
| [CAL formal return](https://github.com/OpenRGD/rgd-calibration/blob/863b840b9988523840ce7ac76beefdc3d4306dc2/docs/handoffs/PROP-01D5-O01-CAL-RETURN.md) and [RI formal return](https://github.com/OpenRGD/rgd-reality-ingress/blob/a4f2a5a83af6d9a63731b0de3db34ef80f93ac2e/docs/RI-PROP-CAL-01-NATIVE-EVIDENCE-BOUNDARY.md) | Qualification and admission boundaries | Positive physical evidence remains HOLD; no direct access, reader, metrology or time implementation in this repository. |

BS-02A may prepare a bounded offline evaluation adapter/report consuming actual existing synthetic outputs, with a transparent analytic aggregation of research outcomes separate from owner authority. Do not duplicate the predictive estimator, build a second qualification engine, or bypass exact-context checks. If an arm or factorial factor cannot be represented without changing owner semantics, report NOT_IMPLEMENTED and request owner review rather than simulate a PASS. Reuse existing negative conformance and test against missingness, incompatible context and abstention. Preserve all original owner result flags. No new code in BS-01D.

## 9. Review gates and next milestone

| Gate | State |
| --- | --- |
| Prior-art comparative extraction | Documentary, bounded; novelty NOT_ESTABLISHED |
| Target, contrasts, estimand, missingness and falsification | Candidate draft; independent review pending |
| Parameters, sample plan, measurement/reference method and custody | TBD; must lock before confirmatory execution |
| Offline synthetic evaluation design / owner feasibility | BS-02A planned; no execution yet |
| Positive native evidence and physical method | HOLD per BS-01C and PROP D.5.2B/G1–G6 |
| Any motion, physical change or acquisition | HOLD pending independent owner and safety approval |
| Empirical conclusion, canonical knowledge, peer review, CMS/website release | NOT_ESTABLISHED / HOLD |

Suggested next: BS-01D.1 — Independent Protocol Review & Synthetic Study Freeze. Review feasibility of comparisons, margins, coverage and analysis with a qualified independent reviewer; select purely synthetic study conditions and lock an exact test plan. BS-02A — Synthetic Adaptation & Replay Conformance follows after the relevant offline design review. Physical protocol and admission are separate gates; no delay to documentary research because of physical blockers.
