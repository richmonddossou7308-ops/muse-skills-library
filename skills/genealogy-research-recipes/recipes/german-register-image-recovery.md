---
id: "german-register-image-recovery"
title: "Recover a German register entry through its locality, record offices and register version"
summary: "Trace an emigrant's German place name to its church or civil register entry through locality, record office and register version."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "GERMAN-REGISTER-IMAGE-RECOVERY-01", "text": "**Narrow by the Kreis, Oberamt or state nesting.** Many towns share a name."}]
handoff: ["french-departmental-record-routing"]
checked: "2026-11-02"
checked_basis: "opened 2026-11-02"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool"], "contact": ["contact"]}
router: {"section": "Records by country and region", "group": "Germany", "order": 159}
---

# Recover a German register entry through its locality, record offices and register version

Use this recipe when a German place name from an emigrant's records, usually written in the United States, has to be traced to a church or civil register entry. Typical starting points are a clerk's phonetic spelling, a bare kingdom or province name, or a village with several namesakes. The same applies when a transcript, extract, duplicate or village lineage book has pointed you to an entry. Three mistakes come up often:

- choosing the first town with a matching name;
- assuming that town kept its own church and civil records;
- citing a derivative as if it were the original entry.

For general dated-gazetteer checks and counting namesakes, use [evidence/proof judgment](evidence-proof-judgment.md). For letter-pattern candidates for an uncertain German word, use [AI for documentary records](ai-for-documentary-records.md). For Catalog/film/DGS work and jurisdiction by event year, use [FamilySearch workflows](familysearch-practical-record-workflows.md). For Polish seat and confession districts, use [Polish index-to-original recovery](polish-index-original-record-recovery.md). For Russian-Empire origins, use [Russian-Empire emigrant origin recovery](russian-empire-emigrant-origin-recovery.md). For Jewish registration offices, use [JewishGen family reconstruction](jewishgen-search-family-reconstruction.md).

## Contents

- 1\. Keep the literal string; generate readings before searching
- 2\. Resolve the candidate in a period gazetteer, then confirm it with context
- 3\. Separate namesakes with the Kreis and non-parish records
- 4\. Read the office line; record each jurisdiction separately
- 5\. Date the territory and convert the name
- 6\. Search catalogues as finding aids, not gazetteers
- 7\. Classify the register version behind every image
- 8\. Read the full entry, including the bottom of the page
- Close with a recovery packet

## 1. Keep the literal string; generate readings before searching

- **Copy the place exactly as written** in each record, with the record type, date and writer. Check every spelling before you search on it.
  - Preserve each spelling as a search term. Compare readings across independent records before choosing a normalized form [S1].
  - A pastor or census taker from a different dialect or language area often wrote the name by ear. [S1], [S14]
- **Generate candidate readings:**
  - b/p, d/t and g/k consonant swaps [S1];
  - a gazetteer wildcard query that keeps only the letters you trust, such as the first letter plus the ending. The Meyers site accepts asterisk wildcards. [S2], [S3]
  - reverse-alphabetical place indexes searched by ending, such as Roger Minert's German place-name indexes, which are arranged by state or province [S1], [S2];
  - alternate-language forms from a regional place register and a map of the period. The Saxon historical gazetteer lists Bautzen under both Bautzen and Budyšin [S4], [S82].
- **Treat every hit as a candidate.** Compare it with the handwriting before you accept it. [S3]
- **Keep an unresolved reading open.** Save the literal string and the candidates the handwriting or jurisdiction could not distinguish [S1].

## 2. Resolve the candidate in a period gazetteer, then confirm it with context

- **Choose the gazetteer that matches the area:**
  - Meyers Orts- und Verkehrs-Lexikon (1912) for the German Empire at its pre-World War I extent, including areas now in Poland, France, Denmark and Lithuania [S3], [S12], [S13];
  - GenTeam for Austrian, Czech, Slovak and Slovenian areas. It needs a free login and gives former and current names, the parish and archive information. [S3], [S6]
  - Kartenmeister for places east of the Oder–Neisse, including East and West Prussia. It gives the modern name and the nearest parish. [S8], [S10]
  - the 1905 Prussian municipality gazetteer (Gemeindelexikon) on Ancestry, which gives Protestant and Catholic parishes and the civil registry office. The presenter says its index gives a volume, page and line, and he warns that the Ancestry set is far from complete. [S8]
  - GOV (Geschichtliches Ortsverzeichnis, gov.genealogy.net) to fix a place's Kreis, parish and state at the event year. Each place has a unique GOV ID, and its memberships in higher administrative and church units are recorded for historical periods. Use it beside Meyers for border and Kreis changes after 1912, since Meyers shows only the 1912 state. Cite the GOV ID as place context only, never as evidence of the event. [S46], [S47]
