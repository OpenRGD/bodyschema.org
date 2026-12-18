# BS-02A.2 — Implementation wiring & separate exploratory probe

Date: 2026-12-18. Owner requested continuing work and deferring external reviewer recruitment. Independent review remains HOLD, not waived or replaced. No SYN-01 data generation, fitting or evaluation. No physical input or actuation.

## Scope

Build common visible/scorer packet assembly, full-cardinality native policy integration and block/report aggregation. The original SYN-01 formula translation is connected at source level to the fixed manifest and exact row identities; its build and aggregate entry points stop unconditionally at the existing scientific admission boundary. Native study-domain prediction and end-to-end full-grid execution are deliberately not admitted in this revision. Do not call this an accepted full implementation. The actual exercised code is the independent exploratory probe using the same packet/fit/score and aggregation components; the frozen SYN-01 protocol is not changed.

## BS-RQ-001-EXP-01 (exploratory, fixed before run)

The probe uses a different namespace, applied increment (325 mrad), base (110 mrad), nominal change (±35 mrad) and bias (±45 mrad); no row is taken from SYN-01. Twenty blocks, five artificial conditions, four sign combinations each (change direction ±, bias sign ±). Each block 8 FIT / 12 REVIEW / 6 COUNTER / 8 FINAL. Six existing arms, 160 scheduled final opportunities, 960 final arm-query slots per receipt. No randomized or physical data.

| Condition | Mechanism |
| --- | --- |
| clean | Changed nominal body, small deterministic noise |
| mixed_independent | 2/3 development rows with bias in z only; w unaffected |
| shared_error | Same additive bias in z and w throughout development |
| missing_witness | w and ell unavailable; half of FINAL references missing |
| unchanged_shared | Body unchanged; same additive bias in z and w |

All formulas, IDs and scoring rules in study/probe_design.py and study/block_reporting.py. No thresholds selected from outcomes. Report every condition and arm, exact finite-grid loss bounds, coverage, paired conditional MAE, incorrect/correct/missed proposals, sensitivity at the five abstention costs, Q/R/C contrasts and resource/row accounting. No inferential p-values, scientific acceptance, or claim of empirical generalization. This small artificial probe is useful to demonstrate when screening works or fails, not proof of effectiveness or novelty. In particular shared-error cases intentionally challenge the witness policy. Public deterministic design is unblinded. Avoid tuning SYN-01 based on this probe; any later protocol amendments must be versioned and explicitly justify prior exposure to exploratory results.

## Engineering boundaries

Use exact owner pins and committed Linux CPython lock. Retain the previous smoke and off-grid semantic hashes; new tests must check exact manifest completeness, domain separation, oracle exclusion, missingness and common-mode failures. Workflow runs only fixed probe and conformance, not the main study. Candidate SYN-01 report checks all 224 block IDs and scenario counts; actual full-grid acceptance, study-domain native predictor, independent review and execution remain held. No fake disposition, no permission toggles. No owner changes, deployment or CMS activation.

Software and exploratory results may be integrated as separate public research material after exact-head CI and evidence review. Report probe results with its own ID, not BS-RQ-001-SYN-01.
