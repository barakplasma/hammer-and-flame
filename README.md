# The Hammer & the Flame

A mobile-first illustrated history of Hanukkah and the Maccabean revolt, told from a sympathetic Jewish perspective. The adult saga, TL;DR and toddler editions have independent navigation. No backend or build step needed to read.

## Read and develop

[GitHub Pages](https://barakplasma.github.io/hammer-and-flame/) or open `index.html` locally. The site uses CDN fonts, GSAP and Leaflet; geographic map tiles and credited archival artwork require connectivity. accessible text descriptions and all narrative text remain embedded for offline reading.

```sh
python3 build.py
python3 -m unittest discover -s tests -v
```

Edit `en.json`, `characters.json`, `battles.json` or `index.template.html`, then rebuild. Source-linked scene records have the shape `[heading, text, ...sourceIds]`.

## Editorial status

- 16 chapters; 116 scenes; approximately 7,700 main-narrative words; about 43 minutes at 180 words per minute, excluding optional biographies and reference reading.
- 31 expanded character dossiers with distinct symbolic portraits, life and career, significance, uncertainties and source links; eight campaign dossiers; separate TL;DR and toddler editions.
- Ancient texts, modern scholarly references, short original-language quotations, historical source notes.
- Public-domain historical illustrations are credited individually. The engravings and accessible text descriptions are not archaeological reconstructions. Original painted comic art and complete Hebrew localization remain outstanding.
- No Wikipedia articles used as historical sources. Wikimedia Commons is used only for public-domain artwork records. Grokipedia remains a preferred tertiary reference when independently accessible; primary texts and scholarship take priority.

The adult edition has mature historical themes, but no intentionally graphic imagery. Dates, locations and reconstructed interpretations carry caveats. This is a sourced editorial draft, not an independently peer-reviewed publication.

## Webtoon composition

The [Clip Studio vertical scrolling guide](https://www.clipstudio.net/how-to-draw/archives/157055) informs the adult edition's mobile composition. Each chapter has an editable `direction` object in `en.json`: palette (`tone`), lead illustration, per-scene illustration choices (`shots`), and slower or quicker spacing (`pauses`, `quick`). Text is segmented into short sentence groups at render time; the complete narrative remains in the locale file. Mature and toddler modes are separate. For future production art, compose chapters on a continuous tall canvas, export text-free responsive image segments, and retain accessible HTML text for localization. Review the compositions at phone viewport sizes before finalizing new illustrations. Unillustrated scenes display accessible text descriptions.

### Source references

References to Sefaria texts show their textual citation inline. Sefaria Linker opens source text in a popup; on smaller screens or if Linker is unavailable, the reference opens the source directly. Other sources use numbered notes. Selecting a note number in the source list returns to the particular citation that opened it. The footer uses Sefaria’s [open-use attribution badge](https://developers.sefaria.org/docs/usage-of-our-name-and-logo).

## Generated raster artwork

See [art bible](docs/art-bible.md). The rendering pipeline supports local responsive 480px and 960px WebP illustrations, lazy loading, an explicit artwork manifest and accessible text descriptions. The first nine image pairs are committed and enabled in `assets/art/manifest.js`. For future batches, add both WebP sizes for each ID and update the manifest; no HTML rebuild is needed for activating existing catalog IDs. The toddler art is intentionally separate.

## Source policy

Complete English and Hebrew editions of both books and the English Sefaria excerpts are available with [edition credits](sources/README.md).

Use Sefaria first for Tanakh, rabbinic texts, 1–2 Maccabees and Josephus. Prefer Jewish translations when available (including the Kahana Hebrew edition of 1 Maccabees); Sefaria may also host non-Jewish translations, whose provenance should be checked before quoting. For ancient Greek wording, use academic critical editions or scholarly digital transcriptions. Use Jewish historical scholarship, Israeli institutions and other academic sources for historical context. Do not cite Catholic or other Christian religious websites for biblical or Jewish religious texts. The project's English narrative and short original-language quotations are distinct from linked translations.

### Artwork batch 02

Eight landscape narrative panels are uploaded. They use a single native-size 480px WebP rather than upscaled duplicates. GitHub Pages runs `python3 scripts/update_art_manifest.py` before deployment to activate every complete known image set; upload the WebP files directly to `assets/art/`, without editing the manifest. Run the same script locally to activate images for local reading. The existing nine portrait/environment anchors retain both sizes.

## Read aloud and accessible imagery

The adult and TL;DR editions have a floating Play/Stop narration control. Playback starts at the first visible scene and continues through the remaining story in short utterances; pause resumes at the last reported word boundary (or the start of the current segment on browsers without boundary events). Narration reads the story, inline character-card names, native names, roles, descriptions and dates, plus original-language quotations followed by their English translations. It excludes source menus and decorative image descriptions. The browser's speech service supplies the voice; availability and background playback vary by device. Missing or failed illustrations display a Placehold.co image with the intended illustration description as alt text. If the remote placeholder cannot load, the browser retains the alt text. Actual illustrations have individual captions; the general historical-art caveat appears in the source notes. The toddler edition uses its own child-friendly images and the same accessible placeholder mechanism.

### Speech and mobile accessibility

Native-language names and quotations identify their languages with HTML `lang` attributes. Uncommon transliterated Hebrew and ancient Greek terms have semantic language-of-parts markup, while familiar English vocabulary and established English forms retain the page language. The original visible text is unchanged for search, translation, Braille and screen readers. No forced phonetic spellings, hidden substitute labels or screen-reader pronunciation overrides are used.

See [Adrian Roselli's guidance](https://adrianroselli.com/2023/04/dont-override-screen-reader-pronunciation.html), [WCAG 2.2 language of parts](https://www.w3.org/WAI/WCAG22/Understanding/language-of-parts.html), and [CSS Speech Level 1](https://www.w3.org/TR/css-speech-1/). CSS Speech is progressive enhancement with limited support, not a pronunciation API.

The optional website narrator uses the same curated glossary to speak native forms with available matching Hebrew or modern Greek voices; this is separate from assistive technology. Readers can disable native narration in Aa, select an English voice, and listen to glossary examples. Missing native voices fall back to the original printed wording. Modern Greek is not an authentic reconstruction of ancient Greek. Aramaic, Latin, Assyrian or other languages should be tagged only when genuinely present; do not invent historical translations or assume modern dialect voices are interchangeable. The glossary is defined in the HTML template and must be reviewed when adding terms or translating.

### Synchronized reading

The adult and TL;DR modes use a single floating Play/Stop button. Playback starts at the selected word, if a text selection is present, or the first word on the line closest to 35% of the usable viewport. It follows the visible text automatically. Speech boundary events highlight the corresponding original text using DOM ranges and the CSS Custom Highlight API, including native-language substitutions. If a browser does not report word boundaries or support the Highlight API, the active text block is highlighted instead; no synthetic word timing is invented. Stop clears narration and highlighting; pressing Play again starts from the current viewport. Actual eye position cannot be measured.

Original-language quotations and inline character cards are queued in DOM order, including cards further along a horizontally scrolling strip. The narrator requests the original block language, even when optional native-term narration is off. Greek can use a modern Greek voice when ancient Greek is unavailable; Hebrew uses an available Hebrew voice. Aramaic is not silently relabelled Hebrew. If a language is unsupported and the speech engine reports an error, narration reports it and continues. The separate character encyclopedia dialog is not included in automatic story narration.

### Artwork batch 03 and editorial pass 01

Eight further illustrations are catalogued and assigned to the Jerusalem Divided and The Tyrant chapters. Upload the batch 03 WebP files to `assets/art/` to activate them. See [editorial pass 01](docs/editorial-pass-01.md) for the first 29 rewritten scenes. The current art is imaginative, not a reconstruction; the Egypt encounter image uses symbolic scenery.

### Batch 04 and artwork transfer

Eight new persecution and early-resistance panels are committed alongside their placements. A private Google Drive staging folder was used to transfer encoded WebP bytes from the image workspace to the GitHub connector. Each Git blob SHA was checked against the locally computed hash before committing. No public sharing, credentials in files, or manual artwork upload is required.

### Batch 05 and editorial pass 03

Eight new panoramic panels (16 responsive assets) are committed. The Emmaus, Beth Zur and Temple dedication chapters have been edited, bringing the total to 98 revised scenes. See `docs/editorial-pass-03.md` and the art bible.

### Batch 06 and editorial pass 04

Eight additional illustrations cover the renewed imperial expedition, negotiations, Nicanor's era and Judah's death. The 30 revised scenes are documented in [editorial pass 04](docs/editorial-pass-04.md). Artwork is automatically transferred and verified before committing.

### Editorial pass complete

The first developmental edit now covers all 16 chapters and 156 narrative scenes. See [the final editorial pass](docs/editorial-pass-05.md). A dedicated source/chronology audit and copyedit remain separate tasks.

### Reader copyedit

A reader-facing copyedit of the English and Hebrew text: shorter scenes, fewer hedges, more primary-source detail. See [the reader copyedit pass](docs/reader-copyedit-pass-01.md).

### Batch 07

Eight further illustrations cover Jonathan, Simon and the epilogue, bringing the catalog to 57 images. All 16 chapters now have generated art and the first narrative edit is complete.

### Batch 08 — illustrated toddler edition

All nine bedtime-story pages now have their own gentle storybook illustrations, with revised read-aloud prose and accessible alt text. The art is symbolic rather than archaeological or ritual instruction. The catalog contains 66 illustrations; all transfers are verified and committed automatically.

### Batch 09

Nine new character portraits; 75 illustrations in total, and 21 of 31 character cards illustrated.

### Batch 10 — character coverage complete

Ten remaining character portraits are committed and enabled. All 31 character cards have generated artwork (including seven reused scene illustrations). Total: 85 unique illustrations. A dedicated portrait for each of the seven scene-backed cards remains an optional refinement.
