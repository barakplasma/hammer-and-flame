#!/usr/bin/env python3
"""Activate every complete, known WebP artwork set present in the checkout."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
template = (ROOT / "index.template.html").read_text()
catalog = json.loads(re.search(r'const artworkCatalog=(\{.*?\});', template).group(1))
art = ROOT / "assets" / "art"
active = []
for key, metadata in sorted(catalog.items()):
    paths = [art / f"{key}-{width}.webp" for width in metadata.get("widths", [480, 960])]
    if not all(path.is_file() for path in paths):
        continue
    for path in paths:
        with path.open("rb") as file:
            header = file.read(12)
        if header[:4] != b"RIFF" or header[8:] != b"WEBP":
            raise ValueError(f"Invalid WebP: {path}")
    active.append(key)
(art / "manifest.js").write_text("globalThis.HAMMER_ART = " + json.dumps(active) + ";\n")
print(f"Activated {len(active)} artwork sets")
