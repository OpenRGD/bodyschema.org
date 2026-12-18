# BS-RQ-001-EXP-03 — Conditional identifiability and selective adaptation: exploratory results

Date: 2026-12-18. **Executed synthetic exploratory research, not independently reviewed or preregistered.** [Fixed design](BS-RQ-001-EXP-03-design.md) committed at [06502bc](https://github.com/OpenRGD/bodyschema.org/commit/06502bc277eab4b39691c8b74b9480be1399707d) before the run. [Exact log-derived summaries](BS-RQ-001-EXP-03-results.json), all 116 case summaries [lambda 0](BS-RQ-001-EXP-03-cases-lambda-0.json), [lambda 1/2](BS-RQ-001-EXP-03-cases-lambda-half.json), [lambda 1](BS-RQ-001-EXP-03-cases-lambda-1.json), [challenge cases](BS-RQ-001-EXP-03-challenge-cases.json). No real robot data, no scientific or operational acceptance.

## Scope

116 deterministic blocks: 108 factorial, four false-coupling cases, two counter-drift cases, two observational aliases. 3,944 original synthetic records; 928 FINAL opportunities; 3,712 scheduled slots across four displayed policies. Seven raw native arms contribute 6,496 raw query slots, plus 352 derived native query slots for 22 candidate blocks (derived B0 and A000, 16 per candidate). These are not independent replicates. B1 conventional, B2 two-witness Q/R/C, B3 three-witness screen, B4 conditional feasible-set correction with actual native PROPRIO fit and prediction on derived synthetic records. Known exact baseline, finite declared lambda set, and constant response/bias within the model are artificial assumptions. See prior art and precise equations in the design. No claim of novel mathematical identification or physical calibration.

## Factorial results (108 blocks; 864 final opportunities)

| Policy | Coverage | Conditional MAE (mrad) | Mean decision loss (mrad; a=40, cap=100) | Correct | Incorrect | Missed change | No unnecessary proposal |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B1 | 1 | 581/24 | 581/24 | 24 | 48 | 24 | 12 |
| B2 | 1 | 581/24 | 581/24 | 24 | 48 | 24 | 12 |
| B3 | 5/18 | 591/40 | 4751/144 | 12 | 8 | 56 | 32 |
| B4 | 1/6 | 5/8 | 535/16 | 12 | 0 | 60 | 36 |

B4 accepts 18 blocks (144/864 predictions), withholds 90; 84 REVIEW states unresolved, 6 further cases have a resolved direction but fail the narrowness requirement. 24/108 decisive REVIEW state labels are all correct under the supplied valid model. The actual tuple (delta,c,lambda) lies in both REVIEW and joint sets in 108/108 factorial cases, by construction under valid bounds and admitted coupling. This does not validate the assumptions in a physical system or establish calibrated confidence. 84/108 have multiple compatible explanation families. B4 has no incorrect proposal here, but misses 60/72 actual changed blocks, versus 24/72 for B2. Of 36 unchanged blocks, B2 issues 24 incorrect proposals, B3 4, B4 none, with only 6/36 B4 blocks producing predictions. No update was applied.

At a=40, B2 minus B4 decision-loss gain is -443/48 mrad (about -9.23): **B4 is worse overall on the fixed factorial mixture**, despite much lower conditional error. B3 minus B4 is -4/9 mrad. B2-B4 paired common-row MAE gain is 283/12 mrad on 144 jointly evaluated opportunities, not a population-wide effect; B3-B4 common-row gain is zero on 48 opportunities. Sensitivity B2-B4 at costs 0/20/40/60/100 is 1157/48, 119/16, -443/48, -1243/48, -2843/48 mrad. All five costs retained, no post-hoc best cost or universal superiority claim.

## What correction adds under qualified assumptions

With correct known lambda=0 or 1/2 and t available (18 blocks, 144 opportunities), B4 predicts all 144, B2 all 144, B3 48 (1/3 coverage). B2 MAE 581/24 = 24.2083 mrad; B4 5/8 = 0.625 mrad, a 566/581 = 97.42% reduction at equal coverage. B4 recovers uniform common-mode corruption rather than only screening it out. B4 correct proposals 12/12 changed blocks, no unnecessary proposals on six unchanged blocks. This favorable information condition is artificial and provides more model knowledge to B4; not an algorithm-only effect or comparison against an equally informed state-of-the-art observer. When t absent, lambda=1 known, or lambda unknown over the finite declared set, B4 does not correct any factorial block.

Illustrative actual paired cases x096/x097, with the same numerical observations and true delta=36, c=36, lambda=0:
- x096 known lambda=0: delta [35,37], c [34,38] mrad, H3 only. B4 corrects the synthetic REVIEW records, native fit gives 0.625 mrad MAE vs 36.125 mrad B2, B3 abstains. Correct body-change proposal.
- x097 unknown finite coupling: delta projection [-3,37], c [34,76] mrad, H2 and H3 both feasible. B4 abstains. The projection bounds summarize a union, not the assertion that every interior pair is feasible. A wide projection can preserve a direction while not supporting quantitative correction; no independent metrological qualification of the coupling is inferred.

## Negative challenge results: conditional consistency is not truth

| Challenge | Observed B4 outcome | Limit exposed |
| --- | --- | --- |
| Wrong coupling (4 blocks, true lambda=1 declared 0) | 4/4 narrow/accepted, 4/4 wrong decisive REVIEW states; actual tuple excluded in 4/4; 36 mrad MAE, 2 erroneous proposals + 2 missed changes | An incorrect model assumption can create false certainty that survives repeated measurements and COUNTER. |
| Counter drift (2 blocks) | 2/2 REVIEW narrow, joint set empty, withheld; B2/B3 also abstain | Counterevidence detects this constructed violation of constant bias, not all model misspecifications. |
| Observational alias (2 blocks) | Numerically identical visible inputs and actual native policy signatures; H1/H2/H3 retained, B4 abstains both | A false revision is avoided, but a true change is missed. |

Wrong-coupling x109: true delta=0, c=36, lambda=1. Declared lambda=0 yields delta [35,37], c [-2,2], H1 only. All 32 FINAL predictions across the four wrong-coupling blocks are numeric for B4. This is the crucial counterexample: exact computations do not make a false dependency declaration true. x110/x111 falsely conclude no material change when true delta=-36/+36 and compensating bias cancels the observation.

Alias x114/x115: (delta,c)=(36,0) vs (0,36), true lambda=1 and unknown declared finite set; same declared target R1 and identical visible measurement sequences including FIT, apart from provenance. Identical conditional sets with delta and bias projections [-45,80] and H1/H2/H3. All seven raw native arms have equal predictive signatures apart from provenance; B4 refuses both. No claim of a novel theorem or physical indistinguishability.

## Interpretation and follow-on

Separate (i) source integrity and declared scope, (ii) feasible-set computation, (iii) validation of the observation-model assumptions, and (iv) decision under remaining uncertainty. B4 is a conditional selective policy, not a generally better predictor, a calibrated uncertainty distribution or a metrology engine. Explicitly retained negative cases show why the *assumptions themselves* require evidence. Corrected records carry distinct synthetic refs and derivation mappings; native outputs still withhold physical authority. An appropriate next exploratory direction is **EXP-04 — Assumption Qualification, Model Invalidation & Information-Seeking Body Schema**: use separately available model-qualification observations to constrain admissible coupling, challenge model misspecification and distinguish useful information acquisition from unnecessary abstention. Compare passive reference selection in simulation before any physical feasibility discussion; no device actions or new CAL/RI authority. Preserve the frozen SYN-01 design and avoid threshold tuning without explicit amendment and disclosure.

## Reproducibility

Exact-head [readiness CI 50294566322](https://github.com/OpenRGD/bodyschema.org/actions/runs/50294566322) and [smoke regression 50294566351](https://github.com/OpenRGD/bodyschema.org/actions/runs/50294566351) SUCCESS, 3/3 jobs. 500 distinct methods (428 owner, 20 smoke, 10 readiness, 14 qualification, 9 EXP-01, 9 EXP-02, 10 EXP-03); 2,764 method executions across both current-head workflows. Existing smoke, qualification, EXP-01 and EXP-02 semantic hashes unchanged; committed wheel lock matched. EXP-03 semantic SHA256 `fba1c6d50b588fd639fadbe9d617fb059fb05d2ed07d1cdf8a652ae8dad19442`. No independent replication inferred.

All 12 strata and 116 case summaries persisted from actual job logs. [Full receipt artifact](https://github.com/OpenRGD/bodyschema.org/actions/runs/50294566322/artifacts/17225532329) retains original visible packets, oracle, exact inequalities and vertices, derived lineage, native predictions and scores until 25 December UTC; ZIP not independently downloaded/rehashed. Reproduce from exact tested commit with pinned environment. [PR #4](https://github.com/OpenRGD/bodyschema.org/pull/4) merged at [9c40fec](https://github.com/OpenRGD/bodyschema.org/commit/9c40feccfbdb1f19cbb04aad8a170ccac18a4f08), verified identical source tree, no post-merge run claimed. SYN-01 generated/fitted/evaluated observations zero; independent review and full execution HOLD. No real sensor/device access, robot actions, upstream repo changes, CMS or deployment.