- **Record the gazetteer and the entry you used.** The Meyers site shows the original Fraktur entry next to an indexed transcription, plus old and modern map views. [S3], [S13]
- **Confirm the candidate against a correctly spelled related place.**
  - Narrow a wildcard such as W*heim by historical state and Oberamt, then compare the candidates’ distances from an independently identified place in the same record. In the lecture’s Weikersheim example, Nassau supplied that second location in Oberamt Mergentheim [S2].
  - Write the reason you chose the candidate in your notes, next to the rejected namesakes.

## 3. Separate namesakes with the Kreis and non-parish records

- **Narrow by the Kreis, Oberamt or state nesting.** Many towns share a name. [S13]
  - Record the historical district before choosing a modern name or the nearest Lutheran and Catholic parishes. Namesakes in different counties can point to different books [S9], [S10].
- **Do not write to every candidate parish.** For each namesake, take from the gazetteer the towns that held its court, military district and district office. Then search those non-parish series in the FamilySearch catalogue. [S11]
  - Compare the records that survive for each office. Court marriage contracts, a muster roll or a district house-owner book can identify the family. For two Rosenthals, a house-owner book supplied a sequence for the house back to 1767 [S11]. Check its names against the known family.
- **Use the office towns to place an unindexed village on a sheet** of the 674-sheet Karte des Deutschen Reiches (1:100,000). Meyers also lists the railway station and its distance. Find the station on the sheet and measure that distance as a radius. [S12]

## 4. Read the office line; record each jurisdiction separately

Before browsing baptisms, enter the birthplace and the serving parish as separate fields. A village may have no parish church, and the relevant church can depend on confession and year [S6].

- **Read the office abbreviations in the Meyers entry:**
  - evPfk: Protestant parish church;
  - kathPfk: Catholic parish church;
  - StdA: civil registry office (Standesamt);
  - AG: lower court (Amtsgericht);
  - BKdo: military district command (Bezirkskommando). [S7]
