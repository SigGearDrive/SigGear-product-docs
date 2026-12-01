# SigGear Documentation Policy

Public claim, source-control and confidentiality rules.

## Purpose

Accurate preliminary selection, concise international documentation and reliable retrieval without exposing confidential information.

## Source Hierarchy

Use the highest available source in this order:

1. Released model-specific specification or controlled engineering drawing
2. Approved model- and configuration-specific test report
3. Current certificate or third-party verification document within its stated scope
4. Written engineering confirmation identifying the exact model and configuration
5. Approved product catalog derived from the sources above

Sales messages, marketplace listings, competitor pages, customer statements and AI-generated text are not technical sources of truth.

## Claim Classes

| Class | Example | Publication requirement |
| --- | --- | --- |
| Model-specific specification | Torque, speed, ratio, dimensions, load rating | Exact model, unit, source and configuration scope verified |
| Configuration-dependent function | Driver, encoder, CAN, RS485, EtherCAT, brake | Included hardware and firmware scope stated; optional functions labeled |
| Test-based performance | Noise, temperature rise, efficiency, service life | Test method, sample configuration and conditions available |
| Certification claim | ISO, IATF, EMC or product conformity | Holder, scope, standard and applicable models checked |
| General engineering guidance | Selection factors and definitions | Written as guidance, not as a guaranteed product result |

## Canonical Page Rules

One canonical page per model/series. Link from indexes, FAQs and applications; update repeated summary data in the same PR. Family claims do not automatically apply to each model. Mark optional functions `optional`, `project-specific` or `subject to configuration confirmation`.

## Conflict Handling

Stop publishing disputed values → record model, field, values and source revisions → obtain controlled-source confirmation → update affected pages together → preserve issue/PR decision. Never average, guess by date or choose the most favorable claim.

## Public and Private Content Boundary

This public repository may contain approved product information, application guidance, selection guidance, public company facts and public contact information.

It must not contain:

- Customer names, addresses, messages, requirements or drawings without explicit publication approval
- Prices, discounts, payment terms, internal MOQ rules or internal quotation strategy
- Internal costs, margins, supplier identities or purchasing records
- Unreleased models, uncontrolled drawings or confidential test reports
- NDA-controlled files, credentials, API keys or private system links
- Personal telephone numbers or messaging accounts without explicit approval

## AI-Assisted Writing Rule

AI may organize, translate and check content; never invent or infer technical values, compatibility or standard features. Use approved human-verifiable sources.

## Language Rule

The public documentation language is English. Use the model spelling, terminology and units defined in the [glossary](glossary.md). Write concise factual statements and distinguish confirmed specifications from selection guidance.
