# SigGear — 12-industry / 34-application content audit

Date: 2026-12-24

Scope: GitHub engineering documentation under `docs/applications/`. Preserve the original 12 first-level industry headings in order. The 34 linked application pages are **engineering reference scenarios**, not 34 verified customer cases or production certifications.

## Decision boundaries

- **Keep:** distinct technical intent and relevant approved product/CAD documentation.
- **Keep and strengthen:** strategically relevant industry or application whose existing page is short. Add authentic, approved engineering evidence only when available.
- **Consolidation candidate:** short, mostly template-based product tables and generic application notes overlapping another page. Consolidation is **not a confirmed indexing failure or permission to delete**.
- No public application URL may be removed solely because Search Analytics shows no impressions. Before deletion, confirm the actual URL Inspection result, existing requests, current internal/external links, and replacement target. Preserve technical facts; update links and implement a tested redirect if retired.
- Read-only Google Search Console Search Analytics cannot establish per-URL indexed / not-indexed status. Avoid publishing private GSC click, impression, indexing or lead figures in this public repository.
- Do not alter approved PDF/2D/STEP mappings or existing model-specific ratings.
- The application index retains 12 sectors and all 34 links during this audit phase, so there are no broken bookmarks or industry gaps.

## Application-level content review

| # | Sector | Application URL | Content decision |
| ---: | --- | --- | --- |
| 1 | Embodied Robotics | [`humanoid-robot-joint-actuators`](../../docs/applications/humanoid-robot-joint-actuators.md) | Keep |
| 2 | Embodied Robotics | [`quadruped-robot-joint-gearboxes`](../../docs/applications/quadruped-robot-joint-gearboxes.md) | Keep |
| 3 | Embodied Robotics | [`robot-gripper-gear-motors`](../../docs/applications/robot-gripper-gear-motors.md) | Keep |
| 4 | Embodied Robotics | [`robotic-arm-joint-actuators`](../../docs/applications/robotic-arm-joint-actuators.md) | Keep |
| 5 | Embodied Robotics | [`micro-robotics-gear-motors`](../../docs/applications/micro-robotics-gear-motors.md) | Keep and strengthen |
| 6 | Powered Exoskeletons | [`exoskeleton-joint-actuators`](../../docs/applications/exoskeleton-joint-actuators.md) | Keep |
| 7 | Industrial Automation | [`agv-amr-wheel-drive-gearboxes`](../../docs/applications/agv-amr-wheel-drive-gearboxes.md) | Keep |
| 8 | Industrial Automation | [`industrial-automation-servo-planetary-gearboxes`](../../docs/applications/industrial-automation-servo-planetary-gearboxes.md) | Keep |
| 9 | Industrial Automation | [`laboratory-automation-diagnostic-equipment-gear-motors`](../../docs/applications/laboratory-automation-diagnostic-equipment-gear-motors.md) | Keep and strengthen |
| 10 | Industrial Automation | [`semiconductor-electronics-inspection-equipment-gear-motors`](../../docs/applications/semiconductor-electronics-inspection-equipment-gear-motors.md) | Keep and strengthen |
| 11 | Industrial Automation | [`packaging-labeling-conveyor-gear-motors`](../../docs/applications/packaging-labeling-conveyor-gear-motors.md) | Consolidation candidate |
| 12 | Industrial Automation | [`office-automation-business-equipment-gear-motors`](../../docs/applications/office-automation-business-equipment-gear-motors.md) | Consolidation candidate |
| 13 | Industrial Automation | [`pump-valve-fluid-control-gear-motors`](../../docs/applications/pump-valve-fluid-control-gear-motors.md) | Keep and strengthen |
| 14 | Specialized Industries | [`precision-instruments-optical-mechanisms`](../../docs/applications/precision-instruments-optical-mechanisms.md) | Keep and strengthen |
| 15 | Medical Devices | [`medical-device-micro-gear-motors`](../../docs/applications/medical-device-micro-gear-motors.md) | Keep and strengthen |
| 16 | Mobility & Transportation | [`powered-wheelchair-hub-motor-drive`](../../docs/applications/powered-wheelchair-hub-motor-drive.md) | Keep |
| 17 | Mobility & Transportation | [`automotive-vehicle-small-motion-gear-motors`](../../docs/applications/automotive-vehicle-small-motion-gear-motors.md) | Consolidation candidate |
| 18 | Power Tools | [`powered-screwdriver-planetary-gearbox`](../../docs/applications/powered-screwdriver-planetary-gearbox.md) | Keep |
| 19 | Lawn & Garden Robotics | [`robotic-lawn-mower-wheel-drive`](../../docs/applications/robotic-lawn-mower-wheel-drive.md) | Keep |
| 20 | Lawn & Garden Robotics | [`electric-pruning-shears-planetary-gearbox`](../../docs/applications/electric-pruning-shears-planetary-gearbox.md) | Keep |
| 21 | Low-Altitude Aviation & Aerial Systems | [`optical-imaging-camera-module-gear-motors`](../../docs/applications/optical-imaging-camera-module-gear-motors.md) | Keep and strengthen |
| 22 | Smart Home | [`electric-curtain-blind-window-opener-gear-motors`](../../docs/applications/electric-curtain-blind-window-opener-gear-motors.md) | Keep |
| 23 | Smart Home | [`smart-toilet-bidet-planetary-gear-motors`](../../docs/applications/smart-toilet-bidet-planetary-gear-motors.md) | Keep |
| 24 | Smart Home | [`smart-pet-feeder-litter-box-planetary-gearheads`](../../docs/applications/smart-pet-feeder-litter-box-planetary-gearheads.md) | Keep and strengthen |
| 25 | Smart Home | [`access-control-smart-lock-security-gear-motors`](../../docs/applications/access-control-smart-lock-security-gear-motors.md) | Keep and strengthen |
| 26 | Smart Home | [`consumer-appliance-home-device-gear-motors`](../../docs/applications/consumer-appliance-home-device-gear-motors.md) | Consolidation candidate |
| 27 | Smart Home | [`furniture-seating-adjustable-mechanism-gear-motors`](../../docs/applications/furniture-seating-adjustable-mechanism-gear-motors.md) | Consolidation candidate |
| 28 | Smart Home | [`hvac-smart-vent-damper-gear-motors`](../../docs/applications/hvac-smart-vent-damper-gear-motors.md) | Consolidation candidate |
| 29 | Smart Home | [`smart-hardware-gear-motors`](../../docs/applications/smart-hardware-gear-motors.md) | Consolidation candidate |
| 30 | Smart Agriculture | [`agriculture-outdoor-equipment-gear-motors`](../../docs/applications/agriculture-outdoor-equipment-gear-motors.md) | Keep and strengthen |
| 31 | Other Industries | [`food-beverage-coffee-equipment-gear-motors`](../../docs/applications/food-beverage-coffee-equipment-gear-motors.md) | Consolidation candidate |
| 32 | Other Industries | [`vending-dispensing-kiosk-gear-motors`](../../docs/applications/vending-dispensing-kiosk-gear-motors.md) | Consolidation candidate |
| 33 | Other Industries | [`energy-battery-charging-equipment-actuators`](../../docs/applications/energy-battery-charging-equipment-actuators.md) | Consolidation candidate |
| 34 | Other Industries | [`stage-lighting-display-signage-gear-motors`](../../docs/applications/stage-lighting-display-signage-gear-motors.md) | Consolidation candidate |

