---
id: "archival-image-coverage-verification"
title: "Verifying archival images, case boundaries and search coverage"
summary: "Check archival case boundaries, image order and which pages were actually inspected before calling a search complete."
kind: "judgment"
scope: {"platforms": [], "tasks": ["catalogue/cover disagreements, conflicting readings or completeness claims."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "ARCHIVAL-IMAGE-COVERAGE-VERIFICATION-01", "text": "A completed reader session establishes execution coverage, not transcription accuracy. A new surname was not searched merely because its pages occurred in an earlier sweep for other names."}]
handoff: ["ai-for-documentary-records", "corpus-seeded-name-search", "evidence-proof-judgment", "jewishgen-search-family-reconstruction", "muscovite-census-settler-origin-recovery", "russian-revision-list-household-chaining"]
checked: "2026-10-18"
checked_basis: "opened 2026-10-18"
capabilities: {"browse": [], "local_script": [], "extensions": [], "data_transfer": ["request"], "contact": ["contact"]}
router: {"section": "Research method", "group": "Search coverage and name searches", "order": 8}
---

# Recipe: Verifying archival images, case boundaries and search coverage

Use when an image, transcription, catalogue or name index disagrees with another copy, or when reporting that a case was completely inspected. This recipe verifies the source and the inspected scope; identity conclusions belong to [evidence-proof-judgment.md](evidence-proof-judgment.md).

## Contents

- Separate the objects before counting them
- Catalogue disagreements and reading order
- Report coverage as pages × targets
- Adjudicate each field against the image
- Scan availability and index coverage are different questions

## Separate the objects before counting them

Keep the archival case/volume, digital file or image group, index record, and person distinct. Record the archive/fund/inventory/case, film or DGS, item or digital part, viewer image, and printed page or leaf/verso in separate fields. Preserve identifiers literally before adding a proposed mapping.

For a transcript, retain its image/leaf binding, version or timestamp, and whether human correction is established. Manually triggering recognition still produces machine text. An unavailable newer version neither makes an older transcript current nor disproves its readings. Identify the text actually consulted and its unchecked relationship to the image.

If an original register is unavailable but separately prepared transcriptions are available,
compare their entries and stated record-type coverage for the same target name and period.
Retain both derivative locators, their claimed common original and unresolved discrepancies
or bindings. One transcript's silence does not establish that the original omitted an event;
agreement between copies is not independent corroboration. Family Locket describes a second Jacob Fisher marriage found in a handwritten copy but absent from the typed one, according to the partially inspected lecture transcript [S26]. Compare the two brides’ names and the dates before deciding whether both entries name the same man.

FamilySearch distinguishes image numbers, record pages, household numbers and family numbers. Its item-grouping instructions allow multiple books on a film and a book split across films. A film's image count therefore cannot establish a particular case's boundaries. [S1, S2]

In the FamilySearch Explore Historical Images web viewer, open the image group and use the 3×3 grid icon to see its thumbnails [S69 @2026-11-20].

Scroll through the thumbnails to gauge the group's extent and look for a later title page, a cue from the available excerpt [S68]. Open each candidate title page and its neighbouring frames at readable size. Record the starting image number for each volume you confirm.

For the requested item, inspect opening and closing material and representative interior pages. Reconcile its covers, title boards, headings, foliation and entries with the catalogue. A readable copy's own page count is not independent evidence that it contains the whole case. If an inventory, certification or other copy establishes a boundary, cite that evidence; otherwise report inspected pages with completeness unresolved.

When using a scan of a loose document, check both faces and the full margins even if the visible face is legible. Inspect any face or margin the scan omits in another exposure or the original when available. Record any area you still cannot inspect as a coverage gap [S70].

**Privacy gate:** <!-- privacy-gate: request --> A request for further sheets of a case file asks for more about the people it names, who may be living; answer the privacy gate in `SKILL.md` before you send it, and apply its rule for third persons named in the file.

