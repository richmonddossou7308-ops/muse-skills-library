---
id: "russian-empire-emigrant-origin-recovery"
title: "Recovering a Russian Empire emigrant's origin locality"
summary: "Trace a Russian Empire emigrant from U.S. arrival records, including Canadian transit, back to an exact home locality, mainly 1880–1924."
kind: "records"
scope: {"platforms": [], "tasks": ["conflicting arrival years, changing names, missing manifest pages, two contact fields, separate family arrivals, residence/birthplace ambiguity or an unresolved origin town."]}
privacy: "living-person"
gates: ["privacy-transfer"]
guardrails: [{"id": "RUSSIAN-EMPIRE-EMIGRANT-ORIGIN-RECOVERY-01", "text": "Preserve the wording and field role until the movement and locality evidence resolve them."}]
handoff: ["ai-for-documentary-records", "beider-given-name-variants", "bessarabia-moldova-record-routing", "evidence-proof-judgment", "jewishgen-search-family-reconstruction", "newspapers-com-search-recovery", "research-documentation", "russian-empire-jewish-identity-attribution", "russian-volost-town-administration-records", "source-citation", "usa-immigration-search-recovery"]
checked: "2026-11-02"
checked_basis: "opened 2026-11-02"
capabilities: {"browse": ["record catalogues and original images"], "local_script": [], "extensions": [], "data_transfer": ["publish", "request"], "contact": []}
router: {"section": "Records by country and region", "group": "Russian Empire and Soviet Union", "order": 138}
---

# Recipe: Recovering a Russian Empire emigrant's origin locality

## Contents

- Goal
- The failure to prevent
- Before starting
- Five workflows
- Delegation boundary

## Goal

Build a destination-to-origin research packet for a person who left the Russian Empire or its
successor territories, principally in 1880–1924. The five workflows below cover **United States
arrivals, including Canadian transit**. They work across confessions; the Jewish locality tools
are a branch, not a requirement for every emigrant. For another destination, retain the packet
structure and replace the arrival and citizenship repositories with that country's record system.

The output is a movement chronology, a complete arrival-record extraction, a contact worklist,
a competing-locality table and an archive handoff. An unreadable town name or a missing manifest
remains an explicit unresolved item; it does not prevent recording the other evidence.

## The failure to prevent

An index hit under a familiar name is not yet the right immigrant. A town in a manifest can be a
birthplace, last residence, relative's address or destination. Copying any one of those into a
birthplace field sends the next search to the wrong records. Preserve the wording and field role
until the movement and locality evidence resolve them. [S1–S4, H1]

Use [research-documentation.md](research-documentation.md) for the research log and report,
[source-citation.md](source-citation.md) for citations and
[evidence-proof-judgment.md](../../genealogy-research-recipes/recipes/evidence-proof-judgment.md)
for deciding identity and resolving conflicts. The tables below extend those artifacts with
migration-specific information; they do not replace their interpretation rules.

## Before starting

Choose one emigrant and one question: for example, which locality should be searched for this
person's birth or marriage record? Give people and records local handles such as `P1` and `R1`.
Keep full images, addresses and correspondence in the private working packet; shared examples
use synthetic data. Record unknown confession as unknown rather than assuming it from nationality.

Retain the standard research-log columns in this order:

```text
Date | Repository | URL / Call # / Microfilm # | Research question / what searched for | Locality | Source citation | Results / Comments / Analysis | Document number
```

Log each search, its exact parameters and the collection's relevant place/date coverage. Use
`NIL` for a completed search with no hits. Label inaccessible images, interrupted queries and
unsearched collections separately; they are not completed negative searches.

## Five workflows

### 1. Bound the movement before searching for a ship

Start in the documented destination household. Extract dated appearances from censuses, vital
records, directories, naturalization papers and children's records. Separate an event date from
the later record's reporting date. A child born abroad is a lead to family movement, not proof that
every household member traveled together. [S4]

