# Search and inquiry measurement baseline — 2026-12-01

**Scope:** SigGear GitHub engineering documentation center only. Public-safe aggregate measurements; no customer identities, inquiry bodies, or private project records. Official Globalso website data are not included.

## Source availability

- Google Search Console via Windsor.ai: connected; property `https://siggeardrive.github.io/SigGear-product-docs/`. Daily rows through 2026-11-29 in the current response.
- GA4: property `547548249` was previously connected; the current connector inventory returns no GA4 account. The site retains measurement ID `G-Q14K9BLGK4` and optional analytics consent. Code presence is not a live data-delivery test. See the historical 2026-11-20 GA4 baseline; do not substitute historical values for current results.
- Native platform analytics (TraceParts and industrial directories), company inbox, and private sales pipeline: not retrieved in this review. Current counts are unknown, not zero.
- Avoid disconnecting a working Search Console account to connect GA4. If simultaneous connection is unavailable, use separate dated report exports.

## GSC measurements

28-day comparison (fixed cutoff 2026-11-28; non-overlapping windows):

| Period | Impressions | Clicks | CTR | Impression-weighted average position |
| --- | ---: | ---: | ---: | ---: |
| 2026-10-04 to 2026-10-31 | 894 | 14 | 1.57% | 33.70 |
| 2026-11-01 to 2026-11-28 | 1449 | 19 | 1.31% | 35.84 |

Monday–Sunday weekly comparison (latest date returned is 2026-11-29; recent rows may be revised):

| Period | Impressions | Clicks | CTR | Impression-weighted average position |
| --- | ---: | ---: | ---: | ---: |
| 2026-11-16 to 2026-11-22 | 661 | 4 | 0.61% | 40.99 |
| 2026-11-23 to 2026-11-29 | 294 | 5 | 1.70% | 29.03 |

CTR is total clicks divided by total impressions, not an average of daily CTR. Position is weighted by the daily impression counts. November 19 had 464 impressions and no clicks. Monitor the anomaly; do not infer the cause from a single date.

### Page-dimension signals, 2026-11-01 to 2026-11-28

| Page | Impressions | Clicks |
| --- | ---: | ---: |
| `engineering-resources/planetary-gearboxes/public-cad-release-v1/` | 186 | 13 |
| `selection-guides/robot-joint-actuator-selection-guide/` | 567 | 0 |
| `products/planetary-gearboxes/22p-planetary-gearbox/` | 14 | 2 |
| `products/planetary-gearboxes/32p-planetary-gearbox/` | 28 | 1 |
| `products/robot-joint-actuators/sg6010d/` | 31 | 1 |

No row was returned for custom-engineering URLs in this page-dimension report. This is not proof of zero demand or failed indexing. Page-dimension totals (1521 impressions, 20 clicks) differ from site daily totals (1449, 19); do not force reconciliation or calculate strict conversion shares across aggregations.

## Current conversion definition — direct email only

- `cad_download_click` and model-specific engineering file events measure click intent, not file delivery or inquiries.
- `email_click` measures a mailto link click. `planetary_inquiry_click` can be emitted for the same action; do not add both to derive unique contacts. GA4 must not receive raw email subjects, email addresses, or customer requirements.
- The retired public form's submit-attempt and provider-return events remain historical, not active lead-delivery metrics. Engineering lifecycle actions remain separate from acquisition.
- A received inquiry requires an actual inbox or platform message. A qualified inquiry additionally requires a real project need, a reply path, and enough context for a meaningful next action. Source is the first reliably evidenced acquisition channel; unknown stays Other. No inferred personal-level attribution from GSC or GA4 totals.
- Keep customer-specific records in the existing private sales pipeline. Use aggregate channel metrics only in this repository.

## Next weekly decision

Use the existing weekly attribution SOP and append-only review records. Watch custom/OEM landing pages, preserve the working CAD-download hub, compare fixed complete periods, and reconnect GA4 without losing GSC where supported. A dedicated GA4 consent and event QA session is required before treating site event delivery as live-verified. Do not count internal QA tests as external demand.
