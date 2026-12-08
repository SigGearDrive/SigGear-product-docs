---
title: "Custom Robot Joint Actuator Development | SigGear"
description: SigGear develops custom robot joint actuators for humanoid, quadruped, robot arm and exoskeleton OEM projects. Start from a robot mechanism or STEP model, torque-speed targets, motor/controller architecture or prototype-to-volume requirements.
---

# Custom Robot Joint Actuator Development

[**7 Joint Reference Datasheets & Available CAD**](../engineering-resources/robot-joint-actuators/quick-downloads.md){ .md-button .md-button--primary }
[**12 Planetary Gearhead PDF / 2D / STEP**](../engineering-resources/planetary-gearboxes/public-cad-release-v1.md){ .md-button }
[**Motor Datasheets**](../engineering-resources/motors/index.md){ .md-button }

## “We Have a Robot Mechanism / STEP Model. Can SigGear Review a Custom Joint?”

Yes. SigGear evaluates the reducer, motor, feedback, driver and interfaces as one actuator system from a mechanism, STEP model, link geometry, torque-speed target, controller or prototype.

## Start From the Joint Requirement, Not From an Existing Actuator Model

Public joint platforms are starting points; the custom configuration must satisfy the actual mechanism and operating conditions.

[Send Your Joint Requirement](mailto:luffy@siggear.com?subject=Robot%20Joint%20and%20Compact%20Actuator%20Engineering%20Review) · [Humanoid and Bipedal Robot Joint Engineering](../applications/humanoid-robot-joint-actuators.md) · [Request Engineering Review](mailto:luffy@siggear.com?subject=SigGear%20Engineering%20Inquiry)

## What Can SigGear Supply?

Reducer-only, motor + reducer assembly, planetary or cycloidal joint module, or an integrated drive with configuration-specific feedback and control. [Geared hub motors and mobile drive systems](../products/hub-gear-motors/index.md) can also be reviewed for wheel-drive projects. Agree on the mechanical, electrical and software interface responsibilities and the exact supply scope before quotation.

## Project-Specific and OEM Development

OEM review covers torque-speed cycle, packaging, interfaces, electronics and production plan. Confirm sample quantity, expected annual volume, target cost, validation criteria, tooling needs and delivery schedule where known; feasibility and pricing remain project-specific.

## What the Engineering Review Starts With

Send robot/joint position, payload/link mass, center of gravity, link length, continuous/peak torque and duration, speed/cycle, envelope/weight, radial/axial/overturning loads, voltage/current limits, feedback, control and quantities.

## Planetary, Cycloidal or Another Joint Architecture?

Compare torque/speed, diameter/thickness, motor/ratio, efficiency, backlash, external loads, thermal behavior, noise, backdrivability/holding, control and production constraints.

[Planetary vs Cycloidal Selection Guide](../selection-guides/planetary-vs-cycloidal-robot-joint.md) · [Integrated Joint vs Motor + Gearhead](../selection-guides/integrated-robot-joint-vs-motor-gearhead.md) · [Custom Planetary Gearhead Engineering](custom-planetary-gearbox.md) · [Custom Cycloidal Transmission Engineering](custom-cycloidal-transmission.md)

## Existing Planetary Joint Reference Platforms

Public reference configurations; changes to ratio, motor, envelope, interface, housing, feedback/driver or cables require system review.

| Reference model | Transmission | Published rated torque | Published peak torque | Published rated output speed |
| --- | --- | ---: | ---: | ---: |
| [SG-6010C](../products/robot-joint-actuators/sg6010c.md) | Planetary | 6 Nm | 18 Nm | 310 rpm |
| [SG-6010D](../products/robot-joint-actuators/sg6010d.md) | Planetary | 16 Nm | 50 Nm | 100 rpm |
| [SG-6010HB](../products/robot-joint-actuators/sg6010hb.md) | Planetary | 6 Nm | 18 Nm | 310 rpm |
| [SG-8021](../products/robot-joint-actuators/sg8021.md) | Planetary | 10 Nm | 30 Nm | 160 rpm |

SG-6010HB is a separate catalogue reference (Ø67 mm nominal); its 2D and STEP are not approved for public release. [All seven reference models and available files](../engineering-resources/robot-joint-actuators/quick-downloads.md).

## Existing Cycloidal Joint Reference Platforms

Published values apply only to the listed models; custom variants require engineering confirmation.

| Reference model | Transmission | Published rated torque | Published peak torque | Published rated output speed |
| --- | --- | ---: | ---: | ---: |
| [CPM-80-25](../products/cycloidal-joint-modules/cpm80-25.md) | Cycloidal pinwheel | 10 Nm | 50 Nm | 120 rpm |
| [CPM-100-25](../products/cycloidal-joint-modules/cpm100-25.md) | Cycloidal pinwheel | 25 Nm | 75 Nm | 60 rpm |
| [CPM-78-39](../products/cycloidal-joint-modules/cpm78-39.md) | Cycloidal pinwheel | 20 Nm | 52 Nm | 48 rpm |

