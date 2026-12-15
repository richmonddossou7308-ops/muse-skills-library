---
id: "french-departmental-record-routing"
title: "Route French records by département, creator, series and access rule"
summary: "Route French civil, census, military, notarial, property and prison records by creator, département, series and access rule."
kind: "records"
scope: {"platforms": [], "tasks": []}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "FRENCH-DEPARTMENTAL-RECORD-ROUTING-01", "text": "**Send each search to an Archives départementales (AD), not to a national index.** Older civil registers, census lists, military registers, Enregistrement tables and notarial minutes are kept by the AD, each with its own website and series."}]
handoff: ["archival-image-coverage-verification", "evidence-proof-judgment", "french-belgian-civil-act-extraction", "historical-map-record-recovery", "historical-place-name-resolution", "land-index-book-series-recovery", "source-citation", "tax-roll-observation-workflow"]
checked: "2026-11-04"
checked_basis: "opened 2026-11-04"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool"], "contact": []}
router: {"section": "Records by country and region", "group": "Western and Northern Europe", "order": 203}
---

# Route French records by département, creator, series and access rule

Use this recipe before you search for a French birth, marriage, death, census, military, property, notarial, decoration, consular or prison record. It identifies the relevant archive and series from the record's creator and period, and tells you when a civil act is open. It prevents failures such as looking for one national French index that does not exist; reporting "not in the census" after a name search of lists that are mostly unindexed; looking for a soldier's register under his birth year and birth département instead of his classe and recruitment bureau; calling a recent birth or marriage "missing" when it is closed but can be ordered; expecting a duplicate parish register before 1667; looking for a Paris-suburb notary at the Archives nationales; assuming a former Meurthe commune's present département without checking the 1871 annexation line; and stopping an early-1939 camp search at the Pyrénées-Orientales archives, which hold no lists for those months, when the Archives nationales do.

It covers routing, access delays, the INSEE death file, the succession tables, the censuses, the registres matricules, ancien-régime duplicates, property registers, notarial minutes, the Pyrénées-Orientales camp files, the OFPRA Spanish refugee card file and prison admission registers. Link out for the shared steps:

For an adoption lead, a French Basque house-name change or a Breton marriage decree,
use section 10 to identify the separate judgment, house-entry or consent records to seek.
These are conditional retrieval routes; an uninspected record does not resolve the family link.

For a medal application or a French resident abroad, section 11 selects the award
administration or consular post before choosing its records. A consular record follows
its post and collection, rather than the domestic département route alone.

For a known property, section 8 carries a cadastral name into the relevant mortgage
records, or a historical Paris address into its property register and notarial reference.

- **Reading the act once you have it** (act date versus event date, Republican dates, *je dis* corrections, status words, legitimated children, margin notes): [French and Belgian civil act extraction](french-belgian-civil-act-extraction.md).
- **A commune you cannot place, or one renamed or merged:** [historical place-name resolution](historical-place-name-resolution.md).
- **Frame versus page, gaps in an image series and the inspection ledger:** [archival image coverage verification](archival-image-coverage-verification.md).
- **Citing the departmental image:** [source citation](source-citation.md).
- **Identity rulings:** [evidence/proof judgment](evidence-proof-judgment.md).

## Contents

- Inputs to gather first
- 1\. Route by département, not by a national index
- 2\. Work out whether the act is open yet
- 3\. Date a death after 1970 with the INSEE death file
- 4\. Find a death when the commune is unknown
- 5\. Read the nominative census lists household by household
- 6\. Follow the military record created at each stage
- 7\. Choose an ancien-régime register or an earlier civic substitute
- 8\. Find property transfers and notarial minutes
- 9\. Follow a 1939 Spanish refugee into the Pyrénées-Orientales camp files
- 10\. Follow family-linkage clues into their separate records
- 11\. Select the creator behind a medal or consular lead
- 12\. Follow a named prison into its admission register
- Close with a routing packet

## Inputs to gather first

Gather these before searching:

- the event type and approximate year
- the commune under every spelling seen, each with the record it came from
- the département on the event date, and today's département if different
- for a man born from about 1847, his birth year and every known residence around age 20
- for a recent event, the person's death date if known, and for a marriage, both spouses' death dates
- any series reference (cote) or image locator already seen
- for a property inquiry, the historical location, bounded transfer period and any
  cadastral case, recorded name, address or deed reference, each with its own source

## 1. Route by département, not by a national index

