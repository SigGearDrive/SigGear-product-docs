---
title: Custom Cycloidal Gearbox & Reducer Engineering | SigGear
description: Custom cycloidal gearbox and reducer engineering for compact robot joints, motor integration, mechanical interfaces, prototypes and design refinement.
---

# Custom Cycloidal Transmission Engineering

## Start From the Joint Requirement, Not the Transmission Assumption

Send continuous/peak torque and duration, speed, diameter/thickness, external loads, motor, duty, backlash/positioning, driver/encoder/communication and prototype/production quantities.

[Send Your Joint Requirement](mailto:luffy@siggear.com?subject=Custom%20Cycloidal%20Transmission%20Engineering%20Review) · [Request Engineering Review](mailto:luffy@siggear.com?subject=SigGear%20Engineering%20Inquiry)

## When a Cycloidal Structure May Be Worth Evaluating

Consider cycloidal for compact high-torque rotary joints; compare torque-speed cycle, peak duration, envelope, radial/axial loads, efficiency, backlash, thermal behavior and control before selecting.

## Common Custom Cycloidal Project Situations

### The current catalog joint does not fit

Review diameter/thickness, mounting/locating features, output interface, rear housing, connector and driver/encoder.

### The motor or controller is already selected

Send motor drawing, voltage, speed, current/power, shaft/mounting, driver, encoder, communication and assembly envelope.

### The customer needs the reducer or mechanical module only

Reducer-only, customer motor/control or integrated drive: confirm supply scope for the selected platform.

### The torque requirement is known but the architecture is not

Compare architectures against torque, speed, envelope and representative operating conditions.

## Existing SigGear Cycloidal Reference Platforms

Published model values do not apply to custom configurations without confirmation.

| Reference model | Published transmission | Published reference data |
| --- | --- | --- |
| [CPM-80-25](../products/cycloidal-joint-modules/cpm80-25.md) | Cycloidal pinwheel, 25:1 | 80 mm OD, 10 Nm rated torque, 50 Nm peak torque, 120 rpm rated output speed |
| [CPM-100-25](../products/cycloidal-joint-modules/cpm100-25.md) | Cycloidal pinwheel, 25:1 | 100 mm OD, 25 Nm rated torque, 75 Nm peak torque, 60 rpm rated output speed |
| [CPM-78-39](../products/cycloidal-joint-modules/cpm78-39.md) | Cycloidal pinwheel, 39:1 | 78.7 mm OD, 20 Nm rated torque, 52 Nm peak torque, 48 rpm rated output speed |

## CPM-80-25 as a Public Engineering Reference

![CPM-80-25 without integrated driver — public reference image](../assets/images/products/cycloidal-joint-modules/cpm80-25/cpm80-25-no-driver-output-angle.webp){ width="420" loading="lazy" }

*Public reference: CPM-80-25, without integrated driver.*

Datasheet, mechanical interface, simplified STEP (with/without driver) and measured performance data are released. Test points at 24/36/48 V are not continuous ratings. Published rated torque: **10 Nm**; peak: **50 Nm**. Confirm current limits, duty, peak duration, temperature and installation.

[View CPM-80-25](../products/cycloidal-joint-modules/cpm80-25.md) · [View CPM-80-25 Datasheet](../engineering-resources/cpm80-25/datasheet.md) · [View Mechanical Interface](../engineering-resources/cpm80-25/mechanical-interface.md) · [View Measured Performance Data](../engineering-resources/cpm80-25/performance-test-data.md)

## What Can Be Reviewed for a Custom Project

Review the following configuration-dependent parameters together; changes can affect performance, life, thermal limits and cost.

| Engineering area | Examples |
| --- | --- |
| Transmission | ratio and cycloidal structure based on the selected platform |
| Motor integration | motor size, speed, shaft, mounting and electrical constraints |
| Packaging | outer diameter, axial thickness, housing and installation envelope |
| Output interface | mounting pattern, flange, locating feature and customer-side mechanical interface |
| Feedback / control | Hall / encoder / driver configuration where supported by the selected platform |
| Communication | CAN or RS485 where supported by the selected driver configuration |
| Performance target | torque, speed, backlash, external loads and duty cycle |
| Assembly | cable, connector and rear-housing arrangement where applicable |

## Integrated Driver or External Driver?

**CPM-80-25 / CPM-100-25:** with or without integrated driver; confirm encoder, communication and connectors. **CPM-78-39:** standard Hall sensors, no standard integrated driver or absolute encoder. Do not generalize CAN, RS485 or closed-loop control.

## What to Send First

Application, continuous/peak torque and duration, speed, envelope, external loads, motor/control, duty, feedback/communication, prototype and volume requirements.

## Engineering Development Path

**Requirement → Feasibility → Architecture → Motor/interface → Drawing → Prototype → Test → Refinement → Design confirmation → Pilot → Production.**

## Applications

Humanoid and quadruped robots, arms, exoskeletons, rehabilitation and compact rotary axes. Potential applications, not public customer cases.

## Confidential Custom Projects

Confidential customer designs are not published; released CAD, interfaces and test data are public reference evidence.

## Not Sure Whether to Use Planetary or Cycloidal?

Share torque, speed, space and application before selecting transmission architecture.

[Open Custom Precision Transmission Engineering](index.md) · [View Custom Planetary Gearhead Engineering](custom-planetary-gearbox.md)

## Discuss Your Cycloidal Transmission Project

Email the requirements already available.

[luffy@siggear.com](mailto:luffy@siggear.com) · [Request Engineering Review](mailto:luffy@siggear.com?subject=SigGear%20Engineering%20Inquiry) · [Send Your Joint Requirement](mailto:luffy@siggear.com?subject=Custom%20Cycloidal%20Transmission%20Engineering%20Review)
