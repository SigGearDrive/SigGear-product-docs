# Google Search Console — SigGear GitHub Pages indexing handoff

## Verified project property and public sitemap

- Search Console URL-prefix property: `https://siggeardrive.github.io/SigGear-product-docs/`
- Public XML sitemap: `https://siggeardrive.github.io/SigGear-product-docs/sitemap.xml`
- Sitemap index (alternative, not required when submitting the XML directly): `https://siggeardrive.github.io/SigGear-product-docs/sitemap-index.xml`
- GitHub Pages project root: `https://siggeardrive.github.io/SigGear-product-docs/`

## Owner checks: read the existing sitemap record first

1. Open [Google Search Console](https://search.google.com/search-console/) and select the exact URL-prefix property above (not `siggear.com`).
2. Open **Indexing → Sitemaps**.
3. Read the existing submitted sitemap records before taking action. If `sitemap.xml` is already listed, preserve that record and its history; a new deployment is not a reason to submit it again. Submit the existing public `sitemap.xml` once only if no submission record exists.
4. Record the status, last read time, discovered URLs and specific errors privately, separately from GitHub sitemap counts. If a listed sitemap reports a fetch or processing failure, inspect its details and compare them with the published XML, HTTP response and relevant crawl settings before deciding on a corrective action. Do not delete, rename, repeatedly resubmit or create duplicate sitemap variants as a routine response. A successful public HTTP check does not by itself resolve a Google-reported failure.
5. Open **Indexing → Pages** to see Google's **indexed / not indexed** totals and exclusion reasons. A sitemap URL count is never an indexed-URL count.
6. Use URL Inspection on a small set of priority URLs, especially the engineering download hub, the 8–42 mm product comparison, and one model page. Request recrawling only when a changed page needs it; repeated requests don't speed it up.

### Established planetary reference URLs

Inspect these only when a page-specific change or observed issue warrants it; this is not a recurring submission checklist.

- `https://siggeardrive.github.io/SigGear-product-docs/engineering-resources/planetary-gearboxes/public-cad-release-v1/`
- `https://siggeardrive.github.io/SigGear-product-docs/products/planetary-gearboxes/8-42mm-planetary-gear-reducer/`
- `https://siggeardrive.github.io/SigGear-product-docs/products/planetary-gearboxes/22p-planetary-gearbox/`
- `https://siggeardrive.github.io/SigGear-product-docs/applications/electric-pruning-shears-planetary-gearbox/`
- `https://siggeardrive.github.io/SigGear-product-docs/applications/humanoid-robot-joint-actuators/`

## Capability-led release: six priority URLs — 2026-12-14

This is a **prepared inspection and recrawl queue**, not a record of requests made, URLs indexed or Google having read the latest version. Complete deployment checks first, then read the current URL Inspection result and the private operation record for each selected URL before taking action.

| Priority | Page | Canonical URL | Change and proposed handling |
| --- | --- | --- | --- |
| 1 | Engineering development capability | https://siggeardrive.github.io/SigGear-product-docs/company/engineering-development-capability/ | New page. After deployment, inspect the canonical URL and request indexing once if needed. |
| 2 | Homepage | https://siggeardrive.github.io/SigGear-product-docs/ | Material positioning and content update. Prioritize recrawling if Google has not yet read the updated version. |
| 3 | Custom engineering overview | https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/ | Material update to the capability and project-entry overview. Prioritize recrawling of the existing URL. |
| 4 | Prototype to production | https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/prototype-to-production/ | Material update to the development and production path. Prioritize recrawling of the existing URL. |
| 5 | Confidential engineering and NDA | https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/confidential-engineering/ | Material update to confidential project engagement. Prioritize recrawling of the existing URL. |
| 6 | Custom robot joint development | https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/robot-joint-actuator-development/ | Important existing page substantially revised in PR #343; this release adds a capability link. Keep it as a recrawl candidate for that substantive update, subject to the current last-crawl and request records. |

Apply the following decision rules rather than requesting every listed URL automatically:

1. Confirm that the deployed page is readable, uses the intended canonical URL, is linked from the site and is included in the generated sitemap. These checks establish publishing readiness, not Google indexing.
2. Read the actual indexed-page inspection result, Google's selected canonical and last crawl. Use the live test when needed to check the deployed version; a successful live test is not proof of indexing.
3. Request indexing for a new or materially updated priority page when needed. If the current version is already reflected in Google's result, do not repeat the request. An indexed page with an important subsequent content update may still warrant recrawling.
4. If a prior request is already pending, preserve its date and follow up on the outcome instead of rerunning it. Repeated requests do not accelerate crawling, and an accepted request does not guarantee indexing.
5. Keep inspection results, request dates and subsequent outcomes in the private operation record. This public handoff must not be updated with private Search Console metrics or treated as evidence that an action occurred.

**Outside this first batch:** About SigGear and Source-Backed Manufacturing Facts receive only small supporting edits. Manufacturing & Quality Evidence was updated in PR #343 and may be considered in a later batch after reviewing its crawl history. Testing & Validation Evidence is not changed in this release. None of these pages needs a priority request solely because the site was deployed.

## Robot joint R&D and prototype-to-manufacturing release — December 14, 2026

**Prepared GSC inspection list; these are not completed URL Inspection actions.** Inspect after successful deployment and check Google's current canonical and last crawl. Request indexing once when needed.

| Priority | URL | Reason |
| --- | --- | --- |
| 1 | https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/custom-robot-joint-rd-manufacturing/ | New: custom joint R&D, concept to validated hardware. |
| 2 | https://siggeardrive.github.io/SigGear-product-docs/engineering-center/robot-joint-prototype-validation/ | New: joint test/validation and measured evidence. |
| 3 | https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/robot-joint-dfm-oem-manufacturing/ | New: manufacturing, pilot and OEM engineering. |
| 4 | https://siggeardrive.github.io/SigGear-product-docs/products/robot-joint-actuators/ | Existing family page, material cross-links added. Inspect for recrawl if necessary. |
| 5 | https://siggeardrive.github.io/SigGear-product-docs/products/cycloidal-joint-modules/ | Existing family page, material cross-links added. Inspect for recrawl if necessary. |
| 6 | https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/robot-joint-actuator-development/ | Existing and recently revised; check earlier submission/inspection before requesting again. |

The existing joint-file hub https://siggeardrive.github.io/SigGear-product-docs/engineering-resources/robot-joint-actuators/quick-downloads/ was previously submitted for indexing and should be monitored, **not automatically resubmitted**. Supporting navigation/metadata changes do not justify repeated requests for every existing page.


## Visual engineering evidence refresh — 2026-12-15

This documentation update places existing, previously published owner-supplied workshop and inspection photos directly into the company engineering capability and robot-joint prototype validation pages. It does **not** publish newly submitted equipment photographs, change the approved public robot joint model/CAD inventory, or create new public landing pages.

| Inspection order | URL | Action |
| --- | --- | --- |
| Follow up | https://siggeardrive.github.io/SigGear-product-docs/company/engineering-development-capability/ | Existing core capability page: check current Google canonical, index state and latest crawl. Request recrawl **only if** the photo-led update is not yet reflected and there is no earlier request pending. |
| Follow up | https://siggeardrive.github.io/SigGear-product-docs/engineering-center/robot-joint-prototype-validation/ | Existing robot joint validation page with new verified equipment photos. Inspect before recrawl. |

Do not submit image URLs as separate priority indexing requests, assume an image has been indexed, resubmit the sitemap merely because HTML gained photographs, or imply tests have passed based on equipment photos. A separate curated 2026-12-15 photo batch is staged locally for release checks; no unuploaded image URL may be used in public page markup.

## Planned real-photo evidence publishing — 2026-12-15

**DRAFT: asset files missing until explicitly uploaded. Do not merge or claim live indexed images until all 11 WebP assets are present.**

The changes refresh existing canonical URLs, not new landing pages. When released, check the existing Search Console inspection and recrawl requests for:

- https://siggeardrive.github.io/SigGear-product-docs/company/manufacturing-and-quality-evidence/
- https://siggeardrive.github.io/SigGear-product-docs/company/engineering-development-capability/
- https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/robot-joint-dfm-oem-manufacturing/
- https://siggeardrive.github.io/SigGear-product-docs/engineering-center/robot-joint-prototype-validation/
- https://siggeardrive.github.io/SigGear-product-docs/engineering-center/testing-and-validation-evidence/

Do not resubmit the existing sitemap for photos, claim images indexed, or make repeat requests on already-pending URLs.

## Historical robot joint and industry reference — 2026-12-14

Continue from the existing seven joint reference models, twelve industry groups and 34 application pages. The twelve industries are groups within the application directory, not twelve additional standalone landing pages.

The following eight URLs preserve the earlier handoff for reference. **Check the private operation record before revisiting them; do not rerun this list automatically.** An unchanged page already confirmed indexed requires no repeat request, and a request awaiting processing should remain pending until its outcome is checked. This table does not disclose or establish any individual URL's current indexing or submission status.

| Page | Canonical URL |
| --- | --- |
| Joint datasheets and available CAD | https://siggeardrive.github.io/SigGear-product-docs/engineering-resources/robot-joint-actuators/quick-downloads/ |
| Planetary joint family | https://siggeardrive.github.io/SigGear-product-docs/products/robot-joint-actuators/ |
| Cycloidal joint family | https://siggeardrive.github.io/SigGear-product-docs/products/cycloidal-joint-modules/ |
| SG-8021 reference | https://siggeardrive.github.io/SigGear-product-docs/products/robot-joint-actuators/sg8021/ |
| Custom robotic joint development | https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/robot-joint-actuator-development/ |
| Twelve industries directory | https://siggeardrive.github.io/SigGear-product-docs/applications/ |
| Powered wheelchair application | https://siggeardrive.github.io/SigGear-product-docs/applications/powered-wheelchair-hub-motor-drive/ |
| Robotic lawn mower application | https://siggeardrive.github.io/SigGear-product-docs/applications/robotic-lawn-mower-wheel-drive/ |

1. Inspect the existing canonical URL and record Google's selected canonical, last crawl and indexing reason privately.
2. Request indexing only when a new or materially updated page needs it and no equivalent request is already pending. Preserve existing sitemap records and diagnose any reported failure rather than resubmitting after every deployment.
3. An absence from a Search Analytics date window is not proof that a page is unindexed. Keep historical natural-crawl items separate from this inspection queue.
4. Keep the published release boundary: seven joint reference models, six models with released original STEP; SG-6010HB remains PDF-only. Existing frozen selection references remain unchanged.
5. Maintain a private record of inspection result, actual request date, subsequent indexed status, impressions, clicks and inquiry evidence. Do not turn a prepared queue into a submission claim.

## GitHub Pages project path caveat

A file at `https://siggeardrive.github.io/SigGear-product-docs/robots.txt` is inside a project subdirectory, **not the domain-host robots file**. Google normally looks at `https://siggeardrive.github.io/robots.txt`. Do not assume that the subdirectory robots file advertises the sitemap to Google.

Maintain and inspect the existing sitemap record in Search Console; submit once only when a record is missing. The connected Windsor.ai Google Search Console integration is read-only; it reports Search Analytics and limited Sitemap data but cannot submit sitemaps or retrieve the full Pages indexing report.

The CI workflow `.github/workflows/check-live-pages-http.yml` checks whether the public sitemap responds successfully, whether key canonical URLs are listed, and reports what is available at the host-root robots URL. It **cannot prove Google has indexed a URL**.

Reference: [Google sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [robots.txt location rules](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt) · [URL recrawl guidance](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl).

## Monitoring without false claims

- Compare Search Analytics clicks, impressions, CTR and average position using the **same property and date windows**; allow approximately 2–3 days for finalized data.
- Search Analytics URLs with impressions are evidence of search visibility, not a complete list of indexed pages.
- Review Pages indexed/excluded totals and Sitemap status inside Search Console after major releases. Keep these private operational figures out of public repository pages.
- Do not change all 34 application pages again without a page-specific reason, a verified technical issue, or sufficient post-recrawl search data.
