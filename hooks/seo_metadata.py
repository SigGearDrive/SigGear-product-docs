"""Build-time SEO metadata for SigGear MkDocs output.

- Inject static JSON-LD BreadcrumbList on important content pages.
- Inject semantic ItemPage JSON-LD for B2B model documentation without public offers.
- Rewrite sitemap lastmod values from Git history so deploy date is not
  incorrectly reported as the modification date of every page.

No pricing, ratings, reviews, or unpublished technical values are invented.
"""

from __future__ import annotations

import json
import re
import subprocess
from datetime import datetime, timezone
from html import escape as html_escape
from pathlib import Path
from urllib.parse import urljoin
from xml.etree import ElementTree

import yaml

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data" / "products"
DOCS_DIR = ROOT / "docs"

FAMILY_META = {
    "robot_joint_actuator": {
        "name": "Robot Joint Actuators",
        "url": "products/robot-joint-actuators/",
    },
    "cycloidal_joint_module": {
        "name": "Cycloidal Joint Modules",
        "url": "products/cycloidal-joint-modules/",
    },
    "planetary_gearbox": {
        "name": "Precision Planetary Gearheads",
        "url": "products/planetary-gearboxes/",
    },
    "hub_gear_motor": {
        "name": "Hub Gear Motors",
        "url": "products/hub-gear-motors/",
    },
}

SECTION_META = {
    "applications": ("Applications", "applications/"),
    "selection-guides": ("Selection Guides", "selection-guides/"),
    "custom-engineering": ("Custom Engineering", "custom-engineering/"),
    "engineering-center": ("Engineering Center", "engineering-center/"),
    "company": ("Company", "company/"),
    "knowledge-base": ("Knowledge Base", "knowledge-base/"),
}

_product_by_src = {}
_resource_product = {}


def _resource_slug(src_uri: str) -> str:
    stem = Path(src_uri).stem
    if stem.endswith("-planetary-gearbox"):
        stem = stem[: -len("-planetary-gearbox")]
    return stem


