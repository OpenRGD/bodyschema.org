# BS-PUBLIC-01B — Shared CMS admission and protected build

2026-12-18. **CMS admission HOLD; protected draft preview candidate only.** Design accepted for implementation by the successor request; exact Atlas layout and editorial source remain unchanged. No public release, no content import or physical/scientific acceptance.

## Observed owner contract

Read-only catalog: site code/brand/name and apex/www host collision counts zero in shared CMS; not a reservation. The existing scoped editorial gateway `cms.fn_read_scoped_editorial_gateway_v1` requires active exact site/domain, a current scoped delivery grant and versioned same-site attribution/snapshot. Detail returns authorized/data, schema_version 1.0, exact post/version/slug, markdown_v1 body, sources and internal links. Anonymous and authenticated generic roles cannot execute this gateway. Its existing server-side owner boundary must be reused, not replaced with direct database credentials. No additional permission or new API schema proposed.

The [admission crosswalk](BS-PUBLIC-01B-cms-admission.json) maps 11 post candidates and five structural pages. IDs, published versions and all editorial/release flags remain unassigned/false. The consumer-side [detail validator](prototype/cms_contract.py) is an offline compatibility candidate, not an installed gateway or authentication system. Its test fixture is synthetic. Require an actual owner-approved transport and exact admitted versions before using it. Missing, denied, foreign, stale or mismatched content must never fall back to source drafts. The structural page source/disposition remains an owner decision. No duplicate CMS, user management, database, write API, service-role key or direct privileged query.

## Hosting scope

Use the single BodySchema project in existing hosting team, provider authentication on **All Deployments** before any content upload; no custom domain attached, no public aliases or share bypass. Preview only, explicit exact source build, no automatic production link. A production-environment build of these drafts stops. [Protected builder](prototype/build_protected.py) reuses the already-tested 16-page generator and source hashes; static output contains only HTML, CSS, robots deny-all and a not-found page; no served receipt, raw study files or private data. HTTP headers supplement provider authentication; noindex is not access control. This is a protected owner design/content review, not a CMS-backed publication or a permitted public static fallback.

## Remaining owner admission

Use existing site-registry review lane and inactive reservation precedent; exact owner response on identity/primary uniqueness/isolation/rollback, verified editorial principal, draft/version acceptance, approved post projections and structural page contract. Review exact texts, author/rights/disclosure and data distribution separately. Do not execute migration or register active site/domain on basis of this document. No new experiments. Public production and DNS remain HOLD.
