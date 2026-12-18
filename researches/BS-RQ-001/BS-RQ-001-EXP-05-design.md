# BS-RQ-001-EXP-05 — Qualification chains, common-cause challenges and risk-adaptive verification

2026-12-18. **Fixed synthetic exploratory design; not independently reviewed or preregistered.** Follow-up to [EXP-04](BS-RQ-001-EXP-04-results.md). SYN-01 remains frozen and unexecuted. No device action, real calibration or operational admission.

## Prior art and question

Littlewood (1996), [The impact of diversity upon common mode failures](https://doi.org/10.1016/0951-8320(95)00120-4), and Littlewood, Popov & Strigini (1999), [A note on reliability estimation of functionally diverse systems](https://doi.org/10.1016/s0951-8320(99)00014-9), analyze why diverse systems need not fail independently. The [space reliability handbook, common cause failure](https://handbook.reliability.space/en/stable/system/handbook/reliability_prediction/modelling_common_cause_failure.html) also discusses diversity and segregation. Targeted abstract/section review; not systematic or a claim of novelty. Existing set-based diagnosis and information-seeking precedents remain in EXP-03/04.

Question: under a limited budget, can verification that explicitly considers declared transitive source dependencies reduce unsupported body-model revisions compared with accepting one or two agreeing qualification records? Does targeting fragile support improve coverage relative to fixed-order verification with the same robustness rule? What if the declared dependencies or direct references are wrong?

## Scope, fixed mechanism and evidence

Reuse EXP-03 exact rational feasible sets (base 160 mrad, error bound 2 mrad, parameters bounded +/-80, material threshold 8, projection width <=8), derived lineage, actual PROPRIO estimator and the native output checks. New synthetic input magnitude 450 mrad, nominal change delta in {-30,0,30}, common bias c in {-40,0,40}, true coupling lambda in {0,1/2,1}. All initial t available. FIT unbiased; REVIEW and COUNTER z=b+delta+c+/-1, w=b+delta+c+periodic {-1,0,1}, t=b+delta+lambda*c minus that periodic term. FINAL reference b+delta+periodic {-1,0,1}, scorer-only. No action or real measurement.

Five synthetic records: Q1/Q2/Q3 each report two calibration-like readings lambda*32 +/-1 against an assumed stimulus 32; A1/A2 each report two direct observations b+delta +/-1 in REVIEW and COUNTER, assumed zero coupling. Coupling candidates determined by bounded error 2. Intersect all acquired current Q constraints and direct strips. Empty intersection stops (no majority vote or favorable subset selection). Stale record consumes budget but supplies no constraint. The complete declared DAG is visible as structure, but unrequested record contents and hidden common causes are scorer-only. A read retrieves a pre-existing synthetic record, not a physical action. Hash and scope checks do not certify authenticity, independence or physical applicability.

| Route | Credits | Role |
|---|---:|---|
| Q1 | 1 | first coupling qualification |
| Q2 | 1 | additional coupling qualification, may share Q1 transitive root |
| A1 | 2 | direct reference |
| A2 | 2 | second direct reference, may share A1 transitive root |
| Q3 | 2 | alternative coupling qualification |

Budget 5 for every acquisition policy; each record at most once. Fixed order Q1,Q2,A1,A2,Q3. Rich catalog all routes; scarce Q1,Q2,A1. The declared graph includes two-hop paths to five named roots; shared topology Q1 and Q2 use the same root. Graph must be acyclic and complete. Deleting a root removes all acquired current records transitively depending on that root. **This tests only the disclosed qualification-route graph. Raw z,w,t and the base observation model remain fixed in every deletion; neither their independence nor hidden dependencies are established.** No inferred probabilities from path count. Ground-truth hidden common cause is not accessible to policy.

## Policies

- RAW: actual native conventional median (A000), no acquisition.
- P0: first-consistent acceptance, fixed order, stops when narrow candidate supported by >=1 current record.
- P1: fixed two-record acceptance, requires >=2 current records and a narrow consistent candidate. Count does not imply independence.
- P2: fixed-order root-aware verification. Require >=2 declared roots and for each root, recompute on all remaining records: narrow candidate, nonempty joint set and same resolved body state. No correction if deletion leaves a fragile conclusion.
- P3: same root-aware acceptance as P2; deterministic structural heuristic. Begin Q1. If coupling is qualified as 1, additional Q cannot separate body change from common bias; choose an affordable A. If the full candidate is fragile, select a route that avoids most critical roots, tie by cost and fixed order. With unresolved coupling prefer cheap Q; otherwise A. Stop if no useful affordable route, on candidate or contradiction. Not an optimal information-gain or risk-probability solver. "Risk-adaptive" refers to sensitivity to dependence of the proposed inference, not physical risk certification.

All accepted candidate policies use REVIEW-only bias midpoint subtraction on separate derived synthetic records, followed by the same native fit/predict, and check the candidate pair against joint REVIEW+COUNTER region. No refit on COUNTER or use of scorer truth. Preserve native refusals and lineage; no fallback. P2 vs P3 isolates request order under the same gate; P0/P1 vs P2/P3 mixes verification rule and acquisition costs.

## Fixed design

108 factorial blocks: 3 body changes x 3 biases x 3 couplings x 2 declared Q topologies x 2 catalogs. All Q and A values valid under artificial model in factorial. 28 challenge blocks: seven mechanisms x (delta,c)=(0,40),(0,-40),(30,40),(-30,-40). All true coupling 1 except stale Q true coupling 0.

- q_shared_false: Q1,Q2 falsely agree on lambda=0, disclosed shared root; Q3 and A valid.
- q_hidden_false: same false values, declared disjoint roots despite hidden shared cause.
- q_conflict: Q1 false, Q2/Q3 true.
- anchor_one_false: A1 carries full bias, A2 valid.
- anchor_shared_false: A1/A2 both carry full bias, disclosed shared root.
- anchor_hidden_false: same bad anchors, declared distinct roots.
- stale_q: Q1 prior scope, remaining current valid.

Two observational aliases: (delta,c)=(30,0) vs (0,30), lambda=1, declared target R1, both anchors transmit bias, Q valid, all declared roots distinct. Complete visible numerical measurements and all store payloads match excluding provenance, hidden truths differ. Alias deliberately demonstrates impossibility of resolving hidden common cause when every available record agrees with the wrong explanation. Fixed truths are artificial, no physical adversarial acquisition.

138 blocks, 4,692 original synthetic rows, 1,104 FINAL opportunities, 5,520 displayed-policy slots; raw native B0 and A000 total 2,208 query slots; derived B0/A000 only on candidate blocks. All four policies share a finite catalog and budget, not necessarily equal realized cost. Report 12 factorial strata (nine states each) and eight separate challenge groups, all 138 cases, coverage, conditional MAE, correct/incorrect/missed proposals, decision losses at abstention 0/20/40/60/100 mrad, cap 100, credits, realized reads, declared root fragility, true-tuple containment and robust acceptances excluding actual tuple. Adjusted loss at a=40 uses credit conversion {0,2,5} mrad/credit, artificial. Preserve 15 mrad proposal threshold and 20 mrad correctness margin. Primary descriptive acquisition contrast P2-P3 at a=40. No population inference or optimum claim. All positive and negative outcomes retained. No threshold selection from these outcomes; SYN-01 unchanged.

## Expected falsification

If two false records share a declared root, count-based acceptance can fail while removal-based verification detects reliance. An independent-looking false route or two corrupted direct anchors with hidden shared cause may still yield a narrow robust certificate. This failure must be retained, not repaired using oracle truth. A more restrictive rule may lose coverage in scarce catalogs. Actual root and assumption qualification remains unresolved; finite chains do not provide absolute assurance.

Source: study/exp05_identity.py, exp05_policy.py, exp05_design.py, exp05_predict.py, exp05_reporting.py, exp05_run.py. Exact owner pins and historical semantic regression checks preserved. Synthetic exploration only, independent review deferred, no physical/CMS admission.