- **Use the punctuation to tell who held each office.** The presenter's rule: an office followed by a comma or semicolon was held in the town itself. [S7] Build the jurisdiction row on it; before you conclude from it that a town lacked an office, confirm the rule in the gazetteer's own introduction.
- **Do not read an absent church as a gap in the data.** The presenter says a church appears in the entry only if the town had one. [S7] For the civil, court and military offices, the gazetteer names the town that held them when the place did not. [S7]
- **Record each office independently.** For Hülshagen, the gazetteer walkthrough identifies a local Standesamt; the church archive lists Hülshagen under Lauenhagen [S5], [S45]. Use the civil office for civil registration and the serving parish for church entries.
- **Fix the Standesamt for the event year, and log what survives.**
  - Civil registration did not start everywhere at once. Check which rule covered the place in the event year:
    - Alsace and the annexed part of Lorraine (German 1871–1918): French civil registers from 1792; see [French departmental record routing, step 1](french-departmental-record-routing.md#1-route-by-département-not-by-a-national-index);
    - left bank of the Rhine, including the Pfalz and Rheinhessen: French-style civil registers from 1798 (in some places 1796), kept until 1875 [S56], [S57], [S58];
    - right bank of the Rhine in the Rhineland: from 1810 to 1875 [S56]. Westphalia went back to church-book duplicates in 1813/14 [S56], so do not extend this date to the Westphalian parts of the former Grand Duchy of Berg;
    - Bremen and Lübeck: from 20 August 1811 to the end of 1875 (in Lübeck, after 1813 only the city and the areas just outside its gates) [S59], [S60];
    - Hamburg: civil registers under French rule (the archive holds volumes of 1814), then its own civil registers from 1866 [S61], [S62];
    - Frankfurt am Main: marriages from 1849, births and deaths from 1851 [S63];
    - Baden: church-kept civil-status books from 1810, mayors as registrars from 1 February 1870 (section 6) [S48];
    - Prussia: from 1 October 1874 [S64];
    - the rest of the German Empire, Württemberg included: from 1 January 1876. [S64]
  - For an event before your place's start date, search the church registers and any state copies (section 7).
  - Use the Standesamt district that covered the place in the event year, not the later Kreis or the nearest town. [S26]
  - Before you search an office, note which year ranges of its registers survive and where they are kept. Record a missing range as a coverage gap, not as evidence that the event did not happen. A civil death entry may cite the marriage office and its register number. [S27]

  - For former eastern territories, Standesamt I has an incomplete replacement collection, and the Landesarchiv holds transferred historical registers [S73 @2026-11-19]. Check the specific office, register type, surviving years and reported Ancestry coverage [S26 @2026-11-19], [S28 @2026-11-19].

- **Do not assume one village means one register.**
  - Read the gazetteer’s parish field and nearby churches separately. Meyers lists Preetz Stadt as Kührsdorf’s Protestant parish; after researchers missed a baptism in Preetz, a participant reported locating entry 26 at nearby Wankendorf [S31], [S85]. Cite the register image once inspected.
  - When following a family across several births, search each plausible church for every child. A researcher reported Meimersdorf baptisms in both Flintbek and Kiel St. Nikolai [S30].
  - Read a banns entry for the church that solemnized the marriage: the Teupitz transcription records banns locally and in Berlin but places the wedding in Berlin’s Luisenstadtkirche [S32].
  - Mark each parish's role (banns, consent, wedding, baptism). Before you call an entry missing, search neighbouring parishes, hospital towns and the mother's home parish, and record which book held each entry.
- **List a parish for each confession the family may have belonged to.** Regional tools give the nearest Lutheran and nearest Catholic church as separate targets. [S9], [S10]
- **Search the holding town only for entries about your village.** Search its records under the holding town's name. [S7]
- **Widen the year window.** A birth year worked out from an age at marriage or death is often rounded, so search several years either side. [S5], [S6]

**Use the Meyers map to find alternative churches.** Open **Map**, then use the Protestant or Catholic option under **Toggle Historical Map** and click a pin to identify the church town. In **Ecclesiastical**, read the stated serving parish above the nearby-church table. Use the denomination columns and the approximate distances in miles to shortlist candidates for the event year [S106 @2026-11-22], [S107 @2026-11-22], [S85 @2026-11-22].

**Widen a fruitless parish search in passes.** Start with the serving parish, then search nearby churches of the relevant confession in distance bands, for example within about 5 km (3 mi), then out to about 10 km (6 mi). Record the books and years covered in each pass. Use distance to order the search and confirm jurisdiction separately [S106], [S107].

**Open the place's GenWiki article for each confession's parish and for where the books are.** Search the place in CompGen's GenWiki (wiki.genealogy.net) [S77 @2026-11-16]. A place article usually gives a short history, notes on the church books and civil-registration records, where the church books are kept, and references to microfilms and digitised copies [S78 @2026-11-16]. Read *Kirchliche Einteilung/Zugehörigkeit* for the parish each confession belonged to and *Genealogische Quellen* for the books [S79 @2026-11-16]. Treat the article as a lead, not as the jurisdiction row: confirm the parish against Meyers and, for the event year, GOV (section 2), and confirm the holdings with the custodian or portal (section 6).

Worked example, for the Weikersheim of section 2: the article (Internet Archive capture of 13 November 2025; page last edited 24 May 2024) assigns Catholic Weikersheim to Laudenbach parish and gives start years for the Protestant books of Weikersheim, Elpersheim, Nassau and Schäftersheim. It says the Württemberg Protestant books can be consulted on microfilm at the Landeskirchliches Archiv Stuttgart and, for many parishes, as images on Archion, and it links the digitised second copies of the Catholic books (1808–1875) in Staatsarchiv Ludwigsburg, holding F 901. [S79]

## 5. Date the territory and convert the name

- **Read a kingdom, duchy or province name as the place that applied when the person emigrated.** Many emigrants who left before the 1871 unification gave the state of origin as their birthplace. [S14]
  - Search under the name used at departure and the name under which the record was later catalogued. For the Duchy of Nassau, distinguish Prussia’s annexation in 1866 from formation of its Hessen-Nassau province in 1868 [S14].
  - A change of jurisdiction name between records is not a migration. A piece of Bavaria was moved into Hessen-Nassau without anyone moving. [S14]
- **Choose archives by the historical state, not the present Land.** Church, civil, town, district and state records for one village can sit in different archives. [S15], [S16]
- **For territory lost after World War I or II, convert the German name.**
  - Use a German-to-foreign locality register. It is arranged by country, with one section ordered by the German name and another ordered by the foreign name. [S16]
  - If it lists several places with the same name, choose the one whose Kreis matches the Meyers entry. [S16]
  - For the postwar Polish name, the *Amtliches Gemeinde- und Ortsnamenverzeichnis der Deutschen Ostgebiete unter fremder Verwaltung* gives German and Polish localities and districts. A BYU reference guide identifies FamilySearch film 824243, item 2 [S83]. The lecture places the German–Polish list at image 124 [S16], [S12]; check the title frames before citing an image.
  - For the part of East Prussia that went to Russia, use the U.S. Board on Geographic Names gazetteer for the USSR and certain neighbouring areas (Gazetteer No. 42, 1959), in seven volumes. [S16]

## 6. Search catalogues as finding aids, not gazetteers

- **For a town now in another country, search the FamilySearch catalogue twice:** once under the present foreign name and once under the historical German name. The catalogue's place database is good but not perfect. [S17]
- **If the village is missing, search under its parish town** or the town that held the relevant office. [S6], [S7], [S17]
- **Find the civil-register custodian through archive descriptions.** The Auprès de nos Racines article suggests searching the locality together with `Personenstandsbücher` in Archivportal-D and Deutsche Digitale Bibliothek. Treat this as a finding-aid search tactic; the article's Munich result and current search controls were not reproduced. [S40]
  - Open the description and record its level (fonds, series or item), named archive, archival reference and link to the partner's catalogue. In the inspected DDB civil-registration fonds description, the archive name and partner links supplied the next catalogue to check. [S41], [S42]
  - Follow the partner reference to establish the register type, years and next retrieval step. A fonds description is a lead to the books, not an inspected entry or a promise of images. Keep image access unverified until the relevant book or entry is actually opened.
- **Check the portals by the holding archive.** A missing FamilySearch film leaves Archion, Matricula and the archive’s own catalogue to check. Record which repository covers the parish, confession, book type and years [S6], [S7].

  - Archion requires a paid, time-limited pass to view register images [S67 @2026-11-19].

  - Archion’s directory lists Protestant Landeskirchen and state archives, as well as the Catholic dioceses of Hildesheim, Speyer and Trier [S68 @2026-11-19]. Matricula lists 19 German Catholic dioceses and the state copies for Baden, Württemberg and Hohenzollern. Berlin, Erfurt, Freiburg, Görlitz, Hamburg, Köln, Speyer and Trier were absent from its list [S69 @2026-11-19], [S70 @2026-11-19].

  - A listed archive may still lack the parish or years. Open the parish page and note the years shown.
  - Use the Ancestry collection titles for the Württemberg family tables and Protestant registers of Baden, Württemberg and Hesse as search terms. Check the specific book for images or an index [S66], [S71], [S86]. For Brandenburg and Posen duplicates, FamilySearch’s July 2026 update identifies collection 1491272. Check image access for the parish and year [S72], [S84].

**Find Archion books by parish.** Use **Location Search** with the parish town or browse **All Archives** down to the parish, then choose the book type and years. Look for the person inside the volume. Existing machine transcriptions for selected books are found through the place search and read in the viewer [S98 @2026-11-22], [S101 @2026-11-22], [S99 @2026-11-22], [S100 @2026-11-22].

**Find Matricula books by locality.** Use **Search for Places** with the parish town. If the place search misses, browse **Fonds** by country, holding archive and parish. Leave the date filter broad for the first pass and inspect the full parish book list, including additional pages. Narrow by register type or year once you know which book you need [S98 @2026-11-22], [S101 @2026-11-22], [S102 @2026-11-22], [S103 @2026-11-22], [S126 @2026-11-22].

**Use the Matricula camera link to open the book's images.** If you cannot open the images, save the book's archival identifier and check the holding archive's catalogue for access or another copy. A listing alone establishes neither online access nor the reason images are unavailable [S101 @2026-11-22], [S103 @2026-11-22], [S126 @2026-11-22].

**Check the confession and record type of a Matricula fonds.** For Protestant military church books, check the Evangelical Church in the Rhineland's Boppard archive listing for the Koblenz and Cologne garrisons [S101 @2026-11-22], [S105 @2026-11-22].

**Look for a parish book's own name index before scanning images in order.** Check the first and last images for a surname index and the parish list for a separate *Namensregister* covering the event. Use the page or folio it gives to reach the entry. If the index misses, browse the relevant event and year in the book [S101], [S103], [S104].

- **Hesse: open the civil-register second copies in Arcinsys Hessen.** The digitised Personenstandsnebenregister (the registry offices' second copies, now archive holdings) sit under Staatsarchiv Marburg > H Personenstandsarchiv Hessen, holdings HStAM 900–926. [S44 @2026-11-19]

  - A thumbnail beside the archival reference marks a digitised volume. Open it with 'Digitalisate öffnen' or in the DFG-Viewer. LAGIS lists the online volumes by registry office. [S44 @2026-11-19]

  - In January 2026 volumes were online up to births of 1900, marriages of 1930 and deaths of 1965; the death cut-off follows a 60-year rule (§ 9(2) sentence 3 HArchivG). [S44 @2026-11-19], [S64 @2026-11-19] So wartime deaths (1939–45) normally fall inside the online range and births after 1900 normally do not. Deaths up to 1980 were available on application, with a user form, to the Hessisches Staatsarchiv Marburg. [S64 @2026-11-19] Before you plan a request, check the archive's current cut-off and confirm coverage for the specific volume.

  - A missing thumbnail means the volume is not yet digitised or not yet cleared for publication, not that it is lost. [S44 @2026-11-19]
  - Check other Länder on their own official sites.

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The Hesse death query sends the deceased person's name and any birth or death dates and places entered to MyHeritage. Clear the gate in `SKILL.md` before searching and omit living relatives' details.

  **Search MyHeritage’s Hesse death index** (*Germany, Hesse, Deaths*, collection 11007) for selected communities in present-day Hesse, 1848–1990. Open the entry image when available and extract the birth and death dates and places and the names of parents, including the mother's birth surname, where recorded. If the office or year is absent, return to the archive's Standesamt and volume search above [S117 @2026-11-22], [S118 @2026-11-22].

- **North Rhine-Westphalia: check the Landesarchiv NRW's second registers before writing to a Standesamt or municipal archive.** Marriages 1874/1876–1899 and deaths 1874/1876–1938 are digitised; coverage is partial and growing, and birth registers are not on the list. Start from the Landesarchiv's [Digital family research](https://www.archive.nrw.de/en/landesarchiv-nrw/geschichte-erfahren/familienforschung/digital-family-research) page. Westphalia-Lippe registers open through the archive.nrw.de search; Rhineland volumes (PA 3102 marriages, PA 3103 deaths) open through the department's online pages. [S50 @2026-11-19], [S51 @2026-11-19]

  - **Search the name index by birthplace, not only by surname.** The MyHeritage index of these registers is searchable in the Schlagwortsuche (keyword search) of the Archivportal NRW (archive.nrw.de). It holds the names and, where recorded, the birth date and birthplace of the people named on each certificate. Certificates are titled `Todesfall <name>`, so pair `Todesfall` with a place or region of origin (`Todesfall Pommern`, `Todesfall Kolberg`) to find migrants from the eastern provinces who died in Westphalia. Narrow the results with the Laufzeit (date range) filter, which uses the death date. [S52 @2026-11-19], [S53 @2026-11-19], [S54 @2026-11-19]

  - So far only death registers (1874/76 to June 1938) of Regierungsbezirk Münster are indexed: Kreise Ahaus, Beckum, Borken, Coesfeld, Lüdinghausen, Landkreis Münster, Recklinghausen, Steinfurt, Tecklenburg and Warendorf; Städte Bocholt, Bottrop, Gelsenkirchen, Gladbeck, Münster and Recklinghausen; and Isselburg. Marriage registers (1874–1899) and other districts are to follow; check the [current list](https://www.archive.nrw.de/landesarchiv-nrw/geschichte-erfahren/familienforschung/familienforschung-digital/indexdaten-zu-den). The image link opens the register without marking the name, so find the certificate and read all of it. [S52 @2026-11-19], [S53 @2026-11-19]

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased person's search name and any birth or death dates and places entered go to MyHeritage. Clear the gate in `SKILL.md` before submitting the query and leave out living relatives' details.

  **Search MyHeritage's separate collection** *Germany, North Rhine-Westphalia, Deaths 1874-1938* (10864) for civil deaths in that span [S87 @2026-11-20], [S88 @2026-11-20]. Use a hit to identify the Standesamt, registration year and certificate number, then verify the date of death on the register image [S88 @2026-11-20], [S89 @2026-11-20]. Coverage is incomplete, so on a miss check the Landesarchiv's holdings for the office and year and browse the volume if available [S88 @2026-11-20].

  **Use collection 10864 for Arnsberg, Detmold and Münster deaths.** Its district coverage differs from the archive's keyword index above. Check the specific Standesamt and year in the archive holdings when the commercial index misses [S111 @2026-11-22], [S117 @2026-11-22], [S114 @2026-11-22].

  **Browse Rhineland deaths by registry office in PA 3103.** For Düsseldorf or Köln districts, open the alphabetic group containing the Standesamt and choose the year. For a closed office, check its successor office's group. For a volume missing from the sequence, check the *Nachträge* (additions) [S112 @2026-11-22], [S115 @2026-11-22].

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The deceased spouses' names and any birth or marriage dates and places entered go to MyHeritage. Clear the gate in `SKILL.md` before submitting the query and leave out living relatives' details.

  **Search MyHeritage's NRW marriage index** (*Germany, North Rhine-Westphalia Marriages, 1874-1899*, collection 20726) for civil marriages, including those in the Münster, Detmold and Arnsberg districts [S93 @2026-11-21], [S94 @2026-11-21], [S95 @2026-11-21]. Use a hit to find the register image and read the spouses' birth dates and places, the marriage date and place, and the names of parents and witnesses where recorded [S93 @2026-11-21], [S94 @2026-11-21]. If the name search misses or you cannot open the image, browse the Landesarchiv NRW's digitised marriage registers by Standesamt and year [S97 @2026-11-21].

  **Set the search window by the locality's jurisdiction.** For a marriage before 1876 in a Prussian locality, include 1 October 1874 through 31 December 1875 in the Standesamt search. For a locality then in Lippe, use 1 January 1876 as the series start [S96].

- **Baden 1810–1870: open the Standesbücher.** From 1 January 1810 the clergy, and the rabbis for Jewish communities, kept their registers as civil-status books and sent a second copy (Standesbuch) to the district office after each year's end. Mayors became civil registrars only from 1 February 1870. [S48]

  - The second copies are at the Generallandesarchiv Karlsruhe (390) for northern Baden and at the Staatsarchiv Freiburg (L 10) for southern Baden, both fully digitised by the Landesarchiv Baden-Württemberg. [S48 @2026-11-19], [S49 @2026-11-19]
  - For a Baden event of 1810–1870, check this copy as well as the parish original. Classify it as a church-kept duplicate (section 7), not a Standesamt record.

  **Privacy gate:** <!-- privacy-gate: third-party-tool --> The South Baden query sends historical subjects' names and any event dates or places entered to MyHeritage. Clear the gate in `SKILL.md` before searching and omit living relatives' details.

  **Search MyHeritage's South Baden duplicate indexes** for 1810–1870 by event type, using births (21126), marriages (21127) or deaths (21128). For a birth, capture both the birthplace and place of baptism. For a marriage, record the birthplaces and residences of both spouses. For a death, keep the death and burial details separate. Check those leads against the Freiburg L 10 volume above and classify the image as a duplicate [S119 @2026-11-22], [S123 @2026-11-22], [S125 @2026-11-22], [S124 @2026-11-22].

- **Württemberg from 1808: check the parish Familienregister.** From 1 January 1808 the Protestant and Catholic parishes of Württemberg kept a Familienregister (family register) on printed forms, one sheet per couple with the couple's parents and children. [S65] Use the Ancestry collection title "Württemberg, Germany, Family Tables, 1550-1985". [S66] Classify a Familienregister line as a parish family register (section 7) and check it against the baptism, marriage and burial books.

- **Recheck access against the holding archive’s list.** A February 2026 lecture relied on Hülshagen extracts, but Archion’s Schaumburg-Lippe collection now lists Hülshagen with Lauenhagen [S5 @2026-11-19], [S45 @2026-11-19]. Look for the volume covering the event and compare the extract with its image. Record the actual barrier if you cannot inspect the entry.

- **A no-hit in an online civil index is not absence.**
  - Browse the dated images and check side text as well as the printed form. A Stralau researcher reported unindexed death notifications written beside entries, including notices from hospitals or care institutions [S29].
  - Record the last visible entry number and date, and compare the online range with the archive’s inventory. The Berlin III images reportedly stopped at no. 882 when no. 910 was sought; wartime loss was a forum explanation [S29]. Record the gap as unavailable online until the custodian establishes whether the volume survives.
- **Date the parish, and treat a portal's year range as one custodian's holdings.**
  - Check when the parish began and which parish served the place before. Danzig-Emaus dates only from 1906; St. Nikolai served the area before then. [S34]
  - A participant who traced Behlendorf before the Archion series beginning in 1761 pointed to copies of the Nusse books for 1614/1618–1760 in the Lübeck city archive. [S33]
  - Build a table of custodian, register type, years and serving parish. If every church copy has a gap, turn to the civil registers (the Standesamt step in section 4). [S34]

**Places now in Poland: also search Szukaj w Archiwach** (szukajwarchiwach.gov.pl), the Polish State Archives' portal of archival descriptions and scans, which includes the PRADZIAD data on parish and civil registers [S81 @2026-11-16]. Records are listed under the place that created them, the parish or the civil registry office (*urząd stanu cywilnego*), so search the seat you fixed in sections 4 and 5, not only the village [S80 @2026-11-16]. Search under the German name and again under the Polish name from section 5: not every result is listed under both [S77 @2026-11-16], [S80 @2026-11-16]. Separate same-named places by the gmina and the archive shown with each result, and record each unit's reference code [S80 @2026-11-16]. FamilySearch's January 2022 guide says the portal does not include church diocesan archives, so a miss there does not settle where a Catholic parish's books are [S80 @2026-11-16]. For the vital-records search, PRADZIAD and coverage gaps, use [Polish index-to-original recovery](polish-index-original-record-recovery.md).

**Check Catholic holdings for missing prewar Lutheran books.** If the usual catalogues leave a gap in a place now in Poland, check the Catholic diocesan inventory under the former Lutheran parish's German and Polish place names. The Catholic diocesan archive of Koszalin–Kołobrzeg lists prewar Lutheran registers under *Ewangelickie księgi metrykalne* [S91 @2026-11-20].

**Privacy gate:** <!-- privacy-gate: contact --> The message gives an existing village contact the historical parish, register type and years. Omit family identifiers, follow the Living people rules in `SKILL.md` and clear the gate before sending it.

**Ask an existing village contact** whether the present Catholic parish has the former Lutheran parish's books or scans and where they can be consulted [S90], [S92]. Record the holding parish or archive and the book reference for any scan you receive, then classify the register version (section 7).

**Privacy gate:** <!-- privacy-gate: third-party-tool --> The Berlin birth or death query sends the subject's name, any parent names entered and any event dates and places to MyHeritage. Clear the gate in `SKILL.md` before searching. Keep any possibly living person's details local until the gate is cleared.

**Search MyHeritage's Berlin civil birth index** (21095, 1874–1915) for the child's birth date and place and parents' names. Save the registration date and the Standesamt when supplied [S119 @2026-11-22], [S120 @2026-11-22].

**Search the Berlin civil death index** (MyHeritage 21124, 1874–1994) for the person's death date and place and birth date. Save the Standesamt when supplied [S119 @2026-11-22], [S121 @2026-11-22].

**Continue in the Landesarchiv Berlin name lists.** If a commercial index misses or omits the entry number, use the archive's *Standesamtsabfrage*. Select the Standesamt and register type, then browse the office's name lists for the register number and year. Use that locator to recover the full entry (section 7) [S122 @2026-11-22].

**Brandenburg and Berlin: also search the Brandenburg-Datenbank** (db-brandenburg.de), a volunteer database of transcribed sources [S76 @2026-11-12]. Its categories include church books, civil registers, address books, cemeteries and graves, war memorials including the fallen, genealogical evaluations (OFB), and Familienstammbücher und Ahnenpässe. Civil registers are added office by office and year by year, each marked as a name index (*Namensindex*) or a full transcription (*Vollabschrift*), for example "Standesamt Berlin 10b (B) Geburten 1904 (Namensindex)" [S74 @2026-11-12]. The Metasuche searches only the databases you select, also matches birth names, and does not yet cover every database [S75 @2026-11-12].

Record the databases, offices and years you searched and the form each was in. A name-index hit leads you to the register entry; it is not the entry. A miss counts only for the offices and years the database holds.

## 7. Classify the register version behind every image

**Privacy gate:** <!-- privacy-gate: request --> The order for a full civil register entry and its Sammelakte (later in this list) can name people who may be living if the entry is recent; answer the privacy gate in `SKILL.md` before you order it.

- **Name the version for each image:**
  - parish original;
  - church-book duplicate (Kirchenbuchduplikat);
  - later recopy;
  - parish family register (Württemberg Familienregister);
  - transcript, abstract or extract;
  - periodical extract;
  - compiled Familienbuch, Ortsfamilienbuch or Ortssippenbuch.
- **Keep the original and the duplicate separate.** Two images of the same entry, one from each version, can differ: one may carry an entry number or page numbers added later, and stamps are later additions. [S18]
  - Cite each version with its own repository and locators. Never merge them.
  - Do not assume a duplicate exists. Requirements differed by state and period (Westphalia, for example, required them 1815–1874; for Baden 1810–1870 see the Standesbücher in section 6); check the rule for your state and years first. [S18], [S19]
  - Beidler says duplicates were usually made at about the same time as the originals and are often nearly identical; use one when the original is unavailable. [S19]
  - Transcribe conflicting fields from both versions. For one bride the original and duplicate reportedly named different mothers, and both proposed parental couples existed [S35]. Compare independent records for each couple before deciding.
- **Treat transcripts, abstracts and extracts as secondary gateways.** Check whether the original still exists and how to reach it; sometimes it no longer survives. [S19]
- **Treat a civil name-index line as a locator; order the full entry and its Sammelakte.**
  - A Standesamt Namensregister line (office, year, entry number) is not the entry. Ask for a complete, uncertified copy of the original register entry with all marginal notes, not an 'Urkunde', which archives read as an official certificate. [S36], [S39] In the same request, ask for the collected supporting file (Sammelakte or Beiakte); Landesarchiv Berlin catalogues these as separate units. If an online collection ends before your year, continue in the archive's own name indexes. [S36]
  - Follow every marginal reference by office, register number and year. A single birth entry can point to several later marriages; make a separate search for each referenced entry [S32].
  - Check the supporting files at each office that posted the banns. One reported marriage file contained only the banns and left a previous spouse’s death unresolved [S37]. A birth certificate filed for the banns or a death registration may identify the birth office and entry number [S38].
  - If the birth data rest only on an unsourced tree, get the civil marriage entry before you search for the baptism. [S31]
  - For the Standesamt I registers from former eastern territories, Berlin's official service description says name indexes and supporting files survive only occasionally. [S73] Do not generalise that survival statement to every German registry office; record an unavailable file as a coverage gap, not as evidence.
- **Read a 'Civil' christening in an index as a civil registration.** In a FamilySearch index, a 'christening' labelled 'Civil' is a Standesamt birth entry, and its date is the day the birth was registered; Ancestry searches return these entries too. Look for the church baptism separately, and check the image to see which date the index took. [S35]
- **Check how the register was compiled.** For a register grouped by family, read the introduction, handwriting and entry sequence for signs of later recopying. Classify it as a recopy only when the evidence supports that description, and compare a contemporary version when available [S20].
- **Use periodical extracts as a guide only.** Find them through the periodical's place index and table of contents, then read the original entry. [S23]
- **Use compiled lineage books to navigate, not as proof.**
  - Find the family through the surname index. Each family has a number, and each spouse's entry ends with the number of that spouse's parents' family. Follow those numbers back one generation at a time. [S22]
  - Note which parishes or villages the book says it covers. Find copies through the FamilySearch catalogue or WorldCat, since most are not online. [S21]
  - Before reporting a negative OFB result, record the compiler’s selection criteria and actual coverage. The Rieden OFB selected Sonthofen entries marked *aus Rieden* and chiefly covers 1800–1860, although the parent parish books start in 1610 [S55]. Browse the parent registers for unlabelled entries and earlier years.
  - Check every entry against the parish images before you use it. [S21], [S22]

## 8. Read the full entry, including the bottom of the page

**Read the historic Standesamt form letter where present.** Under the 1899 forms, A is birth, B is marriage and C is death. Confirm the event type from the text. Read both facing pages of a B entry, including the witnesses and signatures on the continuation [S98], [S108], [S109], [S116].

**In a birth entry, capture the child's event details and the parents' own fields.** Record the child's name and birth date and place. Read the parents' names, residence and religion where stated [S98], [S109], [S110].

**In a marriage entry, read the bride and groom separately.** Record the entry number and registration date, the marriage place and date, and each spouse's birth details, occupation and residence where given. Record who signed as a witness from the continuation [S98], [S108], [S109], [S110], [S116].

**In a death entry, record event and registration separately.** Transcribe the death date from the death statement and log the date of registration as a separate fact. Read the deceased's name, birth or maiden name, occupation and residence separately from the reporter's name, occupation and residence. Capture age, religion, birthplace and any spouse, parents or other relatives named, with each role or relationship as written. Transcribe an explicit birth date as given. Label any birth year worked out from the age at death as inferred [S98], [S109], [S110], [S111], [S112], [S113], [S114].

**Check the upper right and other margins of a marriage entry for a spouse's death note.** If the note identifies a death registration, record its date, office and entry number where given, then follow it to the death register [S109], [S110], [S116].

- **Keep a named sponsor separate from a proxy.** When a baptism names someone acting in the sponsor’s place, transcribe the clause, record each person’s role, and mark an uncertain reading for image review. A translated extract can suggest which words to check in the original [S43].
- **Check illegitimate baptisms for a later note.** Read to the foot of the page for a father’s name, the later act and its date. If the note or another source identifies the local Amt, search its records for the legitimation separately [S24], [S25].
  - Search the child under both surnames. Later records, such as an emigration index, may use the father's name. [S24], [S25]
- **Treat the presenter's legal dates as leads.** He links naming the father to an 1826 ordinance and links the child taking the mother's status to a 1677 law, framed in Bavarian and Prussian terms. Do not apply these rules to Württemberg, other states or other periods without checking the law that applied. [S24], [S25]
- **Verify the meaning and timing of a cross beside a baptism.** Check the register’s notation and later marriage and burial records. A reported marked baptism could still be matched provisionally to a marriage about thirty years later [S35]. The mark alone cannot establish that the child died in infancy.

## Close with a recovery packet

Return the following:

- **Locality resolution:** the literal strings, the candidate readings with the gazetteer and entry used, the chosen place and why, the rejected namesakes, and the Kreis/state nesting.
- **Jurisdictions:** each confession's parish, StdA, AG and BKdo, each marked as held in the town or by a named other town.
- **Territory and names:** territories by period, the modern foreign name, and the catalogue search terms.
- **Versions:** a version classification for each image, with separate locators.
- **Entry text:** a full transcription that includes the marginal and closing notes, with separately labelled sponsor and proxy roles when the entry distinguishes them.
- **Status flags:** verified on the original image; gazetteer-stated; derivative-only; volume lost/unavailable (with the last entry number seen); or access-pending (only after the portals and catalogue were rechecked, with the check date).
- **Next step:** the next record that would decide the case (court legitimation file, house-owner book, muster roll, Sammelakte, marginal-note reference, or the other register version).
