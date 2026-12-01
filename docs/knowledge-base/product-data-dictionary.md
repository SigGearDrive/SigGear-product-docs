# SigGear Product Data Dictionary

SigGear product master-data records provide a machine-readable inventory of the claims already published on canonical product pages. They support GitHub search, AI-assisted retrieval and automated consistency checks.

## Record Location

Product records are stored in `data/products/`. One YAML file represents one published model or series.

## Record Fields

| Field | Meaning |
| --- | --- |
| `schema_version` | Version of the record structure |
| `record_id` | Stable lowercase identifier matching the YAML filename |
| `record_type` | `model` or `series` |
| `model` | Official model number for a model record |
| `display_name` | Human-readable product or series name |
| `product_family` | Controlled product-family identifier |
| `canonical_page` | Unique public page for the model or series |
| `public_page_status` | Publication state of the canonical page |
| `record_status` | Status of the structured inventory record |
| `configuration_summary` | Boundary statement for included or configuration-dependent components |
| `published_specifications` | Exact public value strings mirrored from the canonical page |
| `sales_usage` | Permitted preliminary use, confirmation requirements and prohibited shortcuts |
| `technical_review` | Public inventory status and boundary for non-public source or approval records |
| `source_control` | Public claim source and handling of non-public technical sources |
| `cad_control` | Non-sensitive CAD / drawing source status, including approved drawing reference code and whether detailed assembly CAD is public or request-only |
| `inventory_checked_on` | Date the record was compared with the public page |

## Status Meanings

`public_page_status: published` = public canonical page. `record_status: published_inventory` = mirrors public claims, not engineering certification. `technical_source_status: not_recorded_in_public_repository` = controlled evidence kept private, not absent.

## Exact-String Rule

Preserve exact `published_specifications` strings and units (e.g. `24–48 VDC`, not `48 V`). Update canonical page and YAML together; the validator checks exact values.

## Configuration Boundaries

Driver, encoder, brake, CAN, RS485, EtherCAT and control modes are configuration-specific unless explicitly standard. `sales_usage` records permitted, confirmation-required and prohibited claims; peak torque is not continuous.

## Technical Review Boundary

`technical_review.public_inventory_status: complete` confirms public inventory, not engineering approval. Controlled sources/reviewer identities remain private; approved non-sensitive reference codes/review dates may be published. `next_internal_action` records remaining reconciliation or revision work.

## CAD Control Boundary

`controlled_2d_drawing`: approved non-sensitive identifier. `full_assembly_step_status`: review/supply status. `public_raw_assembly_step: false`: no public full assembly; `true`: release at `public_full_assembly_step_path`. Source revision/approval remains separate; records contain no controlled CAD itself.

## Source Boundary

Public data and approved non-sensitive metadata only. No customer files, prices/costs, supplier details, unreleased products, private drawings, restricted tests or NDA material.

## Validation

Run:

```bash
python scripts/validate_product_data.py
```

The check verifies required fields, unique identifiers, canonical-page coverage and exact published-claim synchronization.
