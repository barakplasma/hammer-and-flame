#!/usr/bin/env python3
"""Import explicitly licensed museum photographs. Normal builds do not need the network."""
import hashlib
import io
import json
from pathlib import Path
from urllib.request import Request, urlopen
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "historical"
SOURCES = {
    "alexander-stater": {
        "person": "alexander",
        "title": "Posthumous portrait of Alexander III on a gold stater",
        "date": "286–281 BCE",
        "credit": "The Metropolitan Museum of Art, Gift of Edmund Kerper, 1952, 52.127.4",
        "license": "Public Domain",
        "record": "https://www.metmuseum.org/art/collection/search/254719",
        "description": "Issued by Lysimachos; an idealized portrait of Alexander, not a lifetime likeness.",
        "provider": "met",
        "id": 254719,
    },
    "antiochus-v-tetradrachm": {
        "person": "antiochus5",
        "title": "Antiochus V Eupator on a silver tetradrachm (obverse)",
        "date": "164–162 BCE",
        "credit": "The Cleveland Museum of Art, Gift of J. H. Wade, 1916.975.a",
        "license": "CC0",
        "record": "https://www.clevelandart.org/art/1916.975.a",
        "description": "Royal portrait of the child king, wearing a diadem.",
        "provider": "cleveland",
        "id": "1916.975.a",
    },
}
def fetch(url):
    req = Request(url, headers={"User-Agent": "Hammer-and-Flame historical art importer (educational open-access website)"})
    with urlopen(req, timeout=45) as response:
        return response.read(30_000_000)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for key, entry in SOURCES.items():
        if entry["provider"] == "met":
            data = json.loads(fetch(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{entry['id']}"))
            assert data["isPublicDomain"] is True
            url = data["primaryImageSmall"] or data["primaryImage"]
        elif entry["provider"] == "cleveland":
            data = json.loads(fetch(f"https://openaccess-api.clevelandart.org/api/artworks/?accession_number={entry['id']}"))["data"]
            item = next(x for x in data if x["accession_number"] == entry["id"])
            assert item["share_license_status"] == "CC0"
            url = item["images"]["web"]["url"]
        else:
            raise ValueError(entry["provider"])
        assert url.startswith("https://")
        raw = fetch(url)
        with Image.open(io.BytesIO(raw)) as photo:
            photo.load()
            photo.thumbnail((1200, 1200))
            photo.convert("RGB").save(OUT / f"{key}.webp", "WEBP", quality=90)
        manifest[key] = {**entry, "image_source": url, "sha256": hashlib.sha256((OUT / f"{key}.webp").read_bytes()).hexdigest()}
    (OUT / "sources.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+"\n")

if __name__ == "__main__":
    main()