def _load_products() -> None:
    if _product_by_src:
        return

    for path in sorted(DATA_DIR.glob("*.yml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if data.get("record_type") != "model":
            continue
        if data.get("public_page_status") != "published":
            continue

        canonical = str(data.get("canonical_page", ""))
        if not canonical.startswith("docs/"):
            continue
        src_uri = canonical[len("docs/") :]
        _product_by_src[src_uri] = data
        _resource_product[_resource_slug(src_uri)] = data


def _absolute(config, relative: str) -> str:
    base = str(config["site_url"]).rstrip("/") + "/"
    return urljoin(base, relative)


def _planetary_model_source_metadata(page) -> dict:
    """Read the canonical product's published Markdown metadata.

    MkDocs navigation labels such as "10P (10 mm)" can shadow the
    longer title and description in frontmatter during page rendering.
    For the 12 published planetary model pages and selected priority
    gearhead discovery and application pages, prefer controlled frontmatter
    over short navigation labels and generic site descriptions.
    """
    src = page.file.src_uri.replace("\\", "/")
    product = _product_by_src.get(src)
    priority_hubs = {
        "index.md",
        "company/engineering-development-capability.md",
        "engineering-center/robot-joint-prototype-validation.md",
        "custom-engineering/custom-precision-gear-manufacturing.md",
        "custom-engineering/confidential-engineering.md",
        "products/planetary-gearboxes/index.md",
        "products/planetary-gearboxes/8-42mm-planetary-gear-reducer.md",
        "products/planetary-gearboxes/micro-planetary-gearheads-8-16mm.md",
        "products/planetary-gearboxes/miniature-planetary-gearheads-20-32mm.md",
        "products/planetary-gearboxes/compact-planetary-gearheads-36-42mm.md",
        "selection-guides/planetary-gearhead-quick-selector.md",
        "engineering-resources/planetary-gearboxes/public-cad-release-v1.md",
        "engineering-resources/motors/index.md",
        "knowledge-base/product-model-index.md",
        # Six standard robot joint actuator landing pages and their download hub.
        "engineering-resources/robot-joint-actuators/quick-downloads.md",
        "products/robot-joint-actuators/index.md",
        "products/cycloidal-joint-modules/index.md",
        "products/robot-joint-actuators/sg6010c.md",
        "products/robot-joint-actuators/sg6010hb.md",
        "products/robot-joint-actuators/sg6010d.md",
        "products/robot-joint-actuators/sg8021.md",
        "products/hub-gear-motors/sg2877.md",
        "products/hub-gear-motors/sg2878.md",
        "products/cycloidal-joint-modules/cpm78-39.md",
        "products/cycloidal-joint-modules/cpm80-25.md",
        "products/cycloidal-joint-modules/cpm100-25.md",
        "applications/index.md",
        "applications/electric-pruning-shears-planetary-gearbox.md",
        "applications/electric-curtain-blind-window-opener-gear-motors.md",
        "applications/robot-gripper-gear-motors.md",
    }
    is_planetary_model = bool(product and product.get("product_family") == "planetary_gearbox")
    if not is_planetary_model and not src.startswith(("applications/", "custom-engineering/")) and src not in priority_hubs and src != "engineering-resources/planetary-gearboxes/index.md":
        return {}

    source = DOCS_DIR / src
    if not source.is_file():
        return {}
    raw = source.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        return {}
    yaml_text, marker, _ = raw[4:].partition("\n---\n")
    if not marker:
        return {}
    metadata = yaml.safe_load(yaml_text) or {}
    return metadata if isinstance(metadata, dict) else {}


def _page_title(page) -> str:
    source_metadata = _planetary_model_source_metadata(page)
    meta_title = source_metadata.get("title")
    if not meta_title:
        meta_title = page.meta.get("title") if getattr(page, "meta", None) else None
    return str(meta_title or page.title or "").split(" | ")[0].strip()


def _real_evidence_image(page, config) -> dict | None:
    """Return the approved real-image asset for planetary evidence pages.

    Only images that are already published as real SigGear product evidence are
    surfaced here. Application illustrations or inferred customer-case images
    are intentionally excluded.
    """
    src = page.file.src_uri.replace("\\", "/")

    if src == "index.md":
        relative = "assets/images/products/planetary-gearboxes/36p/36p-real-product-evidence.png"
        alt = "Real SigGear 36P 36 mm compact planetary gearhead; one example from the 8–42 mm range"
    elif src == PLANETARY_SERIES_SRC:
        relative = "assets/images/products/planetary-gearboxes/siggear-8-42mm-planetary-gearheads-real-lineup.jpg"
        alt = "Actual SigGear 8–42 mm precision planetary gearhead family, original group lineup photograph of 12 model sizes"
    elif src in {
        "products/planetary-gearboxes/micro-planetary-gearheads-8-16mm.md",
        "products/planetary-gearboxes/miniature-planetary-gearheads-20-32mm.md",
        "products/planetary-gearboxes/compact-planetary-gearheads-36-42mm.md",
    }:
        # Use a true, model-specific representative original image for each
        # category's Open Graph and Twitter preview, never a synthetic lineup.
        slug, alt = {
            "products/planetary-gearboxes/micro-planetary-gearheads-8-16mm.md":
                ("12p", "Real SigGear 12P Micro Planetary Gearhead, representative of 8–16 mm models"),
            "products/planetary-gearboxes/miniature-planetary-gearheads-20-32mm.md":
                ("24p", "Real SigGear 24P Miniature Planetary Gearhead, representative of 20–32 mm models"),
            "products/planetary-gearboxes/compact-planetary-gearheads-36-42mm.md":
                ("36p", "Real SigGear 36P Compact Planetary Gearhead, representative of 36–42 mm models"),
        }[src]
        relative = f"assets/images/products/planetary-gearboxes/{slug}/{slug}-real-product-evidence.png"
    else:
        data = _product_by_src.get(src)
        if not data or data.get("product_family") != "planetary_gearbox":
            return None
        model = str(data.get("model") or "").strip()
        if not model:
            return None
        slug = model.lower()
        # All 12 public model photos use the owner-approved 2048x1365 PNG files.
        filename = f"{slug}-real-product-evidence.png"
        relative = f"assets/images/products/planetary-gearboxes/{slug}/{filename}"
        alt = f"Real SigGear {model} planetary gearhead product photograph"

    if not (DOCS_DIR / relative).is_file():
        return None

    return {
        "url": _absolute(config, relative),
        "alt": alt,
    }


def _image_object(image: dict) -> dict:
    return {
        "@type": "ImageObject",
        "@id": image["url"] + "#primaryimage",
        "url": image["url"],
        "contentUrl": image["url"],
        "caption": image["alt"],
        "representativeOfPage": True,
    }


def _image_meta_tags(image: dict) -> list[str]:
    url = html_escape(str(image["url"]), quote=True)
    alt = html_escape(str(image["alt"]), quote=True)
    return [
        f'<meta property="og:image" content="{url}">',
        f'<meta property="og:image:alt" content="{alt}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:image" content="{url}">',
        f'<meta name="twitter:image:alt" content="{alt}">',
    ]


def _list_item(position: int, name: str, url: str) -> dict:
    return {
        "@type": "ListItem",
        "position": position,
        "name": name,
        "item": url,
    }


def _breadcrumbs(page, config) -> dict | None:
    src = page.file.src_uri.replace("\\", "/")
    current_url = _absolute(config, page.url)
    items = [_list_item(1, "SigGear", _absolute(config, ""))]

    product = _product_by_src.get(src)
    if product:
        family = FAMILY_META.get(product.get("product_family"))
        items.append(_list_item(2, "Products", _absolute(config, "products/")))
        if family:
            items.append(_list_item(3, family["name"], _absolute(config, family["url"])))
        items.append(_list_item(len(items) + 1, str(product.get("model") or _page_title(page)), current_url))

    elif src.startswith("products/"):
        parts = src.split("/")
        items.append(_list_item(2, "Products", _absolute(config, "products/")))
        if src == "products/index.md":
            return {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": items,
            }
        if len(parts) >= 3:
            category = parts[1]
            family = next((v for v in FAMILY_META.values() if v["url"] == f"products/{category}/"), None)
            if family and not src.endswith(f"{category}/index.md"):
                items.append(_list_item(3, family["name"], _absolute(config, family["url"])))
        items.append(_list_item(len(items) + 1, _page_title(page), current_url))

    elif src.startswith("engineering-resources/"):
        parts = src.split("/")
        product = _resource_product.get(parts[1]) if len(parts) > 1 else None
        if product:
            family = FAMILY_META.get(product.get("product_family"))
            items.append(_list_item(2, "Products", _absolute(config, "products/")))
            if family:
                items.append(_list_item(3, family["name"], _absolute(config, family["url"])))
            product_src = str(product["canonical_page"])[len("docs/") :]
            product_rel = product_src[:-3] + "/" if product_src.endswith(".md") else product_src
            items.append(_list_item(len(items) + 1, str(product.get("model")), _absolute(config, product_rel)))
            items.append(_list_item(len(items) + 1, _page_title(page), current_url))
        else:
            items.append(_list_item(2, "Engineering Center", _absolute(config, "engineering-center/")))
            items.append(_list_item(3, _page_title(page), current_url))

    else:
        first = src.split("/", 1)[0]
        section = SECTION_META.get(first)
        if section:
            section_name, section_url = section
            if src not in {f"{first}/index.md", f"{first}.md"}:
                items.append(_list_item(2, section_name, _absolute(config, section_url)))
            items.append(_list_item(len(items) + 1, _page_title(page), current_url))
        else:
            return None

    if len(items) < 2:
        return None

    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": items,
    }


def _model_page_schema(page, config) -> dict | None:
    """Describe B2B model pages as technical item pages, not retail offers.

    Google's Product rich results require a genuine public offer, review or
    aggregate rating. SigGear's engineering series have none of those as
    verified master data, so a partial Product snippet would be misleading.
    Model identifiers and public engineering specifications remain in HTML.
    """
    src = page.file.src_uri.replace("\\", "/")
    data = _product_by_src.get(src)
    if not data:
        return None

    if data.get("product_family") not in {
        "robot_joint_actuator",
        "cycloidal_joint_module",
        "planetary_gearbox",
        "hub_gear_motor",
    }:
        return None

    url = _absolute(config, page.url)
    page_name = _page_title(page)
    catalog_name = str(data.get("display_name") or data.get("model"))
    name = page_name or catalog_name
    model = {
        "@type": "Thing",
        "@id": url + "#catalog-model",
        "name": name,
        "identifier": str(data.get("model")),
        "url": url,
    }
    if catalog_name != name:
        model["alternateName"] = catalog_name

    item_page = {
        "@context": "https://schema.org",
        "@type": "ItemPage",
        "@id": url + "#webpage",
        "name": name,
        "url": url,
        "inLanguage": "en",
        "publisher": {
            "@id": "https://www.siggear.com/#organization",
            "@type": "Organization",
            "name": "Guangdong SigGear Drive Intelligent Technology Co., Ltd.",
            "url": "https://www.siggear.com/",
        },
        "mainEntity": model,
    }

    source_metadata = _planetary_model_source_metadata(page)
    description = source_metadata.get("description")
    if not description:
        description = page.meta.get("description") if getattr(page, "meta", None) else None
    if description:
        item_page["description"] = str(description)
        model["description"] = str(description)

    image = _real_evidence_image(page, config)
    if image:
        image_object = _image_object(image)
        item_page["primaryImageOfPage"] = image_object
        model["image"] = image_object

    return item_page



PLANETARY_SERIES_SRC = "products/planetary-gearboxes/8-42mm-planetary-gear-reducer.md"
PLANETARY_MODELS = ["8P", "10P", "12P", "14P", "16P", "20P", "22P", "24P", "28P", "32P", "36P", "42P"]


def _planetary_series_schema(page, config) -> dict | None:
    src = page.file.src_uri.replace("\\", "/")
    if src != PLANETARY_SERIES_SRC:
        return None

    url = _absolute(config, page.url)
    items = []
    for position, model in enumerate(PLANETARY_MODELS, start=1):
        slug = model.lower()
        model_url = _absolute(
            config,
            f"products/planetary-gearboxes/{slug}-planetary-gearbox/",
        )
        items.append(
            {
                "@type": "ListItem",
                "position": position,
                "item": {
                    "@type": "Thing",
                    "@id": model_url + "#catalog-model",
                    "name": f"SigGear {model} Precision Planetary Gearhead",
                    "identifier": model,
                    "url": model_url,
                },
            }
        )

    schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": url + "#webpage",
        "name": _page_title(page),
        "url": url,
        "inLanguage": "en",
        "publisher": {
            "@id": "https://www.siggear.com/#organization",
            "@type": "Organization",
            "name": "Guangdong SigGear Drive Intelligent Technology Co., Ltd.",
            "url": "https://www.siggear.com/",
        },
        "mainEntity": {
            "@type": "ItemList",
            "name": "SigGear 8–42 mm Precision Planetary Gearheads",
            "numberOfItems": len(items),
            "itemListElement": items,
        },
    }

    image = _real_evidence_image(page, config)
    if image:
        schema["primaryImageOfPage"] = _image_object(image)

    return schema


