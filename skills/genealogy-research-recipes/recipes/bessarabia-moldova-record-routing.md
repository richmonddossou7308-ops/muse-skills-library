---
id: "bessarabia-moldova-record-routing"
title: "Route a Bessarabian or Moldovan record by date, district and bank of the Dniester"
summary: "Route a Bessarabian, Moldovan or left-bank Dniester event by date, district and present custodian."
kind: "records"
scope: {"platforms": [], "tasks": ["Search Bessarabian and Chișinău notarial acts in the ANA notarial fonds by office, notary and year.", "Search Bessarabian and Moldovan newspapers in the Arcanum database and read each hit on the page image."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "BESSARABIA-MOLDOVA-RECORD-ROUTING-01", "text": "**Route by date and district, not by the word \"Bessarabia\".**"}]
handoff: ["archival-image-coverage-verification", "corpus-seeded-name-search", "evidence-proof-judgment", "familysearch-practical-record-workflows", "galicia-bukovina-habsburg-record-routing", "historical-place-name-resolution", "jewishgen-search-family-reconstruction", "old-believer-sectarian-record-recovery", "russian-empire-emigrant-origin-recovery", "russian-empire-jewish-metrical-book-recovery", "russian-orthodox-metrical-book-recovery", "russian-revision-list-household-chaining"]
checked: "2026-11-02"
checked_basis: "consulted 2026-11-02"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["request"], "contact": []}
router: {"section": "Records by country and region", "group": "Central and Eastern Europe by period state", "order": 101}
---

# Route a Bessarabian or Moldovan record by date, district and bank of the Dniester

Use this recipe before you search for a birth, marriage, death or census entry from Bessarabia, today's Moldova or the left bank of the Dniester. It sends each event to the state, district and archive of its own date. It prevents six failures: routing by the word "Bessarabia" or by today's border, reading Ясский уезд (Yassy uezd) as the Romanian city of Iași, sending a post-1940 search for the north of Khotin or for the south to Chișinău, looking for a left-bank event in Bessarabian books, reading a FamilySearch name-search miss as an absence, and correcting a Romanian or Cyrillic spelling instead of searching both.

It covers the period routing, the left bank, the 1941–1944 Transnistria fonds, ANA fond 211 for metrical books, the revision lists and Romanian–Cyrillic name lanes. Link out for the shared steps:

