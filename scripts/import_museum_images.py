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
SOURCES.update({
    "antiochus-iii-coin": {
        "person": "antiochus3",
        "title": "Antiochus III the Great on a royal coin",
        "date": "222–187 BCE",
        "credit": "British Museum; photograph by Marco Prins / Livius",
        "license": "CC0 1.0",
        "record": "https://www.livius.org/pictures/a/greek-portraits/antiochus-iii-the-great-coin/",
        "description": "The diademed royal profile is an ancient official portrait.",
        "provider": "direct",
        "url": "https://www.livius.org/site/assets/files/17382/coin_antiochus_iii_the_great.jpg"
    },
    "antiochus-iv-coin": {
        "person": "antiochus",
        "title": "Royal portrait of Antiochus IV Epiphanes",
        "date": "175–164 BCE",
        "credit": "Antioch Museum; photograph by Marco Prins / Livius",
        "license": "CC0 1.0",
        "record": "https://www.livius.org/pictures/a/greek-portraits/antiochus-iv-epiphanes-coin/",
        "description": "Ancient coin portrait of the Seleucid ruler associated with the persecution in Judea.",
        "provider": "direct",
        "url": "https://www.livius.org/site/assets/files/37212/coin_antiochus_iv_musant.jpg"
    },
    "demetrius-ii-drachm": {
        "person": "demetrius2",
        "title": "Silver drachm of Demetrius II Nicator",
        "date": "c. 145–141 BCE",
        "credit": "The Metropolitan Museum of Art, Bequest of Charles K. Wilkinson, 1986, 1987.481.1",
        "license": "Public Domain",
        "record": "https://www.metmuseum.org/art/collection/search/328095",
        "description": "Probably depicts Demetrius II; clean-shaven portrait from his first reign, relevant to the Maccabean narrative.",
        "provider": "met",
        "id": 328095
    }
})

def fetch(url):
    req = Request(url, headers={"User-Agent": "Hammer-and-Flame historical art importer (educational open-access website)"})
    with urlopen(req, timeout=45) as response:
        return response.read(30_000_000)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest_path = OUT / 'sources.json'
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    for key, entry in SOURCES.items():
        path = OUT / f'{key}.webp'
        if key in manifest and path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == manifest[key]['sha256']:
            continue
        if entry["provider"] == "met":
            data = json.loads(fetch(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{entry['id']}"))
            assert data["isPublicDomain"] is True
            url = data["primaryImageSmall"] or data["primaryImage"]
        elif entry["provider"] == "cleveland":
            data = json.loads(fetch(f"https://openaccess-api.clevelandart.org/api/artworks/?accession_number={entry['id']}"))["data"]
            item = next(x for x in data if x["accession_number"] == entry["id"])
            assert item["share_license_status"] == "CC0"
            url = item["images"]["web"]["url"]
        elif entry["provider"] == "direct":
            if entry['license'] != 'CC0 1.0' or not entry['url'].startswith('https://www.livius.org/site/assets/files/'):
                raise ValueError('Unapproved direct image source')
            url = entry['url']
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