## SG-6010C as a Public Engineering Reference

Public datasheet, interface and simplified STEP. Driver-equipped CAN, USB Type-C, position/velocity/torque control and encoder features require quoted hardware/firmware confirmation.

[View SG-6010C](../products/robot-joint-actuators/sg6010c.md) · [View SG-6010C Datasheet](../engineering-resources/sg6010c/datasheet.md) · [View SG-6010C Mechanical Interface](../engineering-resources/sg6010c/mechanical-interface.md)

## CPM-80-25 as a Public Cycloidal Reference

Public datasheet, interface, STEP and measured performance. Released test observations are not universal continuous ratings.

[View CPM-80-25](../products/cycloidal-joint-modules/cpm80-25.md) · [View CPM-80-25 Measured Performance Data](../engineering-resources/cpm80-25/performance-test-data.md)

## What Can Be Reviewed in a Custom Joint Project

Review the following items as a system; changes affect torque, speed, thermal behavior, mass, efficiency, life, control and cost.

| Engineering area | Examples |
| --- | --- |
| Transmission | planetary or cycloidal structure, ratio and gearbox architecture |
| Motor | motor type, speed, power, torque constant and mechanical interface where applicable |
| Packaging | outer diameter, axial thickness, housing and total joint envelope |
| Output | flange, shaft, locating feature and robot-side mounting interface |
| Feedback | Hall / encoder arrangement supported by the selected configuration |
| Driver | integrated or external driver architecture |
| Control | position, velocity or torque control where supported by the selected driver |
| Communication | CAN, RS485 or other supported project-specific interface |
| Safety | brake, power-off behavior and mechanical stops where required |
| Mechanical load | radial, axial and overturning load review |
| Integration | cables, connectors, housing and assembly arrangement |

## If You Do Not Know the Required Joint Torque

Send payload, link mass/length, center of gravity, acceleration, external force, joint angle, cycle and gravity orientation. Estimate gravity, acceleration and external-force torque before selection.

[Open the Robot Joint Actuator Selection Guide](../selection-guides/robot-joint-actuator-selection-guide.md)

## If You Have a Motor or Controller Already

Send motor drawing/shaft, speed/voltage/power, current limit, encoder, communication, space and output torque/speed.

[Motor + Gearbox Integration Engineering](motor-gearbox-integration.md) · [CAN, Encoder & Driver Guide](../selection-guides/robot-joint-can-encoder-driver-selection.md) · [Prototype → Design-In → Production](prototype-to-production.md) · [Open the Engineering Center](../engineering-center/index.md)

## Robot and AI Hardware Applications

Humanoids, quadrupeds, robot arms, exoskeletons, rehabilitation, service robotics, grippers and compact automation; potential applications, not customer cases.

[Browse Micro Gear Motors](../products/micro-gear-motors/index.md) · [Robot Gripper and Dexterous-Hand Applications](../applications/robot-gripper-gear-motors.md)

## Engineering Development Path

**Requirement/CAD → Torque and motion → Architecture → Motor/control → Interface → Drawing → Prototype → Representative test → Refinement → Design freeze → Pilot → Production.**

[Sample Validation](../engineering-center/sample-validation-workflow.md) · [Design-In Checklist](../engineering-center/design-in-checklist.md) · [Pilot Preparation](../engineering-center/pilot-preparation-review.md) · [Production Release Review](../engineering-center/production-release-review.md) · [OEM Volume Manufacturing & Delivery](oem-volume-manufacturing-delivery.md)

[Manufacturing & Quality Evidence](../company/manufacturing-and-quality-evidence.md) · [Testing & Validation Evidence](../engineering-center/testing-and-validation-evidence.md). Reference assets and successful sample tests do not automatically establish production approval.

## What to Send First

Robot type/joint position, load/link geometry, torque/speed, envelope, voltage, motor/controller, encoder/communication, cycle, prototype and production quantity.

## Confidential Robotics Projects

Customer CAD and proprietary robotics projects remain confidential. Released reference data can support initial evaluation. [Arrange confidentiality & NDA](confidential-engineering.md) before sharing protected files.

## Discuss Your Robot Joint Project

Email your joint requirement or CAD.

[luffy@siggear.com](mailto:luffy@siggear.com) · [Request Engineering Review](mailto:luffy@siggear.com?subject=SigGear%20Engineering%20Inquiry) · [Send Your Joint Requirement](mailto:luffy@siggear.com?subject=Robot%20Joint%20and%20Compact%20Actuator%20Engineering%20Review)
