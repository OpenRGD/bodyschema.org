# BS-01C — Evidence contract reconciliation and owner dependencies

Date: 2026-12-17 · Status: documentary source review complete for the bounded scope; positive physical evidence admission HOLD. This document is a research crosswalk, not a normative interface or an owner register.

## Source baseline

The legacy [dynamic_body_schema_v1 configuration](https://github.com/OpenRGD/openrgd/blob/afe1a831b950a4e6560f0285a0103fc4eaa343b7/spec/03_agency/proprioception_model.jsonc) declares spatial envelope, posture, collision and sensory discrepancy policies. It is not proof of an adaptive estimator. Static modality precedence and numeric example thresholds require independent qualification before operational interpretation.

[PROPRIO owner closure](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/docs/PROP-01D5-2A1-OWNER-CLOSURE.md) supersedes the earlier response snapshot. Integrated PROPRIO #18 contains negative synthetic conformance only. Historical exact-head [CI](https://github.com/OpenRGD/rgd-proprioception/actions/runs/47661743790) completed successfully; 428 distinct methods and 1712 executions are reported in the owner receipt. These are software checks, not independent experiences or physical evidence. No new tests executed for BS-01C.

Existing test dependencies remain CAL `466a3e1fb24648a6d75d91435a0e439883af0ce0` and RI `5372f758df79c93fc887f3858d878635447f4a4d`; newer reviewed candidate sources are not automatically adopted.

## Dependency map

| ID | Owner and reference | Current review / remaining requirement |
| --- | --- | --- |
| O01 | [CAL formal response](https://github.com/OpenRGD/rgd-calibration/blob/863b840b9988523840ce7ac76beefdc3d4306dc2/docs/handoffs/PROP-01D5-O01-CAL-RETURN.md) | Scoped synthetic research accepted; qualified common quantity, context, independent reference and uncertainty still required. E.3B.2B/E.3C. |
| O02 | [RI formal response](https://github.com/OpenRGD/rgd-reality-ingress/blob/a4f2a5a83af6d9a63731b0de3db34ef80f93ac2e/docs/RI-PROP-CAL-01-NATIVE-EVIDENCE-BOUNDARY.md) | Scoped negative conformance accepted; A04B native original/normalized association and authorized supplied view still required. Current A04 profile is not a native joint/encoder admission. |
| O03 | [PERIPH hardware roadmap](https://github.com/OpenRGD/rgd-periph/issues/2#issuecomment-7456978290) | Identify source-owner native producer, exact firmware/device/slot/session, sole reader and access lifecycle. Transport success is not metrology. |
| O04 | [Core-B candidate status](https://github.com/OpenRGD/openrgd/blob/55a034ceb1cdaab8bed6848fcdde85c9436bc9e0/contracts/kernel/v0.1.0/STATUS.json) | Actual applied input, outcome and recovery, independently qualified association and safety allocation. Required for action-conditioned research; not a demand to actuate for a passive review. |
| O05 | [EVOL E.3](https://github.com/OpenRGD/openrgd/pull/53), [E.4](https://github.com/OpenRGD/openrgd/pull/63), [E.5](https://github.com/OpenRGD/openrgd/pull/64) | Open draft candidates for bitemporal assessment, morphology comparison and detached consumer display. Exact subject/AsBuilt/body revision/frame and applicability required. |
| O06 | [Chronograf RFC 0.3](https://github.com/RobotChronograf/chronograf-spec/pull/1) | Candidate time semantics; actual owner-pair capture/receipt/availability/import/commit relations and uncertainty required. No restamping. |
| O07 | [Core-D history handoff](https://github.com/OpenRGD/openrgd/blob/7b15fda5c825f9359ce0045377ec38364de19efb/contracts/temporal-memory/v0.1.0/COG_HISTORY_HANDOFF.md) | Authenticated custody, trusted reservation/decision history, canonical writer and receipt needed before durable verified knowledge claims. No competing ledger. |

Two formal scoped owner responses (O01/O02); five outstanding direct dispositions in inspected threads. All positive physical gates remain held. O08–O11 (Memory, Cognition, Console and Module Manager) are downstream dependencies for authorized consumption and deployment, not reasons to duplicate software or delay offline methodology.

## Scientific implications

The [actual PROPRIO validation implementation](https://github.com/OpenRGD/rgd-proprioception/blob/348f86fd97fa19fd911e0ca4a6bc82079416e16a/src/rgd_proprioception/knowledge_validation.py) checks declared partition separation and a local protocol commitment. It explicitly does not certify external preregistration, untouched validation data, actual group membership, chronology, statistical significance or causal attribution. Different hashes do not imply physically independent measurements.

An encoder can reproduce a systematic bias in both training and test data. Evaluate physical state against a qualified reference separate from the adaptation data and assess shared uncertainty. For a difference Y−X, variance is Var(Y)+Var(X)−2Cov(X,Y); independence cannot be inferred merely from distinct files. Standard uncertainty is not automatically a residual error bound.

## Candidate sequence and evidence dossier

1. Identify a native source (O03); prepare RI A04B (O02), body revision scope (O05), temporal qualification (O06) and metrological criteria (O01) in existing workstreams.
2. Qualify one passive supplied observation through PROP-0.1D.5.2B, preserving denied, unavailable, stale, incompatible and uncertain cases. This is not an adaptation outcome.
3. Prepare independent comparative validation. Action-conditioned experiments need O04; preregistration, sampling, missingness, safety and physical admission are separate gates.
4. Preserve trusted custody and independently reviewed decisions before durable verified knowledge consolidation (O07). An offline dossier is non-authoritative.

The proposed dossier contains exact source and revision references, native and normalized observations, scoped access, quantity/frame, independent reference, uncertainty, qualified time, exclusions and independent review. Do not introduce a new schema or duplicate an owner verifier.

The [SO-101 evidence protocol](https://github.com/OpenRGD/openrgd.org/blob/6d8ad97207d182f36dda8f9a6d361c3ce07adbcc/docs/editorial/SO101_EVIDENCE_PROTOCOL.md) describes operator-reported observations without public raw evidence/hash or independent audit. SO-101 remains a candidate for future qualification only. No private adapter or host audit was performed.

## Next milestone

BS-01D — Comparative Prior Art & Research Methodology. Literature and offline methodology may proceed without physical operation, production deployment or CMS activation.