## Rationales for the consolidation queue

- **Industrial Automation**: packaging/labeling and office paper feed are concise application analogies with a 3-model downloadable table. Consider folding their distinct mechanics (roller pull, speed, jam recovery) into an OEM automation review page while keeping original source/reference boundaries.
- **Mobility & Transportation**: automotive auxiliary flaps/covers are a short candidate-gearhead scenario without model-specific automotive qualification. Do not misrepresent this as an automotive-certified design.
- **Smart Home**: appliance lids, adjustable furniture, HVAC dampers and generic smart-hardware latches share nearly identical structure and reference tables. Review overlap with the retained smart-lock, curtain and other relevant landing pages.
- **Other Industries**: coffee, vending, charging latches and stage-lighting entries are all short candidate-selection pages; ensure the "Other Industries" sector retains representative technical context before consolidating anything.
- **Strategic zero-visibility pages**: medical auxiliary equipment, laboratory automation, semiconductor inspection, fluid-control mechanisms, optical instruments, aerial imaging, micro robotics, smart pet devices, smart locks, and smart agriculture remain useful as sector/application examples, even without an observed Search Analytics record. Improve specificity with nonconfidential engineering inputs rather than inventing case studies.
- **Core robotics and actual released model pages** remain linked to real datasheets and available CAD; prioritize technical clarity and inquiry conversion, not extra keyword pages.

## Publishing and deletion gate

