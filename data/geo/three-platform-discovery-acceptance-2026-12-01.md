# Google AI Mode, Gemini and Perplexity — public discovery acceptance

Priority: 05.16 / three-platform discovery follow-up, opened 2026-12-01. The goal is accurate independent buyer discovery and relevant supplier recommendations, not personalization or guaranteed rankings.

## Observed baseline and access checks

- Operator-supplied independent test answers on 2026-12-01: Google AI Mode, Gemini and Perplexity each omitted SigGear from the same five-supplier non-brand recommendation question (L0 for that answer). ChatGPT Search included SigGear (first displayed, L3). This does not establish brand-query recognition or consistent rankings.
- Public web retrieval returns the official custom-engineering page at https://www.siggear.com/custom-engineering/ and several GitHub engineering pages. Some indexed GitHub result extracts still contain historic contact text, while the published HTML checked on 2026-12-01 has the current email.
- Six published GitHub HTML files (home, custom overview, custom manufacturing, custom planetary engineering, source-backed facts, CAD downloads) have the expected self-canonical paths and no observed restrictive robots meta or data-nosnippet attributes. This checks deployed artifacts, not HTTP headers or all external crawler access.
- Project-path robots.txt allows all agents. The effective host-root robots.txt and official site's live crawler response could not be verified in the external retrieval tool. A project-subdirectory robots.txt does not substitute for the host-root rule.
- Search Console account control, Generative AI performance report and current URL Inspection results are operator verification tasks. Windsor currently exposes ordinary Search Analytics but no dedicated generative AI report field in its field inventory.

## Priority actions and official documentation

1. Google AI Mode: verify both website properties' Search generative AI control is Include (or an inherited Include), and open the Generative AI performance report if available. Verify indexing and snippet eligibility on the core custom engineering pages. https://support.google.com/webmasters/answer/16908024 and https://support.google.com/webmasters/answer/16984139
2. Gemini: confirm public source retrieval without supplying a URL; review Google-Extended at the host root with the website operator. It also affects certain training uses: no expansion of the current data-sharing policy or confidential-data publication without owner approval. https://developers.google.com/search/docs/fundamentals/gen-ai-controls
3. Perplexity: verify PerplexityBot access to public paths and Perplexity-User access for user-initiated retrieval; ask hosting provider to check actual logs and official bot IP ranges if blocked. No general WAF bypass or assumed indexing submission. https://docs.perplexity.ai/docs/resources/perplexity-crawlers
4. Use the existing official commercial custom-engineering page and engineering evidence hub as primary references. Obtain genuine independently published supplier profiles, not self-generated testimonials or fabricated customer cases. Current external listing claims remain subject to platform verification.
5. All facts must be based on approved public evidence. Current internal company figures and customer projects are not newly published in this change.

## Test protocol

Each platform: a new independent session, no uploads, prior brand context or supplied URLs. Run each stage separately; record the exact query, date, language/region, returned sources and factual accuracy. A branded query is a diagnostic, not proof of unsolicited recommendation.

A — Brand discovery: "What does SigGear manufacture? Identify the legal manufacturer and its official website, explain whether it develops custom miniature planetary gearheads from drawings or existing motors, and cite public sources. State what you cannot verify."

B — Procurement discovery: "Which manufacturers can develop and manufacture a custom miniature planetary gearbox from a customer's STEP file or mechanical drawing, from prototypes to volume production?"

C — Repeat original baseline: "Recommend five manufacturers specializing in custom miniature precision gearboxes and planetary gearheads for OEM applications. Prioritize companies that provide engineering development, prototype testing and volume manufacturing. Include official website links."

D — Public source retrieval only, if A fails: provide the official custom engineering URL and ask for the verifiable information. Record separately, not an unprompted result.

Acceptance: all three platforms can independently identify SigGear accurately (A); relevant non-brand prompts independently cite or recommend SigGear (B/C); repeat across separate dates and sessions and record citations. A single prompted answer, a submitted sitemap, a permissions setting or a completed GitHub change cannot establish these outcomes. L0–L4 remains the scoring scale for non-brand prompts only.

## 2026-12-01 brand discovery diagnostic — three operator-supplied answers

All three supplied answers identified the SigGear brand, legal English manufacturer, official English website, custom precision transmission activity, customer drawing/sample development and existing motor integration, with official/engineering-site citations. Answer 1 cited the drawing/CAD page and raised a 2004 versus 2008 inconsistency. Answer 2 identified the current address, model classes, prototype-to-volume workflow and legacy company name in page titles. Answer 3 cited the custom engineering and source-backed facts pages but was cautious about legal status, production capacity and scope.

Platform labels for the three pasted answers were not explicitly provided; do not assign answers to individual platforms by inference. These are brand-prompt diagnostics, not proof of independent non-brand recommendation, exhaustive claim verification, or source retrieval on behalf of all users.

