---
id: "russian-military-repression-record-episodes"
title: "Recover separate military and Soviet-repression record episodes"
summary: "Read Russian WWI, Soviet WWII and repression records as separate dated episodes before merging them into one life."
kind: "records"
scope: {"platforms": [], "tasks": ["awards versus loss reports, repeated arrests or copied regional entries, GWAR and OBD Memorial queries, Russian-front WWI prisoners of war, WWII Soviet prisoners of war and occupation victims."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "RUSSIAN-MILITARY-REPRESSION-RECORD-EPISODES-01", "text": "an award order after a missing report does not, by itself, establish survival between those dates. Obtain an event-specific source before extending a life or death interval."}]
handoff: ["chechen-ingush-1944-deportation-records", "evidence-proof-judgment", "galicia-bukovina-habsburg-record-routing", "research-documentation"]
checked: "2026-10-18"
checked_basis: "opened 18 October 2026"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["request", "third-party-tool"], "contact": ["contact"]}
router: {"section": "Records by country and region", "group": "Russian Empire and Soviet Union", "order": 140}
---

# Recipe: Recover separate military and Soviet-repression record episodes

## Contents

- Goal
- Start from the event and source scope
- Preserve date roles and successive episodes
- Recover the next document before combining the biography
- Sources

## Goal

Move from WWI/WWII or Soviet-repression name hits to source-linked episodes without merging
different people, different arrests or different record types into one apparent final fate.
Use [evidence/proof judgment](evidence-proof-judgment.md) for the identity ruling; this recipe
organizes the records and retrieval gaps that the ruling needs.

## Start from the event and source scope

For each result, record the portal, original contributing collection, record ID, document type,
archive/file/page locator and whether its image was actually read. Two portals reproducing one
document are two access routes, not two independent observations.

OBD Memorial describes a bank centered on deaths, missing persons and other irreversible losses,
including primary burial locations. That remit does not make every hit a death certificate or
make the bank a complete service roster. Its own account identifies material still needing
recovery/digitization. Keep coverage conclusions at the level actually documented. [H1]

OBD Memorial's search is not deaths-only. Its advanced search has loss groups (Сведения о
потерях, including POW documents and striking-off orders), Book of Memory groups (Книги Памяти)
and personnel groups (Сведения о личном составе). The personnel groups hold conscription and
demobilisation lists, transit-point and reserve-regiment lists, unit name lists, the officer
service-card file and the sailors' card file, so they include men who came home. Choose the
groups for the question and record which were enabled. A miss shows neither non-service, nor
death, nor survival. [H23]

For a WWII servicemember who may have returned to Bashkortostan, use Russian State Library catalogue
record 01000853663 to choose the district or city volume of «Они вернулись с победой» (Kitap,
Ufa, from 2001). The series lists servicemembers who returned alive. After checking the
locality's volume, look in vol. 14 for additions to vols. 1–12 and in the supplemental
vol. 15. Vol. 12 also covers Bashkortostan MVD and FSB staff. [H173 @2026-12-06]

For Bashkortostan home-front labour, use Russian State Library catalogue record 01004498865
to choose the district or city volume of «Герои тыла» (Kitap, Ufa, from 2009). The series
lists recipients of the medal «За доблестный труд в Великой Отечественной войне 1941–1945 гг.».
Check vol. 17 for the republic's MVD and the 2010 supplementary lists for Ufa's Kirovsky,
Ordzhonikidzevsky and Sovetsky districts. [H174 @2026-12-06]

For a WWI lead, check the portal's present collection/search scopes, including any separate
document catalogue, before describing what a name search covered. An empty hero-name search cannot establish that an
individual never served; neither does it prove that a particular unindexed file exists. For
Austro-Hungarian army service for men from Galicia and Bukovina, see
[Route a Galician or Bukovinian record by date, confession and custodian](galicia-bukovina-habsburg-record-routing.md).

On GWAR (gwar.mil.ru, «Памяти героев Великой войны 1914–1918», In memory of the heroes of the
Great War 1914–1918), read a card's place as the residence or call-up place. As read in a 2025
archived capture of the form and in the site's own text seen in search-engine extracts on
2 November 2026 (the live site failed TLS), the person search puts its place fields (Губерния,
Уезд, Волость, Населённый пункт: province, district, rural district, settlement) under 'Место
жительства / место призыва на военную службу' (residence / place of call-up), and the form has no
separate birthplace group. Take a birthplace only from the underlying document, and use the
card's area only as a search area for the baptismal parish. [H16], [H17]

GWAR's sources are selected separately, among them name lists of losses, the award card file,
the prisoner-of-war card file, burial passports and service records (послужные списки). Record
which sources a search included. A miss in loss material says nothing about the POW card file,
burial passports or service records, and a tool or API that queries only some card types does
not cover the rest. A card count is not a people count: the site's own figures give about 6.8
million POW-file cards for about 3.5 million lower-rank records, so a result set is not a roster
of soldiers, residents or families. Do not name the archive behind the POW card file until a card
or the site states it. [H17], [H18]

Among GWAR's wound material, a genealogist found the notification of a wounded man's admission to a
lazaret or hospital (отчетно-осведомительная карточка) the most informative card: it gives religion
and nationality (народность), age or sometimes the birth year, residence, marital status, occupation
before the war and literacy. Cards on arrival, white for officers and blue for lower ranks, give the
illness or wound and the place of treatment, and name lists of the wounded give the place of call-up
or birth, religion and the place of the battle. [H144] Open every card type a search returns for the
man, not only the first. To find relatives, search the surname with the guberniya, uezd or volost of
residence or call-up and vary the combinations; a guide advises adding the patronymic and the volost
for a common surname, and warns that each added field can lose a record whose name or place was
written wrongly [H145]. Use a namesake from the same place as a parish or household-record search lead. Establish the relationship there [H144].

Beyond GWAR, search two name lists for lower ranks and award holders, which a 2023 Dzen guide lists
among its WWI sites. [H122 @2026-11-15] The СВРТ database (1914.svrt.ru) is built from the published
alphabetical lists of lower-rank losses held in the Russian State Library; on 2026-11-15 it held
1,337,430 records, searched by surname and by given name and patronymic, with guberniya, uezd and
settlement filters. [H119 @2026-11-15], [H120 @2026-11-15] For a St George Cross, numismat.ru
publishes S. B. Patrikeev's consolidated lists of the cross's holders for 1914–1922, more than
900,000 names, as PDF volumes by class and cross number; its own name search for WWI covers only
six regiments, so read the volumes for the class and number range. [H121 @2026-11-15]

For a WWI St George award, consult the archived pages of Rosarkhiv's «Георгиевские кавалеры
Великой войны 1914–1918». The 25 June 2024 capture of the About page describes an index of the
Order of St George, St George Cross and St George Weapon, compiled from sources including
РГВИА, РГИА and РГАВМФ. Follow the archival reference to the document it identifies, such as a
service record or award sheet. For an Order or Weapon award date, check the source for that
award, such as the 1914–1917 imperial orders. Use РГИА, ф. 496, оп. 3 for the alphabetical
lists that supply the Cross numbers. [H170]

On the holder card preserved in the 25 March 2023 capture, take the Cross number from
«Номер награды» and the file and folio reference from «Поисковые данные». Card 11831 gives
Cross no. 414 and РГИА. Ф.496. Оп.3. Д.902. Л.25. Keep the date range [1913-1917] as
written until a source establishes a more precise date. [H171]