1. Use property `https://siggeardrive.github.io/SigGear-product-docs/` in Google's URL Inspection to verify each consolidation candidate's true indexing state; Search Analytics alone is insufficient.
2. Cross-check actual referral/engagement traffic in connected analytics if available. Zero Google clicks is not proof of zero traffic from every channel.
3. Check bookmarks/inbound links and all repository references, including `mkdocs.yml`, application directory, approved datasheets and scripts.
4. For each approved deletion, move its unique mechanism note and file references into a suitable retained page, update internal links, introduce a tested redirect, and then delete its original Markdown source from the same PR.
5. Run repository validation and public deploy checks. Do not delete 12 sector headings or alter the historical company-experience positioning.


## Round 2 — eight Smart Home / Other Industries mechanism notes migrated to sector overview

The 2026-12-24 directory refresh added concise engineering scope notes under **Smart Home** and **Other Industries**, preserving distinct application requirements without generating more thin SEO landing pages. Original 8 reference URLs and approved model PDF/2D/STEP links remain published pending confirmed URL Inspection and approved redirect planning.

| Existing reference page | Sector destination carrying the unique mechanism requirement | Source-specific checks preserved in the sector overview | Additional internal backlink review before eventual retirement |
| --- | --- | --- | --- |
| `applications/consumer-appliance-home-device-gear-motors/` | `applications/#smart-home` (section) | Lid hinge or rotary-valve breakaway torque, current-limited end stops | Smart toilet, smart pet, curtain and 16P reference pages |
| `applications/furniture-seating-adjustable-mechanism-gear-motors/` | `applications/#smart-home` | Screw lead, stroke, holding and obstacle protection | 20P and 42P product references |
| `applications/hvac-smart-vent-damper-gear-motors/` | `applications/#smart-home` | Seal torque, fail-state, separate fire/smoke compliance | 16P and 22P references, SEO architecture maps |
| `applications/smart-hardware-gear-motors/` | `applications/#smart-home` | Battery release, peak current and sound limits | Smart lock and 16P references |
| `applications/food-beverage-coffee-equipment-gear-motors/` | `applications/#other-industries` | Jam torque and incremental adjustment | 20P and 22P references |
| `applications/vending-dispensing-kiosk-gear-motors/` | `applications/#other-industries` | Blocked-product recovery and cycle life | 32P reference |
| `applications/energy-battery-charging-equipment-actuators/` | `applications/#other-industries` | Safe load release and emergency release | 24P reference |
| `applications/stage-lighting-display-signage-gear-motors/` | `applications/#other-industries` | Inertia, thermal/cable loads and overhead-load safety | 24P reference |

**Not yet a deletion release.** Before retiring any of the eight old URLs, confirm its Google indexed status and request history, validate its non-Google referral/lead value, update all backlinks and MkDocs navigation, and introduce a tested redirect to a relevant retained URL. Keep the twelve industry headings, safeguard the engineering downloads, and update the repository's current 34-application validator in the same reviewed deletion PR. Do not remove an entire sector without providing an equivalent substantive landing context.


## Draft retirement proposal — eight application references (NOT DEPLOYED)

As of 2026-12-24, 8 proposed legacy article URLs are staged for retirement in a separate, **unmerged draft PR**, reducing 34 to 26 active reference articles but preserving all 12 original sector groups and approved CAD/download files. Application-specific mechanism requirements have already been carried into the Smart Home and Other Industries text in the sector hub.

Proposed old canonical URL paths: `/applications/consumer-appliance-home-device-gear-motors/`, `/applications/furniture-seating-adjustable-mechanism-gear-motors/`, `/applications/hvac-smart-vent-damper-gear-motors/`, `/applications/smart-hardware-gear-motors/`, `/applications/food-beverage-coffee-equipment-gear-motors/`, `/applications/vending-dispensing-kiosk-gear-motors/`, `/applications/energy-battery-charging-equipment-actuators/`, `/applications/stage-lighting-display-signage-gear-motors/`.

All 8 have zero observed Google Search Console click/impression rows in the checked window, but **this does not prove they are unindexed**, and non-Google referral/lead traffic is not available from the currently connected tools. Google URL Inspection is blocked by current account permissions. **Do not merge without index inspection and lead/backlink review.**

This branch removes the old Markdown source, adds MkDocs static HTML redirect stubs toward `/applications/`, preserves necessary previous `/Applications/...` aliases, updates 15 model/application contextual hyperlinks, and updates application-count tests. GitHub Pages **does not issue true server-side HTTP 301 responses** for these generated static redirects. For any SEO-significant indexed URL, use a hosting solution that supports real 301 if required rather than assuming MkDocs client-side redirect is equivalent.

Keep the 12 industry headings and ensure all existing PDF, 2D and STEP files, model data, internal links, 26 surviving page URLs and generated redirect paths pass automated checks before release.
