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
