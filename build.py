#!/usr/bin/env python3
"""Generate a portable standalone HTML from the English narrative and data."""
import json
from pathlib import Path
root=Path(__file__).resolve().parent
s=(root/'index.template.html').read_text()
for token,name in [('__LOCALE__','en.json'),('__HEBREW__','he.json'),('__WEBTOON__','webtoon.json'),('__CHARACTERS__','characters.json'),('__BATTLES__','battles.json')]:
    s=s.replace(token,json.dumps(json.loads((root/name).read_text()),ensure_ascii=False).replace('</','<\\/'))
(root/'index.html').write_text(s)