- **Parish candidates, the consistory copy, delo and leaf span, margin notes:** [Russian Orthodox metrical-book recovery](russian-orthodox-metrical-book-recovery.md).
- **A Jewish entry:** the registering rabbinate and its substitutes in [Russian-Empire Jewish metrical-book recovery](russian-empire-jewish-metrical-book-recovery.md); JewishGen's Bessarabia revision-list fields (previous-revision age, former household number) in [JewishGen search and family reconstruction](jewishgen-search-family-reconstruction.md), sections "Ages" and "Further pivots".
- **Chaining a household across revisions:** [revision-list household chaining](russian-revision-list-household-chaining.md).
- **Old Rite registers and the other Old Believer series:** [Old Believer and sectarian record recovery](old-believer-sectarian-record-recovery.md).
- **A village you cannot place, or one with several names:** [historical place-name resolution](historical-place-name-resolution.md).
- **Frame versus leaf, composite volumes and the inspection ledger:** [archival image coverage verification](archival-image-coverage-verification.md).
- **Browsing an unindexed FamilySearch image group:** [FamilySearch practical workflows](familysearch-practical-record-workflows.md), workflow 3.
- **The recording office's form of a name as its own search lane:** [corpus-seeded name search](corpus-seeded-name-search.md).
- **A German colonist recorded abroad as born in "Germany" or "Russia":** [Russian-Empire emigrant origin recovery](russian-empire-emigrant-origin-recovery.md).
- **Identity rulings:** [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- Inputs to gather first
- 1\. Fix the state and district on the event date
- 2\. Look for a left-bank event outside the Bessarabian books
- 3\. For 1941–1944 east of the Dniester, add the Transnistria Governorate fonds
- 4\. Search Bessarabian metrical books in ANA fond 211 by opis
- 5\. Search revision and census lists by fond, not by name
- 6\. Generate Romanian and Cyrillic name forms as query lanes
- 7\. Search notarial acts by fond, office and year
- 8\. Search digitised newspapers on Arcanum
- 9\. Search 1906–1907 Duma voter lists for a locality lead
- Close with a routing packet

## Inputs to gather first

Gather these before searching:

- the event type and approximate year
- the village under every name form seen (Russian, Romanian, Soviet), each with the record it came from
- the district exactly as the record writes it (uezd, județ or raion), with that record's date
- which bank of the Dniester the village lies on
- the confession: Orthodox, Old Rite, Lutheran, Roman Catholic or Jewish
- any archive cipher (fond, opis, delo) or FamilySearch image group already seen

## 1. Fix the state and district on the event date

- **Route by date and district, not by the word "Bessarabia".** The same village was recorded by different states:
  - **Russian Empire, until 1918:** the Bessarabian oblast, later guberniya, divided into цинуты (ținuturi), which were renamed uezds in the reforms that followed 1828 [S1].
  - **The south only, 1856–1878:** the Treaty of Paris gave Izmail and Cahul uezds to the Principality of Moldavia [S1]. Russia regained them in 1878 as one Izmail uezd [S1].
  - **Romania, 1918–1940:** Bessarabia joined Romania in 1918 [S1], [S3].
  - **Soviet, 1940–1941:** Soviet forces occupied Bessarabia in June 1940, and the Moldavian SSR was created on 2 August 1940 [S3].
  - **Romania, 1941–1944:** Romanian rule returned as the Bessarabia Governorate; in the south it ran from 19 July 1941 to 25 August 1944 [S4]. East of the Dniester, Romania ran the Transnistria Governorate (step 3).
  - **Soviet again from 1944:** in the south, Romanian rule ended on 25 August 1944 [S4].
- **Do not apply the late uezd list to earlier years.** The eight uezds Akkerman, Bălți, Bender, Izmail, Kishinev, Orhei, Soroki and Khotin are the state after 1887. Before 1856 the south had separate Izmail and Cahul uezds; from 1878 it formed one Izmail uezd; and the name Bălți uezd dates only from 1887 [S1].
- **Read Ясский уезд (Yassy uezd) as the Bălți district before 1887.** On 6 March 1887 Ясский уезд was renamed Белецкий (Bălți) uezd [S1]. Bălți had been its uezd town since the Bessarabian oblast was formed in 1818 [S5]. In a pre-1887 Bessarabian record, Ясский уезд means this district, not the Romanian city of Iași. The ANA opis labelled "Iași" needs the same check (step 4).
- **For the south in 1856–1878, do not expect the Russian imperial series to cover the event.** Check the ANA opisi for Cahul and Izmail year by year (step 4). Record a year with no section as a jurisdiction gap, not as a lost book.
- **Before choosing a successor archive, find which side of the 1940 line the village fell on.** Two parts went to the Ukrainian SSR, not the Moldavian SSR:
  - the northern part of Khotin uezd, into Chernivtsi oblast, formed on 7 August 1940 [S6];
  - the south, largely the historical Budjak, into Akkerman oblast, formed on 7 August 1940 and renamed Izmail oblast in December 1940. It merged into Odesa oblast on 15 February 1954 [S2], [S4], [S7].

  For a Soviet-era record from those parts, search the Ukrainian successor archives (Chernivtsi or Odesa oblast), not Chișinău. The Izmail oblast's archival section was wound up in February 1954 after the merger [S7]. Fix the village under its 1940 name with the place-name recipe first.

**Find the July 1949 deportation train list in ANA fond R-3397, inv. 4.** For Operation Iug (6–9 July 1949), search Deportari.org’s manual transcription for a deceased subject’s name and record the cited dosar and page [S46 @2026-12-06]. Follow the *Sursa* link to check the entry against ANA’s wagon lists [S46 @2026-12-06], [S47 @2026-12-06]. If the name search misses, choose among dos. 80–99 and 188–198 by city or raion, train number, or boarding point and destination in the ANA table [S47 @2026-12-06].

**Cross-check a train-list entry in *Cartea Memoriei. Catalog al victimelor totalitarismului comunist*.** Deportari.org gives the volume and printed page for entries it matches to the catalogue [S46 @2026-12-06]. Read the cited page in the ANA PDF. If the index gives no locator, use ANA’s district and locality list to choose among the four 1999–2005 volumes [S48 @2026-12-06].

**Treat Deportari.org’s R-3402, inv. 1–2 entries as leads for Great Terror and execution records.** The project says its maintainer received the PDFs directly on 26 September 2026. Its *Sursa* column displays dashes and the transcription is a pilot [S46 @2026-12-06]. Use the inventory and file numbers for an independent archive catalogue check.

## 2. Look for a left-bank event outside the Bessarabian books

- **Do not search Bessarabian books for an imperial-era event east of the Dniester,** apart from the Tiraspol exception below. The stretch of the left bank that later formed the Moldavian ASSR lay in Podolia guberniya (Balta uezd) and Kherson guberniya (Tiraspol and Ananiev uezds) [S8].
- **Search the Podolia-consistory books for Balta uezd** in the Khmelnytskyi oblast archive (f. 315, the Podolia consistory). For some parishes they are in the Odesa oblast archive, the Mykolaiv oblast archive (f. 484 in the catalogue entries seen) or TsDIAK in Kyiv (f. 224) [S10], [S11].
- **Search the Kherson-consistory books** (Tiraspol and Ananiev uezds) in the Odesa oblast archive. Its published catalogue covers both the Kherson and the Podolia consistory [S10]. Then work parish by parish with the Orthodox metrical-book recipe.
- **Check ANA as well for Tiraspol uezd.** ANA fond 211 has op. 23 "Tiraspol" for 1879–1910 and 1911–1923 [S9], although the uezd lay in Kherson guberniya [S8]. Search both op. 23 and the Odesa archive for a Tiraspol-uezd parish. The ANA page does not say which consistory sent these books, so do not state one; take it from the book's own title.
- **From 1924 to 1940, route left-bank events to the Moldavian ASSR.** It lay inside the Ukrainian SSR and was formed on 12 October 1924 from parts of the former Balta, Tiraspol and Ananiev uezds. Its capital was Balta, then Tiraspol from 1929. In 1940 its western part joined the Moldavian SSR [S3], [S8]. Fix each village's unit for the event date. Do not infer membership of the ASSR from a later Moldovan or Ukrainian address.
- **Expect Latin script in ASSR documents of 1932–1938, and Cyrillic before and after** [S8], [S13]. Read each document's script from the document itself.

## 3. For 1941–1944 east of the Dniester, add the Transnistria Governorate fonds

- **Expect Romanian files for land that was in the Ukrainian SSR before and after the war.** The Romanian Transnistria Governorate held the land between the Dniester and the Southern Bug: parts of today's Vinnytsia, Odesa and Mykolaiv oblasts and the Moldovan left bank. It was created under the German–Romanian agreement signed at Bendery (Tighina) on 30 August 1941. Its centre was Tiraspol, then Odesa from October 1941, and it ended in March 1944 [S12].
- **Search its fonds at the State Archive of Odesa Oblast (DAOO)** [S12]:
  - R-2242, Main Registry of the Governorate, 1941–1944, mainly Romanian;
  - R-2264, Labour Directorate of the Governorate, 1941–1944, Romanian and Russian;
  - R-2357, Ovidiopol county prefecture, 1941–1943, German, Romanian and Russian.
- **Use them for residence, labour and persecution, not for a vital event.** They are administrative files, largely about the persecution and forced labour of Jews, not civil registers [S12].
- **Search the fond prefix in both scripts.** EHRI writes it as Latin P-, its rendering of Cyrillic Р- [S12].

## 4. Search Bessarabian metrical books in ANA fond 211 by opis

- **Search ANA fond 211, "Registrele parohiilor din Basarabia" (parish registers of Bessarabia).** Its table runs from 1811 to 1923, although the page title says 1812–1923 [S9]. It holds Orthodox, Lutheran, Roman Catholic, Old Rite and Jewish (mozaică) registers, mostly in Russian and Romanian, with some Polish, Hebrew and Latin [S9]. So route a Bessarabian crown-rabbinate, Lutheran or Catholic register here by its district opis, not only through JewishGen. Read each register's language from the register.
- **Choose the opis by district and years.** Each opis is linked from the ANA page as a file [S9]. The page listed these on 2026-11-02; take the current numbers from the page:

  | Opis | ANA label | Years |
  | --- | --- | --- |
  | 1 | Bălți | 1811–1910; 1911–1923 |
  | 2 | Tighina (Bender) | 1811–1910; 1911–1923 |
  | 3 | jud. Chișinău | 1812–1910; 1911–1923 |
  | 4 | jud. Cahul | 1828–1852 |
  | 5 | Orhei | 1812–1910; 1911–1923 |
  | 6 | Soroca | 1818–1910; 1911–1923 |
  | 11 | or. Chișinău | 1820–1910; 1911–1923 |
  | 12 | Iași | 1840–1892 |
  | 13 | Orhei (or. Orhei) | 1829–1899 |
  | 14 | Tighina (Bender) | 1847–1894 |
  | 15 | Soroca | 1869–1879 |
  | 16 | or. Bălți | 1827–1874 |
  | 17 | Cahul | 1833–1856 |
  | 18 | Cetatea-Albă (Akkerman) | 1860–1911; 1911–1923 |
  | 19 | Hotin | 1829–1910 |
  | 20 | Ismail | 1871–1900; 1911–1923 |
  | 22 | Akkerman | 1856–1899 |
  | 23 | Tiraspol | 1879–1910; 1911–1923 |
  | 24 | loc. Cobadin, jud. Constanța, România | 1920–1935 |
  | 34 | Hotin | 1911–1923 |

  The labels are Romanian. Tighina is Bender and Cetatea-Albă is Akkerman, as the page itself shows. "jud." marks a county (județ) and "or." a town (oraș), so op. 3 is the Chișinău district and op. 11 the town.
- **Do not file op. 12 under the Romanian city.** The page labels op. 12 only "Iași" (1840–1892) [S9]. Its years overlap the Bessarabian Yassy uezd (step 1). Read the opis file's title and the books' headings to fix which district it covers.
- **Op. 12 aside, two opisi lie outside Bessarabia:** op. 23 Tiraspol (Kherson guberniya, step 2) and op. 24 Cobadin, Constanța county, Romania, 1920–1935 [S9].
- **Read the south against the 1856–1878 cession.** The Cahul opisi stop in 1852 and 1856, and the Izmail op. 20 starts in 1871 [S9]. Check op. 20 for 1871–1878 before you call those years absent.
- **Check the Khotin opisi for the north too.** Op. 19 and op. 34 are Khotin [S9], although the north of the uezd went to Chernivtsi oblast in 1940 [S6]. Look up a northern parish in them before you turn to Chernivtsi, starting with op. 19: a check of the op. 34 (1911–1923) file titles found only villages now in Moldova, such as Briceni and Grimăncăuți [S23]. Op. 19 reaches 1911–1923 only for some parishes. A Chernivtsi-oblast village that was in Bukovina, not in Khotin uezd, before 1918 belongs to [Route a Galician or Bukovinian record](galicia-bukovina-habsburg-record-routing.md).
- **Read an opis's years as a section range.** They do not prove that each year or parish survives. Check each opis file's own title dates against the site table, then the delo list for the parish and year.
- **Privacy gate:** <!-- privacy-gate: request --> A request to the Public Services Agency or to ANA for a register inside or near the 100-year term can name people who are still living; answer the privacy gate in `SKILL.md` before you send it.
- **After the latest year in fond 211, ask ANA, then the Public Services Agency.** On 7 November 2026 the fond's table ended in 1923, op. 24 aside [S9]. Moldova's Public Services Agency (Agenția Servicii Publice, ASP) keeps paper civil-status registers of the last 100 years, and when the term ends each year passes to ANA. ANA took over the 1922 parish registers only in 2023, so later years may still be added [S24], [S25]. For a year after the last one in the fond's table, ask ANA whether it has taken that year in; for a register still inside the 100-year term, ask ASP. This applies to villages now in Moldova; for a village that went to the Ukrainian SSR in 1940, follow step 1.
- **Browse FamilySearch "Moldova, Church Books, 1811–1936"; do not name-search it.** The collection (1943763) offers image browsing and no name index, with images from the state archive in Chișinău [S14]. A name-search miss there tests nothing. Browse by locality and year, and map each image group to its fond 211 opis and delo through the book's title page. The collection runs to 1936, past the end of fond 211, so do not assume every image group is fond 211.

### Use the Jewish vital indexes to find the register

**Search MyHeritage’s *Bessarabia, Jewish Births from JewishGen* by the deceased subject’s name and birth date or place.** The collection was announced with a span of 1829–1915 [S34 @2026-11-20]. Record the child’s name, birth date and place, parents and original-record locator. Capture each grandfather’s name when given and keep the paternal and maternal entries separate [S35 @2026-11-20].

**Search MyHeritage’s *Bessarabia, Jewish Deaths from JewishGen* by the deceased’s name and death date or place.** Record the name, death date and place, age at death, residence and original-record locator. Check for parents or a spouse, and keep the place of death and residence in separate fields [S34 @2026-11-20], [S36 @2026-11-20].

**Search MyHeritage’s *Bessarabia, Jewish Marriages from JewishGen* by a deceased spouse’s name and the event date or place.** The announced marriage span is 1863–1916 [S40 @2026-11-22]. Record both spouses, the event date and place, each spouse’s parents as listed and the original-record locator. Capture the rabbi and witnesses when named. Search the same collection for a divorce and treat its divorce coverage as selective [S40 @2026-11-22], [S41 @2026-11-22].

**Route a marriage or divorce to the registration town and year.** Keep each spouse’s recorded place separate from the registration place [S38 @2026-11-22]. If the locator is missing or the name search misses, check the town and year in JewishGen’s separate marriage or divorce inventory for a film number when listed [S42 @2026-11-22], [S43 @2026-11-22].

**Follow the locator to the town congregation’s register.** Use the archive cipher or the film, item and page when given. If the locator is incomplete, use the registration town and year to choose the opis [S38]. Read *uyezd* as county or district and *gubernia* as governorate or province for an imperial-era entry [S34], [S35]. Read the Cyrillic and Hebrew sides where both are present. Some entries are in Russian only [S38].

## 5. Search revision and census lists by fond, not by name

- **Search Bessarabian revision lists (ревизские сказки) mainly in ANA fond 134.** It is the Bessarabian Treasury Chamber (Camera de stat a Guberniei Basarabiei, Russian Казённая палата). Its own dates are 1824–1917, and it has three inventories [S15]. Most revision lists sit in its opis 2 [S17], [S18].
- **Look for a list from before 1824 outside fond 134.** The fond starts in 1824 [S15]. Other ANA fonds hold lists too, fond 3 among them [S17], [S18].
- **Browse FamilySearch's Moldova poll-tax collection; do not name-search it.** "Moldova, Poll Tax Census (Revision Lists) and Census Lists, 1796–1917" (collection 1985804) shows images only, from the Moldovan national archives [S16], and has no index [S17]. Its poll-tax (revision) lists cover 1796–1859. Its family, resident, population, colonist and ethnic-group lists cover 1818–1917 [S16]. Browse by volume.
- **Do not read a browse label as a full archive cipher.** Before you map a volume back to ANA, read its fond, opis and delo on the volume's title page, or match it against the ANA inventory.
- **Do not stop at JewishGen.** Its Bessarabia revision-list database covers Jewish communities [S19], so a JewishGen-only search cannot find a non-Jewish household. For a Jewish household, use the JewishGen recipe for that database's fields.
- **Chain the household across revisions** with the revision-list recipe.

### Find a Jewish household in the revision-list index

**Search for a deceased household member in JewishGen’s *Bessarabia Revision Lists*.** Start with the ninth, tenth and additional revisions [S44 @2026-11-22]. Check JewishGen’s inventory by town, uyezd and year for the film number or archive reference [S45 @2026-11-22]. Use the list’s own record type and year to assign a revision. Treat MyHeritage’s announced 1835–1951 span as an index date range [S40 @2026-11-22].

## 6. Generate Romanian and Cyrillic name forms as query lanes

- **Search each form as its own lane; never correct the source.** Keep the literal form in the name register, with its record and period.
- **Add the letter lanes from Romanian to Cyrillic:** ș→ш, ț→ц, j→ж, ce/ci→че/чи, che/chi→ке/ки and ghe/ghi→ге/ги [S20], [S13]. For ge/gi, search the Russian-style дже/джи, and also ӂе/ӂи, written with the Soviet Moldovan letter for ge/gi from 1967 [S20], [S13].
- **Treat ă→э and â/î→ы as the Soviet Moldovan Cyrillic standard,** as in mână = мынэ [S20]. It was official in the Moldavian ASSR before 1932 and from 1938, and in the Moldavian SSR from 1940 until the law of 31 August 1989 restored the Latin script [S13]. Do not assume these values in an imperial Russian entry. There, read the form as written and add lanes with other vowels.
- **Cross the 1918 and 1944 lines with given-name lanes.** The same man can appear under a Romanian form in a 1918–1940 or 1941–1944 record and under a Russian form before 1918 or after 1944 (step 1). Even fond 211's registers are written in both Russian and Romanian [S9]. Build each Russian–Romanian pair from the person's own records or a name dictionary. A matched pair is a query, not an identity.
- **Read a Тодор (Todor) form as a lead to the Bulgarian colonies of southern Bessarabia.** In Braga’s nineteenth-century Bolgrad sample of about 2,000 male names, Тодор accounted for 11%, compared with over 20% for Иван [S21]. Search the Bulgarian colony parishes when the locality and period fit [S22]. The name alone cannot identify a person’s origin.

## 7. Search notarial acts by fond, office and year

- **Search ANA fond 36 for imperial-era property acts in the Chișinău court district.** It is the senior notary of the Chișinău district court of Bessarabia guberniya (Notarul superior al judecătoriei districtului Chișinău); its ANA page dates it 1870–1917 and links inventories 1–13, with inventory 5 in two parts [S26 @2026-11-08]. ANA's guide to its fonds (Îndrumător) dates the files 1870–1911 and lists real-estate sales, gifts, mortgage files, powers of attorney and an alphabetical index of the notarial archive [S27 @2026-11-08]. Record both date ranges until the inventory shows which years survive.

- **For a private notary of 1869–1940, choose the inventory by place and notary.** Fond 1437 holds the private notarial offices of Bessarabia (Birourile notariale private din Basarabia), 1869–1940, with inventories 1–142 [S28 @2026-11-08]. ANA's guide arranges them by town and county, gives each notary's years and inventory number, and says the offices drew up wills and certified copies of personal documents [S27 @2026-11-08]. It gives inventory 57 to the Chișinău notary N. Epure, active 1918–1940, with files for 1919–1939 only, so take the years to search from the inventory, not from the notary's years in office [S27 @2026-11-08].

- **For Chișinău after 1944, use the numbered notary offices.** Fond R-2266 is Notary Office No. 1 in Chișinău (Biroul Notarial Nr. 1 din or. Chișinău), 1944–1967, with inventories 1–8 [S29 @2026-11-08]. Fond R-3014 is Notary Office No. 2 in Chișinău (Biroul Notarial Nr. 2 din or. Chișinău), 1954–1970 [S30 @2026-11-08]. Read each inventory's own description before you assume which act types it holds.

## 8. Search digitised newspapers on Arcanum

- **Search the Arcanum newspaper database for notices naming the family, and read every hit on the page image before citing it.** On 21 July 2026 the Arcanum database made available another 450,000 pages from ANA's newspaper collections, covering 1874–2010, among them Бессарабские губернские ведомости (1874–1917), Cuvânt Moldovenesc (1914–1944), Moldova Suverană (1990–2010) and Независимая Молдова (1994–2010) [S31 @2026-11-08]. ANA says they can be read free only in its reading room in Chișinău [S31 @2026-11-08]. An earlier ANA notice offers Советская Молдавия for 1953–1991 free in the same reading room [S32 @2026-11-08].

- **Search Moldova Socialistă with the Soviet Moldovan Cyrillic forms from step 6, not only with Latin Romanian forms.** The Library of Congress guide to its Romanian newspapers lists this party paper as printed in Cyrillic letters and available in the Arcanum database for 1967–1989 [S33 @2026-11-08].

## 9. Search 1906–1907 Duma voter lists for a locality lead

**Search MyHeritage’s *Bessarabia, Voter Lists, 1906–1907 from JewishGen*.** Record the voter’s name, list year, town, uyezd and qualification code when given. Keep Moldova or Ukraine as the modern locator. Use JewishGen’s key to decode the qualification and treat a recorded patronymic as a clue to the father’s given name [S34 @2026-11-20], [S37 @2026-11-20], [S39 @2026-11-20].

**Leave residence unresolved after a miss.** The lists covered men who met voting qualifications [S34], [S39]. For a hit, check whether the listed place was the voter’s residence or the location of qualifying property before routing another record there [S39].

## Close with a routing packet

Return:

- **Jurisdiction row:** the village under each name form, its district (uezd, județ or raion) and the state on the event date, the bank of the Dniester, and the side of the 1940 line.
- **Series rows:** for each event, the series (fond 211 opis, fond 134 opis, Podolia or Kherson consistory, Transnistria fond, or a Soviet record), the archive, the locator down to delo and leaf, and the status: searched, found, not found or not online.
- **Image-group rows:** the FamilySearch collection and image group, its title-page heading, the opis and delo it maps to, and the frames inspected.
- **Gaps:** jurisdiction gaps (the south in 1856–1878), Romanian-period years not yet in fond 211 (ask ANA, then ASP), section ranges not checked year by year, and unresolved labels such as op. 12.
- **Name register:** every literal form with its record and period, and every lane searched, with where.

- **Notarial and press rows:** for each notarial act, the fond, inventory, notary or office, year, act number and date; for each newspaper hit, the title, issue date and page, and whether the page image was read.

The model assembles this packet. The researcher decides identity and kinship.
