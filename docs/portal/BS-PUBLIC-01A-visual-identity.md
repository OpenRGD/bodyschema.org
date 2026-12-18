# BS-PUBLIC-01A — Information architecture and visual identity

2026-12-18 · **Design candidate, not an approved public release.** Source edition [9c746bed](https://github.com/OpenRGD/bodyschema.org/commit/9c746bed5a945f51f6c1a025738ab38049436b62), exact [16-page editorial manifest](../editorial/BS-04A-content-manifest.json). No new scientific study or claim; no CMS, hosting, DNS or domain mutation.

## Visual concept: Anatomical Atlas

A contemporary technical atlas, not a SaaS dashboard. Warm paper, ink-green text, petrol-green information accents and terracotta for caveats and uncertainty. Georgia/system serif gives editorial titles and sustained reading a different character from generic sans-serif application UIs. System sans for navigation and tables; monospace for identifiers and units. No remote fonts, stock robot imagery, animation, decorative badges or promotional metrics. The original vector kinematic plate is explicitly conceptual. Use thin rules, generous reading space, indexed sections and restrained diagrams. This is a proposed visual identity, not a registered logo, approved brand or final artwork rights decision.

See [design tokens](prototype/design-tokens.json), [CSS](prototype/atlas.css) and [original plate](prototype/plate-01.svg).

## Information architecture

Five primary destinations and sixteen candidate routes, preserved from the commissioned edition. No new URL/entity registration. The frontend follows the existing manifest, not a second content database.

| Section | Pages | Template |
| --- | ---: | --- |
| Home | 1 | Editorial masthead, conceptual plate, scoped inventory, knowledge/research indexes |
| Knowledge | 6 | Index with reading sequence; five long-form explanations with section anchors and sources |
| Research | 7 | Programme index, research synthesis, five individual evidence-linked studies |
| Methodology | 1 | Evaluation vocabulary, reproducibility and evidence maturity |
| About | 1 | Scope, relationship to OpenRGD, owner disposition pending |

Reader paths: start with a definition, traverse the five knowledge articles; find the BS-RQ-001 research synthesis and individual studies; inspect methodology, source revisions, denominators and negative outcomes. A consistent breadcrumb, section-level navigation and article TOC maintain orientation. Desktop uses an editorial title area and reading column with a marginal navigation rail. Small viewports stack the layout, maintain text wrapping and allow data-table scrolling rather than truncating scientific values.

## Scientific graphics

Seven briefs from the exact editorial manifest are realized as original HTML/CSS figures, with textual values and captions, plus the conceptual masthead plate. Data-driven figures read exact pinned source JSON; no synthetic outcomes newly generated. The known/unknown EXP-03 projection uses x096/x097, not a confidence interval. EXP-01 keeps undefined MAE visible, EXP-02 distinguishes common-support gain and coverage, EXP-04 uses distinct scales for cost and loss, EXP-05 separates factorial and adverse group denominators. Preserve full tables and negative findings; no graph represents physical validation. All design additions are subordinate to the existing editorial evidence map.

## Local design preview

The [builder](prototype/build.py) renders only exact internally checked draft blobs with explicit draft/release status. It converts source-side Markdown links to relative preview pages or immutable GitHub source URLs, escapes untrusted HTML, renders the three documented display equations as accessible text and never includes raw source files, private records, user accounts or executable experimental code in the output. The layout is a disposable local design prototype; the production portal must consume an approved projection, not this draft generator. No production canonical link, published date, author, license or structured publication assertion. No external runtime assets; all external links require deliberate navigation.

Generate locally from the pinned candidate source:
```bash
python -m venv .preview-venv
# Activate environment; install the two prototype-only pinned packages.
python -m pip install -r docs/portal/prototype/requirements-preview.txt
python docs/portal/prototype/build.py --output /path/to/new/local-preview
python docs/portal/prototype/check_preview.py --root /path/to/new/local-preview
```
Extract the CI preview archive if using the prepared build, open its root index.html in a browser and follow the relative links. The output is not suitable for public hosting. Noindex is a crawler signal, not access control. Use local files only; any later hosted preview must be protected by the owner-approved hosting boundary. The preview receipt enumerates exact output file hashes. This workflow does not modify existing research CI or upstream modules.

## Metadata and accessibility plan

Unique page titles and descriptions derive from the editorial manifest. Explicit English language, one H1, semantic main/nav/article landmarks, section anchors, keyboard focus treatment, skip link, readable table headers, scrollable table regions and visible numerical figure equivalents. No reliance solely on color. Local check covers link and fragment resolution, route count, figure inventory, absence of runtime/script/form and draft/noindex markers. Browser checks use system Chromium in the dedicated CI, opening the same local-only HTML at 1440, 390 and 320 px, checking applied styles, absence of whole-page horizontal overflow, navigation and browser errors, with screenshots. Manual owner visual review and accessibility conformance remain separate; no WCAG certification inferred. At release, canonical URL, indexation, sitemap, robots, structured metadata and claims of authorship/publication must be derived only from admitted content and central entity ownership. No preview URLs in sitemap.

## Acceptance and next

The design is ready for owner visual review once the exact preview build and checks pass. Owner may choose changes to visual identity or navigation; original corpus and internally checked text remain untouched. Rights, attribution, funding/conflicts, AI disclosure and public release are still pending. CMS admission and protected build (BS-PUBLIC-01B/BS-04B) remain separate. Do not start a parallel editorial platform or allow draft content to be deployed. 
