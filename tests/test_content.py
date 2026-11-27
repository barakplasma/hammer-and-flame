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