Read the alphabetical list in the 16 April 2024 capture by award. An Order and a Weapon
entry can link to the same holder card. Different Cross grades can link to separate cards
under variant given names. Keep the awards separate and check the holder's identity across
cards before combining them. [H172]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> MyHeritage searches send the servicemember's name to MyHeritage,
along with any dates, places or father's name entered. Clear the privacy gate in `SKILL.md` before
submitting data about anyone who may be living.

Search MyHeritage's **Former Russian Empire, World War I Casualties** (20771) for military events
dated 1913–1921. Record the residence, event type, date and place, and any separately recorded
death date. The index also covers wounds, disappearances and awards. Check the event type before
using the military event date as a death date. [H154 @2026-11-22], [H155 @2026-11-22]

For a woman who may have nursed in WWI, read the Russian Red Cross Society's printed list of sisters
of mercy assigned to Red Cross, military, public and private hospitals (Petrograd, 1915; 924 pages),
compiled from the Main Directorate's records as of 1 August 1915 and open in the Russian State
Library's digital library. [H123 @2026-11-15] A nurse first assigned after 1 August 1915 cannot
be in it, so a miss says nothing about later service.

For a Red Army man killed or lost in the Civil War, read the «Именной список потерь на фронтах в
личном составе рабоче-крестьянской Красной армии за время гражданской войны» (Moscow, Main
Directorate of the Red Army, 1926, 635 pages), open as a page-by-page scan in the electronic library
of the State Public Historical Library (ГПИБ). [H147 @2026-11-15] A genealogist reads its entries
for the full name, the locality the man was a native of («какой местности уроженец», which can be
his residence or his birthplace), the date and reason he left the unit, and the locality's name as
of 1 January 1926; the date of leaving the unit is most often the date of death. [H146 @2026-11-15]
Record the locality as residence or birthplace, unresolved, and the date of leaving as written, not
as a proven death date.

OBD Memorial returns only records that meet the condition in every filled field, so changing one
name part at a time misses a card with two variant parts. Test chosen combinations instead, for
example Георгиевич, Егорович and Юрьевич as father's-name lanes; they are search lanes, not proof
that the forms name one man. Use the trailing `*` wildcard on uncertain endings (the help documents
it for single-line and full-text queries); е and ё are treated alike. Only one field must be
filled, so when the surname may be unrecognisable, search given name and patronymic with a year
or place and no surname, then filter locally. Flag hits on commonly confused names for an
identity check. Use the same tactics on GWAR or memory books only after reading their own search
help. [H24]

For a suspected Soviet WWII casualty, search OBD Memorial directly. If the user has already
searched MyHeritage for the serviceman, check the user's own MyHeritage Search Alert emails even
if the first search yielded nothing useful. [H151 @2026-11-20], [H152 @2026-11-20] Use any name
variant, birth year, unit or loss date in an alert to locate the underlying report in OBD Memorial
or the repository named in the result. Keep the alert as a lead until the report supports the
identification.

Search MyHeritage's **Soviet Union, World War II Jewish Casualties** (20285) for Jewish soldiers
of the former Soviet Union killed or missing at the front, chiefly in 1941–1945. Compare the birth
year and father's name across hits, and check any reported death year against the attached scan
when one is available. [H156 @2026-11-22], [H157 @2026-11-22]

Search MyHeritage's **Ukraine, World War II Casualties** (20302) for memorial entries for Ukrainian
soldiers killed or missing who fought in or alongside the Red Army, Soviet resistance or other
independent organizations. Compare the birth date and place, enlistment year and father's name.
Read the notes for service and burial details. For either MyHeritage WWII casualty collection,
check the individual outcome before recording a death. Keep a disappearance as missing and
seek a record that establishes any later death. [H156 @2026-11-22], [H157 @2026-11-22], [H158 @2026-11-22]

Search Pamyat Naroda (pamyat-naroda.ru) using Cyrillic name variants. In a dated FamilySearch demonstration, Иванов returned matches where the Latin spelling Ivanov returned none [H75 @2026-11-12]. Include the following record types:
it also holds conscription and demobilisation records from enlistment offices, navy and officer
card files, burial details and loss and POW documents [H76 @2026-11-12], and Vera Miller reports added card
indexes of partisan-movement participants, seamen's card files, burial lists and funeral notices
(2023) and injury records (2025). [H78 @2026-11-12], [H79 @2026-11-12] When name searches fail, search the place of birth
alone, as Miller does, and filter the results locally, as for OBD Memorial above. [H79 @2026-11-12] Enter the
raion or oblast rather than the village, because the search handles place names poorly [H77 @2026-11-12], and
expect the village to be spelled several ways and placed under more than one raion. [H79 @2026-11-12] New
documents are loaded periodically, so repeat a failed search after an update. [H77 @2026-11-12] Search women
and people who were teenagers during the war as well, as Miller advises. [H80 @2026-11-12]

For a Stalingrad lead, take the unit and event date from the Red Army missing-person or casualty
report. Use them to find orders and operational reports in the Presidential Library's **World War II
in Archival Documents** project. Compare the unit's dated location with the servicemember's record
before assigning the person to the battle. If the documents place only the unit there, leave the
individual's participation unresolved. [H159 @2026-11-22], [H160 @2026-11-22], [H161 @2026-11-22]

If the remembered birthplace yields no match, search by name and birth year alone. A serviceman remembered as born in Pereslavl-Zalessky gave Gorodishche in its district as his birthplace. The researcher found his birth in the village’s metrical books [H124]. Copy the place from the original record, then search for other natives of that village and raion. In a Tula-region search the starting place was Kobylinka, named in a woman’s 1944–1945 award papers [H125]. Use a shared village and surname as leads to parish or household records that can establish kinship.

