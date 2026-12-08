---
title: Planetary vs Cycloidal Reducer for Robot Joints | SigGear
description: Compare planetary and cycloidal reducer architectures for robot joints by torque, speed, ratio, packaging, backlash, external loads, efficiency, thermal behavior and control integration.
---

# Planetary vs Cycloidal Reducer for Robot Joints

Compare the actual torque-speed cycle, ratio, envelope, loads, backlash, thermal conditions, backdrivability, motor/control and prototype constraints. Neither architecture is universally better.

[planetary robot joint actuators](../products/robot-joint-actuators/index.md)

[cycloidal joint modules](../products/cycloidal-joint-modules/index.md)

## Quick Comparison

| Engineering question | Planetary architecture | Cycloidal architecture |
| --- | --- | --- |
| Transmission layout | Coaxial multi-gear planetary stages | Eccentric cycloidal reduction with output mechanism |
| Ratio strategy | Ratio depends on stage count and available gear combinations | Ratio depends on the cycloidal mechanism and selected design |
| Torque density | Depends strongly on frame size, stages, materials and bearings | Can be attractive where high reduction and compact joint packaging are required |
| Backlash | Must be checked for the exact gearhead or actuator configuration | Must be checked for the exact cycloidal module and preload / assembly condition |
| Efficiency | Depends on ratio, stage count, speed, lubrication and load | Depends on reduction mechanism, bearings, contact conditions, speed and load |
| External loads | Check output bearing and housing ratings | Check output bearing and housing ratings |
| Backdrivability | Configuration-dependent | Configuration-dependent |
| Noise / vibration | Depends on gear geometry, speed, load and assembly | Depends on eccentric mechanism, bearings, speed, load and assembly |
| Motor / driver integration | Can be gearbox-only, motor + gearbox, or integrated actuator | Can be reducer-centered or integrated joint module depending on the platform |

Do not select a transmission architecture from one row alone.

## When a Planetary Solution Is Worth Evaluating

Coaxial compact design, broad ratio/frame options, existing motor, gearhead-only or integrated assembly, small hands/grippers and auxiliary axes. SigGear public references: 8P–42P and planetary joint actuators.

[Browse 8–42 mm Planetary Gearheads](../products/planetary-gearboxes/8-42mm-planetary-gear-reducer.md){ .md-button .md-button--primary }

[Browse Planetary Robot Joint Actuators](../products/robot-joint-actuators/index.md){ .md-button }

## When a Cycloidal Solution Is Worth Evaluating

Compact high reduction, joint-specific load path, integrated bearings/motor/electronics. CPM-78-39, CPM-80-25 and CPM-100-25 ratings apply to their listed configurations.

[Browse Cycloidal Joint Modules](../products/cycloidal-joint-modules/index.md){ .md-button .md-button--primary }

## What to Compare Before Choosing

### 1. Continuous and Peak Torque

Compare continuous torque, peak torque, duration and repetition under equivalent duty.

### 2. Output Speed

Confirm rated/maximum speed at required torque; maximum torque and speed may not coincide.

### 3. Installation Envelope

Compare installed diameter, thickness, motor length, output, connectors, driver and cable bend radius.

### 4. External Loads

Check radial, axial and overturning loads against the bearing/housing arrangement.

### 5. Backlash, Accuracy and Repeatability

Different specifications: use exact configuration and test-method values.

### 6. Backdrivability and Holding Behavior

Depends on ratio, friction, preload, cogging, brake, lubrication and mechanism; test the actual joint.

### 7. Thermal and Duty Cycle

Specify motion/hold/peak/rest cycles, ambient temperature and cooling path.

### 8. Encoder, Driver and Communication

Confirm motor/output feedback, integrated/external driver and CAN/RS485/EtherCAT for the selected hardware.

## SigGear Public Reference Platforms

For planetary joint evaluation, start with the [planetary actuator product table](../products/robot-joint-actuators/index.md).

For cycloidal joint evaluation, start with the [cycloidal joint-module product table](../products/cycloidal-joint-modules/index.md).

Seven planetary and cycloidal reference models are listed, including [SG-6010HB](../products/robot-joint-actuators/sg6010hb.md) (PDF-only, 2D/STEP not approved for public release). Available 2D references and original STEP files for the released configurations are collected here:

[Robot Joint Datasheets & CAD Downloads](../engineering-resources/robot-joint-actuators/quick-downloads.md){ .md-button .md-button--primary }

## What to Send for an Architecture Review

Send robot/joint, continuous/peak torque and duration, rated/max speed, diameter/thickness, external loads, voltage/current limits, feedback/communication, brake/power-off needs and prototype/volume quantities. CAD or concept is sufficient to start.

**Contact:** Luffy Wang · International Sales / Sales Engineer, SigGear · luffy@siggear.com

[Robot Joint Actuator Selection Guide](robot-joint-actuator-selection-guide.md){ .md-button }

[Custom Robot Joint Development](../custom-engineering/robot-joint-actuator-development.md){ .md-button }

[Request Engineering Review](mailto:luffy@siggear.com?subject=SigGear%20Engineering%20Inquiry){ .md-button .md-button--primary }