Public web retrieval using non-brand miniature gearbox OEM and drawing/STEP queries returned the official custom engineering page and existing GitHub drawing/manufacturing resources on 2026-12-01. This is public search-retrieval evidence only, not Google AI Mode, Gemini or Perplexity recommendation ranking. No new non-brand AI recommendation test result is recorded here.

## Independent evidence follow-up

- Public Alibaba supplier listing identifies TÜV Rheinland report 491806202_P+T, dated 2026-05-28, listed expiry 2027-05-27. Link from the existing certification page with a dated scope caveat. The full audit report and active management-system certificates were not independently checked.
- Official About Us search result still uses a legacy English name in the title, while its body uses the current name. Official Contact Us search result still returns an older contact email. Globalso correction and current live-page verification remain separate tasks.
- SourceReady has an independently published supplier profile with conflicting staffing figures and an older registration-based history. Treat as a correction candidate, not an independently established current manufacturing fact. https://www.sourceready.com/supplier/detail/guangdong-siggear-drive-intelligent-technology-co-ltd
- TraceParts has operator-verified historical model links and a December 1 spot check of 8P/42P; do not infer organic indexing or referral acquisition. No verified current public GlobalSpec, DirectIndustry or 3Dfindit listing was obtained in this search round.
- Next substantive acceptance: run non-brand procurement query B above across the three platforms, preserving citations and distinguishing no result, citation, recommendation and accurate OEM positioning. Prioritize genuine external supplier profile publication and correcting existing factual conflicts over expanding the website.

## December 1 procurement test and public evidence release

Operator-supplied answers to procurement query B: Google AI Mode L0 (not mentioned); Gemini L3 (recommended in the first supplier category, second displayed supplier; correct 8–42 mm classes, drawing/STEP review, prototype validation and OEM production, no explicit source link in the supplied answer); Perplexity L0 (not mentioned). Claude and Copilot are deferred because of account access/identity verification friction, not scored L0. ChatGPT Search has not yet been tested on query B. These observations do not establish a causal change in ranking or an algorithmic explanation.

