# The Hammer & the Flame

A mobile-first illustrated history of Hanukkah and the Maccabean revolt from a sympathetic Jewish perspective. Includes a mature main story, five-minute summary, toddler edition, character encyclopedia and geographic battle atlas.

Open `index.html` in a browser or serve it on any static host. No build required; CDN fonts, GSAP and Leaflet enhance the experience. Map tiles require connectivity.

## Build and check

```sh
python3 build.py
python3 -m unittest discover -s tests
```

Edit the English content in `en.json`, the biographies in `characters.json`, the battle dossiers in `battles.json`, or the interface in `index.template.html`, then rebuild.

## Editorial status

Expanded draft: 16 chapters, 108 narrative scenes, approximately 6,907 words of main narrative, 31 biographies and 8 battle dossiers. Chapter estimates use 180 words/minute and round up; optional biographies and sources add time. The intended hour-long main narrative and commissioned-quality illustrated panels are not yet complete. Existing symbolic SVGs are not archaeological reconstructions. Historical sources are linked in context; dates and disputed locations remain approximate. No Wikipedia sources. Grokipedia is preferred to Wikipedia but has not been verified; primary texts and academic sources take priority.

Hebrew localization: translate JSON and remaining interface labels, preserve original quotations, set lang/dir, and test RTL. Current edition is English.

## Next steps

- Expand the narrative and biographies toward the one-hour reading goal.
- Replace symbolic SVGs with original consistent historical comic panels.
- Add Hebrew localization and verify RTL on mobile.
- Validate source references, chronology, browser navigation and live map behavior.
