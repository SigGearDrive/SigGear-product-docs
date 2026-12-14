---
title: How to Evaluate a Robot Joint Actuator Supplier | STEP, Torque & Control | SigGear
description: Procurement and engineering checklist for evaluating robot joint actuator suppliers. Compare model-specific datasheets, torque ratings, STEP files, 2D drawings, encoder, driver, communication, external loads and prototype validation.
---

# How to Evaluate a Robot Joint Actuator Supplier

Evaluate the exact configuration, released technical data, interfaces, electronics and path to prototype validation and controlled production.

## Supplier Evaluation Checklist

| Area | What to request or confirm |
| --- | --- |
| Product identity | Exact model and configuration being quoted |
| Torque | Continuous torque, peak torque, peak duration and test / operating condition |
| Speed | Rated and maximum output speed at the relevant operating point |
| Size | Complete OD, thickness / length, weight and connector envelope |
| Mechanical interface | Output flange / shaft, locating features, mounting pattern and datums |
| CAD | STEP model for packaging and design-in |
| 2D drawing | Interface dimensions, revision status and whether it is a reference or controlled drawing |
| External loads | Radial, axial and overturning load limits where applicable |
| Encoder | Exact encoder / feedback configuration and resolution if published |
| Driver | Integrated or external driver and the quoted hardware / firmware version |
| Communication | CAN, RS485, EtherCAT or another interface for the quoted configuration |
| Thermal / duty cycle | Continuous operation, hold time, peak events and cooling condition |
| Prototype path | Sample availability, validation plan and engineering review |
| Production path | Configuration freeze, controlled drawing and change-control process |

A supplier should not be assumed to support a function simply because another model in the same family supports it.

**Evaluating a custom engineering partner?** [Joint R&D pathway](../custom-engineering/custom-robot-joint-rd-manufacturing.md) · [Actual prototype validation approach](../engineering-center/robot-joint-prototype-validation.md) · [Manufacturing readiness](../custom-engineering/robot-joint-dfm-oem-manufacturing.md).

## Public Engineering Files Matter

Check model datasheet, 2D, STEP, rated/peak definitions, electronics, available test data and engineering contact. Public CAD supports layout, not final production approval.

## SigGear Public Robot Joint References

Public planetary and cycloidal joint reference platforms; confirm configuration-specific ratings and electronics.

[**7 Joint Reference Datasheets & Available CAD**](../engineering-resources/robot-joint-actuators/quick-downloads.md){ .md-button .md-button--primary }

### Planetary actuator references

- [SG-6010C](../products/robot-joint-actuators/sg6010c.md)
- [SG-6010D](../products/robot-joint-actuators/sg6010d.md)
- [SG-8021](../products/robot-joint-actuators/sg8021.md)
- [SG-6010HB](../products/robot-joint-actuators/sg6010hb.md) — separate PDF-only reference; no public original 2D/STEP

### Cycloidal joint references

- [CPM-78-39](../products/cycloidal-joint-modules/cpm78-39.md)
- [CPM-80-25](../products/cycloidal-joint-modules/cpm80-25.md)
- [CPM-100-25](../products/cycloidal-joint-modules/cpm100-25.md)

These are public reference platforms. Their published ratings and electronics must not be transferred to a different custom configuration without confirmation.

## Manufacturing and Test Evidence

Request real production and inspection evidence, applicable quality-system documents, exact sample/configuration test records, acceptance criteria and a production release plan. Equipment photographs and catalogue ratings do not prove application-specific performance or certification.

[Manufacturing & Quality Evidence](../company/manufacturing-and-quality-evidence.md) · [Released Test Records](../engineering-center/testing-and-validation-evidence.md#released-public-test-records) · [Certification & Factory Verification](../company/certifications.md) · [OEM Volume Manufacturing & Delivery](../custom-engineering/oem-volume-manufacturing-delivery.md).

## Questions for the Supplier Before Ordering a Prototype

Confirm exact quoted variant; continuous/peak torque, duration and duty/thermal conditions; matching STEP and 2D revision; encoder, integrated/external driver, protocol, current/voltage limits, external loads, validation and production release.

## Supplier Comparison: Keep the Boundary Conditions Equal

Compare continuous with continuous torque, complete with complete actuator weight, matching driver configuration and drawing release status, rated loaded speed with rated loaded speed.

## If the Joint Architecture Is Not Decided Yet

Compare complete joint requirements using these engineering references:

[Planetary vs Cycloidal Reducer for Robot Joints](planetary-vs-cycloidal-robot-joint.md){ .md-button }

[Integrated Robot Joint vs Motor + Gearhead](integrated-robot-joint-vs-motor-gearhead.md){ .md-button }

[Robot Joint CAN, Encoder & Driver Guide](robot-joint-can-encoder-driver-selection.md){ .md-button }

## Start a Supplier / Engineering Review

Send torque, speed, envelope, voltage, loads, feedback/communication and prototype quantity.

**Luffy Wang**  
International Sales / Sales Engineer, SigGear

[luffy@siggear.com](mailto:luffy@siggear.com)

[Request CAD, Sample or Engineering Review](mailto:luffy@siggear.com?subject=SigGear%20Engineering%20Inquiry){ .md-button .md-button--primary }
