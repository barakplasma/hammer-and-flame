import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ContentTests(unittest.TestCase):
    def test_references_and_modes(self):
        locale = json.loads((ROOT / "en.json").read_text())
        characters = json.loads((ROOT / "characters.json").read_text())
        battles = json.loads((ROOT / "battles.json").read_text())
        ids = [c["id"] for c in locale["chapters"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(ids), 16)
        self.assertTrue(locale["summary"])
        self.assertTrue(locale["toddler"])
        for ch in locale["chapters"]:
            self.assertTrue(ch["panels"])
            self.assertTrue(set(ch["people"]) <= {p[0] for p in characters})
            self.assertTrue(set(ch.get("battles", [])) <= {b[0] for b in battles})
    def test_editorial_scope(self):
        locale = json.loads((ROOT / "en.json").read_text())
        people = json.loads((ROOT / "characters.json").read_text())
        template = (ROOT / "index.template.html").read_text()
        words = sum(len(p[1].split()) for c in locale["chapters"] for p in c["panels"])
        self.assertGreaterEqual(words, 6500)
        self.assertGreaterEqual(sum(len(c["panels"]) for c in locale["chapters"]), 100)
        for person in people:
            self.assertEqual(len(person[10]), 4)
            self.assertTrue(all(person[10]))
        for chapter in locale["chapters"]:
            for panel in chapter["panels"]:
                for source in panel[2:]:
                    self.assertIn(source, chapter["refs"])
            for quote in chapter.get("extraQuotes", []):
                self.assertIn(quote[4], chapter["refs"])
        self.assertIn("function portraitArt(p)", template)
        self.assertIn("function bioDetails(p)", template)

    def test_storyboard_direction(self):
        locale = json.loads((ROOT / "en.json").read_text())
        for chapter in locale["chapters"]:
            d = chapter["direction"]
            self.assertIn(d["tone"], {"ember", "bronze", "stone", "crimson", "night", "earth", "gold"})
            self.assertTrue(d["lead"])
            self.assertTrue(d["shots"])
            for i in list(map(int, d["shots"])) + d["pauses"] + d["quick"]:
                self.assertLess(i, len(chapter["panels"]))
                self.assertGreaterEqual(i, 0)

    def test_raster_art_manifest(self):
        template = (ROOT / "index.template.html").read_text()
        locale = json.loads((ROOT / "en.json").read_text())
        match = re.search(r'const artworkCatalog=(\{.*?\});', template)
        catalog = json.loads(match.group(1))
        self.assertGreaterEqual(len(catalog), 17)
        manifest = (ROOT / "assets/art/manifest.js").read_text()
        available = json.loads(manifest.split("=", 1)[1].strip().rstrip(";"))
        for key in available:
            self.assertIn(key, catalog)
            for width in catalog[key].get('widths', [480, 960]):
                path = ROOT / "assets/art" / f"{key}-{width}.webp"
                self.assertTrue(path.is_file(), str(path))
                with path.open("rb") as image:
                    header = image.read(12)
                self.assertEqual(header[:4], b"RIFF")
                self.assertEqual(header[8:], b"WEBP")
        for chapter in locale["chapters"]:
            d = chapter["direction"]
            if "leadRaster" in d:
                self.assertIn(d["leadRaster"], catalog)
            for idx, key in d.get("rasterShots", {}).items():
                self.assertIn(key, catalog)
                self.assertIn(idx, d["shots"])
        self.assertIn("srcset=", template)
        self.assertIn("raster-fallback", template)

    def test_jewish_text_source_policy(self):
        for filename in ("index.template.html", "index.html"):
            site = (ROOT / filename).read_text()
            for domain in ("usccb.org", "catholiclibrary.org", "openlxx.com"):
                self.assertNotIn(domain, site)
            self.assertIn("https://www.sefaria.org/The_Book_of_Maccabees_", site)
            self.assertIn("https://www.sefaria.org/The_Antiquities_of_the_Jews.12", site)
            self.assertIn("Kahana_Translation", site)

    def test_accessible_art_and_narration(self):
        template = (ROOT / "index.template.html").read_text()
        self.assertNotIn("<svg", template)
        self.assertNotIn("function characterPortrait", template)
        for marker in ("art-description", 'alt="${esc(label)}"', "audioToggle", "speechSynthesis.speak", "data-audio-scene"):
            self.assertIn(marker, template)

    def test_language_and_floating_audio(self):
        template = (ROOT / "index.template.html").read_text()
        for marker in ('<html lang="en" dir="ltr">', 'lang="${nativeLanguage(p[2])}"', 'lang="${q[3]}"', 'aria-labelledby="dialogTitle"', 'class="audio-bar floating-audio"', 'expandSpeechQueue(blocks,speechPreferences())', 'function languageMarkup', 'he-Latn', 'grc-Latn', 'storyboard-scene.text-scene', 'voice-stress:moderate', 'pause-after:weak', 'speak-as:no-punctuation'):
            self.assertIn(marker, template)

    def test_voice_preview_settings(self):
        template = (ROOT / "index.template.html").read_text()
        for marker in ("function speechParts(", "function pickSpeechVoice(", "function makeUtterance(", "u.voice=voice", "data-pronounce", "englishVoice", "nativeNarration", "pronunciation-edit"):
            self.assertIn(marker, template)

    def test_read_along_controls(self):
        template = (ROOT / "index.template.html").read_text()
        self.assertNotIn('id="audioStop"', template)
        for marker in ("::highlight(narration-word)", "function viewportSpeechStart", "function textRange", "u.onboundary", "function sourceWord", "function speechStart", "Stop narration"):
            self.assertIn(marker, template)

    def test_original_quotes_and_character_cards_are_narrated(self):
        template = (ROOT / "index.template.html").read_text()
        for marker in (".webtoon-chapter .quote > .original", ".webtoon-chapter .quote > .translation", ".profile-strip .char > h3", ".profile-strip .char > .native", ".profile-strip .char > .tag", ".profile-strip .char > p", ".profile-strip .char .card-dates", "lang:el.lang", "function blockSpeechParts", "item.originalLanguage"):
            self.assertIn(marker, template)

    def test_toddler_illustrations(self):
        template = (ROOT / "index.template.html").read_text()
        locale = json.loads((ROOT / "en.json").read_text())
        ids = json.loads(re.search(r'const toddlerArtwork=(\[.*?\]);', template).group(1))
        catalog = json.loads(re.search(r'const artworkCatalog=(\{.*?\});', template).group(1))
        self.assertEqual(len(ids), len(locale["toddler"]))
        self.assertEqual(len(ids), len(set(ids)))
        for key in ids:
            self.assertEqual(catalog[key]["type"], "storybook")
            self.assertTrue((ROOT / "assets/art" / f"{key}-480.webp").is_file())
        self.assertIn("rasterArt(toddlerArtwork[i]", template)

    def test_all_character_cards_have_art(self):
        template = (ROOT / "index.template.html").read_text()
        people = json.loads((ROOT / "characters.json").read_text())
        catalog = json.loads(re.search(r'const artworkCatalog=(\{.*?\});', template).group(1))
        manifest = (ROOT / "assets/art/manifest.js").read_text()
        available = set(json.loads(manifest.split("=", 1)[1].strip().rstrip(";")))
        aliases = {"onias":"onias-court","jason":"jason-negotiation","menelaus":"menelaus-coins","scribe":"eleazar-scribe","mother":"mother-seven-sons","demetrius":"demetrius-court","alcimus":"alcimus-priest"}
        self.assertEqual(len(people), 31)
        for person in people:
            key = aliases.get(person[0], person[0])
            self.assertIn(key, catalog)
            self.assertIn(key, available)
            self.assertTrue((ROOT / "assets/art" / f"{key}-480.webp").is_file())

    def test_local_museum_portraits(self):
        import hashlib
        template = (ROOT / "index.template.html").read_text()
        manifest = json.loads((ROOT / "assets/historical/sources.json").read_text())
        portraits = json.loads(re.search(r'const museumPortraits=(\{.*?\});', template).group(1))
        for key, entry in manifest.items():
            self.assertIn(entry["license"], ("CC0", "CC0 1.0", "Public Domain"))
            self.assertEqual(portraits[entry["person"]]["key"], key)
            self.assertEqual(portraits[entry["person"]]["record"], entry["record"])
            image = (ROOT / "assets/historical" / (key + ".webp")).read_bytes()
            self.assertEqual(image[:4], b"RIFF")
            self.assertEqual(image[8:12], b"WEBP")
            self.assertEqual(hashlib.sha256(image).hexdigest(), entry["sha256"])

    def test_methodology_and_inline_references(self):
        template = (ROOT / "index.template.html").read_text()
        for marker in ("How this story was created", "Numbered references", "Additional recorded research lookups", "function footnote(k)", "footnotes(p.slice(2))", "footnote(q[4])", "footnotes(summaryReferences[i])", "data-footnote", "projectRepo"):
            self.assertIn(marker, template)
        records = json.loads(re.search(r'const auditResearch=(\[.*?\]);', template).group(1))
        self.assertGreater(len(records), 40)
        self.assertEqual(len(records), len({r["url"] for r in records}))
        self.assertTrue(all(r["url"].startswith("https://") for r in records))

    def test_semantic_cards_and_narration_text(self):
        template = (ROOT / "index.template.html").read_text()
        self.assertIn('<article class="char"', template)
        self.assertIn('class="bio-link"', template)
        self.assertIn("function narrationTextNodes(el)", template)
        self.assertIn("text:narrationText(el)", template)
        self.assertIn("for(const n of narrationTextNodes(el))", template)

    def test_hebrew_translation_coverage(self):
        en = json.loads((ROOT / "en.json").read_text())
        he = json.loads((ROOT / "he.json").read_text())
        self.assertEqual(len(he["summary"]), len(en["summary"]))
        self.assertEqual(len(he["toddler"]), len(en["toddler"]))
        for chapter in he["chapters"]:
            original = next(c for c in en["chapters"] if c["id"] == chapter["id"])
            self.assertEqual(len(chapter["panels"]), len(original["panels"]))
        self.assertTrue(all(re.search(r"[א-ת]", p[1]) for p in he["summary"] + he["toddler"]))
        self.assertIn("hebrew-data", (ROOT / "index.html").read_text())

    def test_webtoon_content_and_assets(self):
        import hashlib
        story = json.loads((ROOT / "webtoon.json").read_text())
        source = json.loads((ROOT / "en.json").read_text())
        self.assertEqual([c["id"] for c in story["chapters"]], [c["id"] for c in source["chapters"]])
        panels = [p for c in story["chapters"] for p in c["beats"]]
        self.assertEqual(len(panels), 129)
        self.assertTrue(all(p["captionPosition"] in ("before", "after", "none") for p in panels))
        self.assertTrue(all((p["captionPosition"] == "none") == (not p["text"]) for p in panels))
        self.assertGreater(sum(p["captionPosition"] == "before" for p in panels), 20)
        self.assertGreater(sum(p["gutter"] == "hold" for p in panels), 10)
        self.assertTrue(all(p["gutter"] in ("close", "hold", "transition") for p in panels))
        self.assertTrue(all(re.search(r"[א-ת]", c["titleHe"]) for c in story["chapters"]))
        self.assertTrue(all(re.search(r"[א-ת]", p["descriptionHe"]) and bool(p["text"]) == bool(p["textHe"]) for p in panels))
        self.assertEqual(len({p["id"] for p in panels}), len(panels))
        self.assertLessEqual(max(len(p["text"].split()) for p in panels), 28)
        self.assertGreaterEqual(sum(not p["text"] for p in panels) / len(panels), .09)
        self.assertLessEqual(sum(len(p["text"].split()) for p in panels), 2000)
        for chapter in story["chapters"]:
            self.assertTrue(chapter["beats"][0]["text"], chapter["id"])
            self.assertTrue(any(p["text"] for p in chapter["beats"][-2:]), chapter["id"])
            self.assertTrue(all((not p["text"]) == (p["pause"] == "quiet") for p in chapter["beats"]))
        original = set(json.loads((ROOT / "assets/art/manifest.js").read_text().split("=",1)[1].strip().rstrip(";")))
        generated = json.loads((ROOT / "assets/webtoon/manifest.json").read_text())
        self.assertTrue({p["key"] for p in panels} <= original | set(generated))
        for key, entry in generated.items():
            payload = (ROOT / "assets/webtoon" / (key + ".webp")).read_bytes()
            self.assertEqual(hashlib.sha256(payload).hexdigest(), entry["sha256"])
            self.assertGreater(entry["height"], entry["width"])
            self.assertTrue((ROOT / entry["source"]).exists())
        self.assertEqual(sum(v["type"] == "coin-derived portrait" for v in generated.values()), 5)
        self.assertEqual(json.loads((ROOT / "assets/webtoon/manifest.js").read_text().split("=",1)[1].strip().rstrip(";")), generated)

    def test_build_matches_committed_site(self):
        html = ROOT / "index.html"
        before = html.read_bytes()
        subprocess.run([sys.executable, str(ROOT / "build.py")], check=True)
        self.assertEqual(before, html.read_bytes(), "Regenerate index.html after editing content")
        for key, filename in [("locale", "en.json"), ("character", "characters.json"), ("battle", "battles.json")]:
            match = re.search(r'<script id="' + key + r'-data" type="application/json">(.*?)</script>', html.read_text(), re.S)
            self.assertIsNotNone(match)
            self.assertEqual(json.loads(match.group(1)), json.loads((ROOT / filename).read_text()))

if __name__ == "__main__":
    unittest.main()
