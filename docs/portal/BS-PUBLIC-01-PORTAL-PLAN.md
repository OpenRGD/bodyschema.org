# BS-PUBLIC-01 — Initial public portal plan

2026-12-18 · **Proposed release plan, not an authorized launch.** See [research scope](../../RESEARCH-SCOPE.md) and [roadmap](../../ROADMAP.md). Initial product: a scholarly, accessible, English-first read-only research and reference portal at bodyschema.org. Do not treat this plan as approval of a visual design, domain record, CMS membership, content release or hosting cost.

## Reader journeys and information architecture

Five main navigation destinations: Home, Knowledge, Research, Methodology, About. Prefer quiet scientific typography, useful diagrams with units/assumptions, accessible tables, persistent source links and explicit status labels; a distinct design language rather than a generic SaaS dashboard. Confirm visual direction during BS-PUBLIC-01A, then build only one frontend.

| Candidate route | Purpose and first-edition scope |
| --- | --- |
| / | Define the field; programme mission, research maturity, key findings and limitations; link to knowledge and research |
| /knowledge/ | Five-pillar topic map and introductory reading path |
| /knowledge/what-is-a-robot-body-schema/ | BS-E01 definition and established literature; distinguish biological inspiration from robotic computation |
| /knowledge/body-and-body-knowledge/ | BS-E02 declared, observed, calibrated, estimated, predicted |
| /knowledge/embodiment-change/ | BS-E03 what can change and when old knowledge no longer applies |
| /knowledge/proprioception-and-ground-truth/ | BS-E04 measurement, independent references, correlated error and uncertainty |
| /knowledge/invalidation-and-adaptation/ | BS-E05 competing explanations, invalidation and selective adaptation |
| /research/ | Programme index, research question, corpus and open problems |
| /research/bs-rq-001/ | BS-E06 integrative exploratory synthesis, linked to all five studies; not a confirmatory manuscript |
| /research/bs-rq-001/exp-01/ through /exp-05/ | Five evidence-linked study records, methods, actual and negative results, coverage, assumptions, exact source and reproducibility |
| /methodology/ | Evidence classes, protocol status, estimator/metrics, reproduction and provenance, distinction between review types |
| /about/ | Project attribution, ownership, contributors, funding/conflicts/AI assistance, open research principles, corrections/contact and applicable rights/privacy information |

These are candidate route slugs, not assigned canonical entities or already existing routes. No empty navigation, unpublished paper placeholders, mock performance claims, account system, blog engine, lab execution endpoint or automatic generated articles. Bibliography lives alongside each page and in a consolidated reference section, not copied from abstracts. Optional glossary integrated into Knowledge; no separate ontology. Only add an actual legal/rights/contact page if required and supported by owner-approved information.

## Initial editorial commissioning

Six substantive English texts (BS-E01–E06 above), five concise evidence-backed study pages sourced from existing EXP-01–05 results, and supporting home, methodology and about copy. An article should have a stable ID, clear research/evidence status, author/contributor attribution, publication/update dates only when actually released, exact citations and source revision, assumptions, key limits and correction route. Research pages show negative outcomes alongside positive outcomes. Cite original sources for factual claims; targeted bibliographic checks are not a systematic review. Do not copy upstream figures, code or third-party text without appropriate rights. No public downloadable dataset license or CC license implied by repository visibility; confirm rights before distribution. Human owner approves attribution/AI disclosure/funding/conflicts, licensing, editorial disposition and release. A paper-like format is not peer review. No DOI, journal, indexation or author identity assertion without evidence.

The synthesis should communicate a bounded progression: agreement can be wrong; shared bias can make explanations indistinguishable; a feasible set is conditional on assumptions; information selection can improve coverage; disclosed-root robustness still fails under hidden causes. It must not pool the five studies into a single performance statistic. Present EXP-05 counterexamples and the absence of physical validation visibly.

## Delivery architecture and coordination