def _organization_schema(config) -> dict:
    """One public company identity, available directly in generated HTML."""
    return {
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": "https://www.siggear.com/#organization",
        "name": "Guangdong SigGear Drive Intelligent Technology Co., Ltd.",
        "alternateName": "SigGear",
        "legalName": "Guangdong SigGear Drive Intelligent Technology Co., Ltd.",
        "url": "https://www.siggear.com/",
        "description": (
            "SigGear develops and manufactures custom precision gears, planetary "
            "gearheads, cycloidal reducers and integrated drive systems, from "
            "concept and prototype to OEM volume manufacturing."
        ),
        "foundingDate": "2008",
        "logo": _absolute(config, "assets/brand/siggear-official-wordmark-white-background.png"),
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Building A, Sunflower Smart Park, No. 18 Jinchuan 2nd Road, Xiegang Town",
            "addressLocality": "Dongguan City",
            "addressRegion": "Guangdong Province",
            "postalCode": "523590",
            "addressCountry": "CN",
        },
        "email": "luffy@siggear.com",
        "contactPoint": {
            "@type": "ContactPoint",
            "contactType": "sales",
            "email": "luffy@siggear.com",
        },
        "sameAs": [
            "https://github.com/SigGearDrive",
            "https://www.youtube.com/@siggeardrive",
            "https://www.linkedin.com/company/siggear-gearbox/",
        ],
    }