Also search «Дорога памяти» (1418museum.ru), the database of the museum complex of that name: on
2026-11-15 its home page counted 36,031,044 participant cards, and its search returned cards with
name variants, birth date, rank, birthplace and call-up date and a field for the death date. The
site says that information sent by users is checked before publication and that new cards come
only through its «Сохранить участника ВОВ» form [H126 @2026-11-15]. Compare a memorial card’s death year with a captioned but undated funeral photograph. One family used the card to assign a year to the picture [H127 @2026-11-15]. Grade a death date or photograph there as family-supplied unless
the card names a document, and bound a photograph's date as in
[family-photograph attribution and dating](family-photograph-attribution-and-dating.md#turn-every-other-date-clue-into-a-bound).

For a partisan in Belarus, search the portal «Партизаны Беларуси» (partizany.by), a project of the
publishing house Belarus Segodnya and the National Archive of the Republic of Belarus. [H81 @2026-11-12] Its
cards come from the personnel documents of the Belarusian Staff of the Partisan Movement (National
Archive fond 1450), starting with award documents. Each card gives basic biographical data with
attached copies of the documents, and the search covers name, nationality, birth year, birthplace,
brigade, detachment, position and awards. No registration is needed. Cards existed for more than
185,000 partisans in January 2022 and the base is still being filled [H82 @2026-11-12], so a miss is not a
negative; Vera Miller described it in 2023. [H83 @2026-11-12]

For Navy, border-troop or internal-troop service, or for a partisan commander, identify the custodian
archive first. The Russian State Archive of the Navy (РГАВМФ) holds material from 1696 to 1940 and
says that Navy documents from January 1941 are kept in the Navy Archive, a branch of the Ministry of
Defence Central Archive, in Gatchina. [H113 @2026-11-13] The federal archives' reference centre names
the FSB's Central Border Archive for service in the border troops, the Russian State Military Archive
(РГВА) for service in institutions of the border and internal troops of the VChK–OGPU–NKVD–MVD (a
period it prints as 1918–2001), and the Central Archive of Rosgvardiya for internal troops stationed in
Russia from 1961. [H114 @2026-11-13] For a partisan commander, RGASPI f. 69 (Central Staff of the
Partisan Movement), op. 4 holds 5,607 personal files of the command personnel of partisan detachments
for 1942–1944. [H115 @2026-11-13]

For a soldier or civilian named in the wartime press, search «Страницы Победы» in Yandex's
«Поиск по архивам»: more than 200,000 pages of central, regional, front-line and partisan
newspapers of 1941–1945 from the National Electronic Library, the Russian State Library and other
libraries and archives. [H84 @2026-11-12], [H85 @2026-11-12] Search in Russian, across the whole collection and one paper
at a time. [H86 @2026-11-12] The text was recognised by neural networks [H84 @2026-11-12], so try the spelling variants of
the name and place, and treat a miss as no recognised hit, not as absence from the papers.

For a Red Army serviceman who may have died in German captivity, also search the Soviet
prisoner-of-war index of the Dokumentationsstelle Dresden (Stiftung Sächsische Gedenkstätten). Its
entries show surname, first name, father's name, dates of birth and death, place of birth,
nationality and an identification number, and the same online archive has a separate section for
Soviet citizens who died in Saxony. [H59 @2026-11-08] The foundation's 2009 announcement put the
POW records at about 700,000, from an international research project the Dokumentationsstelle has
run since 2000, and said the online entries give basic data only. [H60 @2026-11-08] Before counting
a Dresden entry and an OBD Memorial POW card as two sources, check each one's stated archival
origin: if both reproduce the same German registration card, that is one source reached twice.

Search MyHeritage's **Soviet Prisoners of World War II Held in Germany** (20309) for a Soviet
servicemember possibly captured by German forces, even if no death in captivity is known. Compare
the birth date and place and father's name. The collection credits the Saxon Memorial Foundation.
Check the underlying record before counting a MyHeritage match and a Dresden match as independent
evidence or assigning a camp. [H159 @2026-11-22], [H162 @2026-11-22]

**Privacy gate:** <!-- privacy-gate: request --> A Dresden or Bundesarchiv enquiry transmits
personal and family details; answer the privacy gate in `SKILL.md` before sending either form
or supporting documents, including details about third persons.

Choose the enquiry destination separately from the Dresden index hit. The Dokumentationsstelle's
enquiry page limits its certificates, since 1 January 2017, to Red Army prisoners and civilians
held in camps or buried in the area it describes as Wehrkreis IV/Saxony, and directs enquiries
outside Saxony to the Bundesarchiv [H134 @2026-11-16]. Do not infer a camp's historical jurisdiction
from today's boundary or assume an index entry establishes the centre's enquiry remit; clarify
a borderline location with the institution.

For a Soviet POW held in a camp or work detachment in the former German Reich, the Bundesarchiv
describes a database enquiry using two forms: its Soviet-POW database form, which may be completed
in Russian, and the signed German Benutzungsantrag. Send both by the email or postal route on
that page; it names Abteilung Deutsches Reich, while Dresden prints a different department
[H135 @2026-11-16], [H134 @2026-11-16]. Use the Bundesarchiv's own current contact instructions.
This POW form does not establish a route for civilian records. Preserve the reply and any
document reference, and apply the same origin check as for Dresden and OBD: another institution's
database reply is not automatically independent evidence.

For a Red Army prisoner who passed through a concentration camp, search the Arolsen Archives'
camp lists on Ancestry as well as in Arolsen's own online archive. Arolsen announced on 26 January
2026 that more than eight million names from concentration-camp lists had been fully indexed with
Ancestry and were free at ancestry.com/alwaysremember with no paid subscription, and that the data
would join its own online archive by 2027. [H128 @2026-11-15] Camp clerks often wrote names by ear,
so one man's documents can carry several spellings. [H129 @2026-11-15] Search every form, and put
Ancestry's wildcards where German clerks varied the spelling: a question mark stands for one
character and an asterisk for several [H130 @2026-11-15], but Ancestry's own help pages state
different limits, one allowing an asterisk only zero to five characters, so follow the conservative
rules in [Ancestry record search recovery, step 8](ancestry-record-search-recovery.md#8-use-wildcards-for-a-specific-spelling-uncertainty). In one Buchenwald file search, Wasil/Wasilij and seven surname spellings included the variants Bel-/Bjel- and -zk-/-ck-/-tz-. The camp card gave Belolipetskoye (Belolipki) where the Soviet record gave Tula, and the researcher located the parents in the Romanovo parish books [H131 @2026-11-15]. Open the camp-card image for the actual birthplace before choosing a parish.

For a Soviet prisoner who died in Finnish captivity, do not send the user to the National Archives
of Finland's former online database: the archive's Arkistojen Portti page says the database closed
in spring 2024 and that its data are openly available on Zenodo. [H61 @2026-11-08] The Zenodo
record 'Suomi, sotavangit ja ihmisluovutukset 1939-1955 -tietokanta' (one XLSX file, CC BY 4.0)
covers about 23,000 people who died in Finland during the Second World War: prisoners of war and
people who died in civilian camps. [H62 @2026-11-08] It lists deaths only, so a miss says nothing
about a prisoner who survived and was handed back.

For a civilian killed on German-occupied Soviet territory, or held there in a camp, ghetto or
other place of forced detention, search the records of the Extraordinary State Commission (ЧГК).
Its central fond is GARF f. R-7021, arranged by republic and oblast, and EHRI's description lists
victim name lists among its contents [H63 @2026-11-08]; Yad Vashem holds copies of its material
relating to Jews as collection M.33 [H64 @2026-11-08]. Also check regional archives' inventories
for oblast and district commission files. Do not expect a name list for every locality: an act can
give only totals. Treat a published document volume, such as the six Belarusian oblast volumes of
«Без срока давности» [H66 @2026-11-08], as a selection: record each document's archival cipher,
and do not read absence from the book as absence from the commission's lists. A list copied from a
ЧГК act, including a copy in another archive's collection, is that act reached again, not a second
source.

For a camp or detention place, start from Rosarkhiv's reference to where documents on Nazi camps,
ghettos and other places of forced detention are kept. Its camp lists for occupied Soviet territory,
by republic and region, give the kinds of surviving documents and the archive holding them; the
text, as reproduced on tkrfkod.ru, carries amendments of 1 January 1997, so confirm each holder's
present name and custody. [H65 @2026-11-08]

For a Ukrainian who was deported to forced labour or lived under German occupation, search
FamilySearch's «Ukraine, Soviet Population Filtration Records, 1943-1991». The filtration files on
returning Soviet citizens hold biographical details, family relations, oral testimonies, affidavits
and photographs, written in Ukrainian. On 12 November 2026 the collection had 271,153 records from
the Poltava, Kyiv, Khmelnytskyi and Kropyvnytskyi regional archives, with files from other archives
still to be added. [H87 @2026-11-12] For a person from another region, a miss there is a coverage
gap, not a negative [H88 @2026-11-12]. To ask that region's state archive for the filtration
file, use the request in step 2 of
[Recover the next document before combining the biography](#recover-the-next-document-before-combining-the-biography),
under that step's privacy gate.

For a Ukrainian who worked in Germany, also check TsDAVO f. 3206 (Reichskommissariat Ukraine, Rivne,
1941–1945). The annotation of its op. 6 (labour department) describes lists, certificates,
questionnaires and personal and court files of Russians and Ukrainians who worked in Germany, and an
alphabetical card index of them; that of op. 2 covers the forced mobilisation of the local population
for work in Germany. [H116 @2026-11-13], [H117 @2026-11-13], [H118 @2026-11-13] These are inventory
annotations, not file titles: find the file in the inventory before you cite it.

Record each repression list’s inclusion rule and the territory searched. The reported Magadan list covers a second conviction in the camps followed by execution there [H6-addition-1]. After a miss, check the republic where the case was tried. A discussion identifies a possible candidate under a different given name in the Stalin lists and a Ukrainian index [H3-addition-1]. Compare identifiers and case details before linking the entries. Search the regional rehabilitation volumes as well as the online list. Contributors reported differences between them and later file transfers [H13]. Use the volume’s archival reference to inquire about the file’s present holder.

For Soviet Ukraine, the trial republic's own database is the State Archival Service's «Український
мартиролог ХХ століття» (Ukrainian Martyrology of the 20th Century), on the Service's portal. It
covers victims of political repression of the 1920s–1950s. A card gives a photograph where one
exists, the name with a short note of occupation, life dates, rehabilitation details and the archive
that holds the investigation file; the sources are the central and oblast state archives and the
sectoral archives of the SBU and the interior ministry. [H89 @2026-11-12] It is a card index, not a set of
scanned files. To obtain the investigation file from the archive the card names, use the request in
step 2 of [Recover the next document before combining the biography](#recover-the-next-document-before-combining-the-biography),
under that step's privacy gate. It is filled archive by archive,
from almost 57,000 people at its launch in November 2020 [H89 @2026-11-12] to 111,731 after an April 2023
addition from the Zhytomyr, Poltava, Sumy and Cherkasy oblast archives [H90 @2026-11-12], so a miss is absence
from the cards loaded so far. Vera Miller pointed to it in 2023. [H91 @2026-11-12], [H92 @2026-11-12]

A family memory that a relative 'was imprisoned under Stalin' is a lead to a conviction, not
evidence of a political case. The sentence could rest on a decree outside the political articles,
such as that of 7 August 1932 on protecting state, collective-farm and cooperative property [H67],
that of 26 June 1940, which made leaving a job without permission punishable by two to four
months' imprisonment [H68], or that of 4 June 1947 on theft of state and public property [H69].
Law 1761-1 defines political repression as coercive measures the state applied for political
motives (art. 1) [H70], and Open List states its scope as people repressed for political motives
[H71]. A person convicted under such a decree may therefore be absent from political-repression
databases although the conviction happened.

To learn whether there was a conviction, use the information-centre request in step 2 of
[Recover the next document before combining the biography](#recover-the-next-document-before-combining-the-biography),
under that step's privacy gate: a non-political conviction record of a person who may be living needs the same care as
a repression file. According to Meduza's 2018 report of an interior-ministry reply, cards of people convicted of state
crimes in the Soviet period, rehabilitated people included, stay permanently in the paper card index, while other
cards are removed from it and kept in electronic form. [H72 @2026-11-08]

Memorial's database «Жертвы политического террора в СССР» (base.memo.ru; its last published
version dates from December 2017) and the Stalin execution lists (stalin.memo.ru) were offline on
7 November 2026: their domain names no longer resolved, and the newest web-archive captures date from
March 2026. Russia's Supreme Court ordered the International Memorial society liquidated on
28 December 2021 and, on 9 April 2026, declared the international public movement Memorial
extremist; Zona.media reported that Memorial's online archives were then taken offline. [H53],
[H54], [H55], [H56], [H57] Cite an earlier search with its site and date, or use a web-archive
capture and say so. Open List (ru.openlist.wiki) is a separate database built on Memorial's and
extended by its users, not a copy of it. [H2], [H58] A portal page that times out, fails its
certificate check or shows a robot check has not been searched: record an access failure, not a
negative result.

The Perm Memorial martyrology states its own inclusion rule. It lists only people repressed on
political grounds by judicial and extrajudicial bodies in Perm krai and since rehabilitated,
compiled from investigation files in ПермГАНИ (Perm State Archive of Recent History). It does not
cover prisoners of ITL (corrective labour camps) and filtration camps, exiles or special settlers;
the site calls collecting them a separate, larger task. So a special settler's absence there says
nothing. [H37]

раскулаченные.рф is a joint project of Sverdlovsk oblast archives, the oblast state archive (ГАСО)
among them, on people dekulakised in the Ural oblast in the 1920s–30s. Its cards give residence,
the basis document and the archive cipher down to the leaf, and, where known, the family members
with kinship and ages. A card can name other household members by their relationship to its head,
so record whose card it is and the target's role on it before attaching a hit. Memsearch aggregates Memorial and other
memory-project databases, regional ones included; record which source database each hit came
from. [H38], [H39], [H40]

**Dekulakisation lists sit in local government fonds.** Under the instruction on the confiscation of
property and the eviction and resettlement of kulaks, approved by the Presidium of the USSR Central
Executive Committee on 4 February 1930, raion executive committees drew up the lists of households to
be evicted from decisions of meetings of kolkhoz members and of batraks and poor peasants, and okrug
executive committees approved them. Special plenipotentiaries of the raion executive committees
confiscated the property with the participation of village soviets, among others, and the village
soviets kept it safe; the OGPU organised the delivery to remote regions of the USSR, and krai or
oblast executive committees the eviction to remote districts of their own krai. [H109], [H110] Look for
the lists, meeting minutes and property records in the fonds of village soviets and of raion and
okrug executive committees, for an eviction within the krai also in the krai or oblast executive
committee's fond, and look for the family's special-settlement file separately. Exile and special
settlement imposed by administrative order are grounds for rehabilitation in their own right
(Law 1761-1, art. 3, point «в») [H100], so a missing investigation file does not rule out repression.

**Labour army (трудармия).** Search the archives of the region where the person's column or camp
worked. The Chelyabinsk oblast archive (ОГАЧО) holds a card file of people mobilised into the
Bakalstroy–Chelyabmetallurgstroy corrective labour camp, with a database searchable by full name, and
says that documents on service in the labour army are also held by the Information Centre of the
Interior Ministry's Chelyabinsk oblast directorate. [H111 @2026-11-13]

Do not rule out the labour army because the person was Russian. Besides Soviet Germans and other
nationalities, ethnic Russians, Ukrainians and Belarusians were mobilised into labour battalions,
most of them young people who had lived under occupation and were considered unreliable, and freed
Soviet prisoners of war and Ostarbeiter of call-up age who were found fit for military service were
also sent to the labour army. [H142] A genealogist's post on wartime labour likewise names returned
prisoners and Ostarbeiter. [H141] The term «трудовая армия» does not appear in official wartime
documents, which speak of labour duty and labour reserves [H142], so search for the column, camp,
construction project or enterprise and the period, not for the word.

Last Address (Последний адрес, poslednyadres.ru) records give the residence, occupation and the
dates of arrest, execution and rehabilitation. Its search, by surname, given name, birth year,
city, street and house, covers only records of people sentenced to death, about 400,000 of more than
3,000,000 entries in its source databases, and many records have no residence. Its lists by name
and by address cover only the plaques actually installed. [H93 @2026-11-12] So a
miss there says nothing about a person who was imprisoned or exiled rather than shot. Vera Miller
recommends it for last addresses, jobs and education. [H94 @2026-11-12]

Бессмертный барак (bessmertnybarak.com) covers people repressed by the state from October 1917 to
1991, about 2.86 million names, and its «Книги памяти» section lists memory books for Russia,
Ukraine, Belarus, Kazakhstan, Poland, Finland, Latvia, Lithuania, Moldova, Crimea and the
Solovetsky Islands, with echelon lists and the Stalin execution lists. Users add photos, documents
and stories; the site says its materials come from various sources, often family memories, and
calls itself a test version. [H95 @2026-11-12], [H96 @2026-11-12] Vera Miller describes victim
pages that can give birthplace, residence, arrest date, charge and sentence, rehabilitation date
and the source of the information. [H97 @2026-11-12] Record the source each page names. A page
copied from a memory book or another database is that source reached again, and a page without a
named source is unattributed information to verify.

**Privacy gate:** <!-- privacy-gate: request --> A query through IPN's form sends details of a
repressed person and the asking family, who may be living; answer the privacy gate in `SKILL.md`
before sending it.

For a person from Poland's pre-war eastern territories (Kresy) deported or imprisoned under
Soviet rule, search IPN's Indeks Represjonowanych (indeksrepresjonowanych.pl). It covers people
who came under Soviet occupation after 17 September 1939 and were repressed in prisons, camps and
exile. About 316,000 records are public out of about 1.2 million in IPN's internal database
(counts as of 2 November 2026). IPN staff search the internal database when answering queries
sent through the site's 'Prześlij zapytanie' (send a query) form, so a miss in the public index
calls for a query, not a negative. The index is built from questionnaires from victims and their
families, Polish archives and institutions, and post-Soviet archival data obtained through
Memorial (Moscow); Ośrodek KARTA published 21 volumes from it in 1995–2013. Check each card's
provenance before treating it as an archival record. [H41]

**Privacy gate:** <!-- privacy-gate: third-party-tool --> An index query sends the subject's name
and any pseudonym or birth year entered to the Lithuanian Special Archives. An EAIS lookup sends
the subject's file locator to the Electronic Archives Information System. Clear the privacy gate in
`SKILL.md` before submitting data about anyone who may be living.

For a Soviet surveillance or prosecution lead in Lithuania, use the Lithuanian Special Archives'
**Electronic Surname Archive** (*Elektroninis pavardžių archyvas*). The archive holds Lithuanian
SSR security-police files on dissidents and political cases. [H165 @2026-11-23], [H166 @2026-11-23]
Use this general name index for Jewish subjects with the same kind of lead. Search by surname and
given name, try Lithuanian and Russian-derived spellings, and use a known pseudonym or birth year
to narrow results. Record the indexed name, birth year if shown, and the fond, inventory and file
numbers for each plausible hit. Check why the person was named in the underlying file. An index
miss leaves the archive's holdings untested. [H167 @2026-11-23], [H168 @2026-11-23]

Check the EAIS digital reading room for a scan of the cited file. [H167 @2026-11-23]

**Privacy gate:** <!-- privacy-gate: request --> A KGB file order sends the subject's file locator
to the Lithuanian Special Archives, and registration supplies the reader's identifying details
to the same archive. Clear the privacy gate in `SKILL.md` before submitting either form.

If a scan is unavailable, register as a reader and order the KGB file for the archive's KGB
documents reading room. Put the fond, inventory and file numbers and the requested consultation
date on the document order form. [H165 @2026-11-23], [H169 @2026-11-23]

For Western-Ukrainian deportation and repression in 1944–1953, search published documentary
series as well as databases. 'Літопис УПА. Нова серія' (Chronicle of the UPA, New Series)
publishes documents from ЦДАГОУ and ЦДАВОУ (the central state archives of public
organisations and of the supreme bodies of power), the SBU archive and West-Ukrainian oblast
archives [H33]. Its reported start in 1995 comes only from a search-engine extract of an unread
page and remains unconfirmed [H32]. A search-engine extract also reports a three-volume series,
'Депортації. Західні землі України
кінця 30-х – початку 50-х рр.' (Deportations: the western lands of Ukraine, late 1930s to early
1950s; ed. Yu. Slyvka, Lviv, 1996–2002; vol. 3 is memoirs). The PDF itself could not be fetched,
so these edition details remain unconfirmed [H34]. Read each volume's contents
before claiming it holds a family list. Cite series, volume and page, and copy only the target
family's entry, since the lists name other private families. Record a compiling body's label such
as 'пособник' (accomplice) as the regime's label, not as fact.

For the 1944 Chechen and Ingush deportation and special-settlement files, see
[Trace a Chechen or Ingush family through the 1944 deportation and special settlement](chechen-ingush-1944-deportation-records.md).

## Preserve date roles and successive episodes

Use the following extraction structure; the table is a research worksheet, not a promise that
every collection supplies every field:

| Document or entry | Extract separately | Do not substitute |
| --- | --- | --- |
| Award material | Action/service dates, recommendation, higher commanders' conclusions, award ordered, order or decree title and date, recipient descriptors, any posthumous wording | Order date for a dated observation of life; the recommended award for the award ordered |
| Loss or missing report | Event/status as written, last contact/event date, report date, unit, informant | “Missing” for a demonstrated death date |
| Military-registration (военкомат) entry | Office, kind of registration, call-up date and 'дата выбытия' (date of leaving the register) exactly as written | 'Выбытие' for a death date or an upper bound on life; a commissariat away from the family's residence for a proven move |
| Hospital or prisoner record | Admission/capture/registration event, place/unit/camp, identifier and recorded outcome | Arrival for discharge, recovery or death |
| Burial entry | Original burial, later reburial if stated, dates and supporting document | Original site for verified present grave location |
| Repression entry | Arrest, allegation/code, deciding body, decision, punishment, later rehabilitation | Allegation for factual guilt; sentence for demonstrated execution |

The date cautions are inferences about what a document actually asserts. In particular, an
award order after a missing report does not, by itself, establish survival between those dates.
Obtain an event-specific source before extending a life or death interval.

Before assigning a WWI wound to an engagement, put the recorded wound date and the campaign
chronology on the same calendar, then compare the unit and locality. Near Baranowicze,
Russian movements peaked on 12–14 July 1916 during preparations for another offensive, and the
German counterattack at Skrobowa began on 14 July. A wound date in that interval alone cannot
distinguish preparations from fighting.
Leave the engagement unresolved until a dated unit record places the unit at the relevant action.
[H163], [H164]

Before you read a WWII loss document's dates, open its first page and tell a front-line loss report
from a post-war household-survey sheet. The district military commissariats compiled the sheets
after the war, as name lists of servicemen whose families had lost contact with them. Instead of a
date, place and circumstances of death they give what reached the family: the month of the last
letter, when contact broke off, when a death notice came, and sometimes the last letter's field-post
number, which can identify the last unit; more often only an approximate period while the man was
still in touch [H132]. A loss report gives the last letter as 4 November 1941 and the missing date as January 1942 [H133]. Enter the letter as last known contact. Seek a separate record for when and where the loss occurred.

If a family assumes a missing WWII relative died when their hometown was destroyed, keep that
place of death unconfirmed. When Soviet military service is plausible, look for a field-hospital
episode even when the family has no hospital lead. Follow any admission to a documented outcome.
[H149]

In OBD Memorial's advanced search, include the hospital and medical-battalion documents and leave
the presumed place of death out of the query. If a hospital record gives a death locality, check
the named burial lists for that locality. Record the death and burial places as distinct fields.
[H150 @2026-11-18]

**Privacy gate:** <!-- privacy-gate: request --> A hospital or wound request asks for
military-medical records about a serviceman who may still be living; answer the privacy gate in
`SKILL.md` first.

For a WWII hospital or wound question, send the archive request to the TsAMO branch for
military-medical documents (филиал ЦАМО РФ военно-медицинских документов, Lazaretny per. 2,
St Petersburg). The Military Medical Museum has not answered archive requests since 2012 and
redirects them to that branch. [H48]

For a WWI prisoner taken on the Russian front, check the ICRC Geneva archive's coverage before
using a database miss. The ICRC's FAQ says that its documents come mainly from the Western Front,
Romania and Serbia, that lists from the Russian front were not sent to Geneva but collected by the
Danish Red Cross in Copenhagen, and that the archive has little information about Russian prisoners.
[H19 @2026-11-12] So a Geneva miss is not a negative. The database can be searched only by name,
and its cards are filed by country and by military or civilian status in 29 separate catalogues.
[H19 @2026-11-12], [H20 @2026-11-12] The Copenhagen material is now at Rigsarkivet (Dansk Røde
Kors, Krigsfangeafdelingen). Only samples survive: two selected boxes of the card index of Russian
prisoners in Germany (c. 1915–1918) and one random sample bundle of lists (1917–1918), listed for
ordering, with no online images found. [H21 @2026-11-12], [H22 @2026-11-12] A miss there is not a
negative either.

A missing award sheet is not by itself a gap. The portal project's own description, quoted in an
[award-archive discussion](https://forum.j-roots.info/viewtopic.php?f=36&t=4542), says that from
the 10 November 1942 decree, commanders of armies, corps, divisions, brigades and regiments could
also issue award orders. No award sheet was foreseen for these unit orders; the deed is described
in the recipient's row of the award list. Read that row and record the order's issuing level. The
same description says some awards have only a short name entry with no deed text, so a row without
a description does not prove that a sheet was lost. This is the project's account, not a check of
any particular order.

Read every side of a WWII award sheet (наградной лист) image and find the conclusions of the
higher commanders and the military council member wherever the form puts them. Those conclusions
could approve, lower or at times raise the recommended award, so a change from the recommendation
is recorded there, not in the proposal. [H25], [H26] On Pamyat Naroda, open every document in the man's
record group, not only the first hit.

Read the party-membership field (партийность) of an award sheet. The standard form has it beside the
year of birth and nationality, with entries such as «член ВКП(б) с 1940 г.», «кандидат ВКП(б)», «чл.
ВЛКСМ» or «беспартийный» («б/п»), though some sheets lack it [H140]. Use the exact affiliation and any admission date to search party records even when family papers contain no membership card [H139]. See [Soviet personal-file recovery](soviet-personal-file-recovery.md#3-route-each-institution-to-its-series-and-present-custodian).

**Privacy gate:** <!-- privacy-gate: request --> A TsAMO request for a document known only by its
locator asks for a serviceman's records and names the family asking; answer the privacy gate in
`SKILL.md` first.

When a record card or unit list gives only «место хранения», copy its archive, fond, opis and delo for a request or later image check. Researchers describe this for political workers’ and officers’ cards and a unit list held at TsAMO [H137], [H136]. Keep dates tied to documents. One unit list gave «выбыл из части» on 19 October 1942, while other records gave August [H136]. A removal from the unit’s strength does not date a death.

A May 2026 article says that far from all surviving documents are on Pamyat Naroda, that officers'
service record cards, though long digitised, are still not open online, and that TsAMO takes
requests through a form on its website and charges for the result. [H138 @2026-11-16] With the
user's go-ahead, request the document from TsAMO by its locator.

From 4 June 1944 to 14 September 1957, the Order of the Red Star, the Order of the Red Banner and
the Order of Lenin were also awarded for long service: the Red Star at 15 years, the Red Banner at
20 and again at 30, Lenin at 25. The Medal 'For Battle Merit' was awarded at 10 years. The Navy
followed from 25 September 1944. Awards were timed to 1 May and 7 November, and in practice Army
and Navy awards stopped in 1956. [H27], [H28], [H29] A decree or order titled 'за выслугу лет'
(for long service) marks these awards. [H28] Before writing a combat narrative for such an award
to a career serviceman, find the title and date of the awarding decree or order.

Identify who supplied the next-of-kin entry and when, if the loss report says. One report named a father who had died before the call-up. A contributor also describes evacuation addresses in that column [H12]. Record the literal entry and check civil records for the relative’s life dates and prewar records for residence.

If a WWII loss report names a deceased mother, take her recorded name and any locality in the
relatives column as leads to her own burial. [H151], [H153] Mark her role in reporting or receiving
notice as unknown unless the report specifies it. Search cemetery registers or grave inscriptions
for her in that locality, then under any later documented surname or residence. Verify the grave
against her life dates or family details and record it separately from the serviceman's burial.

A casualty compilation can list the wounded beside the dead, and a database built from it
can enter the out-of-action date in a field labelled as death. Record the compilation's own
event class and date separately from the database label before treating the date as a death.
The [Russo-Japanese War casualty-book discussion](https://forum.j-roots.info/viewtopic.php?f=181&t=2248)
motivates this check; it does not establish any particular person's fate.

Keep repeated arrests as separate episodes even if the identity is established. OpenList's own
description explains that people can occur in several regional Books of Memory, can have been
persecuted more than once, and can acquire OCR or field-placement errors during compilation.
Thus different dates can describe successive events, duplicates or a collision of identities;
the date difference alone does not select among them. [H2]

Keep a death certificate issued to relatives separate from the sentence, custody and execution records. Record its issue date, issuer, stated cause and date of death, and any later correction. Accounts cited for executions in 1937–38 [H3] and Moscow in 1950–53 [H4] report certificates with false particulars. Establish the individual’s fate from the case and corroborating records. An unsuccessful inquiry about relatives does not date a death. A reported release after a case was terminated shows why the termination alone does not settle the person’s fate [H3].

A KGB note to the CPSU Central Committee of 25 December 1962 (No. 3265-с) documents the
false-certificate practice described above for one group. Under KGB instruction No. 108сс of 1955,
issued with the agreement of the USSR Prosecutor's Office, relatives of people shot by decision of
non-judicial bodies (the OGPU Collegium, troikas, the Commission of the NKVD and the USSR Prosecutor)
were told that the person had been sentenced to ten years in a corrective labour camp and had died
there. Where needed, the death was registered at ZAGS with a date within ten years of the arrest and an
invented cause. For people shot by court sentence, the note says that the Military Collegium of the
USSR Supreme Court and military tribunals registered the death with the execution date and no cause.
It proposes to tell the relatives of the non-judicial cases the real circumstances orally and to
register those deaths in the same way, but it does not show that the proposal was adopted. [H98],
[H99] So for a non-judicial death sentence, do not take the date or cause on a post-1955 certificate as
established; compare them with the sentence and any execution record.

Record each review of a case as its own dated episode, with the deciding body and exact wording.
A Khrushchev-era review may annul a sentence for lack of evidence or of a crime without using the
word 'rehabilitated'. A 1990s decision may then rehabilitate formally; in other files the
Khrushchev-era review stood alone, with no later formal rehabilitation. Do not date exoneration by
the only document that uses the word, and do not call a review a rehabilitation unless its wording
sets the sentence aside. The [repression-records discussion](https://forum.j-roots.info/viewtopic.php?f=64&t=561)
reports both patterns from files posters read. It gives no rule for deciding which pattern applies
to a particular case.

## Recover the next document before combining the biography

Early in a WWII search, check family-contributed memorial pages: Бессмертный полк (Immortal
Regiment, moypolk.ru) story pages, where families upload photos, and the Moscow electronic memory
book «Бессмертный полк. Москва» (polk.mos.ru), which holds relatives' scanned photos and wartime
letters on pages that registered relatives can edit. [H30], [H31] Such scans can be missing from
state databases. Search moypolk.ru with its own search, not a web search engine
([research documentation](research-documentation.md#research-log)). Grade the page text and each posted scan
separately with [evidence/proof judgment](evidence-proof-judgment.md), then seek the original.
Use only the documents and text on these pages: never compare faces or identify anyone in their photos. The
pages can name living relatives; keep their details out of shared output.

**Privacy gate:** <!-- privacy-gate: contact --> A message to the keeper of another serviceman's
memorial page reaches a living person and says which soldier and family you research; answer the
privacy gate in `SKILL.md` first.

Search memorial pages for identified members of the same unit (однополчане). A fellow soldier’s descendants may hold photographs or documents naming others who served with him [H143], [H148].
Contact a page's keeper only when the user asks, and only through the portal's own contact route, as
in [repository photograph collection search](repository-photograph-collection-search.md).

1. Copy the compilation's original source citation and archival locator. For a name collision,
   compare locality, occupation, relatives, unit/camp, case number and event dates. Keep missing
   descriptors unknown. A birth-year tolerance may widen retrieval; it is not an identity rule.
2. **Privacy gate:** <!-- privacy-gate: request --> The custody and exile requests below ask for
   files on a repressed person and family members who may be living; answer the privacy gate in
   `SKILL.md` before sending them.
   For a repression lead, separate the investigation/decision record from custody, transfer,
   settlement and rehabilitation records. Preserve the exact legal code, jurisdiction and date;
   do not guess a missing subarticle or transfer another republic's numbering automatically.
   A sentence handed down between 26 May 1947 and the entry into force of the decree of
   12 January 1950 (effective on publication) cannot have been a death sentence. The Presidium
   decree of 26 May 1947 abolished capital punishment in peacetime, replacing it with 25 years in
   corrective labour camps, and commuted death sentences not yet carried out; the 1950 decree, as
   an exception to it, allowed the death penalty again for traitors, spies and
   saboteur-diversionists. [H35], [H36] So do not infer execution in that window, and check the
   exact decision date, not the offence date. When a mass eviction is framed as a reprisal for a
   village event, tie the family to the operation, not to the event, unless the document links
   them.
   Treat each file class as its own retrieval target. Posters in a [repression-records discussion](https://forum.j-roots.info/viewtopic.php?f=64&t=561)
   report that the investigation file stays where the case was heard. It holds interrogations,
   the decision and rehabilitation papers, not confinement details. A prisoner's personal file
   stayed where the sentence was served, and a transfer could start a second file. For custody,
   ask the interior-ministry information centre of the region of last confinement for a
   registration card, which may carry a file number or a destruction note. For exile, ask the
   place of exile. A [regulation extract](https://forum.j-roots.info/viewtopic.php?f=64&t=564)
   adds exile/special-settlement files and filtration-check files after capture. It also says
   only the requested person's portion of a group case is supplied. The survival and retention
   claims are unverified, and a destruction note is not a negative search of other series. A
   standard certificate gives only core fields, so request family composition explicitly.
   Record whether you received a certificate, selected copied pages or the file read in person
   ([archive-access guide](https://forum.j-roots.info/viewtopic.php?f=64&t=5700)); cite a
   certificate as the certificate, not the inspected file, and treat an omitted fact such as
   relatives as unchecked rather than absent.
   In Russia, the file of a rehabilitated person is open to relatives who show identity and
   kinship and either the person's written consent or proof of death. Other people need the
   written consent of the rehabilitated person or, after death, of the heirs until 75 years after
   the documents were created (joint order of the Ministry of Culture, MVD and FSB No. 375/584/352
   of 25 July 2006; Law 1761-1, art. 11; Federal Law 125-FZ, art. 25 part 3). [H49], [H50], [H51]
   Reports since 2025 say some state archives refuse researchers access to rehabilitated victims'
   files without proof of kinship, citing Rosarkhiv order No. 38 of 2025. [H52] The 2006 order does
   not govern files of people refused rehabilitation or whose cases were not reviewed; for a file
   with a negative rehabilitation finding, the archive gives a certificate of the review result.
   [H49] Any user can get a rehabilitated person's basic biographical data and the review result
   without consent: that is the short certificate. So ask for the file itself, state the kinship
   and attach its proof, and ask for the time and cause of death and the burial place, which the
   archive must give for a rehabilitated person if it holds them. [H49], [H50]
3. Identify the present custodian from a current official finding aid or archive response for
   the particular file/series. A broad Imperial/Soviet/WWII year division is only a starting
   clue; branch, record creator and later transfers can matter. For example, in Ukraine the SBU
   sectoral state archive (ГДА СБУ) and the Sectoral State Archive of the Ukrainian Institute of
   National Memory (ГДА УІНП) are separate custodians. The final provisions of Law No. 316-VIII
   of 9 April 2015, read in the reproduction on kodeksy.com.ua because the official
   zakon.rada.gov.ua page could not be opened, mandated transfer of the repressive organs'
   1917–1991 records to ГДА УІНП within two years [H42]. This was a reading of the reproduction,
   not a check against the official text. The transfer has not been shown complete: ГДА УІНП's
   2025 report lists no SBU accession, and ГДА
   СБУ still cited its own fonds in 2026. Confirm the holder of the specific file and do not assume
   either. [H43], [H44] Apart from the Russian access rule in step 2, this recipe
   supplies no fixed archive boundary, access entitlement or response-time promise.
4. Record what was delivered: pages/images inspected, stated omissions and any unavailable,
   withheld or redacted material. An inaccessible image is not a negative name search. Do not
   recover deliberately withheld content through alternate image leakage.
5. **Privacy gate:** <!-- privacy-gate: request --> A follow-up archive inquiry asks again about
   a person who may be living; answer the privacy gate in `SKILL.md` before sending it.
   When an archive says “no information,” preserve the repository, series or search scope it
   actually checked. Ask about a documented transfer or another specific creator when relevant;
   do not translate a local reply into proof of universal loss or launch an endless archive sweep.

**Privacy gate:** <!-- privacy-gate: request --> A rehabilitation application or certificate request
names the repressed person and can name family members who may be living; answer the privacy gate in
`SKILL.md` before sending it.

**Rehabilitation certificates.** For people repressed by administrative order (exile, banishment,
special settlement or forced labour under restricted freedom, including in "NKVD labour columns";
Law 1761-1, art. 3, point «в») [H100], apply to the internal-affairs bodies; for the other categories,
apply to the prosecutor's office. The repressed person, any other person or a public organisation may
apply where the body that decided the repression was located or where the applicant lives, and the
review may take up to three months (art. 6). [H101] Internal-affairs bodies issue a rehabilitation
certificate or a refusal, which can be appealed in court (art. 7); prosecutors review court and
non-judicial decisions and issue certificates or, where they find no grounds for rehabilitation, send
the case with their conclusion to court (art. 8). [H102], [H103] Rehabilitation documents issued in a
former Soviet republic or by a former USSR body are valid in Russia (art. 11). [H104]

The federal archives' reference centre recommends the Interior Ministry's Main Information and
Analytical Centre (ГИАЦ МВД) for certificates on repression, sentences served and rehabilitation, and
the State Archive of the Russian Federation for residents of Moscow and Moscow oblast repressed in the
1920s–1950s. [H105 @2026-11-13]

**Family members have their own status.** Children who were with repressed parents, or with those
who replaced the parents, in imprisonment, exile, banishment or special settlement, and children left
as minors without the care of both parents or one of them because of unfounded repression, are
themselves recognised as repressed and rehabilitated (art. 1.1). The children, spouse and parents of
a person who was shot or died in custody and was rehabilitated posthumously are recognised as victims
(пострадавшие) (art. 2.1). [H106], [H107] So a child, spouse or parent can hold a certificate of their
own, apart from the repressed person's file; compare the places and dates each gives.

**Copies and withheld pages.** Step 2 above says who may read a rehabilitated person's file. Under
the 2006 order, archives copy documents from terminated criminal and administrative files and from
filtration files free of charge at the request of the rehabilitated, of people who had a filtration
file, and of their relatives and heirs (p. 15). Pages with third persons' personal data can be
withheld, sealed in envelopes, or copied with those data removed (pp. 9, 14). A relative of a person
who had a filtration file needs a notarised power of attorney from that person or the heirs (p. 6).
[H108 @2026-11-13] The rehabilitated person and the heirs may also receive the manuscripts, photographs and other
personal documents kept in the file (Law 1761-1, art. 11). [H104 @2026-11-13]

A target can also appear in someone else's case. A sentence 'as ЧСИР' (member of a
traitor-to-the-motherland's family) points to a relative's own entry and case number. That
relative was not always a husband, and a shared surname does not identify them. A person with no
file of his own may appear as a witness, or be mentioned, in the investigation files of
relatives, in-laws or colleagues. Record the interrogation date and his self-reported statements
from that file. Keep each person's arrest, deciding body, sentence and rehabilitation as separate
episodes. The [camp-relatives discussion](https://forum.j-roots.info/viewtopic.php?f=64&t=7064),
a [witness-interrogation example](https://rodgersforum.borda.ru/?1-29-0-00001498-000-0-0-1668855363=)
and a [relative's-case suggestion](https://rodgersforum.borda.ru/?1-29-0-00000128-000-0-0-1768448567=)
motivate this. Absence from repression lists does not show that a person was never repressed or
died naturally. None of these sources establishes a later fate, or a relative's identity without
documented descriptors.

Check records created by the children for dated statements about a parent. A son’s wartime next-of-kin entry can give a family address after a reported 1933 family exile. Seek the exile order before reconstructing any move [H15]. A daughter’s personnel-file autobiography at a district education office gave her father’s occupation and a death year of 1938, without mentioning his arrest [H3-addition-4]. Record the daughter as the informant and seek the arrest, decision and death records separately. Neither entry dates the family’s departure from exile.

When a report wrapper explicitly describes attached family correspondence, continue to the
actual letter and envelope within the available unit. Keep their separate locators, writer,
soldier and addressee roles, date and literal return/delivery address. Use that dated address
for a specific locality-list search; a later list's different date, address and member roles
remain a separate episode. The [attached-letter example](https://forum.j-roots.info/viewtopic.php?f=197&t=1199)
motivates this handoff. Unnamed children in a letter do not establish a named parent's edge,
and a reported attachment remains uninspected until its actual pages are examined.

Read an obtained investigation file for its embedded documents, not only the accusation. The
arrestee questionnaire or interrogation record may name the spouse, children, siblings and
parents. Copied identity papers may cite issuing offices and children's birth-certificate
numbers. A later prosecution's file may hold a petition from an earlier case. Give each item its
own page locator, date and author, and keep earlier-case papers in their first episode. Treat
family answers as the arrestee's own statements: they are leads to civil-registry (ZAGS) or
village-soviet records, not proof of kinship. If two documents list different children, keep both
versions. The [questionnaire](https://forum.j-roots.info/viewtopic.php?f=64&t=561),
[interrogation-record](https://forum.j-roots.info/viewtopic.php?f=64&t=558),
[copied-passport](https://rodgersforum.borda.ru/?1-16-0-00001211-000-0-0-1779216842=) and
[repeat-prosecution](https://rodgersforum.borda.ru/?1-14-0-00000057-000-0-0-1768992933=) reports
each describe particular files. They do not show that every file holds such material, or that an
earlier case file is lost.

For a supported conscription-office/date lead, check confirmed surviving series for the
conscription-registration entry and its dispatch/command identifier, and separately the
register of incoming front notifications. Carry actual entry and notification locators into
the next retrieval step. Compare available departure, receiving/training and later-unit
records before treating a former unit's missing report as final fate. Dispatch or a hospital
destination does not demonstrate arrival or death. The [soldiers' records discussion](https://forum.j-roots.info/viewtopic.php?f=36&t=1813)
motivates these complementary series checks without establishing survival or current custody.

If a source names the target's commander or another documented officer associate, retain
the event date and exact name/role. Seek that officer's service record for the relevant date,
then use a supported unit reference to choose documents that might name the target. Do not
carry a unit known in a later year back to an earlier event. The same discussion motivates
this associate-to-unit lead; shared service, the target's presence and fate need their own records.

Before looking for a Red Army unit's war diary, orders or loss reports, establish what the unit was
subordinated to on that date from a dated order of battle, not from a unit web page or a memoir. The
General Staff reference «Боевой состав Советской Армии» gives the composition of fronts and armies
as of 22 June 1941 and the first of each later month, down to divisions, brigades and separate
(non-divisional) units, but not a division's own regiments, as its Part I preface states. [H73]
The General Staff's numbered lists (Перечни) set the periods that
formations and units spent in the field army (Действующая армия); Перечень № 5, for rifle and
similar divisions, is an annex to a 1956 General Staff directive. [H74] Take a regiment's division
from the unit's own documents, and treat online compilations of these references as finding aids:
cite the printed edition and confirm the link in the unit's documents.

Read a wartime letter's address by its form and date. Order No. 0105 of the Deputy People's Commissar
of Defence of 6 February 1943 gave every unit and formation a field-post number as its official name
for correspondence with civilians and its permanent address, replacing the earlier addresses made of a
field-post-station number and a conditional unit number. The change took effect on 1 April 1943, mail
addressed in the old way was still accepted until 15 May 1943, and permanently stationed rear
institutions in the military districts got no field-post number. [H112] Identify the system from the
written address and the letter's date, match the number with a reference for that system and period,
and confirm the unit from its own documents.

**Stop condition:** finish the bounded source/episode inventory, state the remaining identity or
fate question, and name the document that could distinguish the alternatives. A further inquiry
needs an identifiable input/custodian and a result that can change the decision. Sending a request
or seeking rehabilitation is a separate action requiring the user's scope and current rules.

## Sources

[Primary-source checks and withheld claims](../sources/russian-military-repression-record-episodes.md).