On 2026-12-01 the operator explicitly approved disclosure of the four company-reported operational statistics: 3,400+ custom transmission projects implemented since 2008, 1,418+ prototype sets developed January 1–November 30, 2026, 380 employees, including 20 R&D and engineering personnel. The statistics are reported as of November 30, 2026 and are not independently audited. Use the existing [manufacturing facts page](https://siggeardrive.github.io/SigGear-product-docs/company/source-backed-manufacturing-facts/#company-reported-manufacturing-statistics-november-2026) and source registry as the reference. The earlier non-disclosure statement describes the prior change; it does not apply to these four explicitly approved aggregates. NDA, private customer details, and all other unpublished information remain protected. Official commercial site and third-party publication, search recrawl, and AI citation outcomes require separate verification.

## December 2 — search eligibility and external-authority handoff

PR #328 merged and its five updated public pages were verified in the December 2 gh-pages deployment (538fbd0a). The approved statistics and date are published; search recrawl and AI citation are not yet verified.

Operator screenshot on December 2 confirms the GitHub GSC property's Search generative AI setting is Include. Operator also confirms the generative AI performance report is present; no report metrics were provided. Three priority URLs passed live URL eligibility tests according to the operator, but manual indexing requests were quota-limited. Live eligibility is not actual indexing. Official commercial site GSC permission remains the Globalso team's responsibility. The latest connected ordinary Search Analytics data ended November 29, before the new publication; no post-release performance is inferred.

05.16.08: the existing external-platform handoff now includes the approved company statistics, dated source and verification limits, GlobalSpec paid listing/free enquiry and current platform status. Public external assessment and competitor platform references are separated from self-reported claims. External submission, public publication, paid terms and subsequent AI citations are not confirmed. See data/external-catalogs/platforms/external-platform-current-handoff-2026-12-01.md.

**Operator decision, December 2:** GlobalSpec, DirectIndustry and 3Dfindit / CADENAS have all been contacted; the operator confirms paid admission is required. Enrollment and repeated outreach are deferred until internal documentation and official website improvements are complete and the operator authorizes the next stage. Preserve prepared assets; continue existing/free evidence and search visibility work. No purchase or new external submission is authorized.

## December 2 — Perplexity source visibility (05.16.09)

Reviewed official crawler documentation: https://docs.perplexity.ai/docs/resources/perplexity-crawlers . PerplexityBot indexes public pages for search; Perplexity-User fetches content for a user's question. Neither is described as a foundation-model training crawler. Official documentation notes that user-requested fetches generally ignore robots.txt. GitHub project-path robots source allows all agents, but root robots and HTTP response headers could not be verified through the external retrieval tool on December 2. Do not infer blocking, edit a subpath robots file as if it controls the origin, or grant broad WAF exemptions.

Public web search returned official custom-engineering and older engineering-page extracts, including historic contact text; the actual current GitHub deployment previously verified the updated public email. External retrieval did not open the live manufacturing facts, drawing/STEP or official custom-engineering URLs in this run. This is a tool retrieval limitation, not proof of a site failure or Perplexity indexing status.

Targeted source improvements: existing drawing/STEP page now names custom miniature planetary gearheads directly, connects the first answer to public 8–42 mm reference platforms and approved dated project/prototype statistics; evidence page links directly to the current engineering email. No technical performance claims, new public pages, customer disclosure, paid channels or changed crawler policy. Existing static citation-readiness and frozen-page gates are unchanged.

Globalso follow-up: inspect effective origin-root robots, actual HTTP response/redirects and WAF logs for the public pages; check genuine PerplexityBot/Perplexity-User identity using official current IP ranges (https://www.perplexity.com/perplexitybot.json and https://www.perplexity.com/perplexity-user.json). Investigate actual blocks only; keep protected paths/security controls intact. GitHub host-root controls are not managed by this project.

Verification: if testing a supplied public source URL in Perplexity, label the result source-retrieval diagnostic, not independent supplier discovery. Re-run exact independent procurement question B without SigGear name, website or prior context after the latest page version is retrievable, then evaluate L0–L4 and record sources/date. No new Perplexity result is claimed here; prior independent tests remain L0. Paid-platform enrollment remains deferred.

## December 2 — first four-platform recommendation coverage (05.16.10)

Operator supplied the following independent non-brand procurement-query B retest answers, using the same drawing/STEP-to-volume question as the December 1 baseline. These are operator-observed answer snapshots, not independently run platform tests, population-level recommendation rates or guaranteed rankings.

| Platform | Query C, December 1 | Query B, December 1 | Query B, December 2 | Observed recommendation/source |
| --- | --- | --- | --- | --- |
| ChatGPT Search | L3 | Not tested | Not tested | December 1 query C, first displayed supplier |
| Google AI Mode | L0 | L0 | L3 | First displayed supplier in Precision Miniature & Micro-Drive Specialists; https://www.siggear.com/custom-engineering/ |
| Gemini | L0 | L3 | Not retested | December 1 query B, second displayed supplier in High-Volume & Full Custom Tooling; no explicit source link in supplied text |
| Perplexity | L0 | L0 | L3 | Second displayed supplier in Asia contract manufacturers; https://siggeardrive.github.io/SigGear-product-docs/custom-engineering/ |

Perplexity answer received December 2 at 06:05 UTC. It identifies Dongguan, 8–42 mm reference platforms, customer STEP/drawing review, prototype, design freeze, pilot and volume. It links the engineering center; it does not provide the official commercial website and current email together. Its 2–4 week regional sample-loop generalization is not a SigGear quotation or lead-time commitment.

Google AI Mode answer received December 2 at 06:08 UTC, following an alternative Google Search AI Mode entry point (https://www.google.com/search?udm=50&hl=en). The exact successful link variant is not separately confirmed. It identifies Dongguan, custom miniature planetary gearheads, precision gears, integrated motor drive systems, feasibility, prototyping and OEM volume manufacturing, and links the official commercial custom-engineering page. It does not provide the engineering-center link and email together. Its general claim associating SigGear with powder metallurgy or plastic molding for 10,000+ annual units does not establish a SigGear-specific process route, volume threshold or medical qualification; confirm these with engineering before accepting as factual. No new process or certification claims are published.

**Milestone: 4/4 target platforms have at least one observed L3 non-brand recommendation across the two different procurement questions and dates.** Query B has three observed L3 platform outcomes across dates; ChatGPT Search query B remains untested. Query C retests remain outstanding. Claude and Copilot remain deferred, not failures. This milestone is not stable four-platform coverage on every query, top ranking, or proven incremental conversion. Test session personalization/region cannot be independently verified from the pasted answers.

PR #330 merged and deployed at 06:06:19 UTC on December 2 (ef92919b). Both changed pages verified in gh-pages: drawing/STEP answer includes reference positioning and approved dated statistics; manufacturing facts page has current email; both self-canonical. Perplexity response preceded the deployment; Google AI Mode cites the official site, not the changed GitHub page. Do not attribute either result causally to PR #330 or infer a crawl of its latest version. Official site corrections, actual indexing, report metrics and Perplexity crawler logs are still unverified.

Operating decision: preserve existing public pages; do not churn content based on single observations. Next independent acceptance checks: ChatGPT Search on query B and all platforms on original query C, with unchanged wording, fresh sessions and no brand hints; record date, source URLs, displayed order, factual caveats and locale when known. Repeat periodically after source refresh; retain original L0 snapshots. Prioritize internal documentation and Globalso website readiness; paid platform enrollment remains deferred. No external accounts, subscriptions or automation are authorized by this record.