Preferred: existing shared scientific CMS remains the only editorial workflow and delivery authority; repository preserves research source and version history. Candidate site code `bodyschema`, canonical candidate `https://bodyschema.org/`, English first. Current coordination evidence is a design-review candidate for future inactive reservation, not registration/admission. Obtain a fresh owner return on code/host/brand collisions, one primary host, inactive semantics, membership isolation, publication/version scope and rollback using existing cms.sites and cms.site_domains. Respect ACT-first consumer and WAM Knowledge editorial sequencing; no generic access widening or duplicate registry. This plan has not queried live DB, hosting, DNS or domain attachment.

Public frontend consumes only owner-approved public read projection (versioned published content or specifically authorized immutable informational source). Drafts/private source, raw receipts, reviewer information and secrets never exposed. If shared CMS admission cannot yet support this site, a separate explicit decision may authorize a strictly bounded static informational release analogous to an approved owner projection; this is not a second CMS, admin, write route or implicit workaround. Otherwise keep protected preview only until admission. No changes to other sites. Coordinate cross-domain subject ownership and canonical graph identity with the central SEO/Knowledge Graph workstream rather than inventing local canonical entity IDs.

## Critical path and acceptance

| Milestone | Work and completion criterion |
| --- | --- |
| BS-CLOSE-01A — Research Corpus Freeze & Evidence Map | Audit exact source/results for all five studies, preserve positive/negative outcomes and all recorded denominators, durable compact summaries/commands/dependency pins and artifact expiry status. Map claims to source, maturity, caveats; reconcile material arithmetic or citation errors. Freeze corpus version and record no new experiment dependency. Recover durable raw receipt bytes where possible; otherwise disclose limits and exact reproduction instructions, do not claim archival completeness. |
| BS-04A — Scientific Editorial Foundation | Commission BS-E01–E06 and study records; targeted primary-source verification and factual/methodological/editorial review; owner approval of copy, rights, disclosure and corrections. Record which content may be released, including exploratory material not independently reviewed. No external review invented. |
| BS-PUBLIC-01A — Information Architecture & Visual Identity | Confirm navigation and route list, content templates, reader journeys, distinct visual direction, accessibility and metadata contract. Can start alongside editorial work. |
| BS-04B / BS-PUBLIC-01B — Shared CMS Admission & Protected Portal Build | Obtain owner procedure/disposition, reconcile existing site/project/domain inventory, approve inactive registration/admission if needed, implement one read-only frontend using approved projection, protected/noindex preview, no draft leakage or admin duplication. If separately approved static informational scope, document exact approved source/version and delivery boundary. Do not register/activate without authorization. |
| BS-PUBLIC-01C — Release Candidate & Anonymous Acceptance | Exact commit/build, review all approved routes and content versions, mobile/desktop and accessibility, negative draft/private/unknown routes, no broad API exposure, stable canonical URLs, scoped sitemap/robots/structured data, preview/alias isolation, privacy and rights, source links, rollback path. Capture actual anonymous response evidence; reuse previous valid tests for unchanged components rather than blanket retesting. |
| BS-PUBLIC-01D — Public Informational Release | Owner approves exact scope and cutover; verify domain/DNS/TLS and hosting before authorized change, public canonical responses and noncanonical isolation, only approved pages indexable, monitor technical acceptance and preserve rollback. Search Console submission separate and only after approval. No journal publication, peer review or scientific confirmation implied. |

The old BS-04C scientific publication-acceptance meaning remains required for formal scientific manuscript publication where applicable; the first informational portal release is a separate narrower gate (BS-PUBLIC-01D). This sequence does not grant scientific publication acceptance. No speculative release date; milestones close by evidence and authorized scope.

Parallel, **not on the launch critical path**: BS-02A.1.2 independent reviewer and full implementation freeze; BS-02A SYN-01 under its original gates; BS-02B/BS-03A qualified physical feasibility and trial; BS-03B reviewed results; BS-05 multi-embodiment replication; EXP-06 dependency graph uncertainty. Resume each only after the appropriate scoped decision. Do not let new research continually expand v1.

## Done for v1

Publicly reachable authorized canonical informational pages with six substantive texts and five study records, traceable to reviewed/approved sources, accurate maturity labels, understandable negative results, no unpublished or private material, stable route/metadata/ownership and verified rollback. Independent peer review and physical evidence may remain absent if their absence is prominent and the informational release is approved. No scientific result accepted by the act of launching the site.
