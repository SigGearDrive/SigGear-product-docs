---
title: Robot Joint CAN, Encoder & Driver Selection Guide | SigGear
description: Engineering checklist for robot joint actuator CAN, encoder, driver and feedback requirements. Clarify control architecture before requesting a joint actuator quotation or prototype.
---

# Robot Joint CAN, Encoder & Driver Selection Guide

Match electronics to the exact joint hardware and controller. CAN, RS485, EtherCAT, integrated driver and absolute encoder are not universal standard features.

## Start With the Control Architecture

Confirm main controller, driver, motor/output feedback, bus, control mode, bus voltage and continuous/peak current limits.

## Encoder Questions

Hall commutation, motor/output encoder, single/multi-turn absolute or incremental feedback, redundancy, resolution and electrical interface. Check packaging, wiring, calibration and driver compatibility.

## Driver Questions

Integrated/external driver; position, velocity, torque/current control; FOC or other method; current/voltage limits, regenerative energy and PC tools. Confirm hardware and firmware before prototype release.

## Communication Questions

CAN, RS485, EtherCAT, USB debugging or other interface: define protocol, topology, update rate, cable length, connectors, controller compatibility and control modes.

## Why “Supports CAN” Is Not Enough

Confirm physical CAN availability, message/protocol set, modes, fixed/configurable protocol, encoder/driver version, voltage/current limits, documentation and commissioning tool.

## SigGear Product References

Optional/project-specific interfaces remain non-standard until confirmed in the quotation.

**Confirmed driver-platform references (driver-equipped configurations only):** [SG-6010D](../engineering-resources/sg6010d/driver-communication.md) · [SG-6010HB](../engineering-resources/sg6010hb/driver-communication.md). The documented SG6010 platform uses a 16-bit single-turn absolute encoder and supports CAN Simple and CANopen; RS485 Modbus RTU requires the corresponding interface hardware. EtherCAT, a second encoder, brake hardware, cables and firmware remain configuration-specific. The driver's electrical limits are not the actuator's continuous torque or current ratings.

[CPM-100-25 dual-encoder configuration](../engineering-resources/cpm100-25/dual-encoder-variant.md) is a separate mechanical/electrical variant; do not transfer its interface or the SG6010 driver specifications to other joint models.

[Planetary Robot Joint Actuators](../products/robot-joint-actuators/index.md){ .md-button .md-button--primary }

[Cycloidal Joint Modules](../products/cycloidal-joint-modules/index.md){ .md-button }

[Robot Joint Datasheets & CAD](../engineering-resources/robot-joint-actuators/quick-downloads.md){ .md-button }

## Minimum Control Information to Send

For an engineering review, provide:

| Category | Information |
| --- | --- |
| Main controller | MCU, industrial controller, Jetson / PC or other controller |
| Bus | CAN, RS485, EtherCAT or other |
| Control mode | position, velocity, torque / current or mixed |
| Feedback | motor-side, output-side, absolute / incremental and required resolution |
| Voltage | nominal and maximum bus voltage |
| Current | continuous and peak current limits |
| Joint behavior | torque, speed, duty cycle and holding requirement |
| Safety | brake, power-off behavior and emergency-stop requirement |
| Prototype | quantity and planned test setup |

## Mechanical and Electrical Selection Must Stay Connected

Ratio, motor, encoder, driver and voltage affect torque/speed, thermal behavior, length, wiring and control limits; review as one configuration. Confirm the matching firmware, protocol documentation, connectors and pinout before commissioning.

[Integrated Joint vs Motor + Gearhead](integrated-robot-joint-vs-motor-gearhead.md) · [Testing & Validation Evidence](../engineering-center/testing-and-validation-evidence.md)

**Contact:** Luffy Wang · International Sales / Sales Engineer, SigGear · luffy@siggear.com

[Robot Joint Actuator Selection Guide](robot-joint-actuator-selection-guide.md){ .md-button }

[Custom Robot Joint Development](../custom-engineering/robot-joint-actuator-development.md){ .md-button }

[Request Engineering Review](mailto:luffy@siggear.com?subject=SigGear%20Engineering%20Inquiry){ .md-button .md-button--primary }
