# The Hammer & the Flame

A mobile-first illustrated history of Hanukkah and the Maccabean revolt, told from a sympathetic Jewish perspective. The adult saga, TL;DR and toddler editions have independent navigation. No backend or build step needed to read.

## Read and develop

[GitHub Pages](https://barakplasma.github.io/hammer-and-flame/) or open `index.html` locally. The site uses CDN fonts, GSAP and Leaflet; geographic map tiles and credited archival artwork require connectivity. accessible text descriptions and all narrative text remain embedded for offline reading.

```sh
python3 build.py
python3 -m unittest discover -s tests -v
```

Edit `en.json`, `characters.json`, `battles.json` or `index.template.html`, then rebuild. Source-linked scene records have the shape `[heading, text, optionalSourceId]`.

## Editorial status

- 16 chapters; 156 scenes; 11,822 main-narrative words; about 66 minutes at 180 words per minute, excluding optional biographies and reference reading.
- 31 expanded character dossiers with distinct symbolic portraits, life and career, significance, uncertainties and source links; eight campaign dossiers; separate TL;DR and toddler editions.
- Ancient texts, modern scholarly references, short original-language quotations, historical source notes.
- Public-domain historical illustrations are credited individually. The engravings and accessible text descriptions are not archaeological reconstructions. Original painted comic art and complete Hebrew localization remain outstanding.
- No Wikipedia articles used as historical sources. Wikimedia Commons is used only for public-domain artwork records. Grokipedia remains a preferred tertiary reference when independently accessible; primary texts and scholarship take priority.

The adult edition has mature historical themes, but no intentionally graphic imagery. Dates, locations and reconstructed interpretations carry caveats. This is a sourced editorial draft, not an independently peer-reviewed publication.

## Webtoon composition

The [Clip Studio vertical scrolling guide](https://www.clipstudio.net/how-to-draw/archives/157055) informs the adult edition's mobile composition. Each chapter has an editable `direction` object in `en.json`: palette (`tone`), lead illustration, per-scene illustration choices (`shots`), and slower or quicker spacing (`pauses`, `quick`). Text is segmented into short sentence groups at render time; the complete narrative remains in the locale file. Mature and toddler modes are separate. For future production art, compose chapters on a continuous tall canvas, export text-free responsive image segments, and retain accessible HTML text for localization. Review the compositions at phone viewport sizes before finalizing new illustrations. Unillustrated scenes display accessible text descriptions.

## Generated raster artwork

See [art bible](docs/art-bible.md). The rendering pipeline supports local responsive 480px and 960px WebP illustrations, lazy loading, an explicit artwork manifest and accessible text descriptions. The first nine image pairs are committed and enabled in `assets/art/manifest.js`. For future batches, add both WebP sizes for each ID and update the manifest; no HTML rebuild is needed for activating existing catalog IDs. The toddler art is intentionally separate.

## Source policy

Use Sefaria first for Tanakh, rabbinic texts, 1–2 Maccabees and Josephus. Prefer Jewish translations when available (including the Kahana Hebrew edition of 1 Maccabees); Sefaria may also host non-Jewish translations, whose provenance should be checked before quoting. For ancient Greek wording, use academic critical editions or scholarly digital transcriptions. Use Jewish historical scholarship, Israeli institutions and other academic sources for historical context. Do not cite Catholic or other Christian religious websites for biblical or Jewish religious texts. The project's English narrative and short original-language quotations are distinct from linked translations.

### Artwork batch 02

Eight landscape narrative panels are uploaded. They use a single native-size 480px WebP rather than upscaled duplicates. GitHub Pages runs `python3 scripts/update_art_manifest.py` before deployment to activate every complete known image set; upload the WebP files directly to `assets/art/`, without editing the manifest. Run the same script locally to activate images for local reading. The existing nine portrait/environment anchors retain both sizes.

## Read aloud and accessible imagery

The adult and TL;DR editions have a sticky Play/Pause/Resume and Stop narration control. Playback starts at the first visible scene and continues through the remaining story in short utterances; pause resumes at the last reported word boundary (or the start of the current segment on browsers without boundary events). Narration reads English narrative and translated quotations, not source menus or image descriptions. The browser's speech service supplies the voice; availability and background playback vary by device. Missing or failed images display their description as ordinary accessible text, never SVG artwork. The toddler edition uses text descriptions until separate child-friendly images are available.

### Speech and mobile accessibility

The narration control floats at the bottom of the screen. Text-only scenes and unavailable images use compact spacing; descriptions remain visible. Native-language names and quotations identify their languages with HTML `lang` attributes. Controls use native buttons, accessible labels, a polite live status and labelled dialogs. The [CSS Speech Level 1](https://www.w3.org/TR/css-speech-1/) declarations add optional pacing, emphasis, voice-rate and punctuation guidance to headings, narrative, quotations and image descriptions. Assistive technology support varies; semantic HTML remains the baseline. The built-in Web Speech API narrator independently applies a small pronunciation dictionary to Seleucid(s) and Maccabim, leaving the visible text untouched. See Reading settings (Aa) for the pronunciation guide. Actual screen readers use OS voices, not the narrator's substitutions.

### Pronunciation controls

Reading settings (Aa) offers voice selection, per-word playback tests and editable English sound-alikes for Seleucid and Maccabim. The narrator breaks mixed-language speech into separate utterances; it selects a Hebrew voice for מַכַּבִּים if one is exposed by the browser, otherwise it uses an English approximation. The chosen English voice is also applied explicitly. Pronunciation is not guaranteed on every engine; the test buttons allow verification and custom tuning on the actual device. These controls do not modify the printed text or OS screen-reader dictionary. No external speech API or paid service is required.