A destination census or similar later record that reports “Germany” or “England” for a Russian
Empire family may reflect the port the informant named, such as Hamburg or Liverpool, rather than
birthplace or nationality. Record the country as written, with its informant and record role. Test
it against the arrival record's embarkation and last-residence fields before sending any search to
that country. [James Tanner's talk](https://www.youtube.com/watch?v=wUyse0sA2cU) motivates this
check as a general warning about nineteenth-century enumeration. It gives no rule for a particular
census and does not make every such entry a port.

A German-speaking household recorded as born in “Germany” may instead come from the Russian Empire's
German colonies, for example in Bessarabia. Compare the birthplace across every census year and the
manifest's origin field before searching German emigration sources. A later census or manifest
origin that reads “Russia” is a reason to add a colony candidate; a reported miss in German
emigration lists is not. The *Werra* manifest from Bremen listed a couple from Russia with a child, Conrad, aged 1½. A published forum search connected them to a Bessarabian colony marriage by names, ages and child [S15]. Record the proposed link; the port of departure does not locate an earlier German home.

**Privacy gate:** <!-- privacy-gate: request --> A request for a resettler's EWZ file sends their
identity and the user's signed application, and a person resettled as a child in 1939–1945 may be
living; answer the privacy gate in `SKILL.md` before you send it.

If the family moved in the 1939–1945 resettlement of ethnic Germans from the USSR, interwar
Poland and Volhynia, Bessarabia or the Baltic states, check the naturalisation and resettlement
files of the Einwandererzentralstelle (EWZ). [H9, H12] The originals are at the Bundesarchiv as
R 69 (Einwandererzentralstelle Litzmannstadt). [H10] NARA holds a copy as Microfilm Publication
A3342 in Record Group 242; its films are not digitised, and searches go through NARA College
Park. [H11] FamilySearch holds only part of the series on film. [H12] Consult these copies before
writing to Germany. A Bundesarchiv request needs a signed application (Benutzungsantrag), which
the user signs and sends by post or as a scan by email. [H9]

For an emigrant who settled in Mandatory Palestine, look for a British Mandate naturalization
(citizenship) application. A 2023 MyHeritage Wiki article reports that the Israel State Archives
holds more than 60,000 of them, has scanned them all onto its website and fully indexed many, that
the collection is incomplete, and that many forms were also filled in Hebrew [H16 @2026-11-08]; a
2017 Times of Israel report dates the applications 1937–1947 [H17 @2026-11-08]. The Israel State
Archives' online catalogue refused an automated fetch with HTTP 403 [H18† @2026-11-08]: open it in
the user's browser, and search Hebrew-script as well as Latin-script name forms before reading a
miss as a negative.

Make one chronology row per reported or documented movement. Preserve every reported immigration
year with its source, then identify the interval supported by the dated appearances. Keep conflicting
arrival dates visible. A later return, a child's separate arrival and an onward crossing are separate
events, not corrections to one universal immigration date. [S1, S5]

A destination marriage can exist as several separately filed records: an application, a licence, a
certificate or return, a county or state copy, and a religious record. Each was made for a
different purpose and can carry different fields. Retrieve every component the jurisdiction created
before concluding that the marriage gives no origin. In the
[village-finding interview](https://www.youtube.com/watch?v=RKqz2lXQU7w), the interviewee describes
a New York City licence application that asked for the couple's and parents' birthplaces. The
interviewee puts it at about 1908–1937 without certainty, so confirm the jurisdiction's actual
series and coverage before relying on those years.

For a U.S. citizenship clue, find the issuing court and retrieve the declaration and petition, plus
attached arrival evidence when present. The stages can be in different courts. Before September 27,
1906, municipal, county, state and federal courts could naturalize; a NARA miss does not exhaust
local court holdings. Later records also require checking the actual court and repository. [H2]
Do not expect every emigrant, wife or child to have a separate naturalization packet.

When a declaration of intention bears the emigrant's signature in Yiddish or another non-Latin
script, record it as a separate, self-written name observation. Have it read independently, log
every proposed reading and any illegible portion, and add the readings to the name-variant searches
for origin-side records. Readers of a Yiddish declaration signature proposed David Goldenberg, although the ending was hard to read and the family used Goldberg in America [S12], [S23]. Search both forms and keep the uncertain letters with the transcription.

**Artifact — movement chronology:**

```text
event_id | person_handle | event_type | event_date_as_recorded | reporting_date | origin_as_written | destination_as_written | record_id | identity_link_basis | uncertainties
```

**Checkpoint:** the ship search has a sourced date interval and plausible route, or a specific
unknown to resolve. Distinguish `departed`, `arrived`, `admitted`, `returned` and `intended
destination`; the last does not establish settlement.

### 2. Recover an arrival record when the name search fails

Use a collection for the plausible arrival port and period. Check its description and gaps before
adding more name filters. U.S. passenger records are arranged by arrival port; New York is one
route, not the default for every Russian Empire emigrant. [H1]

Run a short, logged ladder:

1. Search the documented name variants with the chronology's date interval. Leave an uncertain
   birthplace or nationality filter off the initial searches.
2. Search a spouse, child or documented fellow traveler using their own recorded variants. A search for a second passenger, under the spelling Lewender for Lavender, found the passenger list on FamilySearch. Reading the manifest then provided the children’s names [S3].
   Use [beider-given-name-variants.md](../../genealogy-research-recipes/recipes/beider-given-name-variants.md)
   for supported Jewish given-name variants; keep generated guesses separate.
3. If the database supports it, search the known U.S. contact's name or address. Otherwise inspect
   that contact's appearances in candidate manifests manually. The contact can locate the traveler
   without being a passenger on that voyage. [S7]
4. Try another index of the same collection and compare the images. A new provider's hit does not
   make a second independent record. If a ship/date is known, browse its arrival list and relevant
   passenger sections rather than repeating the same failed name query. Researchers report that browsing
   by hand found manifests the name search had missed, family members listed pages apart on one
   manifest, and detained passengers on separate sheets. [S2, S4]
5. If the arrival record or a family account names Hamburg as the port of departure, or the
   arrival record names an English, French, Belgian or Dutch port, search the Hamburg emigrant
   lists. They cover 1850–1934 with a gap for 1915–1919. [H14, H15] From 1854 to 1910 they keep
   separate lists for direct passengers and for indirect passengers, who were registered on one
   ship in Hamburg and transferred to another before reaching their destination, mostly in
   such a port. From 1870 to 1892 one third or more of the
   passengers went the indirect way; later about 4% did. [H15] Most lists give the last place of
   residence, which can name the town that a manifest gives only as "Russia". [H15] Ancestry says
   its index covers 1850–1914 and 1920–1934 and is complete for those years. [H15] Still try spelling
   variants and browse the images before treating a miss as absence. For other ports and
   for pairing a departure list with its arrival, use
   [U.S. immigration search recovery, workflow 5](usa-immigration-search-recovery.md#5-recover-an-arrival-through-the-departure-list).

For a Canadian route, distinguish **arrival in Canada** from **admission to the United States**.
Follow a U.S. border index/card's ship, port, date and record references to the linked manifest;
“St. Albans” can describe the record system rather than the traveler's crossing town. U.S.-bound
passenger lists made at Canadian seaports omit passengers who declared a Canadian destination. [H3]
Consult Library and Archives Canada's matching port/year records as well. When a 1919–1924
arrival involved Canadian immigration or a stay beyond direct U.S. transit, include LAC's Form 30A
branch; absence from its ordinary passenger-name index does not exhaust that record type.
Passengers in transit directly to the United States were not required to complete Form 30A:
prioritize U.S. Canadian-seaport/border records and do not treat a missing form by itself as a
record gap. [H3, H4, H7]

For an emigrant who settled in Canada, also search LAC's *Immigrants from the Russian Empire,
1898–1922*. It indexes by name the Passport and Identity Papers files of the Russian consulates
in Montréal, Vancouver and Halifax (Likacheff-Ragosine-Mathers collection), with filters for
birth year and religion. Only that series is digitised, so a miss there does not cover the
collection's other files, which LAC holds on microfilm. [H8] On Doukhobor ship lists (arrivals
1898–99, 1902–06, 1909–14 and 1925–32), a patronymic or family nickname was sometimes recorded
instead of the official surname, so add patronymic-as-surname and nickname search lanes.
[S18]

Also search LAC's *Ukrainian Immigrants, 1891–1930*, which gives 14,793 names of Ukrainians who
arrived in Canada. It draws on passenger lists for Canadian and American ports held at LAC and on
Vladimir Julian Kaye's notes and settler dictionaries; its index includes surname variants and some
alternate names, and its entries are in the language of the original documents. [H20 @2026-11-12]

In LAC's Collection Search, `*` at the start or end of a word finds variants and `?` replaces one
unknown letter. [H19 @2026-11-12] Vera Miller, writing on Ukrainian and Russian immigrants to
Canada, also combines `*` and `?` within first or last names, and for a rare given name searches
that name with the surname's first letter and `*`. [S20 @2026-11-12]

Add an anglicized given-name lane, as Miller advises: Ukrainian immigrants
used English forms such as Basil for Vasyl (Wasyl "Basil" Kushnir, in Canada) and Walter for
Volodymyr (Volodymyr or Walter Galan, in Philadelphia). [S20, H21, H22] Log each anglicized form as
a candidate until a record ties it to the person.

**Artifact:** research-log rows and a candidate list:

```text
candidate_id | person_handle | collection | query_or_browse_scope | ship | arrival_port | arrival_date | record_locator | corroborating_details | conflicts | next_check | status
```

Use `unresolved`, `linked-to-target` or `excluded-with-reason` as statuses. Preserve a usable
locator and rationale for each decision. **Checkpoint:** a candidate is linked through the
household/chronology evidence, or the next unresolved search branch is named. A name-only hit
stays unresolved.

### 3. Extract the complete arrival record, including its outcome

Save the full image, ship header and any continuation page required by the form. On a two-page
manifest, pair the correct halves by heading, passenger line number and surrounding names; the
next displayed image is not sufficient evidence that the halves belong together. Look for linked
detention or special-inquiry lists and preserve the passenger reference. Forms and passenger
classes differ, so transcribe the headings actually present. [S1, S2, H5]

Keep both the index spelling and your reading of the image. Preserve uncertain letters and line
references. Read the birthplace, last residence, citizenship/nationality, relative left behind and
destination contact as distinct fields. A port of embarkation is another field; it does not identify
the birth town. [S1, S2, H1]

Transcribe annotations before interpreting them. Consult Marian L. Smith's annotation guide for
the marking's position and form, including cross-references, detention and special inquiry. A
crossed-out line or inspection entry alone does not establish admission, deportation or a name
change. If the outcome record is missing, record `outcome unresolved`. [H5]

**Artifact — arrival extraction:**

```text
record_id | person_handle | collection_and_locator | ship_and_voyage_date | page_and_line | name_in_index | name_read_from_image | age_as_written | birthplace_as_written | last_residence_as_written | nationality_as_written | origin_contact_and_relationship | origin_contact_address | destination_contact_and_relationship | destination_contact_address | prior_visits_as_written | annotations_and_cross_references | outcome_evidence | image_files | unreadable_or_absent_fields
```

Write `field not on form`, `blank` and `unreadable` distinctly. **Checkpoint:** each extracted
field points to the correct image/page/line; every continuation or linked-list gap has a recorded
follow-up. Do not overwrite a missing birthplace with the last residence.

### 4. Follow the two contact leads and the traveling group

Make separate worklist rows for the relative or friend left behind and the person being joined.
Record the relationship exactly as written. Search the destination contact's household, address
and citizenship records for origin clues. Search later-arriving relatives and fellow travelers for
clearer locality wording, using the chronology to test whether they belong to the same family
network. [S1, S3, S4]

When records turn up several people with the destination contact's name, give each namesake a
separate row: birth, arrival and naturalization data, plus the dated addresses from censuses and
citizenship papers. Before linking any of them to the traveler, compare each dated address with the
manifest’s contact address. In one search, neither the 1925 nor the 1930 census address matched it exactly, and one namesake’s naturalization address was only nearby [S16]. Keep the candidates separate until the same person can be followed to the address at the date of arrival.

Only after the target's own, family and contact records give no usable origin, and when the surname
is genuinely rare, build a separate surname survey as a lead list. Record each passenger-list or
other origin-bearing entry for the surname with its stated place, place role, date and locator.
Clusters become candidates for the competing-locality table. The
[Genealogy Gems planning episode](https://www.youtube.com/watch?v=3y1JkCoCpyU) and its
[repeat](https://www.youtube.com/watch?v=VWxN39TRlMk) motivate the survey. Neither measures how
rare a surname is or establishes kinship; a shared surname only guides the next search and never
substitutes for the record that distinguishes the possibilities.

**Privacy gate:** <!-- privacy-gate: request --> When a relative may be living, a request for the
record that settles their birthplace or parentage sends their identity; answer the privacy gate in
`SKILL.md` before you send it.

When the direct traveler has only “Russia” in the birthplace field, a sibling's full arrival or
naturalization record can supply a locality lead. Preserve the documented sibling relationship
and the sibling's own place role: their birthplace is not automatically the target's birthplace.
For destination/return newspaper searches, use the specific retrieval loops in
[newspapers-com-search-recovery.md](../../genealogy-research-recipes/recipes/newspapers-com-search-recovery.md).
For an obscured relative's birthplace or parentage, request the record that distinguishes the
possibilities rather than collecting unrelated people with the surname.

If a relative may have prepaid the passage, look for passage-ticket records such as immigrant-bank
ledgers (e.g. Blitzstein), and open the original entry rather than stopping at an index. Extract
the date, passenger, the passenger's origin address, route and line, then add the purchaser's name
and address as its own contact row. A purchaser recorded under a different surname can be a lead
linking pre-migration and American names; test it by comparing addresses with other records. In a Blitzstein ledger case the passenger and payer had different surnames. The presenter could not establish their relationship from the entry or identify every column with confidence [S13], [S24]. Transcribe the two roles separately and verify the repository from the catalogue.

**Privacy gate:** <!-- privacy-gate: publish --> A forum question publicly exposes the family
surname and case details, which can identify the user and living relatives; answer the privacy
gate in `SKILL.md` before posting.

If money was sent between the emigrant and relatives back home, search the surname in the documents
of Russian consulates in the USA, for example by asking in the J-Roots forum's index topic for them. One researcher followed a hit to FamilySearch film and found papers on an undelivered remittance and refund [S14]. Record the named persons, addresses and disposition as written. Establish the film’s coverage before treating a miss as evidence.

If the emigrant or a relative lived in an émigré community abroad before arriving, for example in
Harbin or Shanghai, search two more lead sources. The Hoover Institution's Russia Abroad Digital
Collection has full-text (OCR) search of Russian-language newspapers published outside the Soviet
Union between 1917 and 1992; in November 2025 it held 584 titles from 96 cities in 35 countries,
free with no registration. [H23 @2026-11-12] Search in Russian and in the language of the place;
Vera Miller reports results in Russian for queries typed in English. [S21 @2026-11-12] China
Families, directed by Robert Bickers at the University of Bristol, searches about 60,000 names of
people who lived, worked or died in China between the 1850s and 1940s, drawn from government
department lists, legal and diplomatic records, cemetery lists and other sources; the site says it
is still under development. [H24 @2026-11-12], [H25 @2026-11-12] It searches by name only, so try
given names when the surname spelling is uncertain. [S22 @2026-11-12] Treat a hit in either source
as a lead to the page or list entry, and a miss as no result for that source only.

For an emigrant registered in Manchuria, the State Archive of Khabarovsk Krai holds f. Р-830, the
Main Bureau for the Affairs of Russian Emigrants in the Manchurian Empire (БРЭМ), 56,850 units,
1932–1947; its personal files of emigrants registered with the bureau, 56,260 of them, came from the
regional security directorate in 1992–1993. [H26 @2026-11-13] Separately, the collection of the Russian
Foreign Historical Archive in Prague (РЗИА, 1923–1945) entered GARF's predecessor in January 1946;
search GARF for it. [H27 @2026-11-13]

**Artifact — contact worklist:**

```text
lead_id | source_record_and_line | person_handle_or_unidentified_name | role_on_record | relationship_as_written | place_and_address_as_written | related_record_ids | locality_clue_and_its_role | conflicts | next_record | status
```

**Checkpoint:** each promising town clue has its person, source, geographic role and next check.
Keep an unidentified contact unidentified. Shared ship, address, cemetery society or hometown
guides a search; none supplies a parent-child link by itself.

### 5. Resolve the locality and hand off to the holding archive

List plausible towns for the raw place string. Separate candidates by coordinates, dated
jurisdiction and nearby places. “Russia” or “Poland” can be the jurisdiction reported at the event
or reporting date; resolve the locality before selecting a modern country's archive. For Jewish
localities, the JewishGen Communities Database supplies historical names/jurisdictions, including
Yiddish variants. Its omission of a village does not show that no Jews lived there; use its Gazetteer
and relevant historical gazetteers/maps for additional candidates. [S6, H6] For a Bessarabian
origin, take the state and district of the event date from
[Route a Bessarabian or Moldovan record by date, district and bank of the Dniester](bessarabia-moldova-record-routing.md).

When a place string on a passenger list cannot be identified, compare its doubtful letters with the
same letter groups in other words on the page. Then test
whether the string is a German transcription of a Slavic name (for example, Sch for Ш) and enter
each resulting candidate in the competing-locality table. In one discussion, comparison with letters elsewhere on the manifest yielded *Schomer*. Zhitomir was proposed but no confirming record was given [S17]. Preserve the handwriting reading and proposed locality as separate hypotheses.

A place name that matches a guberniya or a major city can be a province-level or nearby-city answer
rather than the town of origin. Before entering Kovno, Vilna, Warsaw or a similar name as a town
candidate, add a second row that reads it as the province or as a stand-in for a nearby locality,
and look for a record that names a smaller place. The
[Lithuanian genealogy talk](https://www.youtube.com/watch?v=mXVe1M5AibY) and the
[village-finding interview](https://www.youtube.com/watch?v=RKqz2lXQU7w) motivate this check.
Neither shows which reading applies to a given record, and the talk's generalization about who
lived in cities does not decide between them.

Use [jewishgen-search-family-reconstruction.md](../../genealogy-research-recipes/recipes/jewishgen-search-family-reconstruction.md)
for the Jewish place/name search ladder. For every confession, identify the register jurisdiction
or parish serving the event, then verify its surviving years and actual holding repository. Record
registration society separately from residence or birthplace; use
[russian-empire-jewish-identity-attribution.md](../../genealogy-research-recipes/recipes/russian-empire-jewish-identity-attribution.md)
when imperial Jewish registration or household placement is the unresolved issue.

If Odessa city's Lutheran parish served the family in the 1840s, look for a birth in Ralph E.
Wiseman and coworkers' Odessa Digital Library index, compiled from St. Petersburg Lutheran
Evangelical records published by the LDS. Take the film and item from `Film/It`, the page from
`Pge` and the register number from `Reg` to check the entry on film. A miss leaves other parishes
and years untested. [S26 @2026-12-06] The library permits personal, nonprofit use and requires the
copyright owner's permission for republication or inclusion in a public database. [S27 @2026-12-06]

When the emigrant may have left while charged or sought by the authorities, search pre-1917
Russian-language newspapers for court search notices. Include the provincial *gubernskie
vedomosti*, which printed official search notices. [H13] Search under the Russian name form with
patronymic. Such a notice can name the issuing court, the person's estate (*soslovie*) and town of
registration, and the article charged. Enter that town as a registration-society row in the
competing-locality table, not as a birthplace. Use the court and case details to look for the case
file, and search the town’s metrical books for siblings. A 1906 Mogilev District Court notice read in *Finding Your Roots* called the person sought a Chausy townsperson and cited article 1654 [S19], [S25]. Use the patronymic and chronology to test the candidate. The notice establishes neither birthplace nor identity with the emigrant.

**Artifact — competing localities:**

```text
locality_id | raw_place_string | place_role | candidate_name_and_variants | coordinates | historical_jurisdiction_and_date | modern_country | confession_and_register_catchment | supporting_record_ids | contradicting_record_ids | next_discriminating_record | status
```

For a synthetic example, `R1` says birthplace “Russia,” last residence “Town A,” and mother at
“Town B.” Put those in three role-specific rows. A later petition naming “Town C” creates a birth
candidate to investigate; it does not erase the Town A residence or Town B contact address.

Prepare a handoff with the person's recorded names, requested event/year interval, the
role-specific locality evidence, confession or its unresolved status, citations and image
locators. Add the current archive/catalog reference, surviving coverage and access status.
Keep archive fund/inventory/file references and a FamilySearch film/DGS identifier in separate
fields; record a documented mapping between them when available.

**Artifact — archive handoff:**

```text
person_handle | requested_event_and_years | name_variants_with_record_ids | birthplace_evidence | residence_evidence | registration_evidence | locality_candidates_and_decision_basis | confession_and_register_jurisdiction | holding_repository | fund_inventory_file | film_or_DGS | coverage_checked_and_date | access_status | requested_record_or_next_resolving_record | packet_record_ids
```

**Checkpoint:** the handoff names a supported repository/record series to search, or the precise
record needed to choose between towns. If two towns remain viable, send the competing candidates
and discriminating question. Do not issue an archive request as though the locality were settled.
The 1811 revision-list technique for earlier internal resettlement is a separate task; it is not
the starting record for an 1880–1924 overseas departure. For resettlement within the Empire in
the 1880s–1917, to Siberia or the Steppe, use the internal-resettlement paragraph of
[russian-volost-town-administration-records.md](../../genealogy-research-recipes/recipes/russian-volost-town-administration-records.md).

## Delegation boundary

An assistant can transcribe with uncertainties, normalize a working copy, build these tables and
propose the next discriminating search. Check its readings against the original images using
[ai-for-documentary-records.md](../../genealogy-research-recipes/recipes/ai-for-documentary-records.md).
The researcher owns identity decisions and the archive handoff's locality conclusion. Keep current
access requirements in the log rather than promising delivery times, fixed A-file eligibility or
one access rule for every successor country.
