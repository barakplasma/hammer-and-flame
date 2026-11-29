# Mobile Webtoon adaptation v1

The reference edition remains unchanged and authoritative for historical detail, with footnotes and methodology. The visual edition is a separate, image-led adaptation. WEBTOON CANVAS supports long vertical episodes sliced into 800 × 1280 px upload images; this independent site instead uses responsive panels and 9:16 portrait art where possible. See https://www.webtoons.com/en/notice/detail?noticeNo=1766 and https://www.webtoons.com/en/creators101/webtoon-academy.

Project-specific targets (not official platform requirements): 0–20 words per panel, 35 absolute maximum, at least 30% silent beats, portrait-first composition, occasional wide establishing or detail inserts. Prefer real visual transitions to text-only blocks. Preserve original art without cropping important subjects; existing wide assets may be temporarily retained. Compress the story rather than make every original scene a screen. The visual edition has 129 panels in 16 chapters and 650 narration words; the long-form reference remains available. Deliberately shorter than the initial 35–60 screens-per-chapter proposal in response to the user’s length concern.

All new artwork is generated historical interpretation. For coin-grounded rulers, feed the actual licensed coin photograph to the image model. Display the new portrait as primary and the original artifact separately in biography evidence, with the collection record and provenance. Color, front-facing anatomy and clothing remain conjectural. Keep text in HTML for accessibility, translation, narration and footnotes. Never embed narration as raster text. Planned placeholders describe the specific missing composition and retain portrait dimensions. Do not invent private dialogue.

## Implemented metrics
129 panels, 39 silent (30.2%), 650 words of caption narration. 49 new vertical narrative compositions and five coin-derived portraits are imported from FLUX Kontext Pro jobs. The generated WebP files, source-image paths, prediction IDs and hashes are recorded in assets/webtoon/manifest.json. Existing wide images are retained where appropriate rather than forcibly cropping. No visual or numismatic authenticity is implied by successful generation. The long-form reference and the partial Hebrew edition are preserved.

## Hebrew visual edition
The same complete storyboard is available in Hebrew, including all chapter titles, every caption and all 129 alternative-text descriptions. Reading anchors and narration are language-specific. The long Hebrew reference edition remains a separate partial translation.

## Narrative continuity revision
The original severe word budget was superseded by the continuous-narrative edit. Current English caption count: 1487; silent panels: 26 of 129; maximum 20 words per caption. Narrative coherence takes priority over maximizing silent panels. See [continuous narrative edit](webtoon-continuous-narrative.md).

## Second continuity pass
1686 words, 18 silent panels; 20 maximum words per caption. Do not remove necessary story information to satisfy a quota. Chapter reference links are now grouped at the end, while inline notes remain. Narration follows the captions without chapter-heading interruptions.

## Scroll rhythm and reader controls
Captions are authored in story order and may precede an image to set up a scene or follow an image to reveal its meaning. These placements are stored as captionPosition on each beat and match DOM order for narration. Gutters have explicit editorial meaning: close continuity, a held emotional pause, or a chapter transition. The art retains its intrinsic proportions; no automatic overlays cover faces or objects. Smaller chapter headings and a compact bilingual reader bar preserve the phone viewport. Language changes retain the panel and approximate fractional reading position, including a return switch. The narrator starts with the active panel's caption if no text is visible. All existing 129 IDs, captions, and artwork are preserved. Browser tests cover both languages, DOM order and language switching; visual composition has not been independently reviewed image by image.
