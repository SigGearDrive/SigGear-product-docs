#!/usr/bin/env python3
"""Verify owner-provided SigGear manufacturing, inspection, branding and 80-21 media.

The three 80-21 product-render source files were identified as SG-8021
by the owner on 2026-11-20. They are released as renders, NOT photography.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from PIL import Image, ImageChops, UnidentifiedImageError

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
MANIFEST = ROOT / "data/qa/owner-supplied-company-media-2026-11-20.json"


def fail(message: str) -> None:
    raise SystemExit("Company media validation FAILED: " + message)


def main() -> None:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    records = data["items"]
    if len(records) != 13 or len({x["path"] for x in records}) != 13:
        fail("Expected 13 unique original/derived assets")
    photos = [record for record in records if record["status"] == "equipment_photo"]
    published = [record for record in records if record["status"] == "owner_confirmed_sg8021_render"]
    if len(photos) != 8 or len(published) != 3:
        fail("Expect eight original equipment photos and three owner-confirmed SG-8021 renders")

    for row in records:
        name = row["path"]
        path = ROOT / name
        if not path.is_file():
            fail(f"Original or derived image was not uploaded: {name}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            fail(f"Changed image bytes, wrong original or re-encoded file: {name}")
        try:
            with Image.open(path) as im:
                if im.format != row["format"] or im.size != (
                    row["width"], row["height"]
                ):
                    fail(f"Unexpected format or original image size: {name}")
                im.verify()
            with Image.open(path) as im:
                im.load()
        except (OSError, ValueError, UnidentifiedImageError) as exc:
            fail(f"Image pixel decoding failed for {name}: {exc}")

    # White background is composited, NOT redrawn or recolored.
    official = DOCS / "assets/brand/siggear-official-wordmark-transparent.png"
    white_path = DOCS / "assets/brand/siggear-official-wordmark-white-background.png"
    with Image.open(official) as source:
        expected = Image.new("RGBA", source.size, (255, 255, 255, 255))
        expected.alpha_composite(source.convert("RGBA"))
    with Image.open(white_path) as output:
        if ImageChops.difference(expected.convert("RGB"), output.convert("RGB")).getbbox():
            fail("White logo is not the faithful alpha-composite of the owner's original")

    # The original November source archive remains protected above. This release
    # has its own exact inventory and gallery expectations; test both sets.
    released_root = DOCS / "assets/images/evidence/siggear-2026-photo-library"
    release_files = {
        "siggear-assembly-workstation-wide.webp": "bfe9fee011343f42a47b1f6700ab335e5fa0ad1d",
        "siggear-brushless-motor-test-equipment.webp": "13892dca192e02d94156efbe0b31a0f05e553da1",
        "siggear-dimensional-inspection-laboratory.webp": "1066a487b65aac18449219830dccb7c0d0873e28",
        "siggear-eddy-current-dynamometer-fixture.webp": "3ba2b67bded9715d9bac8b4a904d2eb73cdc0f19",
        "siggear-high-low-temperature-test-chamber.webp": "7becb0e9eb4340cc906c8854a859b4a44a7e0d12",
        "siggear-manufacturing-facility-exterior.webp": "55ff08f461d8bc7747834beaed205bb6dd4492d3",
        "siggear-precision-cnc-machining-workshop.webp": "2df5d58f3becd3ebe2d7cad5d442518c946be216",
        "siggear-precision-machining-operation.webp": "9cf2fdf0dec415235c88b0894d2ec037e64811f7",
        "siggear-precision-transmission-assembly-detail.webp": "9dd8a13f78a949a9db24c222c6817e26fb88131d",
        "siggear-transmission-backlash-test-fixture.webp": "f6de56914e897cd9db0f1b2e33eb1bef1246f8b6",
        "siggear-zeiss-optical-coordinate-inspection.webp": "643c158b1e9b818856d9e00ab5b88263a9c1821d",
    }
    if {path.name for path in released_root.glob("*.webp")} != set(release_files):
        fail("December release must have exactly the eleven approved WebPs")
    for name, blob_sha in release_files.items():
        path = released_root / name
        raw = path.read_bytes()
        header = f"blob {len(raw)}".encode("ascii") + bytes(1)
        if hashlib.sha1(header + raw).hexdigest() != blob_sha:
            fail(f"December release photo differs from its approved source: {name}")
        try:
            with Image.open(path) as im:
                if im.format != "WEBP":
                    fail(f"December release photo is not WebP: {name}")
                im.load()
        except (OSError, ValueError, UnidentifiedImageError) as exc:
            fail(f"December release photo could not be decoded: {name}: {exc}")

    galleries = {
        "company/manufacturing-and-quality-evidence.md": (
            "assets/images/evidence/siggear-2026-photo-library/siggear-manufacturing-facility-exterior.webp",
            "assets/images/evidence/siggear-2026-photo-library/siggear-precision-cnc-machining-workshop.webp",
            "assets/images/evidence/manufacturing/siggear-gear-hobbing-workshop.jpg",
            "assets/images/evidence/siggear-2026-photo-library/siggear-precision-machining-operation.webp",
            "assets/images/evidence/siggear-2026-photo-library/siggear-assembly-workstation-wide.webp",
            "assets/images/evidence/siggear-2026-photo-library/siggear-dimensional-inspection-laboratory.webp",
            "assets/images/evidence/siggear-2026-photo-library/siggear-zeiss-optical-coordinate-inspection.webp",
            "assets/images/evidence/inspection/siggear-universal-testing-machine.jpg",
            "assets/images/evidence/inspection/siggear-thermal-shock-chamber.jpg",
            "assets/images/evidence/inspection/siggear-salt-spray-test-chamber.jpg",
        ),
        "engineering-center/testing-and-validation-evidence.md": (
            "assets/images/evidence/inspection/siggear-cmm-inspection-equipment.jpg",
            "assets/images/evidence/inspection/siggear-universal-testing-machine.jpg",
            "assets/images/evidence/inspection/siggear-thermal-shock-chamber.jpg",
            "assets/images/evidence/inspection/siggear-salt-spray-test-chamber.jpg",
            "assets/images/evidence/siggear-2026-photo-library/siggear-high-low-temperature-test-chamber.webp",
        ),
        "company/engineering-development-capability.md": (
            "assets/images/evidence/siggear-2026-photo-library/siggear-precision-machining-operation.webp",
            "assets/images/evidence/manufacturing/siggear-gear-hobbing-workshop.jpg",
            "assets/images/evidence/siggear-2026-photo-library/siggear-dimensional-inspection-laboratory.webp",
            "assets/images/evidence/inspection/siggear-thermal-shock-chamber.jpg",
        ),
        "custom-engineering/robot-joint-dfm-oem-manufacturing.md": (
            "assets/images/evidence/siggear-2026-photo-library/siggear-precision-machining-operation.webp",
            "assets/images/evidence/siggear-2026-photo-library/siggear-precision-transmission-assembly-detail.webp",
            "assets/images/evidence/siggear-2026-photo-library/siggear-zeiss-optical-coordinate-inspection.webp",
        ),
        "engineering-center/robot-joint-prototype-validation.md": (
            "assets/images/evidence/siggear-2026-photo-library/siggear-transmission-backlash-test-fixture.webp",
            "assets/images/evidence/siggear-2026-photo-library/siggear-eddy-current-dynamometer-fixture.webp",
            "assets/images/evidence/siggear-2026-photo-library/siggear-brushless-motor-test-equipment.webp",
        ),
    }
    retired = "assets/images/evidence/testing/siggear-testing-inspection-equipment-real.webp"
    if (DOCS / retired).exists():
        fail("Visually corrupt testing/inspection montage was restored")
    for page, sources in galleries.items():
        html = (DOCS / page).read_text(encoding="utf-8")
        if retired in html:
            fail(f"Evidence page still cites the visually corrupt montage: {page}")
        cards = re.findall(r'<figure class="siggear-company-evidence-card">(.*?)</figure>', html, re.S)
        if html.count('class="siggear-company-evidence-card"') != len(sources) or len(cards) != len(sources):
            fail(f"Unexpected number of separately captioned evidence cards: {page}")
        for card, expected_source in zip(cards, sources):
            url = "/SigGear-product-docs/" + expected_source
            if (card.count(f'<img src="{url}"') != 1 or
                    card.count(f'<a href="{url}"') != 1 or
                    "<figcaption>" not in card or not (DOCS / expected_source).is_file()):
                fail(f"Missing or mismatched evidence source or caption: {page}: {expected_source}")
    print("PASS: December release: 11 exact, decodable WebPs across five captioned galleries")

    product = (DOCS / "products/robot-joint-actuators/sg8021.md").read_text(encoding="utf-8")
    if "product renderings" not in product or "not physical product photographs" not in product:
        fail("SG-8021 render/photo identity boundary absent from product page")
    if len(published) != 3:
        fail("SG-8021 original product views must be front, side and rear")
    for orientation in ("front", "side", "rear"):
        files = [row for row in published if f"-{orientation}-render.jpg" in row["path"]]
        if len(files) != 1 or files[0]["path"] != (
            f"docs/assets/images/products/robot-joint-actuators/sg8021/"
            f"sg8021-robot-joint-actuator-{orientation}-render.jpg"
        ):
            fail(f"Missing exact confirmed SG-8021 {orientation} media source")
        if files[0]["path"].removeprefix("docs/") not in product:
            fail(f"Confirmed SG-8021 {orientation} render not published on product page")

    approved_logo = "docs/assets/brand/siggear-official-wordmark-white-background.png"
    for filename in (
        "data/external-catalogs/platforms/traceparts.yml",
        "data/external-catalogs/platforms/3dfindit.yml",
    ):
        if approved_logo not in (ROOT / filename).read_text(encoding="utf-8"):
            fail(f"External catalog logo metadata still refers to a missing source: {filename}")

    print("PASS: 13/13 media sources decoded and matched original SHA-256")
    print("PASS: official white-background SigGear logo faithfully matches transparency source")
    print("PASS: 3 owner-confirmed SG-8021 product renders, correctly labelled not photographs")


if __name__ == "__main__":
    main()
