#!/usr/bin/env python3
"""Build and validate the Coastal Observation Journal PDF from its HTML source."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

from playwright.sync_api import sync_playwright
from pypdf import PdfReader

PRODUCT_DIR = Path(__file__).resolve().parent
DEFAULT_SOURCE = PRODUCT_DIR / "coastal-observation-journal.html"
DEFAULT_OUTPUT = PRODUCT_DIR / "build" / "coastal-observation-journal.pdf"


class SourceInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.page_sections = 0
        self.external_resources: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        classes = (values.get("class") or "").split()
        if tag == "section" and "page" in classes:
            self.page_sections += 1
        for attribute in ("src", "href"):
            value = values.get(attribute) or ""
            if value.startswith(("http://", "https://", "//")):
                self.external_resources.append(f"{tag}[{attribute}]={value}")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    source = args.source.resolve()
    output = args.output.resolve()
    if not source.is_file():
        parser.error(f"HTML source not found: {source}")

    html = source.read_text(encoding="utf-8")
    inspector = SourceInspector()
    inspector.feed(html)
    inspector.close()

    if inspector.page_sections != 3:
        raise SystemExit(
            f"Expected exactly 3 worksheet page sections; found {inspector.page_sections}."
        )
    if inspector.external_resources:
        raise SystemExit(
            "External resources are not allowed in this clean-room build: "
            + "; ".join(inspector.external_resources)
        )

    output.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        page.goto(source.as_uri(), wait_until="load")
        page.emulate_media(media="print")
        page.evaluate("document.fonts.ready")
        page.pdf(
            path=str(output),
            format="A4",
            print_background=True,
            prefer_css_page_size=True,
            display_header_footer=False,
        )
        browser.close()

    reader = PdfReader(str(output), strict=True)
    page_count = len(reader.pages)
    if page_count != 3:
        raise SystemExit(f"Expected a 3-page PDF; generated {page_count} pages.")

    page_sizes = []
    for number, pdf_page in enumerate(reader.pages, start=1):
        width = float(pdf_page.mediabox.width)
        height = float(pdf_page.mediabox.height)
        if abs(width - 595.28) > 2 or abs(height - 841.89) > 2:
            raise SystemExit(
                f"Page {number} is not A4: {width:.2f} x {height:.2f} pt."
            )
        page_sizes.append({"page": number, "width_pt": round(width, 2), "height_pt": round(height, 2)})

    manifest = {
        "product": "Coastal Observation Journal",
        "source": source.name,
        "source_sha256": sha256(source),
        "output": output.name,
        "output_sha256": sha256(output),
        "bytes": output.stat().st_size,
        "pages": page_count,
        "page_sizes": page_sizes,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "renderer": f"Playwright {__import__('playwright').__version__}",
        "pdf_validator": f"pypdf {__import__('pypdf').__version__}",
    }
    manifest_path = output.with_suffix(".manifest.json")
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
