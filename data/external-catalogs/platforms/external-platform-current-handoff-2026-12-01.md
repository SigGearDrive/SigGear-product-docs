# Current external-platform handoff — 2026-12-01

**Status:** current editorial and engineering handoff; not confirmation of external upload or publication. Supersedes the October 14 onboarding drafts where names, CAD release, or image references differ. Historical audit records are retained.

## Manufacturer identity

SigGear — Guangdong SigGear Drive Intelligent Technology Co., Ltd.

Precision transmission engineering and manufacturing, from individual gears and customer requirements to validated OEM volume production. Public products are reference platforms, not the complete scope of custom manufacturing.

- Official manufacturer website: https://www.siggear.com/
- Engineering documentation center: https://siggeardrive.github.io/SigGear-product-docs/
- Contact: Luffy Wang — International Sales / Sales Engineer — luffy@siggear.com
- Approved wordmark: `docs/assets/brand/siggear-official-wordmark-white-background.png`
- Current series: 8P–42P, 12 Micro / Miniature / Compact Precision Planetary Gearheads.

## CAD distribution boundary

The published GitHub release manifest confirms 12 original Full Assembly STEP references. A separate simplified four-stage STEP exists for each family. The original full assembly is NOT universal for all ratios, stage counts or interfaces. Retain the existing simplified external-platform import baseline; review any full-assembly ingestion with the platform separately. Do not promise orderable stage-specific CAD or manufacture from the public model without confirmation.

## DirectIndustry first batch — updated editorial data

The following exact values come from the current model YAML records. Ranges span different configurations; never combine all range endpoints as a single operating point. The existing official category names and model identifiers are unchanged.

| Model | Diameter | Reduction ratio range | Rated allowable torque | Maximum momentary torque (not continuous) | Body length range |
| --- | --- | --- | --- | --- | --- |
| 10P | 10 mm | 3.5:1–428.7:1 | 127.5–196.1 mN·m | 255.0–392.3 mN·m | 10.25–18.50 mm |
| 20P | 20 mm | 4:1–1296:1 | 588.4–1274.9 mN·m | 1176.8–2549.7 mN·m | 20.1–34.5 mm |
| 32P | 32 mm | 3.5:1–509.1:1 | 3432.3–7845.3 mN·m | 6864.7–15690.6 mN·m | 28.05–52.95 mm |
| 42P | 42 mm | 3.8:1–660.7:1 | 7845.3–14710.0 mN·m | 15690.6–29420.0 mN·m | 35.6–69.5 mm |

### Listing assets and tracked links

- **SigGear 10P — 10 mm Micro Precision Planetary Gearhead** — [model page](https://siggeardrive.github.io/SigGear-product-docs/products/planetary-gearboxes/10p-planetary-gearbox/?utm_source=directindustry&utm_medium=referral&utm_campaign=industry_directory&utm_content=10p_product_page), [engineering datasheet](https://siggeardrive.github.io/SigGear-product-docs/engineering-resources/10p/datasheet/), [original 2D Drawing PDF](https://siggeardrive.github.io/SigGear-product-docs/assets/downloads/10p/10P_2D_Drawing.pdf), [Full Assembly STEP reference](https://siggeardrive.github.io/SigGear-product-docs/assets/downloads/10p/10P_Full_Assembly.step), [approved original product photo](https://siggeardrive.github.io/SigGear-product-docs/assets/images/products/planetary-gearboxes/10p/10p-real-product-evidence.png). Confirm image rights and platform upload requirements before publication.
- **SigGear 20P — 20 mm Miniature Precision Planetary Gearhead** — [model page](https://siggeardrive.github.io/SigGear-product-docs/products/planetary-gearboxes/20p-planetary-gearbox/?utm_source=directindustry&utm_medium=referral&utm_campaign=industry_directory&utm_content=20p_product_page), [engineering datasheet](https://siggeardrive.github.io/SigGear-product-docs/engineering-resources/20p/datasheet/), [original 2D Drawing PDF](https://siggeardrive.github.io/SigGear-product-docs/assets/downloads/20p/20P_2D_Drawing.pdf), [Full Assembly STEP reference](https://siggeardrive.github.io/SigGear-product-docs/assets/downloads/20p/20P_Full_Assembly.step), [approved original product photo](https://siggeardrive.github.io/SigGear-product-docs/assets/images/products/planetary-gearboxes/20p/20p-real-product-evidence.png). Confirm image rights and platform upload requirements before publication.
- **SigGear 32P — 32 mm Miniature Precision Planetary Gearhead** — [model page](https://siggeardrive.github.io/SigGear-product-docs/products/planetary-gearboxes/32p-planetary-gearbox/?utm_source=directindustry&utm_medium=referral&utm_campaign=industry_directory&utm_content=32p_product_page), [engineering datasheet](https://siggeardrive.github.io/SigGear-product-docs/engineering-resources/32p/datasheet/), [original 2D Drawing PDF](https://siggeardrive.github.io/SigGear-product-docs/assets/downloads/32p/32P_2D_Drawing.pdf), [Full Assembly STEP reference](https://siggeardrive.github.io/SigGear-product-docs/assets/downloads/32p/32P_Full_Assembly.step), [approved original product photo](https://siggeardrive.github.io/SigGear-product-docs/assets/images/products/planetary-gearboxes/32p/32p-real-product-evidence.png). Confirm image rights and platform upload requirements before publication.
- **SigGear 42P — 42 mm Compact Precision Planetary Gearhead** — [model page](https://siggeardrive.github.io/SigGear-product-docs/products/planetary-gearboxes/42p-planetary-gearbox/?utm_source=directindustry&utm_medium=referral&utm_campaign=industry_directory&utm_content=42p_product_page), [engineering datasheet](https://siggeardrive.github.io/SigGear-product-docs/engineering-resources/42p/datasheet/), [original 2D Drawing PDF](https://siggeardrive.github.io/SigGear-product-docs/assets/downloads/42p/42P_2D_Drawing.pdf), [Full Assembly STEP reference](https://siggeardrive.github.io/SigGear-product-docs/assets/downloads/42p/42P_Full_Assembly.step), [approved original product photo](https://siggeardrive.github.io/SigGear-product-docs/assets/images/products/planetary-gearboxes/42p/42p-real-product-evidence.png). Confirm image rights and platform upload requirements before publication.

## External publishing checkpoints

- **TraceParts:** maintain the 12 operator-supplied English URLs and their actual Product IDs/PartNumbers in `traceparts-model-urls-2026-10-14.yml`. Historical STEP AP203 download confirmation does not establish current availability. New Gearhead display names are editorial proposals only; no automatic rename/re-import or ID replacement. Confirm current links, titles, outbound tracked product links and native analytics in the publisher interface before restoring website direct links.
- **DirectIndustry:** follow up the prior exhibitor enquiry; verify the actual account and subscription before publication. Do not duplicate registration or assume any paid terms.
- **GlobalSpec:** confirm supplier account and official listing status before publishing. Use the current manufacturer identity and model master data.
- **3Dfindit / CADENAS:** use the revised onboarding brief and generated manufacturer review matrix. No external listing is claimed live without evidence.
- **Alibaba:** request a dated company-profile and verified-supplier scope review from the authorized operator / assessor. Distinguish brand/manufacturing history from legal registration date and current staffing/site figures from the date and scope of the original assessment. Do not edit or replace historical TÜV evidence.
- **Acceptance:** capture actual published URLs, operator screenshots, data revision, valid outbound links, and platform lead/analytics status; mark unavailable checks as pending. Do not infer backlinks, leads or search rankings from prepared import files.