- **Send each search to an Archives départementales (AD), not to a national index.** Older civil registers, census lists, military registers, Enregistrement tables and notarial minutes are kept by the AD, each with its own website and series. The Ministry of Culture publishes a directory of public archive services as open data [S4].
- **Fix the commune's département on the event date and today.** When the two differ, start from today's AD and read its finding aid for where the series for the event date are held.
- **Date French civil registration from 1792.** The law of 20–25 September 1792 moved registration from the parish priest to the mayor. Separate civil registers begin in 1793. For an act of September–December 1792, also look at the end of the 1792 parish register, where the law placed the first civil acts. The law required each register to be kept in two identical copies, one in the commune and one at the civil court's registry (*greffe*) [S56].
- **Use the ten-year tables (*tables décennales*) to find an act without an exact date.** They were drawn up every ten years from 1803, but the first table's years differ by département: in the Maine-et-Loire the first table covers 1793–1802 [S56]; in the Côtes-d'Armor the first table starts in 1802 [S18]. Take the first table's years from the AD you search. Women are listed under their birth names, and marriages are often indexed under the husband's name only [S56].
- **A Paris event before 1860:** the registers were destroyed in May 1871. Use the reconstructed acts; see [French and Belgian civil act extraction](french-belgian-civil-act-extraction.md#check-a-paris-reconstructed-record-branch).
- **Read series letters as a département's own classification.** Take each cote from that AD's finding aid, not from another département's. The series codes in steps 5, 7 and 8 are single-AD examples.
- **Fix the 1871–1918 annexation before routing a north-eastern commune.** The Treaty of Frankfurt ceded Bas-Rhin, Haut-Rhin except the Belfort area, most of the pre-1871 Moselle département, about one-third of Meurthe (the Château-Salins and Sarrebourg areas), and the Vosges cantons of Schirmeck and Saales [S15]. Saales was partitioned: the part left in France became the canton of Provenchères-sur-Fave [S17].
- **Place a former Meurthe commune before you route it.** The annexed Château-Salins and Sarrebourg areas joined Moselle [S16]. Do not assume which AD holds its pre-1871 registers: resolve the commune in the place-name recipe, then read the finding aid of its present AD.

**Savoie and Haute-Savoie have no civil registers for 1816–1860.** Savoy returned to Sardinian law in 1816 and joined France in 1860, and the mayors took up civil registration again on 1 January 1861. For 1816–1860, look for the event in the Catholic parish registers: duplicates or copies of them were sent to the lay courts and to the bishoprics, and extracts, then certified copies, of the acts of 1828–1860 were handed to the mairies after 1861. The parish registers that a Sardinian decree of 22 December 1815 handed to the priests did not go back to the mairies after 1860; a very large part of those of the Chambéry diocese was deposited in the Savoie departmental archives in 1972. [S57] Record which copy you read.

**A marriage of 22 September 1798 to 26 July 1800 can be in another commune's register.** From 1 vendémiaire an VII to 7 thermidor an VIII, marriages were celebrated only in the canton's chief town (*chef-lieu de canton*). After the cantons were abolished on 17 February 1800, couples went on marrying in the former chief town for a while; the practice ended before 26 July 1800, but not everywhere on the same date. The communes' ten-year tables still list these marriages. [S56] So search the chief town's marriage register as well as the home commune's. The Maine-et-Loire guide says the first page of a commune's birth and death registers names its canton and chief town [S56].

**Paris, 12th arrondissement:** the birth acts of 1 January 1870 to 25 May 1871 were also destroyed; look for them among the [reconstructed acts](french-belgian-civil-act-extraction.md#check-a-paris-reconstructed-record-branch) [S58].

### Use a name index to locate the register

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A civil or parish name search sends the subject's name and any event place, date or relatives entered to MyHeritage. Answer the privacy gate in `SKILL.md` before submitting a query.

**Search the civil or parish index for the event type.** For a civil act in Nord, use MyHeritage's *France, Nord Civil Births, 1820–1915* or *France, Nord Civil Deaths, 1820–1935* within its stated span [S71 @2026-11-20], [S73 @2026-11-20], [S74 @2026-11-20]. For a broader search, select *France, Church Baptisms and Civil Births*, *France, Church Marriages and Civil Marriages* or *France, Church Burials and Civil Deaths* by event. Check place and year coverage even when the title says France. The marriage collection includes selected banns, so identify the entry type before using its date [S71 @2026-11-20], [S75 @2026-11-20], [S76 @2026-11-20], [S77 @2026-11-20].

**Try the *France, Vital Records Index* as a separate transcription route.** It draws on genealogical-society transcriptions and supplies no scans [S71 @2026-11-20], [S78 @2026-11-20], [S79 @2026-11-20]. Use the hit's commune, event type and date to select the parish or civil register and cite the original entry with its page or image locator. If an index misses or its coverage is unclear, return to the departmental finding aid and ten-year tables where applicable.

## 2. Work out whether the act is open yet

**Privacy gate:** <!-- privacy-gate: request --> A request to a mairie for a birth or marriage act that is still closed, as described below, sends the names of people who may be living and your kinship to them; answer the privacy gate in `SKILL.md` before you send it.

- **Open birth and marriage registers 75 years after the register closed, or 25 years after the person's death if that comes first** (Code du patrimoine, art. L213-2 I 4° e) [S12], [S13]. For a marriage, the 25-year rule runs from the death of both spouses [S14].
- **Treat death acts as open at once.** Anyone may request one without giving a reason [S13], [S14]. A 25-year limit applies only to putting death acts online, so an online series can stop short of years that are open on request [S13].
- **Do not report a closed act as missing.** For a more recent birth or marriage, the person, the spouse, ascendants, descendants or a legal representative request a full copy (*copie intégrale*) or an extract with filiation (*extrait avec filiation*) from the mairie. Anyone may obtain an extract without filiation (*extrait sans filiation*) [S14].
- **Compute the window from today's date** and the register's closing year, and record it with the result.

**Expect the online images to stop earlier than the open registers.** The government's answer of 6 October 2015 to a parliamentary written question says that the CNIL's single authorisation AU 029 of 12 April 2012 set a delay of 100 years for putting birth and marriage acts online, which can be cut to 75 years when the margin notes are masked [S13]. So a birth or marriage act between 75 and 100 years old can be open to the public and still be missing from the AD website. The same answer says the ten-year tables are open at once; the ministry considers that their pages can go online after 25 years for deaths and 75 years for births and marriages [S13].

## 3. Date a death after 1970 with the INSEE death file

- **Search INSEE's Fichier des personnes décédées (file of deceased persons) for a death from 1970 on.** It is free open data, published by INSEE under the Licence Ouverte [S1]. It holds deaths registered by INSEE, including some deaths abroad; INSEE warns that 1970–1975 may have gaps [S1].
- **Read the fields it gives:** date of birth, birth place code with the birth commune, or the birth country for a birth abroad, date of death, death place code, and the death act number [S1]. Use it to date a recent death or to find an emigrant's foreign birthplace.
- **Search it through deces.matchid.io.** This independent search engine over the INSEE open-data file has run since January 2020 [S2], [S3]. It is not an INSEE service.
- **Search several name forms.** Try the name with and without a second surname and without accents. Each monthly file is published once and not corrected afterwards [S1], so a misspelled entry stays misspelled.
- **Order the act with its number** (step 2): for a death in France, from the mairie of the death place or of the last domicile; for a death abroad, from the foreign-affairs ministry for a French national, otherwise from the authority that issued the act [S14]. INSEE says the file must not be used to certify anyone's vital status [S1]; cite the act, not the file.

## 4. Find a death when the commune is unknown

- **When even the area is unknown, search a name index of the tables first.** MyHeritage's *France, Tables of Successions and Absences, 1890–1970* indexes, with images, people who died or were officially declared absent in various départements. An entry gives the name, the date and place of death, the age and the spouse, and sometimes the birth date and place, the residence and the parents [S66 @2026-11-16]. Filae runs its own index of the tables. It also covers people declared absent, those who disappeared without trace, and it transcribes the spouses as well as the deceased, so search the name as a spouse too [S68 @2026-11-16]. Filae's indexing began in June 2023 and follows the images available online, so its years differ by département: 1900–1958 in the Ardennes, 1900–1968 in the Tarn [S67 @2026-11-16]. Check that the death's département and year are covered before you read a miss. From a hit, identify the registration office, then read its table and declaration at the AD as below.

- **Search the Enregistrement tables des successions et absences (tables of estates and absences) for the area.** They are usually in sub-series 3 Q, kept by registration office (*bureau d'enregistrement*) and alphabetical by the deceased's surname [S7], [S8]. Some later volumes sit in W accessions [S8].
- **Expect the span to vary by AD.** In the Finistère they run from 1825 and give way to death cards (*fiches décès*) from 1969 [S7].
- **Read what an entry gives:** date of death and domicile, the surviving or predeceased spouse in tables opened from about the late 1880s, and the date of the succession declaration, with its number in later tables [S7]. Entries are not always complete [S8].
- **Follow the declaration date into the registre des mutations par décès (register of transfers on death)** of the same office [S7], then order the death act from the commune the domicile points to.

**Start with the commune of death when it is known.** Search its civil death register for the act, even if the succession table gives a different domicile [S93 @2026-11-22], [S94 @2026-11-22]. If you find the entry in the last domicile's register, check whether it is a transcription of an act drawn up elsewhere. Article 80 provides for that transcription, with an exception when the two places are different arrondissements of the same city [S95 @2026-11-22].

**For a death before 1825, search the older tables.** The Finistère guide says the table des successions et absences was kept from 1 January 1825 and brought together the information of five tables abolished on that day: the tables of deaths, of seals placed and lifted (*appositions et levées de scellés*), of post-mortem inventories, of guardianships and curatorships (*tutelles et curatelles*), and of succession duties paid (*successions acquittées*) [S7]. Look for those five tables among the same registration office's records.

### A 1902 Saint-Pierre victim-index or family lead

For a person independently connected with the Martinique disaster, carry the name and
family clues beyond the victim index. The 2024 presentation describes an incomplete list
assembled from civil registration at the Archives nationales d’outre-mer (ANOM) and death
judgments registered at the Fort-de-France court [S44]. These are two record targets.

1. Search the described memorial or Généalogie et Histoire des Caraïbes victim list where
   available. Preserve the exact entry and any cited act or judgment reference; an absent
   name in this partial list does not establish survival.
2. Follow a civil-registration reference into ANOM’s relevant commune and register.
   For a death-judgment reference, ask the archive which inventory and surviving records
   cover the Fort-de-France court and stated period. If the family lead has no locator,
   use its supported name, locality and dates to request those two searches separately;
   do not substitute the ordinary mainland mairie route for the named court target.
3. Compare the inspected civil entry and judgment with the independent family details.
   Keep their dates, stated persons and locators separate, recording which record
   actually identifies the victim and which link is unresolved. Return the index →
   civil-registration/judgment chain; a surname match alone does not identify a victim.

## 5. Read the nominative census lists household by household

### Check whether a name index covers the commune and year

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A census name search sends the subject's name and any birth or residence filters entered to MyHeritage or FamilySearch. A search in the Archives de Paris index sends the subject's name or historical address entered to the Archives de Paris. Answer the privacy gate in `SKILL.md` before submitting a query.

**Search a year-specific census index when it covers the place.** MyHeritage's *1872 France Census* and *1906 France Census* each list the départements covered. In *1901 France Census*, check the eight listed départements: Charente, Creuse, Dordogne, Eure-et-Loir, Indre, Marne, Orne and Vienne [S71 @2026-11-20], [S80 @2026-11-20], [S81 @2026-11-20], [S82 @2026-11-20]. Check for gaps at commune level before interpreting a miss.

**Search the corresponding MyHeritage census collection for 1911, 1921 or 1931.** Each indexes selected départements and has associated images [S72 @2026-11-20], [S83 @2026-11-20], [S84 @2026-11-20], [S85 @2026-11-20]. From a hit, open the image and read the whole household. Record its commune, street or hamlet, page or image locator, and the birth years, birthplaces and relationships the list actually gives. Keep household membership distinct from kinship inferred by the index.

**Try the département-specific census collection for its own years.** Use *France, Census of Corrèze, 1911* for Corrèze in 1911, *France, Hérault Censuses, 1836–1936* for Hérault, or *France, Côtes-d’Armor Censuses, 1872–1906* for Côtes-d’Armor [S71 @2026-11-20], [S86 @2026-11-20], [S87 @2026-11-20], [S88 @2026-11-20]. Check the exact enumeration and commune within a multi-year range. If coverage is unclear or the index gives no hit, browse the departmental list below.

**For 1896 in present-day Seine-Saint-Denis, search the dedicated MyHeritage collection.** Check the commune and read the household image for ages, residence and stated relationships [S96 @2026-11-22], [S97 @2026-11-22]. If needed, search the separate FamilySearch collection for 1896, which identifies the Archives départementales de la Seine-Saint-Denis as the source [S98 @2026-11-22]. Use the archive and list's own commune, cote and image locator when citing the entry.

**Search the city-specific Paris census index for 1926, 1931 or 1936.** Use the corresponding *France, Paris Census* on MyHeritage and check the arrondissement and quartier on the household image. In 1931 select the Paris collection explicitly [S99 @2026-11-22], [S100 @2026-11-22], [S101 @2026-11-22], [S102 @2026-11-22], [S103 @2026-11-22]. Read the whole household for residence, stated relationships and birth years and places.

**Try the Archives de Paris index by name or historical address.** For 1926, 1931 and 1936, use the street and house number when the name transcription misses. Open the register image to verify the household and record its cote and page. If the index gives no usable result, browse by arrondissement and quartier [S104 @2026-11-22].

### Browse the departmental lists

- **Expect a list every five years from 1836 to 1936, then 1946.** The 1871 census was taken in 1872 and none was taken in 1916 [S5].
- **Find the lists by commune and year.** Up to 1936 they are often in sub-series 6 M [S5], [S6]; in the Côtes-d'Armor the 1946 lists are in a W series [S5]. Inside a commune they run by street and household [S6].
- **Read the columns of the year you open.** The lists give names and occupations [S6]; the role in the household (head, wife, children) is given only from 1881 [S5]. Other columns change by year: birthplace and nationality are absent from 1856 to 1866, and from 1906 a birth date replaces the age [S5]. Do not expect a birthplace in every year.
- **Browse, do not name-search.** Most years have no name index. A few have one, such as the Côtes-d'Armor 1906 census indexed by a local genealogy centre [S5]. Without an index, read the commune household by household, and record a miss only after reading every page of that list.

**In Paris, expect nominative lists for 1926, 1931, 1936 and 1946 only.** The Archives de Paris say the five-yearly censuses produced nominative lists there only in those four years. The lists run by arrondissement, quartier and street, and the streets are not always in alphabetical order. For each building they group the members of a family and give each person's date and place of birth and occupation. The lists are online except those of 1946, which are seen only in the reading room [S59 @2026-11-13]. The same page names census records of 1856–1872 for the 5th and 10th arrondissements among the arrondissement mairies' records [S59 @2026-11-13].

## 6. Follow the military record created at each stage

Use the classe/bureau route for the matricule series it covers. For earlier recruitment,
retain each selection stage separately; for unit context, start from independently
verified service dates.

### Find a man in the registres matricules by classe and bureau

- **Compute the classe as birth year plus 20.** The registers run from the classe of 1867, so men born about 1847 onward [S9 @2026-11-13].
- **Route by recruitment bureau, not by birthplace.** Registers are kept by classe and by recruitment bureau, and a man is recorded where he lived at age 20 [S9 @2026-11-13]. Some cantons belonged to a bureau in another département, and their registers can be in either département's archives. For the classes 1867–1929, the Doubs finding aid places the registers of listed cantons of the Montbéliard and Baume-les-Dames arrondissements, enrolled at the Belfort bureau, in the Territoire-de-Belfort archives, but the 1902–1928 registers of Dole and six neighbouring Jura cantons, enrolled at the Besançon bureau, in the Jura archives [S10 @2026-11-13]. Read the finding aids of both the canton's and the bureau's départements. Search the département of his residence around age 20 first, then his birth département.
- **Open the alphabetical table for each classe and bureau** [S9 @2026-11-13], then the register entry. Check the classes either side if the birth year is uncertain.
- **Use Grand Mémorial as a finder for the classes of 1887–1921.** It searches the departmental registre-matricule indexes nationally and links each hit to the departmental archive's record [S11 @2026-11-13]. Coverage depends on each AD's indexing. Cite the departmental register and image, not Grand Mémorial.
- **Search Neogenea by name where no name index covers the soldier.** For a classe outside Grand Mémorial's 1887–1921, or a département whose AD site cannot be searched by name [S46 @2026-11-13], search [Neogenea](https://neogenea.fr) by surname. It indexes registres matricules that the ADs have put online without a name index [S47 @2026-11-13]. A vision model reads the names and volunteers check the readings [S46 @2026-11-13], [S47 @2026-11-13]; on 2026-11-13 its coverage page showed fewer than half of the images reread by hand [S61 @2026-11-13]. The classes covered differ by département, and the coverage page lists them for each one [S61 @2026-11-13]: check on that page that the soldier's département and classe are covered. Treat every hit as a pointer: open the register image on the AD site and confirm the classe, bureau and matricule there. A miss in Neogenea does not prove the man is absent, and neither does a failed name search in an AD interface that expects the classe first. Fall back to routing by classe and bureau.

- **Read a FamilySearch or MyHeritage copy of a departmental index by its own scope, not its title.** Both sites carry name indexes made from some ADs' registres matricules [S62 @2026-11-16], [S63 @2026-11-16], [S64 @2026-11-16]. Treat a hit as a pointer: carry its year, place and number to the AD's alphabetical table and register, and confirm the classe, bureau and matricule on the image. Do not read a miss as absence until you have checked the collection's own limits:
  - **Saône-et-Loire:** *France, Saône-et-Loire, Military Conscriptions, 1867–1940* was supplied by the Saône-et-Loire AD and, for legal reasons, holds only people born more than 120 years ago [S62 @2026-11-16], [S63 @2026-11-16]. An entry gives the soldier's name, birth year, date and place of enlistment and a registration number [S62 @2026-11-16]. Count the 120 years back from today's date: a man born after that date cannot be found there whatever the title's 1940, so go straight to the AD's table for his classe and bureau.
  - **Vienne:** both sites describe *France, Vienne, Military Draft Cards, 1867–1921* as covering men born 1867–1921 [S62 @2026-11-16], [S64 @2026-11-16]. Read those years as classes. FamilySearch's citation names the source as the Vienne *registres matricules du recrutement militaire*, 1867–1921 [S64 @2026-11-16], and a 2010 report gives the births of the conscripts in the Vienne registers of 1867–1908 as 1847–1888 [S65 @2026-11-16]. Search the index for men born about 1847–1901 (classe minus 20), and do not drop a man born before 1867. An entry gives the birth date and place, the parents, the year and place of draft registration and an entry number [S62 @2026-11-16]; for a man born after about 1901, go to the AD's tables for his classe and bureau.

- **Do not assume an Alsace-Moselle man of the annexation years has no French military record.** The First World War registres matricules of the Bas-Rhin, Haut-Rhin and Moselle were drawn up by the French administration after the three départements returned to France in 1918, to list the men who could still be called up; men killed in the war or already released from service obligations are therefore absent [S50 @2026-11-13]. In the Bas-Rhin they start with the class of 1893 [S50 @2026-11-13]. The Bas-Rhin's online alphabetical indexes start with class 1894; its registers themselves are not online [S49 @2026-11-13]. A 2017 report says the Haut-Rhin put classes 1893–1921 online, filed by recruitment bureau (Colmar or Mulhouse) [S48 @2026-11-13]. For German service the entry usually gives only the service dates or the bare words *service dans l'armée allemande* (service in the German army) [S48 @2026-11-13], [S50 @2026-11-13]. The French register cannot trace service in the German army, so take unit and service details from the German record [S50 @2026-11-13].
- **For an Alsace-Lorraine veteran who survived, also search the ONAC files at the Bas-Rhin archives.** The Office national des anciens combattants files in 718 D and 844 D are indexed and include about 70,000 First World War files. They hold veterans'-card and veterans'-pension applications made after the decree of 28 June 1927, for Bas-Rhin residents and for Alsace-Lorrainers settled outside the three départements. A file can contain the man's original German military papers (Militärpass, Soldbuch) and German service statements [S50 @2026-11-13].

Read the matricule’s successive-address section after identifying the recruit. Copy each address with the date attached to it, then use that dated commune or street to select census and civil-register searches, including another département when the address changes. Keep an address annotation separate from a regiment’s location; neither a name hit nor a unit transfer places the family at the same address. [S69], [S70]

Continue through the reserve and later annotations rather than ending at discharge from active service. A matricule can add later residence and family-status information, including a reported number of children. Date the observation by its annotation and preserve exactly what it states: a child count does not identify the children, establish their birth dates or mean they were born during active service. [S69], [S70]

### Check military indexes by recruitment jurisdiction

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A recruitment name search sends the recruit's name and any birth or enlistment filters entered to MyHeritage. Answer the privacy gate in `SKILL.md` before submitting a query.

**Search the military index for the recruitment place.** For enlistment or conscription in Nord, use MyHeritage's *France, Military Enlistees and Conscripts of Nord*. Carry the date and place of enlistment or conscription from a hit into the appropriate recruitment series [S71 @2026-11-20], [S89 @2026-11-20]. For conscription in the former Seine from 1887 to 1921, use *France, Military Conscripts of Seine*. Take the bureau and matricule from the hit to the register image and confirm the classe there [S71 @2026-11-20], [S90 @2026-11-20]. Use the historical recruitment jurisdiction when choosing the index. After a miss, continue with the classe and bureau or the earlier recruitment stages below.

**Search the Calvados or Rhône Military Registration Cards for the recruitment place.** MyHeritage lists both collections by département [S97 @2026-11-22]. Use 1867–1921 for Calvados and 1865–1932 for Rhône as leads to recruitment classes. Begin with birth year plus 20 and leave the birth filter open when the birth year is uncertain [S107 @2026-11-22], [S108 @2026-11-22], [S109 @2026-11-22]. Compare the birth date and place, residence and parents on a hit. Carry the registration place and date and any source number to the departmental finding aid for the bureau, classe and matricule. After a miss, check the departmental tables for the recruit's actual bureau and classe [S105 @2026-11-22], [S106 @2026-11-22], [S109 @2026-11-22].

**Read the full Seine matricule.** Copy the occupation from *État civil* and the physical description from *Signalement* [S91], [S92]. Read *Détail des services et mutations diverses* with *Corps d’affectation* and record the mobilization date, each regiment and its assignment date when given, and the date and wording of any discharge [S91], [S92]. Record transfer to the reserve and final discharge as separate events. Cite the register cote and the image that supplies each detail [S92].

### Find a death connected to a conflict

**Privacy gate:** <!-- privacy-gate: third-party-tool --> A military death index query sends the deceased candidate's name and any birth, death or relative filters entered to MyHeritage. Answer the privacy gate in `SKILL.md` before submitting a query.

**Search the free France, Military Death Index, 1914–1961 on MyHeritage** for a conflict-related death, particularly in the First World War. It uses MémorialGenWeb data and can also include civilians killed in France and members of foreign armed forces killed fighting there [S111 @2026-11-22], [S112 @2026-11-22]. Compare the conflict, unit, death place and burial place when given. Use the index as a lead to a military death record or civil death act [S110 @2026-11-22], [S111 @2026-11-22]. Keep a miss limited to the coverage of the index.

### Before classe 1867: follow the local recruitment stages

For a corroborated earlier class and locality, check the surviving recruitment series
before assuming the later matricule lookup applies. The 2025 presentation describes
municipal H and departmental R as finding leads [S38]; take each cote and covered year
from the actual local inventory.

1. Locate the municipal alphabetical recruitment list and preserve the commune, class
   year, person details and entry locator actually supplied. The presentation places
   this list in communal series H; verify its survival and custody for the commune.
2. Follow the candidate into the canton's *tableau de recensement*, described in
   departmental R. Compare the recorded identity details across the two entries;
   a same-name hit does not establish that they concern the same recruit.
3. Read that canton and class's lottery list. Copy the number, literal outcome and any
   recorded exemption, replacement or number exchange, keeping the named parties in
   their stated roles. A draw or a census entry alone does not establish service.
4. Seek the *liste définitive du contingent* in the relevant departmental inventory.
   Retain its recorded final status, dates and any destination unit or battalion; the
   source describes a destination as a possible field, not a universal one [S38].
5. Return the linked stages and unresolved links. A selection or final-contingent listing
   does not by itself establish physical departure or a complete service history.
   If the final record or destination is missing, leave it unresolved before choosing
   a unit to trace.

### A First World War matricule: select a bounded JMO interval

Start from an independently identified matricule and its dated unit transitions.
Preserve each unit designation, arrival, transfer and injury date with its source and
uncertainty. A blank departure field does not establish continuous presence.

1. Choose a small interval around a supported arrival or recorded injury, death or
   decoration, within the unit/date bounds actually documented. Distinguish assignment
   from confirmed presence and leave gaps unresolved. Do not select a convenient unit
   journal merely because its dates overlap the war.
2. The 2024 presentation carries matricule-derived regimental information to the
   histories and *journaux de marche et d'opérations* (JMO) on Mémoire des Hommes [S37].
   Verify the actual journal's unit and date coverage, then inspect the selected pages.
   Keep the journal date and page/image locator separate from the personal record.
3. Record what the journal states about the unit, and about an individual only where
   it actually identifies that person. Compare the unit context with the matricule's
   transitions and preserve conflicts. A unit action is not automatically the soldier's
   participation, and the journal may omit him entirely.
4. Return the bounded interval, pages inspected and resulting unit context, with any
   unavailable, uninspected or uncertain stretch explicit. Do not fill the soldier's
   personal chronology from the regiment's whole wartime narrative.

## 7. Choose an ancien-régime register or an earlier civic substitute

- **Expect one copy before 1667.** The Ordonnance de Saint-Germain-en-Laye of 1667 required parish registers to be kept in two copies, one sent to the court registry (*greffe*) [S18].
- **Expect patchy greffe copies from 1667 to 1736.** The royal declaration of 9 April 1736 restated the duty because it had been widely neglected, and required two registers, both authentic [S19]. In the Gard the greffe collection starts between 1667 and 1736 depending on the parish [S20].
- **When one copy is lost or damaged, look for the other in a different series.** The parish original usually sits in the communal fonds (GG, then E) or E-dépôt; the greffe copy forms its own E sub-series [S18]. In the Côtes-d'Armor the greffe copy of the parish registers is in 6 E (7 E holds the civil registers) [S18]; read each AD's finding aid for both copies.

### Before parish registers: a northern town’s civic admission book

For a known northern French or Picard town and a lineage gap before parish registers,
select its *registre de réception* or *livre de bourgeoisie*. The 2026 presentation
describes chronological civic admissions, possible filiation and published transcriptions
of these books [S45]. Civic status itself does not establish the proposed parent.

1. Use the town and bounded admission period to identify the relevant book and edition
   in the local inventory or catalogue. Keep the civic-admission record distinct from a
   parish register; the source also describes nonresident bourgeois, so residence alone
   does not determine whom the book can include.
2. Use a published transcription as a finder. If it has an index, check its covered
   years and follow the reference into the dated entry; otherwise search the relevant
   chronological stretch. Preserve the admission date and register/page locator, then
   seek the corresponding original entry. If only the edition is accessible, cite it
   explicitly and leave the original’s inspection status open.
3. Extract the literal parent wording and the named parties’ stated roles. Compare that
   statement with the existing lineage before adding a parent; distinguish an explicit
   filiation from a shared surname, a civic-status label or a later editor’s inference.
   Return the town/period → admission book → transcription/original entry chain and
   the relationship wording actually recovered.

## 8. Find property transfers and notarial minutes

### When the notary is known

- **Look for minutes over 75 years old in the AD.** Take the sub-series from that AD's finding aid; the Nièvre, for example, files them in 3 E [S22]. Younger minutes usually stay with the notary's office [S21].
- **Send only Paris intra-muros notaries to the Archives nationales.** Their minutes go to the Minutier central; notaries elsewhere, the Paris suburbs included, deposit with their AD [S21].
- **Search by notary, not by client.** Identify the notaries working in the place and period, then read each one's chronological répertoire (*répertoire*), kept alongside the minutes [S21]. Use a name index only where one exists for that notary.
- **Expect marriage contracts and inventaires après décès (post-mortem inventories)** among the minutes; the Archives nationales publish a series of Minutier central inventaires après décès [S23].

### When the notary is not known

If the répertoires of the place's notaries (see above) are lost for the period or do not lead to the act, use the registration records [S60]. From 1693 every notarial act had to be declared at a contrôle des actes office. In December 1790 the contrôle was replaced by the enregistrement, whose registers list in date order all the acts passed before the notaries of each office's area. The administration made tables of these registers by kind of act: sellers, buyers, marriage contracts, wills and others. [S60] In the Maine-et-Loire guide's example, a table entry gives the parties, the date of the act, the date of registration and the notary. The guide warns that some tables give only the registration date; then read the registration register at that date for the notary and the act date [S60]. The guide's AD keeps the ancien-régime records in series C and the later ones in sub-series 3 Q; take the cotes from your own AD's finding aid.

### From a cadastral case to a transfer deed

Keep the fiscal case, named person and parcel as separate references. The 2024 presentation
warns that a case can continue after a death and omit intermediate heirs [S39]. Use the
entry as a retrieval lead, not as proof of an unbroken ownership or complete heir list.

1. Copy the recorded name and dated parcel information. Select the historical mortgage
   bureau covering the commune and the period from its actual inventory. The
   Côtes-d'Armor guide describes a name-based search: a cadastral reference first supplies
   a person's name, rather than directly identifying a mortgage account [S40].
2. Follow the bureau's *registre indicateur* from surname to the alphabetical table's
   volume and folio; identify the person there and copy the repertoire volume and case.
   The mortgage case is a person's account, not the cadastral case [S40]. Preserve both
   locators and resolve namesakes before joining them.
3. In that account, distinguish transcriptions from credit inscriptions. Follow any
   continuation account and retain the transcription volume/article and date [S40].
   The entries are not identified by parcel: inspect candidate acts within the supported
   period and compare their property descriptions rather than choosing by name alone.
4. Convert the fiscal volume reference to an archival cote through that bureau's
   inventory, then obtain the complete transcription [S40]. Use any actual notary/date
   reference to seek the minute through the route above. Keep the two copies distinct.
5. Compare the inspected act's parties and stated succession roles with the fiscal entry
   and other evidence. Reuse [land-index recovery](land-index-book-series-recovery.md)
   for the full-instrument inspection and [tax observations](tax-roll-observation-workflow.md)
   for fiscal capacity. A missing heir in the matrix proves neither exclusion nor title.

Return the name-to-account-to-act chain and the parcel match actually established.
An unidentified bureau, missing register or unresolved identity remains a retrieval gap;
no index hit establishes which heirs held this property.

### A Paris address: choose its property record before the notary

Fix the historical street name, number, date and location within the old Paris core or
an annexed commune. Use [place-name resolution](historical-place-name-resolution.md)
and [historical maps](historical-map-record-recovery.md) for name, numbering and
boundary changes; a modern arrondissement alone does not select the historical record.

- **Old core:** use a *calepin des propriétés bâties* for the recorded owners, occupants
  and building description, and a *sommier foncier* for mutation references [S39], [S41].
  These sources overlap: the official guide lists sommier periods 1809–1859, 1859–1880
  and 1880–1945. Do not stop the sommier search at 1852 when calepins begin.
- **Search the address as indexed for that period.** The guide indexes calepins under
  both the historical arrondissement or commune and the present location [S41]. Keep
  each returned cote and date span; an address match is not yet a person match.
- **Carry the sommier's actual mutation date, nature and notary into the minute search.**
  Its property entry is the bridge to the notary [S39], [S41]; retain the referring
  entry and the separate notarial act, including any conflicting names or dates.
- **A commune before its 1860 annexation:** select its cadastral records instead of
  assuming the old-core route applies [S39]. Compare intermediate dated plans when
  urban change prevents a secure parcel/address match; leave uncertain links open.
- **Check access before ordering.** The official page opened 2026-11-05 warns that
  D1P4 before 1901 is inaccessible because of asbestos [S41]. A descriptive hit does
  not establish that a calepin can be inspected; record its actual access status.

## 9. Follow a 1939 Spanish refugee into the Pyrénées-Orientales camp files

**Privacy gate:** <!-- privacy-gate: request --> The OFPRA file question below sends a refugee's name and identity details, and a refugee who applied from 1945 may be living; answer the privacy gate in `SKILL.md` before you send the form.

- **Take early-1939 camp lists from the Archives nationales, not the department.** The Pyrénées-Orientales departmental archives hold no nominative data for the crossing of January–February 1939 and the months after; their nominative data run from September 1939 to November 1942 [S24]. For Argelès, Sûreté nationale series F/7/14731 at the Archives nationales holds nominative lists and individual notices from 2 February 1939 to 17 May 1940, including the first arrivals of 31 January to 2 February 1939 [S25], [S28]. F/7/14732 covers Barcarès and F/7/14733 Saint-Cyprien and other Pyrénées-Orientales sites [S28]. These lists are partial [S25]: a miss in them is not a negative.
- **Search the department's camp name database and its list of internee files,** both linked from its camp resources page [S24]. In the prefecture fonds, 109 W 330 holds nominative lists for the Argelès-sur-Mer camps, 1939–1940 [S25]. The Argelès camp memorial holds no internee lists itself [S25].
- **Check the Archives nationales police card files for a refugee with a French police file:** the Sûreté nationale central file, individual files to 1940 [S27], and the administrative police file, about 150,000 files opened from March 1941 to 1949, which records internment, transfer and release [S26]. These are individual police files, not camp lists.
- **Search OFPRA's online Spanish refugee card file (*fichier espagnol*, archives.ofpra.gouv.fr) for a refugee who sought protection from 1945.** It holds 185,646 cards, compiled from 1945, when the Office central des réfugiés espagnols was created [S52], [S53]. A 1939 arrival appears only if they applied from 1945 on. Create a personal account first: OFPRA staff validate it on working days, and the card images open only after that [S52]. Search a woman under both her married and her birth surname [S51]. A card records civil status, birthplace, place of residence and occupation [S53]: read the census list for the residence (step 5) and carry the birthplace to Spain. The card points to a paper case file, which you can consult only in OFPRA's reading room [S52], [S53].
- **Ask OFPRA's Mission histoire whether a case file stands behind the card.** Send the archives access form to `mission-histoire@ofpra.gouv.fr`. Its finding aids are closed to the public, so staff run the name search and answer only whether a file exists, normally within 1 to 2 months; they do not research its contents for you. If one exists, they offer a reading-room appointment [S51], [S53]. OFPRA is moving its archives: routine search requests received after 30 October 2026 must be resubmitted from 26 February 2027, and the reading room is closed from 30 November 2026 until its planned reopening on 26 February 2027 at 198 rue Carnot, Fontenay-sous-Bois [S55]. You may photograph documents open to consultation; name files open 50 years after their last document, and earlier ones need an exemption request [S54]. Then read the AD's own M or W inventory for a foreigner file and resident card, and the Archives nationales for a naturalization file [S51].
- **Carry the search back to Spain** from the birthplace or identity these files give.

## 10. Follow family-linkage clues into their separate records

### An adoption claim without its judgment

Search the person's marriage and death acts, including their margins, and the reported
adoptant's succession papers for an adoption-judgment date or reference. The 2022 adoption
presentation identifies these places as possible sources of the judgment date [S29].
Use the succession-table route in step 4 when it supplies a declaration to inspect;
do not assume the table itself contains the adoption reference.

- Copy the judgment date and any court, parties or locator actually written, beside the
  referring act's own date and image. Keep an unreadable or absent court unresolved.
- With those details, ask the relevant archive to identify the historically competent
  court, surviving judgment series and request conditions for that period. A date alone
  does not identify a court, and this route supplies no universal adoption-series code.
- Keep the judgment as a separate retrieval target. Do not apply the civil-register
  access calculation in step 2 automatically to it or to an earlier birth act replaced
  after adoption; confirm the applicable conditions with the custodian.
- Report the reference found and whether the judgment was requested, inspected,
  unavailable or still unidentified. Upbringing does not establish adoption. Use
  [evidence/proof judgment](evidence-proof-judgment.md) to keep any documented legal
  parentage distinct from biological descent.

### A Basque surname change across a marriage

When a French Basque surname changes across marriage, compare the earlier name with the spouse’s surname and the house name. The 2022 presentation describes a son-in-law taking over his in-laws’ farm and using his wife’s surname, which was the house name [S30]. Test that explanation against the particular couple’s records.

1. Keep the person's earlier surname, spouse's surname and house name as separate fields,
   each with its dated source and commune. Preserve any wording for entry into the house.
2. Retrieve the marriage entry. Use step 8 to locate the relevant notary and any surviving
   marriage contract, inheritance instrument or post-mortem inventory described for that
   place and period. Follow an actual reference to house or succession papers; if no
   reference or custody is established, leave that target unresolved.
3. Compare the spouses, stated parents, dates, house wording and succession roles across
   the inspected documents. Record which document connects the earlier name to the later
   household, and which links remain hypotheses. A same-named house can have successive,
   unrelated occupants; a house label alone does not identify a person or establish title.
4. Return the name-and-house sequence with its supporting locators and missing links.
   Do not turn surname frequency into origin evidence, or house-name continuity into an
   uninterrupted paternal line. A claimed heiress's status or property right still needs
   documentary and historical legal support.

### A Breton marriage mentioning a decree of justice

When a historical Breton marriage says a party is *décrété* or names a *décret de justice*,
copy that wording and any jurisdiction, seat and date before searching only notarial
minutes. The 2022 presentation describes a judicial marriage-consent route for a party
under 25 whose father had died, with a sénéchal rather than a notary recording it [S31].
Confirm that context for the actual party and period; the label alone does not establish it.

1. Use the jurisdiction named in the marriage to select that court's finding aid at the
   relevant AD. Look for the described consent proceedings in series B, verifying the
   particular court, date span and cote rather than applying another AD's subdivision.
   If the marriage supplies no jurisdiction, ask the archive to resolve it for the stated
   residence and period; do not choose a court from a modern commune name alone.
2. Request the surviving decree or consent proceeding and record the actual access and
   image availability. The presentation's 2022 statement about documents not being online
   is not a current digitization rule or a survival guarantee.
3. Inspect the proceeding for filiation and for each person's stated relationship and
   paternal or maternal side. The source describes such kin statements; do not fill them
   into an uninspected file or expect every proceeding to preserve the same roster.
4. Return the marriage-to-court locator chain and the statements actually recovered.
   Keep friends, relatives and consenting parties in their stated roles, and test identity
   and kinship under the evidence/proof workflow. A marriage act or a notarial-only search
   does not exhaust this separate judicial route.

## 11. Select the creator behind a medal or consular lead

### Sainte-Hélène: departmental lists and the separate application

Start from an independently identified applicant and the supported application commune.
The 2026 presentation describes requests passing from the mairie to the préfecture and
central administration, with departmental communal lists in M or sometimes R and
separately surviving individual packets assembled by mayors [S32].

1. Check that department's actual inventory for the named decoration, commune and period.
   Treat M/R as search leads, not fixed cotes. A report of central-file loss does not
   establish the loss of local lists or packets.
2. Retrieve the communal entry and ask separately whether its application packet survives.
   Preserve each locator and the documents actually present; a list is not the packet.
3. Compare the index's birth year or age with the application statements, original birth
   entry and any dated service evidence recovered. Preserve conflicting values and any
   calendar-conversion basis; do not silently correct an index or infer service from age.
4. Return the index, local entry and packet as linked records with their retrieval status.
   An incomplete index miss or unresolved date does not settle identity or service.

### Epidemic decorations: distinguish the form, date and awarding administration

Record the medal's actual inscription, any named recipient, date, class and whether it is
a table medal or a wearable decoration. The 2022 presentation distinguishes these forms
and describes different responsible administrations over time [S33].

- Use the form and period to identify the issuing administration before choosing its
  records. Check the AD's decoration descriptions in M, then the responsible ministry's
  holdings. The source also names R for military material; confirm the actual series and
  creator rather than copying a code or assuming one ministry covers every form.
- Search the locality's press around a supported award date, using Gallica or RetroNews
  where relevant issues are available. Carry an announcement's date, recipient and award
  wording into the administrative search; keep it distinct from an inspected award file.
- Return the variant, issuer-selection basis, inventories and bounded press result.
  Leave uncertain attribution, missing files and conflicting dates unresolved. Census
  sub-series 6 M in step 5 is not a decoration-file locator.

### A Légion d’honneur lead missing from Léonore

Keep the independent award clue, identified person and plausible award period even when
Léonore returns no dossier. The 2024 presentation names two published alternatives:
the five-volume *Fastes de la Légion d’honneur* (1845) for early promotions, and
*Bulletin des lois* nomination announcements from 1818 [S42].

1. Select the publication whose period covers the clue. Search its actual name index
   where available, preserving name variants and the volume/page reference. The
   presentation describes Gallica copies and Filae indexes; check which volumes and
   indexes you can actually consult rather than assuming complete online coverage.
2. Follow the index reference into the publication itself. Record the printed name,
   nomination date, award wording and original page, keeping the index entry separate.
   Compare the person with independent identity clues before joining the nomination
   to the dossier search.
3. Return either that dated nomination or the publications, volumes and index coverage
   checked. Both alternatives are incomplete [S42]: another miss does not disprove the
   award, and a nomination does not by itself establish receipt of the decoration.

### A French resident under an overseas consular post

**Search civil marriage and death registers at the supported overseas destination.** A miss in the French birth commune leaves the destination search open. For an event in California before July 1905, select the county of the event [S114 @2026-11-22]. In the reported Breton case, a birth-commune search found neither event, and the researcher traced the marriage to Monterey [S113 @2026-11-22]. Follow any French consular lead separately.

Fix the consulate or consular section and residence period first. The official guide
routes immatriculation through the post fonds' *chancellerie*, distinguishes civil and
notarial primata collections from duplicata, and warns that registration was voluntary
[S35]. Check those separate inventories, including earlier notarial registers left in
the post fonds; take custody and request conditions from the selected description.

The consular-fonds guide also identifies military material [S36]. Keep military files
separate from consular immatriculation despite the shared word *matricule*. The 2022
presentation motivates these parallel searches [S34]; its reading-room and date-limit
statements are not current access instructions.

Return the post, period, collection, cote, inspection status and actual family or image
content. An unregistered person is not thereby absent from the country, and a file
description does not establish a photograph, service history or family relationship.

## 12. Follow a named prison into its admission register

Start from a dated press report or military-record annotation that actually names a
prison. Keep its wording and identity clues beside the bounded detention period. The
2024 presentation uses these leads to select an institution before searching its
*registres d’écrou* (admission registers) [S43].

1. Open the relevant AD’s finding aid for that institution and period. The presentation
   gives series Y as a lead; take the actual cote and surviving date span from the
   selected inventory. Distinguish the penal categories and register types it describes,
   using the clue’s stated status rather than choosing a register by surname alone.
2. Locate that institution’s alphabetical table or general repertory. The presentation
   describes alphabetical tables in older registers and later repertories referring to
   several register types [S43]; use the actual arrangement without assuming a common
   transition date. Read the name entry for its admission number (*numéro d’écrou*)
   and any register, date or category reference.
3. Carry those references into the specified register and admission entry. If a separate
   nominative index supplies an archival cote, follow that cote back to the AD record;
   retain the index and original as distinct sources. Copy the admission number and
   page/image locator so another researcher can retrace the handoff.
4. Compare the entry’s recorded civil identity, occupation and dates with the independent
   clues. Preserve any judgment or sentence reference for separate retrieval; record
   only the fields actually present. Return the clue → institution/category → table or
   repertory → register-entry chain, with unresolved identity and retrieval links.

## Close with a routing packet

Return:

- **Jurisdiction row:** the commune under each spelling, its département on the event date and today, and the annexation status for an 1871–1918 north-eastern event.
- **Access row:** for each birth or marriage, the open date computed from closure and deaths, and whether the act was ordered from the mairie.
- **Series rows:** for each search, the AD, series and cote (or the INSEE file, Grand Mémorial or Archives nationales finding aid), the classe and bureau for a soldier, the notary for a notarial act, and the status: searched, found, not found, closed or not online.
- **Census rows:** each commune and year read, the pages read, and whether a name index existed.
- **Family-linkage rows:** the adoption-date reference and separate judgment target, the
  Basque name-and-house sequence, or the Breton marriage-to-consent locator chain, with
  the records inspected, unresolved custody/access and unproven links kept explicit.
- **Award/consular rows:** the decoration form and creator or consular post, separate
  index/list/packet or registration/civil/notarial/military targets, actual inventory
  references, inspected contents and unresolved date, custody or identity questions.
- **Military-stage/context rows:** linked municipal, canton, lottery and final-contingent
  entries with literal outcomes and any stated destination; or the matricule-derived
  unit/date bounds, selected JMO pages and unit observations kept separate from personal
  presence, departure or participation conclusions.
- **Property rows:** separate cadastral and mortgage cases, historical bureau, table and
  transcription locators, or the dated Paris address and selected property register;
  the deed/notary reference, actual access and inspection status, and unresolved parcel,
  person or succession links.
- **Prison row:** the dated institutional clue, selected penal category, table or
  repertory reference, admission number and original entry locator, with identity links
  supported by the inspected records.
- **Alternative death/parentage rows:** the Saint-Pierre index and separate civil or
  court targets, or the town’s civic-admission book and edition/original locator; retain
  the wording inspected and any unresolved victim or parentage link.
- **Gaps:** INSEE years 1970–1975, greffe copies before 1736, unindexed census years, and for early 1939 whether the Archives nationales camp lists were read.

The model assembles this packet. The researcher decides identity and kinship.