def _engineering_home_schema(page, config) -> dict | None:
    """Identify the engineering homepage and its actual company publisher."""
    if page.file.src_uri != "index.md":
        return None

    metadata = _planetary_model_source_metadata(page)
    url = _absolute(config, page.url)
    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": url + "#webpage",
        "name": str(metadata.get("title") or page.title),
        "description": str(metadata.get("description") or ""),
        "url": url,
        "inLanguage": "en",
        "publisher": {
            "@id": "https://www.siggear.com/#organization",
            "@type": "Organization",
            "name": "Guangdong SigGear Drive Intelligent Technology Co., Ltd.",
            "url": "https://www.siggear.com/",
        },
    }


def _json_script(schema: dict, marker: str) -> str:
    payload = json.dumps(schema, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return (
        f'<script type="application/ld+json" data-siggear-seo-schema="{marker}">'
        f"{payload}</script>"
    )


def _restore_planetary_model_head(output: str, page, config) -> str:
    """Ensure priority planetary source SEO fields appear in published HTML.

    This changes the generated <title> and description only; navigation,
    canonical URLs, source specs, product file paths and CAD stay intact.
    """
    metadata = _planetary_model_source_metadata(page)
    if not metadata:
        return output

    title = str(metadata.get("title") or "").strip()
    description = str(metadata.get("description") or "").strip()
    if title:
        # The source title already carries the SigGear brand on priority pages.
        # Do not append an extra generic documentation suffix in Google snippets.
        complete_title = title if re.search(r"\bSigGear\b", title, re.I) else f"{title} | SigGear"
        title_tag = f"<title>{html_escape(complete_title, quote=False)}</title>"
        output = re.sub(r"<title>[^<]*</title>", lambda _: title_tag, output, count=1)

    if description:
        description_tag = f'<meta name="description" content="{html_escape(description, quote=True)}">'
        output = re.sub(
            r'<meta\s+name="description"\s+content="[^"]*"\s*/?>',
            lambda _: description_tag,
            output,
            count=1,
        )
    return output


def on_post_page(output: str, page, config, **kwargs) -> str:
    _load_products()
    output = _restore_planetary_model_head(output, page, config)

    blocks = []
    if page.file.src_uri in {"index.md", "company/about-siggear.md", "contact.md"}:
        blocks.append(_json_script(_organization_schema(config), "organization"))

    engineering_home = _engineering_home_schema(page, config)
    if engineering_home:
        blocks.append(_json_script(engineering_home, "engineering-home"))

    breadcrumb = _breadcrumbs(page, config)
    if breadcrumb:
        blocks.append(_json_script(breadcrumb, "breadcrumb"))

    model_page = _model_page_schema(page, config)
    if model_page:
        blocks.append(_json_script(model_page, "model-page"))

    planetary_series = _planetary_series_schema(page, config)
    if planetary_series:
        blocks.append(_json_script(planetary_series, "planetary-series"))

    image = _real_evidence_image(page, config)
    if image:
        blocks.extend(_image_meta_tags(image))

    if not blocks or "</head>" not in output:
        return output

    return output.replace("</head>", "\n".join(blocks) + "\n</head>", 1)


def _git_date(path: Path) -> str | None:
    try:
        rel = path.relative_to(ROOT)
    except ValueError:
        return None

    result = subprocess.run(
        ["git", "log", "-1", "--format=%cI", "--", str(rel)],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    value = result.stdout.strip()
    if not value:
        return None

    try:
        # Normalize Git's timezone-aware commit timestamp to UTC before
        # converting it to a sitemap date. This prevents commits made just
        # after midnight in Asia from appearing one day in the future while
        # GitHub Actions is still on the previous UTC date.
        return datetime.fromisoformat(value).astimezone(timezone.utc).date().isoformat()
    except ValueError:
        return None


def _source_for_url(relative_url: str) -> Path | None:
    clean = relative_url.strip("/")
    if not clean:
        candidate = DOCS_DIR / "index.md"
        return candidate if candidate.is_file() else None

    candidates = [
        DOCS_DIR / f"{clean}.md",
        DOCS_DIR / clean / "index.md",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def _latest_date(*values: str | None) -> str | None:
    valid = [v for v in values if v]
    return max(valid) if valid else None


def on_post_build(config, **kwargs) -> None:
    site_dir = Path(config["site_dir"])
    sitemap = site_dir / "sitemap.xml"
    if not sitemap.is_file():
        return

    site_url = str(config["site_url"]).rstrip("/") + "/"
    hook_date = _git_date(Path(__file__))

    ElementTree.register_namespace("", "http://www.sitemaps.org/schemas/sitemap/0.9")
    tree = ElementTree.parse(sitemap)
    root = tree.getroot()
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}

    for url_node in root.findall("sm:url", ns):
        loc_node = url_node.find("sm:loc", ns)
        if loc_node is None or not loc_node.text or not loc_node.text.startswith(site_url):
            continue

        relative = loc_node.text[len(site_url) :]
        source = _source_for_url(relative)
        source_date = _git_date(source) if source else None

        # The SEO hook changes generated structured data globally. Its latest
        # commit date is therefore also a real significant page modification.
        lastmod_value = _latest_date(source_date, hook_date)
        lastmod = url_node.find("sm:lastmod", ns)

        if lastmod_value:
            if lastmod is None:
                lastmod = ElementTree.SubElement(
                    url_node, "{http://www.sitemaps.org/schemas/sitemap/0.9}lastmod"
                )
            lastmod.text = lastmod_value
        elif lastmod is not None:
            url_node.remove(lastmod)

    tree.write(sitemap, encoding="utf-8", xml_declaration=True)

    # Keep the sitemap index's lastmod in sync with the generated XML sitemap.
    # Its source file intentionally has no hard-coded date.
    index_path = site_dir / "sitemap-index.xml"
    if index_path.is_file():
        newest = max(
            (
                url_node.findtext("sm:lastmod", default="", namespaces=ns) or ""
                for url_node in root.findall("sm:url", ns)
            ),
            default="",
        )
        index_tree = ElementTree.parse(index_path)
        index_root = index_tree.getroot()
        for entry in index_root.findall("sm:sitemap", ns):
            loc = entry.findtext("sm:loc", default="", namespaces=ns)
            if loc != site_url + "sitemap.xml":
                continue
            date_node = entry.find("sm:lastmod", ns)
            if newest:
                if date_node is None:
                    date_node = ElementTree.SubElement(
                        entry,
                        "{http://www.sitemaps.org/schemas/sitemap/0.9}lastmod",
                    )
                date_node.text = newest
            elif date_node is not None:
                entry.remove(date_node)
        index_tree.write(index_path, encoding="utf-8", xml_declaration=True)