When an archive sends copies it selected from a case file, list the archival sheet numbers actually received. The highest number shows only that the file was at least that long; gaps in the foliation mark sheets not supplied. Record the packet as an excerpt with its known minimum extent, not as the case. Request the remaining sheets, citing the sheet numbers already received, and record whether the archive supplied them or withheld them. The [repression-file copy reports](https://forum.j-roots.info/viewtopic.php?f=64&t=561) motivate this. Sheet numbers do not show what omitted sheets contain or whether they can be released, and an unexplained gap is not evidence that nothing more was recorded.

When a repository directs you to microfilm and the item is absent, compare the series description with the roll's scope and inspected frames, following the example from the available excerpt [S71]. Request access to the unfilmed material once the comparison locates the gap, giving the series entry, the film and roll identifiers, and the frame range that shows where the item should fall [S72].

When reading a case file in a reading room, record three categories by sheet number: sheets inspected, sheets kept in sealed envelopes or otherwise withheld, and sheets shown without permission to copy and noted only by hand. Withheld is not missing, and neither status shows what those sheets contain. Note the viewing date and any further release after a request, because access to the same file can change. Originals released to the family may have been replaced by copies with receipts. The [sealed-envelope reports](https://forum.j-roots.info/viewtopic.php?f=64&t=561) and a [quoted access regulation](https://forum.j-roots.info/viewtopic.php?f=64&t=564) motivate this. They do not establish any archive's current practice.

On a record page in Romania’s Descoperă Arhivele Naționale portal, open the "Media / Fișiere" list and save every numbered scan PDF when keeping a local copy of the register [S86 @2026-11-22], [S87 @2026-11-22]. If listed, keep the separate `_IDX.pdf` with the finding aids. Record each scan PDF's page range and reconcile the transitions and volume boundaries before reporting coverage.

When a supplied archival image package includes a repository-produced HTML companion, retain
it beside the images. It may preserve the archival signature, reported image count, repository
link and received usage statement that image filenames omit. Bind it to the stated unit and
apply the existing extent checks separately. The [NRW archive download description](https://www.compgen.de/2025/10/landesarchiv-nrw-mit-neuen-digitalisaten-und-downloadmoeglichkeiten/)
motivates retaining that source object; a stated count does not establish complete coverage.

## Catalogue disagreements and reading order

If a copy-holder's short catalogue description leaves several possible originating files,
inspect an actually available fuller catalogue representation and the copy's title board.
Keep the copy item/film key and proposed original repository/signature separate; bind only
the supported original unit and inspected copy extent. The [CAHJP copy example](https://forum.j-roots.info/viewtopic.php?f=153&t=1225)
describes a fuller MARC record, without establishing current fields or controls. A selected-city
copy can be a fragment of the original case; leave an unsupported binding unresolved.

Classify a disputed number before correcting it: archive case, old office reference, volume, act, page or leaf. An old cover and a current inventory can use different identifiers for the same physical object. Preserve both readings and seek their binding; a numerical pattern on neighbouring covers only suggests a mapping. Read struck-out and replacement labels together. A deciphered digit alone does not settle current catalogue attribution.

Treat a fund/inventory/case citation from older notes or a publication as a dated, second-hand lead recorded with its citing source, not as a current locator. If it does not match the current inventory or cover label, check for renumbering, splitting during restoration, or parts moved into separate units. Map it through an archive conversion table where one is available, then read the sheet numbers again and keep the old and new locators. Recheck 'lost' conclusions made under the old numbering. The [renumbered-inventory discussion](https://rodgersforum.borda.ru/?1-3-0-00000102-000-0-0-1780133454=), [separated-lists note](https://rodgersforum.borda.ru/?1-36-0-00000063-000-0-0-1769266561=) and [secondary-citation caution](https://forum.j-roots.info/viewtopic.php?f=181&t=4753) motivate this. They do not supply a conversion table.

If separately catalogued sections have continuous page numbers, test whether they came from one binding. Compare the end of one section with the start of the next, then check the physical binding and section markers if available. Record the separate catalogue locators and carry the proposed binding as a hypothesis until the original or other binding evidence confirms it [S73].

When consecutive files of minutes appear to leave a date gap, read the entire finding aid and follow each labelled date sequence separately. Distinguish draft minutes from regular minutes. If the filename leaves their status unclear, use the section headings and check the end of the original binding for appended drafts [S74].

If a later minute cites a missing earlier minute, record the cited date and section alongside the later minute's locator and use them to search the correct run [S74]. When minutes record a submission whose attachment is missing, cite the minute for the dated submission and leave the attachment's contents unresolved [S75].

For historical building-permit drawings, use the property or project identifier to group the catalogue entries, such as district, block and plot [S77]. Date each relevant sheet from its approval stamp or drafter's annotation before using it to establish a building sequence. If a sheet shows only the floor plan, search the other entries for its elevation and verify that both sheets belong to the same project [S76].

Check sequence independently from totals. Compare foliation, headings and entries continuing across pages, including transitions between digital parts. Repeated page labels can represent recto/verso, restarted numbering or another section. A complete image set can still be in the wrong order. Do not renumber or merge items from filenames alone.

Check a newspaper page's printed title, date or issue number against the issue under which it appears. Use printed pagination and continuations to check the order of neighbouring images. If the grouping conflicts with the printed identifiers, resolve the issue and page from another copy or hold the citation open [S78].

Before jumping through an unindexed group, inspect title/end cards and readable internal
labels to establish its arrangement and direction. An end-of-roll card at the first image
is a clue to check for reversed order. Within a section whose observed labels support an
ordered run, retain the labeled positions and use progressively smaller forward/backward
jumps toward the target label. Recheck the arrangement at section changes; if labels are
inconsistent or the material is loose, use a bounded sequential inspection instead. Save
the anchor locators and ranges actually inspected: jumping over images does not search
them or establish that a target is absent. The map-roll demonstration motivates this
navigation aid, without verifying the original roll or any household location. [S25]

When a folded letter, card or overlay conceals part of an entry, inspect adjacent frames
for another exposure with it opened or lifted. Confirm that both images show the same
item, retain both locators and distinguish the as-found view from the revealed text.
A repeated exposure is a possibility to check, not a guarantee that hidden text was
captured. If none is available, retain the obscured area as an inspection gap. [S24]

For an unnumbered verso, inspect the actual preceding recto and surrounding sequence before
assigning a leaf/verso binding; leave it unresolved when that context is missing. A film-end
card directing continuation on another reel leaves that part queued until inspected. Keep
printed page, original folio and viewer frame separate rather than deriving one with a fixed
ratio. The [evacuation-film examples](https://forum.j-roots.info/viewtopic.php?f=197&t=1199)
sharpen the sequence check without establishing that the reported images are complete.

When an index points into an earlier image set, locate a known entry or heading in both
versions and retain its old/new coordinates before reusing the pointer. Added or removed blank
and duplicate frames can break a fixed offset. Leave the conversion unresolved if the needed
version is unavailable; an absent film field does not prove that no film exists. The
[Lithuanian image-set example](https://forum.j-roots.info/viewtopic.php?f=164&t=1202)
motivates this version-specific anchor check.

Do not take an image's record type, denomination or jurisdiction from the collection title. Open the image's own citation or information panel and the volume's headings. Record which parishes, chapels and event types it actually contains; a volume can interleave several. When one image differs from its neighbours, compare the adjacent images and identify it by its printed form heading. The [mislabelled register](https://www.youtube.com/watch?v=jfWVACjBbbM) and [burial-permit](https://www.youtube.com/watch?v=WO4b4eUWm2s) examples motivate this. They do not establish how common mislabelling is or why an item was filed there.

An inventory line, file title or online catalogue heading can describe only the first document bound into a composite file, use vague wording such as "various villages", carry a wrong year, or lag behind an approved revised inventory. Before ruling a file in or out, inspect it or a published contents list. Record each bound part with its district, year, record type and leaves, and keep the title and inventory version used beside what the file shows. An archive reply based on titles does not establish what a fond lacks. Before reporting a church's year missing, check later-added inventory entries and cases titled for related churches of the same place. The [composite revision-file listing](https://rodgersforum.borda.ru/?1-7-0-00000156-000-0-0-1768979291=), [misdated confession-list report](https://rodgersforum.borda.ru/?1-7-0-00001243-000-0-0-1778141289=), [catalogue-heading note](https://rodgersforum.borda.ru/?1-29-0-00000095-000-0-0-1681915156=) and [inventory-title discussion](https://rodgersforum.borda.ru/?1-14-0-00000075-000-0-0-1768980711=) motivate this. None shows how common such errors are.

A scanned or user-transcribed inventory can itself be incomplete. Read its heading notes for sheets skipped during scanning, and note any superseded inventories it lists. Treat a gap in file numbers in such a copy as an uninspected stretch of the inventory, not as an absent file. Confirm against the archive's full current inventory before reporting a file or parish-year missing. The [scanned-inventory transcriptions](https://rodgersforum.borda.ru/?1-3-0-00000104-000-0-0-1731557574=) and [their earlier part](https://rodgersforum.borda.ru/?1-3-0-00000101-000-0-0-1701788730=) motivate this. They do not show what the skipped sheets listed or whether the missing numbers exist.

## Report coverage as pages × targets

For each assigned page, retain its source locator, target-name set, inspected area, readable portions and findings. Distinguish:

- inspected and readable for the target;
- inspected with a specific unreadable area;
- unavailable or not inspected.

A frame seen only at thumbnail size, in a gallery grid, contact sheet or reduced montage, stays unavailable or not inspected: handwriting legible on the full image may not be legible at that size. Exclude a candidate or report an entry absent only after opening each frame of the range singly at a size where the script can be read. FamilySearch's 2015 viewer announcement offers its thumbnail gallery as a way to browse a collection, with any thumbnail opening the single image view [S48].

A completed reader session establishes execution coverage, not transcription accuracy. A new surname was not searched merely because its pages occurred in an earlier sweep for other names. Reconcile existing page/target coverage before repeating or expanding work. For a visual-only request, inspect images; OCR candidates can be a separately labelled channel only when compatible with the requested method.

Where a register carries running numbers or a clerk's summary, use them to check your own tally, for the inspected stretch only. Fix the unit of count first: a repeat photograph of an entry adds nobody. Keep three values apart: the written total, the arithmetic sum of its columns and your own count. A written 85 against columns summing to 83 is recorded as 85 with a note. Never add, drop or reclassify entries, or change anyone's sex or estate, to make the totals agree. A match supports coverage of that stretch, not each reading or the completeness of the file.

Before reporting an expected entry absent from a metrical book, check whether a leaf is missing. Trace boys’ and girls’ birth-entry numbers separately [S61]. A jump from girls’ entry 286 to 289 in a 1909 Bogoroditsk uezd book led a researcher to look for the intervening leaf [S59]. A clerk may also have skipped a number, so confirm the loss from page continuity, the dates of the neighbouring entries or another copy before you report a leaf missing. A gap in the archive's leaf numbers, or a spread whose birth entries on the left do not pair with the godparent entries on the right, is also a reason to look for a lost leaf [S60]. Read the certification sheet (лист-заверитель) at the end of the file: it gives the number of leaves and records lettered leaf numbers and numbers skipped in error, so a skipped number listed there is not a lost leaf [S62], and archive staff sometimes list missing leaves there [S60]. A leaf lost before the file was numbered leaves no gap in the leaf numbers, so check the entry runs as well [S60]. Check the other churches bound in the same file. The researcher found the missing Bogoroditsk leaf among another church’s entries at the very end [S59]. A leaf that stays missing is a coverage gap, not negative evidence.

If a numbered spread appears to be missing and the register carries totals forward, compare the total at the foot of the preceding spread with the corresponding figure at the head of the following one. Check that both are for the same column or category. Use a mismatch with a break in sequence to flag a suspected omission and compare with another copy or the original to distinguish it from a clerk's error. Keep other flagged spreads unresolved until checked individually [S79].

When a jump in page numbers leaves a verso unaccounted for, look for text showing through from the reverse on the adjacent image. Use it to locate the suspected side and verify it in another exposure or the original before transcribing it. In the reported Helsinki parish volume I Ja:1, show-through on the sheet before page 17 flagged an unphotographed page 16 that comparing the last page number with the image count would have missed [S80].

**Privacy gate:** <!-- privacy-gate: contact --> A scan-gap report sends record locators and a description of the break to archive staff. If those details disclose data about anyone who may be living, apply the privacy gate in `SKILL.md` before sending. Omit personal names and record text unless necessary and authorized.

Report a suspected scan omission to the archive with the archival unit, digital file number and the printed numbers of the adjoining spreads. Say whether you found a break in the contents as well as in the numbering, and label the omission suspected if the scan alone leaves it unresolved [S79].

After a jump to the expected date in a chronological roll or image group, and before reporting an entry absent, inspect the group's final images for out-of-sequence additions and any roll index, and record in the coverage statement that the end was checked. A roll index is a finding aid; still read the original entry it points to. The [microfilm rule of thumb](https://www.youtube.com/watch?v=5Rcm-OakCes) motivates this check. It does not establish how often appended images or indexes occur, or that every digitized image group keeps its roll ending.

In a revision list or other listing of several places, a place need not form one continuous block. It can have a main section, a separate section for those who died or departed since the previous count, or a short later entry under its heading that continues another place's numbering. Before reporting a household absent or counting a place's households, read the case's full leaf sequence and record every leaf range bearing its heading. A compiler's place index is a finding aid; verify its ranges on the images. In the coverage statement, record a missing beginning or end, or missing old-numbered leaves, as ranges in both old and current leaf numbering. The [revision-list leaf discussion](https://rodgersforum.borda.ru/?1-14-0-00000057-000-0-0-1768992933=) and [1744 revision-list place index](https://rodgersforum.borda.ru/?1-7-0-00001243-000-0-0-1778141289=) motivate this. Each concerns one case, and the index's leaf numbers were not checked against images.

When one parish's registers for successive years sit in different files, keep a per-year row: file locator, the first image of each part (births, marriages, deaths), and what that year's book actually covers and records. Note a part that stops mid-year, poor legibility, a viewer binding that differs from the file label, and the first year a field such as surname or mother's name appears. A field missing before that year, or an event after a part stops, is a coverage gap, not negative evidence. A [metrical-book year ledger](https://rodgersforum.borda.ru/?1-7-0-00001315-000-0-0-1780134215=) motivates this. It covers one parish; its starting years do not transfer elsewhere, and it does not explain the gaps.

In a volume covering several settlements, check the end of each settlement’s section for a surname list as well as the front and back of the volume. Record the section and leaf of any list you find. The NIAB discussion includes a search for a surname list in revision returns [S21]. Verify which sections in your volume actually have one, and read the underlying entries even when a surname is missing from a list.

When asked whether everything has been reviewed, list every source and bound part with the
question and targets under which it was read, the inspected range and its run-log reference.
Reconcile prior runs before calling a part unread merely because it is absent from the current
index. For a complete reading of your own transcript index, use the
[delegated text-reading checks](agent-research-project.md#reading-your-own-transcript-index).

Issue 341 reports that a neighbouring parish’s book, bound into the same volume, had already been read in its own run. Its entries were missing from the host parish’s index. Check the other parish’s run log before counting the book as unread [S56].

Before retiring an older extraction pass, carry its unresolved doubts and conflicts into a
register linked from the current person or question note. Keep the competing literal readings,
their dates and source locators, who raised the doubt, its reason and its current status. A new
index's clean rows do not resolve an earlier conflict; retain the earlier pass as evidence.

Issue 341 reports an older note linking the same wife’s name and patronymic to a man whose patronymic differed in 1904 from the readings in 1902 and 1906. The replacement index carried both forms without the conflict flag [S56]. Keep the three dated readings together until the underlying entries resolve the identity question.

## Adjudicate each field against the image

Open a native-resolution passage with preceding words, the complete entry and any continuation line. Keep the full page for headings and context; a tight surname crop can conceal the given name or patronymic. Distinguish an entry's subject from an owner named inside an address, witness, institution or place.

When an archival file sits on Wikimedia Commons as one PDF, download the original file under the site's rules and extract its embedded page images in their native format, for example with poppler's `pdfimages -all` (this catalog ships no script for it). Keep the page-to-image map (`pdfimages -list`, or `-p` for page numbers in file names) and the file's licence statement. Commons serves page renders only at standard widths and throttles thumbnail rendering under load, so a render is a resampled derivative: transcribe from the extracted images, and use renders or thumbnails only to find the cover and contents. [S30, S31, S32] The model reading an image may itself receive a downscaled copy; see [ai-for-documentary-records.md](ai-for-documentary-records.md).

An archive download can be a multi-page TIFF holding several sheets in one file. Pillow, for one, opens such a file at frame 0 without any error and saves only that frame unless told to save all frames. [S39] Count the frames (`n_frames`), extract every one and record which frame is which sheet before you read anything or call a page absent from the file. A JPEG's EXIF orientation tag can make the displayed image differ from the stored pixels; Pillow's `ImageOps.exif_transpose` exists to apply it. [S40] State whether crop and OCR coordinates refer to the stored or the oriented pixels, and apply the orientation only to a recorded derivative copy.

Before reading a conflict into a field, confirm the image reaches the record's outer edges. A tile assembly or stitched download with no internal gaps can still miss an edge strip, such as the right-hand column of tiles: check its outer bounds against the viewer's or source's stated dimensions, record the region and zoom level, and never call a partial assembly the full original. If one provider's scan looks cropped, shaved or distorted, open the same record at another provider. Record which image supplied each reading. A second scan of the same original completes the reading; it is not independent corroboration. On a second scan of a draft card, the previously cropped edge showed the stated age, 24. The conflicting birth year still needed separate evidence [S11].

**Privacy gate:** <!-- privacy-gate: request --> When the record may name a living person, ordering a copy of its image (below) is a record request; answer the privacy gate in `SKILL.md` before you order it.

If a viewer publishes a IIIF manifest, save it. Its canvases give the publisher's image order and canvas IDs. Canvas width and height have no unit and fix only the aspect ratio, so take pixel dimensions from the image's `info.json` [S42]. Fetch images through the Image API at `full/max` rather than taking viewer screenshots. `max` is the largest size the server will deliver, and `maxWidth`, `maxHeight` or `maxArea` in `info.json` can cap it below the stored master [S41]. Record the width, height and any of those caps, and do not call a capped image native resolution. If the cap prevents a reading, look for an official original-file download or order a copy. Compare any PDF download from the same viewer, and record which rendition supplied each reading. A canvas label is the publisher's display string, not a verified folio number: the frame/folio separation above still applies.

Image API 2.0 defines `full` but no `max` among its size forms [S94]. Version 2.1 defines both and marks `full` for replacement by `max` in version 3.0 [S95]. If a `full/max` request fails, retry the same image with `full/full`. A failure that the retry fixes is a request-syntax mismatch, not an unavailable image: log it that way, with both request URLs. If both requests fail, availability stays unknown.

Keep literal readings, uncertainty and normalized values separate. Confirmation of a surname does not confirm guessed initials or parentage. A readable patronymic supplies the stated paternal name, not a unique father. A clearly printed impossible date remains a literal reading with normalization unresolved.

When register entries carry numbers in the margin, search the same volume for a section keyed to those numbers, for example at the back, before treating the front entry as complete. Extract both parts with their own image locators and cite them together, keeping each reading bound to its part. The [English Jewish birth-register example](https://www.youtube.com/watch?v=BivX3fFXJRw) motivates this check. It does not establish that other registers use the same layout, and failing to find a keyed section in pages not yet inspected is not evidence that none exists.

When readers or the user disagree, compare the same strokes field by field. Preserve the attributed correction and superseded draft, then update the parent assessment so rejected readings do not return in later summaries. Apply the dependency review in [evidence-proof-judgment.md](evidence-proof-judgment.md) if a corrected field changes an identity hypothesis.

For manual review, provide the exact full source page, citation and neutral question; add a crop as a supplement. Multiple questions can use stable codes. Preparing a review packet does not resolve its questions. Several readings of one image, by people, models or OCR, remain one documentary chain; see the verification rules in [ai-for-documentary-records.md](ai-for-documentary-records.md).

## Scan availability and index coverage are different questions

A catalogue entry, a working scan and a searchable name index establish different things. Verify the actual file and case/part correspondence; a repository page or predicted filename alone does not prove scan availability. A failed retrieval leaves availability unknown. In Russian archive catalogues, an оцифровано (digitised) or ЭФП (электронный фонд пользования, the electronic use copy) flag shows that a use copy exists, not how it can be viewed: in the reading room only, by paid remote viewing (see the RGADA example in [muscovite-census-settler-origin-recovery.md](muscovite-census-settler-origin-recovery.md)) or free. [S33] Check that file's access terms before telling the user it is online; until then, keep the cipher and continue with open catalogues and other copies.

For a partly digitised series, enumerate the catalogue units across the required dates and open the scans for each one. Log isolated units without accessible scans and longer gaps between units that open [S81]. When the archive announces an addition or completion, reopen the exact unit and check the previously missing pages before changing their coverage status [S82].

If a web archive recovers a lost image directory, open the links for the pages you need and verify each image and its capture date independently of the directory snapshot [S84]. If only the directory was captured, cite it for what was listed and seek the actual pages in another copy [S83].

If previously available images stop opening, recheck the same unit and look for a repository notice that identifies it for rephotography. Check for the earlier film or another copy while a confirmed replacement is pending. Reopen the target frames before marking them available again [S85].

**Privacy gate:** <!-- privacy-gate: request --> A request about a file withheld for its condition tells the archive whose records you are researching and why; answer the privacy gate in `SKILL.md` before you send it.

A file marked ПФС (плохое физическое состояние, poor physical condition) is withheld from the reading room, not lost. Record it as inaccessible, with the archive's mark and any act number, and keep it open in the coverage statement. A reply about a withheld revision list scheduled restoration for the second quarter of 2024 [S57]. Log a planned date as a follow-up lead until the archive confirms the work is complete. Rosarkhiv's order of 25 June 2020 on documents in unsatisfactory physical condition puts each such document on a list, posted online, with its planned restoration dates; a reader refused one may read the commission's conclusion, ask for the planned timing and conditions in writing, get a copy of the use copy if the conclusion allows one before restoration, and appeal the restriction; whether that order is still in force was not checked [S58]. Check the archive's posted list if it has one, then ask the archive for the planned restoration or digitisation date and whether a copy can be made before then.

Before calling a Ukrainian archive file (справа, file) undigitised, or drafting an archive request for it, look up its fond/opys/sprava (fund/inventory/file) cipher in Duck Inspector (Качиний Інспектор, `inspector.duckarchive.com`). It is a volunteer, non-commercial cross-index of where digitised Ukrainian case files are already published online, such as on FamilySearch, ARCHIUM and Ukrainian Wikisource, with links to them. [S27 @2026-11-19] Also check the Ukrainian Wikisource page `Архів:<archive>/<fond>/<opys>/<sprava>` (the Архів, "Archive", namespace): inspect the file-page links and its parent inventory for the exact cipher [S28 @2026-11-19], [S67 @2026-11-19]. Search the Wikimedia Commons File namespace by the cipher too: oblast-archive inventories have been uploaded there as PDFs. [S29 @2026-11-19] For the 1875 Zherebky St Michael parish book (ДАЖО 1/77/74), the Commons link opened the Commons home page. Log that destination separately from the FamilySearch link [S28 @2026-11-19]. Open the copy, then verify the DGS and the target frames on the host itself before citing. Read the cover against the title, as in the composite-file check above, and record each file's licence separately. A miss in any cross-index does not prove that no scan exists. Coverage varies by fond, so a hit or a miss for one fond says nothing about another fond of the same archive or guberniya. Read the tool's terms and do not bulk-query it; for bulk use, the site links a public database copy for developers. [S27 @2026-11-19]

For Kharkiv church and civil registrations, start with the State Archive of Kharkiv Oblast
(ДАХО) finding aids: its reference page lists an index to metrical books in fond 40
[S63 @2026-11-16], and its R-6531 electronic-file page lists alphabetical journals to
civil-registration books by inventory and file, including journals for restored birth entries
[S64 @2026-11-16]. Match the historical settlement, period and record type to the full cipher.
A listed alphabetical journal is an index to follow, not the act entry itself; a linked download
still needs its format, title and actual contents checked.

Also look for Kharkiv copies in the Wikimedia Commons categories for fond 40 and fond R-6531
[S65 @2026-11-16], [S66 @2026-11-16]. The R-6531 category uses Latin `R`, while listed file titles
use Cyrillic `Р`; try both when a cipher search misses. Open the individual file description
and retain its uploader, stated archive credit, source link and rights statement. A Commons
upload is not necessarily publication by the archive. Verify the cover, foliation and inspected
extent against the inventory, using the PDF/image checks above. A missing category item neither
establishes loss of the archival file nor rules out another copy.

To search the finding aids of several Ukrainian archives at once, use the ARCHIUM inter-archive
portal (searcharchives.net.ua). It searches the finding aids of the archive sites built on ARCHIUM,
among them ЦДАВО, ЦДІАК and the Poltava, Lviv, Kyiv and Kirovohrad oblast archives. It covers fond
titles, historical notes, fond and inventory annotations, file and document titles where present, and
index entries, and it can limit the results to digitised files. [S51 @2026-11-13], [S52 @2026-11-13] A
miss covers only the archives on the portal and their finding-aid text, not names inside page images.

Duck Inspector is also a finding aid, not only a cipher lookup. Its search covers case titles, identifiers, author, location, years and tags [S49 @2026-11-12]. Translate the name, community, church, synagogue, event or group into Ukrainian and search the titles. Search by subject as well as record type. Miller retrieved titles about pogroms, student lists, nobility, Volksdeutsche and trade unions [S50 @2026-11-12]. She found that a result list seems to stop at about 50, so add a keyword or a year range and search again instead of reading the first list as complete [S50 @2026-11-12]. A title hit is a lead to a case: open the linked copy and read it before attaching it to a person.

For Ukrainian parishes, also check OpenHeritage (`openheritage.online`). Its catalogue of metrical books and archival sources by settlement (`/uk/metrical-books`, `/en/sources/coverage`) shows, for up to 20 chosen places, which record types are catalogued (metrical books, confession lists, revision lists, censuses), by decade and archive. [S43] Each count is a number of distinct sources. A register spanning several decades appears in every decade cell it covers but only once in the row total, so never add decade cells together to count surviving registers. The matrix includes possible place matches unless you exclude them, and each result is flagged as an exact or a possible match. [S44] A possible match is not a confirmed parish-to-village link: record whether possible matches were included. An empty cell may only mean that nothing has been catalogued yet, not that the records were lost. If search hits come grouped by document, request all matching pages before you call a register searched, and open each hit on the host image.

For Ukrainian parish books, search the UaRoots `Каталог` (Catalogue) by archival cipher or by current or historical settlement name [S90 @2026-12-06]. If a file is labelled for several settlements, verify the target settlement on the book pages before reporting coverage for it [S90 @2026-12-06]. UaRoots also offers record search by surname, year or settlement [S91 @2026-12-06].

For deceased subjects, search `Пошук людей` (People Search) with at least three surname letters and try an older spelling where relevant [S92 @2026-12-06]. Before login, `Згадки` (Mentions) shows counts, settlements and years for matches in automatically recognised scans, including books without a table [S92 @2026-12-06]. Sign in to see names, dates and scans and to use `Індекси` (Indexes), which separates surname, given name, patronymic, role and settlement into fields, and `Оцифровані` (Digitised), which searches for surnames anywhere in a table row, including parents, godparents and witnesses [S92 @2026-12-06]. Record which views you searched before reporting a surname miss.

Follow a `Згадки` hit to its linked book page [S93 @2026-12-06]. Verify a table hit against the full entry on the scan because UaRoots can bind the table row to the wrong scan area [S93 @2026-12-06].

For Estonian and Latvian church books, check the national archives' image portals. The Rahvusarhiiv (National Archives of Estonia) has digitised Lutheran and Orthodox parish registers in Saaga; family research there is free but needs user registration, and its AIS catalogue links digitised items to Saaga. Saaga's record titles are usually in the language of the records, such as German, Russian or Estonian. [S45] Raduraksti (Latvian State Historical Archives) hosts parish registers of several confessions, with revision lists and the 1897 census. [S46] Search German, Russian and local name forms, and browse by parish where there is no index. Before converting a date, check whether that book uses Julian, Gregorian or double dates; do not assume one calendar for a whole province or period. Apply the offsets in [evidence-proof-judgment.md](evidence-proof-judgment.md), and for revision lists see [russian-revision-list-household-chaining.md](russian-revision-list-household-chaining.md).

Raduraksti's home page, checked 2026-11-08, also links to Riga house registers (late 19th century to 1918) and to separate databases of passports of residents of Latvia (1918–1940), University of Latvia students (1919–1944) and deportees (1941–1953) [S47 @2026-11-08]. For a person in interwar Latvia, search the passport collection; the house registers end in 1918. The only census on the list is the 1897 one: do not assume the 1935 census is online there.

For Lithuanian metrical books, the Lithuanian State Historical Archives (LVIA) say that images were uploaded to ePaveldas (`epaveldas.lt`) until early 2022 and that digitised files have gone to the EAIS Digital Reading Room (`eais.archyvai.lt/repo-ext`) since 2022; the reading room also holds the books shown on ePaveldas. For a file already uploaded there, the ePaveldas main view shows only its cover. To see the whole file, click the cover, open "Objekto duomenys" (object data) at the lower left and follow the Digital Reading Room link [S55 @2026-11-15]. A cover-only view on ePaveldas therefore does not show that the rest of the book was not digitised.

Check each retrieval before you trust it. Before saving or citing an image from a dynamic viewer, match the loaded image to the selected frame by image ID, load completion and content, not by the address bar or frame counter; if the match cannot be shown, record the locator as uncertain, and never give the previous image the new frame number. Decode every image counted as obtained or readable in a coverage claim, including every frame of a multi-image file, and check that it shows the record, not a login, error or protection page. File existence, byte size and successful decoding do not establish that anyone read the page. A hash proves the bytes, not their description. Compare an extracted PDF text layer with the page image before searching it, and look at a page with empty OCR before calling it blank. A truncated response is usable only if the needed table is complete by its own bounds and row count. None of these signals supports a negative search: compare the derivative with the displayed page and re-read the affected pages.

Decode every image before marking it covered. Issue 341 reports a file that passed a size check because it contained 389,448 bytes, all zero; no reading pass had inspected it [S56]. Count it as unreadable until you can open a usable copy.

For JewishGen Ukraine, follow the current Ukraine RD FAQ to its monthly/cumulative upload listings. Compare the actual file reference, years, locality and record type; retain the inspected row and listing date. The FAQ describes periodically updated upload lists, not a guarantee of complete transcription of every case subsection. A missing row does not establish permanent non-indexing. [S3]

An upload for a case does not establish that its supplementary, merchant or other subsection was completely indexed. Resolve that narrower question against a stated coverage scope or the relevant source entries. Index records, people, households and scan pages have different denominators; equal totals do not prove completeness. Preserve the original's locator for each indexed entry, as JewishGen's transcription guidance requires. [S4]

Before reading a no-hit in a name index as an absence, test what the index covers against the original. Pick a few entries at random in the original pages, including people in minor roles such as witnesses or neighbours, and look each one up in the index; then check a few index entries against their originals. Record which roles are indexed, how names were transcribed and which sampled entries are missing. An index can include a baptism's child and parents but not its witnesses, or a deed's grantor but not its grantee or neighbours. [S53], [S54] A no-hit counts only for the roles and spellings the sample shows the index covers.

Before ending a card-index search at the expected alphabetical position, compare the order of the headings at several points in the relevant filing block. If the sequence breaks, browse the block by image and log the range you actually checked [S88]. In the Dahlström card index, follow reference cards from the name section to the relevant subject, topographic or probate section [S89].

Before ordering or citing a file by an index's fund/inventory/file reference, query an archive holdings database or published inventory by place, year and record type. Compare the returned file number and description with the citation. A file of a different record type at the cited number signals a likely citation error; keep both references until the file is opened. A holdings database lists surviving files and their references, not their entries. A surname search there therefore fails, and a matching file does not show that the person's entry exists. The [Vilnius holdings-database exchange](https://forum.j-roots.info/viewtopic.php?f=164&t=5924) motivates this from one example.

A compiled reference database or online fond list can omit a fond it never processed, or fail to display one. Before reporting a fond or file as not held, establish whether that finding aid covers the fond at all, and consult the archive's own inventories. For LVIA fond 1046, a reference-database contributor reported that its signatures had not been entered. A second reader found the fond in the online list where another had seen a jump from 1043 to 1049 [S18]. Check the fond and its inventory separately from the referenced file and any scan.

A later volunteer surname index to a census can state what its compilers skipped, such as
military lists, households whose first-listed resident was outside the target group, or
attached workforce lists. Keep those omissions with the index; its no-hit is not a search of
the whole census. An index compiled by the original enumerators belongs to the same census:
use it to locate an entry or check a reading, cite it separately and verify the entry on the
census sheet itself. The [Dvinsk census indexing thread](https://forum.j-roots.info/viewtopic.php?f=168&t=289)
motivates both checks without establishing that the enumerators' index survives complete.

Record which sides of loose documents an image copy shows; filming can miss a page or a reverse side, and a published abstract may exclude whole categories of entries, so read a derivative's front matter for stated exclusions. Report an absent page, side or entry as missing from the inspected copy and queue a check of the original or another filming at the holding archive. The [territorial-census example](https://www.youtube.com/watch?v=Eh06QweqW3g), [unfilmed-reverse remark](https://www.youtube.com/watch?v=t70iQZdquD0) and [parish-register abstract example](https://www.youtube.com/watch?v=t7TW9qyShIU) motivate this. None establishes a filming practice or how often omissions occur.

Deliver the literal passage and verified fields, the exact inspected locator, coverage actually achieved and remaining gaps. For OCR retrieval use [corpus-seeded-name-search.md](corpus-seeded-name-search.md); for household reconstruction use [jewishgen-search-family-reconstruction.md](jewishgen-search-family-reconstruction.md).

Sources and the distinction between provider facts and workflow synthesis: [source notes](../sources/archival-image-coverage-verification.md).
