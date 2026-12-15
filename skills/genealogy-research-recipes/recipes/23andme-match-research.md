---
id: "23andme-match-research"
title: "Working with 23andMe DNA: matches, matrices, segments, and preservation"
summary: "Research 23andMe matches: the comparisons the site permits, numerical matrices, segment painting and preserving dated results."
kind: "platform"
scope: {"platforms": ["23andme", "dna-painter"], "tasks": ["match worksheets, connection permissions, selected-segment painting, parent-side information, ancestry confidence/history, legacy bucketing, reconstructed ancestors, extension exports/groups, manual shared-match charts, or floating research-tree branches."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "23ANDME-MATCH-RESEARCH-01", "text": "The expensive mistake is assuming that every visible DNA Relative can be compared in every position, every percentage is autosomal-only, and every Download button returns the same kind of evidence."}]
handoff: ["ai-for-dna-research", "evidence-proof-judgment", "unknown-parentage-wato", "xdna-phasing-judgment", "ydna-mtdna-interpretation"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["23andme", "dna-painter"], "local_script": [], "extensions": ["Genea browser extension (optional)"], "data_transfer": ["export", "link", "third-party-tool", "upload"], "contact": ["contact"]}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 44}
---

# Working with 23andMe DNA: matches, matrices, segments, and preservation

## Contents

- Goal
- Start with the account you actually have
- Practical how-to index
- Recipe 1: find a usable anchor and build a match worksheet
- Recipe 2: use both rankings without mixing the quantities
- Recipe 3: turn a cluster into a numeric research matrix
- Recipe 4: get the segment comparison you can actually perform
- Recipe 5: distinguish DNA Relatives parent labels from ancestry-side inference
- Recipe 6: preserve the five different data products
- Recipe 7: preserve ancestry painting without turning it into matching evidence
- Recipe 8: bucket a legacy segment file with a known relative's list
- Recipe 9: improve a Reconstructed Ancestor through verified tree placements
- Recipe 10: export and group visible matches with Genealogy Assistant
- Recipe 11: build a manual Leeds worklist from Relatives in Common
- Recipe 12: carry a match into an unconnected research-tree branch
- Prompt patterns

## Goal

Turn a 23andMe account into a usable research packet: identified matches, a between-match
matrix, selected matching segments, and dated exports. Choose the next action from the
account's actual capabilities and each match's sharing permissions.

The expensive mistake is assuming that every visible DNA Relative can be compared in every
position, every percentage is autosomal-only, and every Download button returns the same
kind of evidence.

## Start with the account you actually have

Open the relevant profile and make a short capability sheet. Record the date, account/profile,
available tools, and any eligibility or sharing message shown on screen.

| Capability | What to check | Useful output |
| --- | --- | --- |
| DNA Relatives | Participation, available list and filters | Match identities and displayed amounts |
| Relatives in Common | Target's shared-match list and separate Shared DNA status | Between-match relationships and reported overlap |
| DNA Relatives Clustering | Availability, target selection, adjustable thresholds, Download | Numeric between-match matrix |
| Advanced DNA Comparison | Available primary profiles and permitted comparisons | Selected matching-segment rows |
| Data downloads | Raw DNA, relatives export, ancestry coordinates, other offered files | Separate dated artifacts |
| Parent information | Tested connected parents and available phasing features | Explicitly scoped side information |
| Family Tree / Reconstructed Ancestors | Placed DNA relatives, contributing relatives, and available ancestor profiles | Dated partial ancestry reconstruction |
| Optional browser extension | Enabled features and available account pages | Match/shared-match CSVs and group labels |

Check the vendor's current help and the account's eligibility message before paying for an
upgrade or planning a tool-dependent workflow. Subscription names, chip requirements,
regional availability, and match-list limits change. A missing button deserves an access
check; a withheld comparison belongs in the worksheet as **unavailable**. Participation and
ancestry sharing disclose different fields; record both. [O1]

Read DNA Relatives as a capped list of the closest matches, not a roster of everyone who tested.
23andMe's Premium Ancestry page advertises up to 5,000 DNA Relatives for members
[O28 @2026-11-12]; practitioners reported a 1,500-match list without a membership from 2021 to
2023 [S31 @2026-11-12], [S32 @2026-11-12], [S7 @2026-11-12]. Record the membership state and the
list size with each worksheet. Estes reports that matches the user has communicated with, or tried
to, are kept after they would otherwise roll off the list [S7 @2026-11-12], [S31 @2026-11-12]. A
distant cousin missing from a full list may sit below the cap: record `not in the capped list`,
not `not tested` or `not related`. One endogamous side can fill the list with distant matches.
In Perl’s 1,500-match list, just 88 matched his mother even though both parents had tested [S32 @2026-11-12]. Count that as the maternal representation in the retained list, not a count of maternal relatives who tested.

For a requested visibility pause, check matching participation, existing Connections and the
actual ancestry/health sharing scope for each managed profile separately. Record the states
actually offered; do not assume a matching opt-out stops established sharing or deletes data.
The [2023 Connections correction](https://dna-explained.com/2023/10/29/23andme-dna-relatives-connections-event-history-report-and-other-security-tools/)
motivates this check without guaranteeing current controls or invisibility.

Practitioners described a returned chromosome browser and newly introduced clustering in
2026; current official help describes both tools. Check access for this profile; help pages can retain
outage banners alongside feature documentation. A returned browser does not establish that
an all-match segment export also returned. [S1, S3, O2, O3]

Choose the output before choosing a tool: use recipes 1–3 for family leads and pairwise
amounts, recipe 4 for matching segments, recipe 5 for parent-side information, and recipes
6–7 for preservation and ancestry-coordinate handling, recipe 8 for filtering legacy segment
files with a known relative's list, recipe 9 for improving an ancestor reconstruction, and
recipe 10 for developer-documented extension exports and grouping, recipe 11 for a manual
shared-match chart, and recipe 12 for unconnected research-tree branches.

## Practical how-to index

These are individual tasks within the twelve broader workflows. Pick the task first, then read
the numbered recipe for its inputs, source support and limits. The index includes useful
everyday procedures alongside the less obvious permission and data-format distinctions.

| Task | Concrete action | Recipe |
| --- | --- | --- |
| Build an anchor worksheet | Record each match's amount with you and with an identified anchor | 1 |
| Recover family clues | Capture profile surnames, locations and an external tree link | 1 |
| Search archived notes | Filter the actual notes field in a dated relatives CSV | 1 |
| Find a willing contact | Work newest/activity information and another member of the target cluster | 1 |
| Maintain a connection queue | Record requests and find accepted partners with Connections filtering | 1 |
| Investigate a changed match rank | Compare percentage and relationship sorts while keeping X scope explicit | 2 |
| Prepare close-match calculator input | Preserve original amounts and half/full IBD labels before conversion | 2 |
| Recover between-match amounts | Hover cluster cells and retain the numerical CSV | 3 |
| Reuse a cluster matrix | Load the supported CSV in DNA Painter and verify sample pair values | 3 |
| Focus on one target family | Generate a target-centered cohort alongside a chart centered on you | 3 |
| Split a broad endogamous chart | Vary between-match thresholds separately and check known anchors | 3 |
| Recover omitted cluster members | Check the selected cohort and vary match count where offered | 3 |
| Arrange a third-person comparison | Make the intended primary profile selectable through the required connection | 4 |
| Preserve selected matching segments | Copy the numerical browser table with both profiles and supplied units/build | 4 |
| Paint one selected match | Paste the supported table into DNA Painter's Paint a new match | 4 |
| Place a new match against family data | Add tested-family sharing columns to an anchor segment worksheet | 4 |
| Orient the generated tree | Use an identified cousin to establish which placed branch is which | 5 |
| Investigate a missing grandparent line | Keep four branch columns plus unassigned/multiple-lines leads | 5 |
| Estimate an ancestor's haplogroup | Document matches' direct lines through two different children | 5 |
| Request genotype data | Start the separate raw-data request and retain confirmation | 6 |
| Preserve an account snapshot | Keep five distinct products and retain older exports as dated originals | 6 |
| Compare ancestry confidence | Save two supported confidence views and their coordinate exports | 7 |
| Paint population assignments | Use the dedicated ancestry importer and check copy/category handling | 7 |
| Compare ancestry model updates | Compare available Version History results and read the Change Log | 7 |
| Turn a country/group into a records lead | Save its confidence label and inspect the appropriate geographic detail | 7 |
| Filter archived segments by a cousin | Bucket the main segment CSV with compatible same-platform identifiers | 8 |
| Bucket without a full companion export | Supply exact IDs in a first column headed BucketMatchID | 8 |
| Add useful reconstruction input | Verify descent and attach the actual DNA Relative in the correct tree position | 9 |
| Audit an ancestor reconstruction | Compare displayed amount/completeness and contributing relatives over time | 9 |
| Export match-list pages with an extension | Choose a page count, save the CSV and check GUIDs against visible rows | 10 |
| Export an anchor's shared-match list | Retain both your amount and each relative's amount with the anchor | 10 |
| Label a whole shared-match cohort | Use the extension's cross-page group selection and record its scope | 10 |
| Keep labels usable across tools | Apply a consistent color/name scheme and export Groups with match IDs | 10 |
| Make a manual shared-match chart | Start an eligible uncolored seed and color its RIC cohort in a spreadsheet | 11 |
| Preserve overlapping groups | Keep every seed-list membership rather than forcing one color per person | 11 |
| Check a broad group with another seed | Save a separate run from a documented alternative anchor | 11 |
| Build a floating research branch | Add the match as an unconnected person in a private research tree | 12 |
| Keep DNA observations with the branch | Tag provider/tester and retain dated amounts, IDs and available clues | 12 |

## Recipe 1: find a usable anchor and build a match worksheet

1. Start with a relative whose genealogical identity you already know. Open their profile and
   preserve the match identifier or stable profile link, displayed name, shared amount and
   unit, segment count if available, and provider-predicted relationship.
2. Add Family Background's ancestral surnames, locations, and external tree link. Record
   these as the match's reported information. Search the named branch with those clues;
   verify the person and descent in the tree before assigning your match to it. [S6]
3. Open Relatives in Common and record how much each useful match shares with the anchor as
   well as with you. Add an **identified relationship** column alongside the provider's
   prediction. The extra pairwise amounts often reveal a parent, child, sibling, or close
   cousin inside a group of otherwise distant matches. [S1, S5]
4. **Privacy gate:** <!-- privacy-gate: contact --> A message to a match reaches a living person
   and may ask for their family details; answer the privacy gate in `SKILL.md` first.
   Use the available newest-relative or activity information to choose a contact who is
   likely to respond. Ask for a specific connection or a specific ancestry question.
   Record the request date and the permission still needed. [S1]

**Privacy gate:** <!-- privacy-gate: link, contact --> Connection requests open further DNA
comparisons between the tester and living matches, and the questions below ask those matches for
family details; answer the privacy gate in `SKILL.md` before sending either.

Make this a repeatable connection queue: inspect recently added matches, request the explicit
connection needed for the planned comparison, then use the Connections filter when available
to find accepted partners. For a genealogy question, ask for the relevant grandparents'
names, dates and places, their tree link, and whether they tested elsewhere. An active
person in the target's cluster can be a useful starting contact. [S1, S8]

Keep a searchable notes index outside the account. A 2023 practitioner account reports that
notes accompanied the relatives export. Inspect an existing CSV for that field; search it
locally by surname, place, branch or haplogroup. Where the field or export is absent, put
these clues directly in the worksheet, keyed to the match ID. A compact note such as
`branch=unknown; place=Tulchin; tree=URL; question=grandparents; evidence=reported` makes
later filtering practical without upgrading a reported clue into an identified ancestor.
The note format is synthesis; the historical export is not a current availability promise. [S7]

**Privacy gate:** <!-- privacy-gate: contact --> Approaching another cluster member contacts a
living DNA match about the family question; answer the privacy gate in `SKILL.md` first.

When one target does not respond, try an identified or active member of the same cluster.
Their cooperation can provide another route into the family. Their segment data establish
their own comparison; they do not supply the unavailable target's coordinates. [S1]

Suggested worksheet columns:

`profile | match ID/link | name | own amount/unit | anchor amount/unit | predicted relation |
identified relation | reported surnames/places | tree URL | sharing state | next question |
retrieval date`

## Recipe 2: use both rankings without mixing the quantities

Compare percentage ordering with strength-of-relationship ordering when they disagree.
The latter follows the provider's relationship prediction, which can incorporate segment
structure. These are different orderings, not interchangeable measurements. The dated 2022 practitioner example highlights
this particularly for endogamous match lists. [S4]

Before selecting a match by an autosomal cutoff or entering an amount into an autosomal
relationship calculator:

- Inspect whether the displayed amount includes X sharing. The 2022 account describes
  X-inclusive percentages and X-only matches with a different predicted relationship.
- Obtain the autosomal amount from available DNA details or segment rows when possible.
  Keep the X amount in a separate column.
- Preserve the original percentage and its scope. If the autosomal contribution is
  unavailable, mark it unavailable and choose a match with usable information.

Do not infer that strength-of-relationship sorting excludes X; neither the practitioner
account nor the checked official sorting help establishes that. Avoid transferring a historical universal percentage-to-cM cutoff into a current
analysis. Use the provider's labeled amounts and a calculator suited to the quantity you
actually have. [S4]

For close sibling comparisons, also retain the browser's half/full IBD distinction. Before
using a percentage or total in another calculator, check how both tools count fully identical
regions. The 2022 sibling article describes a historical 23andMe counting difference; do not
apply its conversion automatically to a current output. Preserve the original amount and
tracks instead of silently treating unlike totals as equivalent. [S9, O2]

The practical question is why this match changed rank, and whether its available evidence
helps the named branch. A provider prediction remains a prediction even when its ordering
is convenient. The current help defines the available sorts; check that definition rather
than reverse-engineering a biological relationship from the order. [O4]

## Recipe 3: turn a cluster into a numeric research matrix

Where clustering is available, begin with a known anchor or a target's Relatives in Common.
Record the selected target and all thresholds before generating the chart. [S1, S2]

**Privacy gate before steps 2 and 4:** <!-- privacy-gate: export, third-party-tool --> The cluster
CSV holds the listed matches' names and pairwise shared amounts, and loading it into DNA Painter
puts them into an outside tool. Before downloading it, answer the privacy gate in `SKILL.md` and
keep the file on the user's own device. Before loading, record whose rows the file holds, check
who can see the matrix in that account, and require explicit permission covering this action, this destination and each
person's data in the file. Replace match names with local handles before loading, as
[AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline) requires. If
permission is unclear, or the matrix cannot be used with handles, keep it in the local spreadsheet.

1. Hover useful intersections to inspect the between-match amounts.
2. Download the cluster CSV and retain the original. Its cells describe pairwise sharing;
   they are not chromosome start/end coordinates.
3. Open the file in a spreadsheet. Check the row and column identities and a few displayed
   pair values against the account before using it to infer close relationships.
4. Only after the privacy gate above: the February 2026 DNA Painter account describes pasting this
   CSV into a matrix through its **Load** menu. Verify that route in the current tool, then check imported labels and
   pair values. [S2]
5. Treat the controls separately: minimum/maximum sharing with you, minimum sharing between
   matches, and connection strength. Current official help gives an exploratory Leeds-style
   example of 50–70 cM minimum and 300–500 cM maximum with you. It describes connection strength
   1 as favoring mutually interconnected groups and 0 as maximally merging groups. Save the
   actual settings; these examples are not relationship or segment-validity thresholds. [O3]
6. If endogamy merges the chart into one broad group, raise the between-match minimum and
   keep your own match minimum at least as high. Official examples start at 30–50 cM and
   can exceed 100 cM in strongly endogamous cases. Compare changed membership against known
   anchors, including useful matches the filter removed; do not call the stricter chart
   the true family structure. [O3]
7. Save a second run with one deliberate setting change. Keep blanks, zeroes and omitted
   people as exported; do not relabel them as measured biological non-matches. A matrix
generated under different filters needs its own date and settings.

Use two runs for two different questions. A chart centered on you surveys the available
groups; a chart focused on one relative explores that target's shared-match cohort. Keep
the target selection with each matrix. If useful known cousins are absent, check the selected
cohort before assuming the branch disappeared. A February 2026 demonstration also varies
the number of included matches. Where that control is offered, vary it separately from DNA
thresholds and compare identities, not just colors. [S1, S2, S14]

Use the matrix to select the next identifiable person or willing comparison partner. A
cluster can guide branch research without naming the common ancestor or establishing a
same-segment group. Keep that attribution open until the required comparisons and family
identities are available.

## Recipe 4: get the segment comparison you can actually perform

Record three separate facts for each candidate:

- Is this person present in the shared-match list?
- What does the separate Shared DNA indicator report: Yes, No, or a withheld/unavailable state?
- Which numerical browser comparisons are permitted?

A Relatives in Common row records the shared-match connection. The separate **Yes** indicator
reports three-way overlapping DNA under the provider's definition. **No** does not rule out
a shared genealogical ancestor. A permission-limited result remains unavailable. The indicator
supports a segment hypothesis without identifying the ancestor; inspect the permitted pairwise
comparisons before assigning an interval. [O5]

**Privacy gate:** <!-- privacy-gate: link, export --> A connection request asks a living match to
share more DNA data, and copying the comparison table takes living people's segment data out of
the account; answer the privacy gate in `SKILL.md` before either.

The 2026 practitioner workflow distinguishes mutual Open Sharing from an explicit
connection. Open Sharing can expose a match's comparison with yourself. To make another
person the primary profile for a comparison with a third person, that primary profile must
be selectable as a managed or connected profile. Open Sharing to yourself alone does not
grant this selection. Check the primary-profile selector and record the missing permission
before requesting a connection. [S1, O2]

Where allowed, use the overlap's comparison link or **Compare with more relatives** to reach
Advanced DNA Comparison. Scroll to the numerical table and copy the selected rows into a
local spreadsheet. This route is described in the 2026 practitioner accounts. [S1, S3]

Preserve the focal profile, comparison partner, chromosome, start/end positions, cM, SNP count
if supplied, units, genome build if supplied, and retrieval date. Preserve half/full IBD
labels when supplied. Keep provider columns verbatim. If a field is absent, record that absence; do not manufacture it for an importer.
Retain the original copied table alongside any reshaped import file.

**Privacy gate before painting:** <!-- privacy-gate: third-party-tool --> The copied table holds
the comparison partner's segment data, and a comparison between two other profiles holds both of
theirs. Before pasting it into DNA Painter, answer the privacy gate in `SKILL.md` for each person
in the table:
record the destination map and who can see it, and require explicit permission covering this
action and destination. Label each person with a local handle in the map, as
[AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline) requires. Being
permitted to view a comparison does not establish that permission. If it is unclear, keep the
rows in the local worksheet.

For a single match, DNA Painter's current help describes pasting the numerical comparison
table into **Paint a new match**. Preview it before saving: confirm the intended partner,
chromosome, endpoints and cM, and inspect which rows the importer accepts or filters. Keep
the original table so a failed or partial import can be retried without another account
visit. This gives a selected-match painting route when a bulk export is absent. [O10]

Add these rows to a known anchor-relative worksheet, with columns for which tested family
members share each match. Kitty Cooper describes this as a practical way to place new
matches against an existing family segment map. [S3]

For segment attribution and endogamous cluster interpretation, use
[ai-for-dna-research](ai-for-dna-research.md). For segment trust, X inheritance and phasing,
use [xdna-phasing-judgment](xdna-phasing-judgment.md). Relationship placement belongs to
[unknown-parentage-wato](unknown-parentage-wato.md); ancestor and identity rulings belong to
[evidence-proof-judgment](evidence-proof-judgment.md). Supply identified, permitted
comparisons to those methods.

## Recipe 5: distinguish DNA Relatives parent labels from ancestry-side inference

Classic DNA Relatives maternal/paternal filters depend on a tested, connected parent. Check
which parent is connected and what the label actually covers. A surname, ethnic similarity,
or shared haplogroup does not create that parent connection. This requirement is documented
for those DNA Relatives filters, not for every feature using a parent-side label. [O4]

For a "which side?" question, name the exact tool and output before interpreting its label.
Family Phasing / Parental Inheritance estimates ancestry-composition inheritance using
database relatives and can operate without a tested, connected parent. That is a different
output from the classic DNA Relatives Mom/Dad filters. Record whether a side assignment comes
from a connected parent, an inferred group, or an ancestry-composition model. Preserve unnamed
Parent 1 / Parent 2 labels until their identities are established; an inferred side does not
name the common ancestor. The current Premium Parental Inheritance page explicitly describes
Family Phasing without a connected parent; do not carry the older classic parent-based
phasing requirement into that different product. Record the feature name and inference
basis with the result. [O6]

Treat an inferred side assignment as suspect where the database relatives it relies on are
related through more than one path, such as in endogamous families or with double cousins and
other double relationships. A relative known on one side may also carry DNA from the other,
which can pull segments to the wrong parent. Check the affected matches against documented
pedigrees and an identified anchor before sorting matches by this label. The
[GeneaVlogger update discussion](https://www.youtube.com/watch?v=gpq-ePNCr9E) explains this
mechanism for automated side-assignment tools; it does not test 23andMe's feature
specifically and gives no error rate. [S20]

To orient the generated Family Tree, start with an identified cousin or other documented
relative and check their placed branch. Do not assume that the left/right order names your
mother's and father's sides. The 2023 unknown-grandparent workflow combines these anchors,
tree placements and Relatives in Common. [S8]

Treat an automatic Family Tree placement as a hypothesis. 23andMe estimates placements
from shared DNA and ages, considering the predicted relationships among matches when it
chooses which tree to show. [O29 @2026-09-04]

A large age gap can occur within one generation, according to the podcast excerpt. [S33†]
When one branch repeatedly had children at younger ages than the other, keep a
same-generation relationship in play. Count the parent-child links from each match to
the candidate common ancestor to test the predicted generation. [S34]

**Privacy gate:** <!-- privacy-gate: contact --> Asking a candidate family for a tree and
grandparents' details approaches living people about a possible grandparent line; answer the
privacy gate in `SKILL.md` first.

Build a worklist with four grandparent columns plus **unassigned / multiple lines**. Record
the documentary anchor, provider placement and RIC links separately for each match. When
three grandparent lines are known, investigate a residual group as a candidate fourth-line
lead; lack of links to those anchors does not assign it automatically. Ask the candidate
family for a tree and grandparents' details, then test that lead with the relationship and
evidence recipes. This worklist is synthesis of the source's method.

Use the haplogroup shown in a profile as a bounded search clue. For incompatible calls,
direct-line exclusions, and choosing a more informative test, use
[ydna-mtdna-interpretation](ydna-mtdna-interpretation.md).

Treat a haplogroup search as a lead list, not a count. Test a DNA Relatives keyword search with
a relative whose profile visibly shows that haplogroup. If that known positive is missing,
record the search as unreliable for this profile, not as zero matches. Check that a short label
does not also return longer labels it prefixes. When searching dated relatives exports, use
23andMe's own label string and record each file's tester, download date and approximate match
count. 23andMe's haplogroup tree can skip levels another vendor names, so also count broader upstream labels; a
match may carry only a less specific call. A hit is a contact lead, not a measured Y-DNA match
or proof of your direct line; check its side against a parent's list. No hit covers only the
files searched. The [keyword-search discussion](https://genarchivist.net/showthread.php?tid=1392)
and [a saved-download search thread](https://genarchivist.net/showthread.php?tid=275) report
these failures without establishing their cause. [S24]

To estimate a target ancestor's haplogroup, search DNA Relatives for that family's rare
surnames and places. For each hit, document the match's direct female line (for mtDNA) or
male line (for Y) back to the ancestor. Use profile fields such as grandparents' birthplaces
and surnames as leads; confirm each generation in records. An autosomal match through the
ancestor does not by itself carry the ancestor's haplogroup. Accept a partial haplogroup only
when at least two documented lines through different children of the ancestor show compatible
calls, and record it at the shared upstream level. One line, or two lines through the same
child, remains a hypothesis. A match's haplogroups show only where that person has chosen to
show ancestry results. 23andMe assigns a paternal haplogroup only to males; one shown for a
woman comes from a linked male relative's result, such as her father's or brother's, so record
it as his call. 23andMe offers no Y or mtDNA matching: DNA Relatives compares shared chromosome
segments, so this is not a measured haplogroup match. For a deeper call or the next test, use
[ydna-mtdna-interpretation](ydna-mtdna-interpretation.md). [S30, O1, O21, O22]

## Recipe 6: preserve the five different data products

| Artifact | What it preserves | Practical handling |
| --- | --- | --- |
| Raw genotype file | Tested marker calls | Request separately; allow for processing and email delivery |
| Relatives/match CSV, when offered | The exported match fields at that date | Save the original and inspect its actual columns |
| Cluster matrix CSV | Between-match amounts for selected settings | Save target, thresholds, labels, and date |
| Selected segment table | Coordinates for permitted comparisons | Save focal person, partners, units, and supplied build |
| Ancestry Composition coordinates | Population assignments along chromosomes | Save confidence setting and date |

A raw genotype download does not preserve your match identities or private conversations.
A matrix CSV does not preserve matching-segment coordinates. Ancestry Composition coordinates
describe ancestry assignments; they do not establish a match's shared segment. [S1, S3, S5]

**Privacy gate:** <!-- privacy-gate: export --> The raw data download is a copy of the tester's
genome; answer the privacy gate in `SKILL.md` before requesting it, and keep the file on the
user's own device.

Request raw data early if preservation matters. 23andMe's raw-data help asks for the profile's
date of birth before the request and again before the download. It says a notification email
follows when the file is ready, usually after about one week but sometimes up to thirty days
[O8 @2026-11-12]. Confirm the email address and retain the request confirmation as
preservation checks. Read the current delivery instructions before promising a download time.
This is a separate genotype request, not a backup of DNA Relatives.

Preserve profile clues, external tree links, useful communications, and the match worksheet
alongside exported files. Start with the closest identified matches and the branch relevant
to the research question. [S5]

Keep pre-breach relatives exports and older cluster outputs as dated originals. Add a new
snapshot instead of overwriting them. A missing person in today's displayed list may reflect
participation, access, or list limits; inspect those conditions before using the absence in
an analysis. The 2024 preservation article describes an outage-era workflow and historical
exports, not the current feature set. [S5, S6]

**Privacy gate before any transfer:** <!-- privacy-gate: upload --> Uploading the genotype file
gives another service the tester's genome and, under its settings, can show the tester in other
users' match lists. Before any upload, answer the privacy gate in `SKILL.md`: record the tester, the
destination and the matching and visibility settings it offers, and require the tester's explicit
permission for that destination and those settings. Permission to test with 23andMe or to analyze
the results does not cover another service. If permission is unclear, keep the file local.

Keep the untouched 23andMe genotype file before any transfer or format conversion, and
preserve transformed copies separately. Check the destination's current acceptance page
for the original chip/file version and live upload availability. A destination's usable
marker set and downloadable output need not reproduce the source file. Transfer advice in
an old tutorial is a lead to verify, not a standing list of working destinations.
For example, MyHeritage's current official help says it no longer accepts DNA uploads;
an older instruction to upload 23andMe there is obsolete. [O13]

If the user requests a privacy or account change, clarify the requested object before
acting: destruction of a stored physical sample, deletion of stored digital genetic/account
data, or withdrawal of research consent. A March 2025 article treats these as separate
actions. Keep one entry for each requested object, with the request date, available provider
response and unresolved questions; do not infer one action from confirmation of another.
Make the user's preservation choices before any separately authorized irreversible action.
A confirmation records what the provider reported; it is not independent verification of
destruction, deletion or an effect on completed research. Where the current request route
or effect is unavailable, leave it unresolved. [S27]

23andMe's owner changed in 2025. On 30 June 2025 23andMe announced that the U.S.
Bankruptcy Court for the Eastern District of Missouri had approved the sale to TTAM Research
Institute, a nonprofit. TTAM completed the acquisition of the Personal Genome Service and
Research Services business lines on 14 July 2025. [O24 @2026-11-12], [O25 @2026-11-12] TTAM
committed to honour 23andMe's existing policies that let individuals delete their account and
genetic data and opt out of research. [O23 @2026-11-12] Before the sale, the attorneys general
of New York and 27 other jurisdictions, including the District of Columbia, sued 23andMe. They
argued that it could not sell customers' genetic data without their consent. [O26 @2026-11-12]
The service now runs as 23andMe Research Institute. Its privacy statement, read on 12 November
2026 (last updated 17 October 2025), says an account can be deleted in Account Settings at any
time, that deletion opts the account out of research and discards the sample, that deletion
cannot be reversed and that it is subject to retention requirements. It also says that 23andMe
and/or its contracted genotyping laboratory will retain genetic information, date of birth and
sex as legal obligations such as the federal CLIA laboratory rules require, even after the
account is deleted. [O27 @2026-11-12] Before advising whether to delete, preserve or transfer
the data, read the current privacy statement and terms; do not rely on guidance written before
the sale.

## Recipe 7: preserve ancestry painting without turning it into matching evidence

When the question concerns an ancestry assignment, use Ancestry Composition's chromosome
painting and confidence controls rather than a match-segment table.

**Privacy gate before saving or importing ancestry coordinates:** <!-- privacy-gate: export, third-party-tool --> Saving
the ancestry-coordinate CSV or a Computed Data file copies the tester's chromosome-level
ancestry assignments, and pasting either into DNA Painter or another painter gives that tool those
assignments. Before saving either file, answer the privacy gate in `SKILL.md` and keep it on the
user's own device; before importing it, record whose results they are, the destination map and who can see
it, and require explicit permission covering this action, this destination and each person's data.
If permission is unclear, keep the coordinates in a local spreadsheet.

1. Record the selected confidence threshold and save the ancestry-coordinate export.
   Current official help specifies NCBI Build 37 for this CSV; keep that build with these
   rows without assuming it establishes the build of a different export. [O7]
2. Compare a second supported confidence setting and retain both outputs. Record which
   assignments persist, broaden or disappear; a changing assignment does not document a
   particular ancestor.
3. Keep these rows labeled as population assignments when painting or importing them.
   They are not pairwise IBD coordinates and cannot substitute for a missing match table.
4. If two matching intervals show different ancestry labels, do not reject the DNA match
   from the colors alone. Official help explains that Ancestry Composition and DNA Relatives
   use different phasing treatments. Check the actual matching evidence separately. [O7]

Inspect population categories before summarizing imported rows. One 23andMe export included both Northwestern European and the narrower British & Irish label [S11].
Keep the original rows and choose a consistent category level for a summary; do not add
nested labels as if they were independent tracts. Record that filtering choice. [S11]

Where a parent has a 23andMe ancestry result, compare the population painted at the same
chromosome interval in both kits. Treat different labels on an interval believed inherited from
that parent as a discrepancy to investigate, not as proof that either label is wrong. The
parent's painted label may be on the copy that was not passed on. Unless phasing or matching
establishes which parent passed on the child's segment, it may come from the other parent. A
[version-update discussion comparing parent and child paintings](https://genarchivist.net/showthread.php?tid=1972)
motivates this check without validating any category. [S26]

Before relying on a small or trace assignment, open 23andMe's Ancestry Composition white
paper, matching the result's version where identifiable (our precaution; the video does not
address versions). Record that population's published precision and recall. These figures
vary by population, so judge each trace against its own population's figures; do not treat
every trace as noise or every trace as real. They are aggregate performance figures; they do
not prove that this tester's trace is correct. The
[GeneaVlogger white-paper walkthrough](https://www.youtube.com/watch?v=19axV2xDZSU)
motivates this check without establishing current values. [S21]

Keep ancestry overlays in a clearly labeled map or layer, separate from a map of identified
matching relatives. Painting both can help explore an interval, but a matching color is not
an ancestor identification. Check the imported intervals and the original confidence
setting before drawing conclusions from an imported overlay.

The 2022 population-painting tutorial uses the chromosome map's settings menu and
**Import 23andme ancestry composition** to paste its CSV. Use the dedicated population
importer in a separate map and check the imported rows. The same tutorial warns
that Copy 1 / Copy 2 can change parental meaning across chromosomes without identified-parent
phasing. Save those labels verbatim and check the present export's phasing basis; do not
rename Copy 1 globally as Mom from one chromosome. This is a dated export lesson, not a
requirement that every current phasing feature have a tested parent. [S13]

Do not read a population painted on both copies as ancestry from both parents unless both
copies carry it over the same interval. Without identified-parent phasing, one painted copy can
combine maternal and paternal DNA along a single chromosome. A population on Copy 1 of some
chromosomes and Copy 2 of others, or on both copies at different places on one chromosome, may
still come from one parent. Keep its side unknown until a tested parent or other phasing
evidence settles it. Large overlapping regions painted with that population on both copies of
several chromosomes are different: at any one position one copy comes from each parent, so they
can indicate that both parents carry some of that ancestry. [S28]

For a changed ancestry result, open the available **Version History**, compare the new and
previous outputs, and read its **Change Log**. Record both version labels and confidence
settings. The September 2025 version-7 announcement limits that release to V5 customers
with ancestry-service access and gives Premium members a broader previous-version/confidence
history. Compare what this account offers; an algorithm update changes the estimate rather
than documenting a newly inherited ancestor. [S18, O18]

Where the profile-data settings offer a Computed Data download, request it as a further dated
artifact and inspect whether it holds earlier Ancestry Composition versions. A
[computed-data discussion](https://genarchivist.net/showthread.php?tid=730) reports past-version
coordinates in this file, including for recent-chip testers. Keep each row's version or revision
label and confidence level, and compare versions at the same confidence level. Retain the
original before importing it into a third-party painter, whose colors need not match 23andMe's.
The thread does not establish which version is more accurate, nor that the file or menu path is
still offered. [S25]

Where an Ancestry Timeline is offered, record each population's displayed birth range. The cited
presenter interprets it as an estimate of when the most recent ancestor fully of that population
was likely born, assuming the whole share came from one ancestor; keep that reading unresolved
until current help for the feature and the result version establish its definition, and verify it
there before using the range to select generations. It does not mean the population appears in
every generation since that date, and several ancestors may have contributed. Use the range only
to choose which generation of the documented tree to search first, not to identify a particular
ancestor. The [presenter's explanation](https://www.youtube.com/watch?v=bGT_9CcA674)
motivates this reading without vendor documentation. [S22]

For a recent geographic lead, open the Country Match or Genetic Group and save its displayed
confidence label. Inspect a Country Match's available shaded subregions: darker shading
reflects more DNA-sharing participants reporting ancestors there, not a percentage of your
ancestry. Genetic Groups have no subregions; their outlines summarize reference individuals'
recent-ancestor birth locations and can cross national borders. Use the named places to
choose records and compare documented family locations, without assigning a particular
ancestor or parental side from this display alone. Current help gives inconsistent numeric
confidence bands, so retain the actual qualitative label. [S19, O19, O20]

Where a ranked list of match-reported locations is shown for a population (the 2021 videos
show one; check whether the current Country Match display offers it), read it as places that
matches report in their own family information. The presenter says most of those places usually
come from the matches' lines unrelated to their connection with you; treat that as his
observation, not a provider fact, and keep each place's relevance unresolved.
Large metropolitan areas rank high because many people in that population report them. An
unexpectedly small locality is the more useful lead. Hold it as a hypothesis to test against
documented lines, not as an origin. The
[presenter's ranked-list example](https://www.youtube.com/watch?v=bv9KiUV4Os8) and
[a second review](https://www.youtube.com/watch?v=dCLTYFFRPVk) motivate this from his own
understanding, without vendor documentation. [S23]

## Recipe 8: bucket a legacy segment file with a known relative's list

An older all-match segment export can still support a new branch-focused worklist. DNA
Painter's Bucketing tool filters the main segment file by identifiers found in other files;
it does not require a tested parent. [S10]

**Privacy gate before bucketing:** <!-- privacy-gate: third-party-tool, export --> Both files list
third parties' match data, and the companion file belongs to another tester. Before loading either
file, or a filtered result, into DNA Painter, answer the privacy gate in `SKILL.md`: require explicit permission
covering this action, this destination and each person's data in both files, including the
relative's permission for their file, and strip identifiers the tool does not need, as
[AI for DNA research](ai-for-dna-research.md#verification--privacy-discipline) requires. Access to
a relative's file is not that permission. If it is unclear, filter the files locally in a
spreadsheet instead. Keep a downloaded filtered result on the user's device and delete it when the
question is answered.

1. Select your original segment CSV as the main file. Use the correct tester's file; a raw
   genotype download or clustering matrix is a different input.
2. Add an authorized match or segment file from an identified relative on the branch of
   interest. Use the same testing platform so identifiers correspond. Inspect a few known
   matches before filtering. Keep the source tester and file date with each input. [O9]
   If a full companion export is unavailable but the relative's matching IDs are available,
   the tool also accepts a minimal CSV whose first column is headed `BucketMatchID`. Use
   exact IDs from the same platform, not names or IDs copied from another vendor. [O9]
3. Choose inclusion or exclusion deliberately and record all size filters. Inclusion makes
   a branch candidate list. If using a parent's list for exclusion, label the remainder
   **not found in this parent's supplied list**; gaps in that list can remain.
4. Download the filtered CSV, retaining the originals. Inspect it in a spreadsheet or import
   it into a separate DNA Painter map/group for follow-up. [S10, O9]

These buckets use match-list membership, which can include different relationship paths.
They do not establish pairwise matching on the same interval or assign every segment to the
known relative's branch. Inspect useful matches with recipe 4 and the existing DNA judgment
recipes, especially in endogamous families.

Check unexpected bucketed matches individually before assigning a branch. In Perl’s test, his father-in-law and a second cousin had 17 bucketed matches in common across lists of more than 10,000, although he knew of no relationship between the two testers [S10]. Return to the individual shared-match evidence for the proposed branch.

## Recipe 9: improve a Reconstructed Ancestor through verified tree placements

Where the feature is available, use it to explore an ancestor's partial ancestry profile.
It depends on DNA relatives placed in the Family Tree. The October 2025 tutorial demonstrated
an early beta; the March 2026 official launch describes parents and grandparents. Check
current eligibility rather than copying the tutorial's beta-enrollment requirement. [S12, O11]

1. Save the ancestor label, displayed reconstructed amount/completeness, available ancestry
   view and listed contributing relatives before changing the tree.
2. **Privacy gate:** <!-- privacy-gate: link --> Placing a DNA Relative attaches a living
   person's tested profile to the Family Tree; check who can see the Family Tree and its
   placements under the current settings and answer the privacy gate in `SKILL.md` before
   placing the relative.
   Verify the identity and descent of a useful DNA Relative. Check their current placement
   and relevant alternate paths before adding or correcting their position.
   Attach the actual DNA Relative to the right tree person; merely typing an ancestor's name supplies
   no additional tested DNA. [S12]
3. Revisit the profile after the tool updates. Save the date, placed relative and changed
   output. The vendor says additional placed relatives can make a profile more complete;
   a change is not guaranteed for every added person. [O11]
4. Inspect contributing relatives where that view is offered. Resolve misplaced donors
   before using the ancestor's population breakdown in further research. [S12]

Tree placement is an input. Do not move an uncertain relative between candidate brothers
and treat a fuller reconstruction as proof of which brother was the ancestor. Endogamy and
multiple paths can also impair attribution. Preserve the result as a partial model, separate
from your documentary tree and independently tested relationship hypothesis. [S12, O12]

## Recipe 10: export and group visible matches with Genealogy Assistant

The April 2026 visual-tagging article points to Genealogy Assistant for 23andMe shared-match
groups. Its developer separately documents match-list and shared-match CSV downloads.
These are extension operations, distinct from a native 23andMe export. Check the extension's
current installation, license and feature settings before relying on them. No extension was
installed or used on a private account for this recipe. [S15, O14, O15]

**Privacy gate before using the extension:** <!-- privacy-gate: third-party-tool, export --> These
features run a third-party extension inside the signed-in DNA Relatives pages and save matches'
names, amounts, relationships and links, up to the whole accessible list. Before enabling any of
them, answer the privacy gate in `SKILL.md`: record the tester and the fields each export collects, inspect the extension's
current permissions and where it sends or stores data, including its saved groups, and require
explicit permission covering the extension, each export and the people's data it collects. Keep
the CSVs private and local. If permission or the extension's data handling is unclear, do not
install or run it; use the manual worklist in recipe 11.

1. Enable **23andMe Download Matches Pages as CSV File** in the extension panel and open
   DNA Relatives. Type a page count, or click **select all** for every page from the one you
   are on; the download follows the list's on-screen filters and sort order. Download the CSV
   and retain tester, retrieval date, filters and chosen scope. Developer-documented
   columns include shared amounts, segment count, predicted relationship, star status,
   Groups, Match GUID and Match URL. Check several IDs and amounts against visible rows.
   [O14 @2026-11-12]
2. For a particular anchor, enable **23andMe Download Shared Matches as CSV File** and open
   that match's Relatives in Common. Choose the page scope and download. The documented CSV
   separates your shared amounts from **Shared cM with Match** and **Shared Percentage with
   Match**, retaining URLs and GUIDs. Use those labeled quantities to populate the anchor
   worksheet rather than transcribing each between-match value. Record the focal tester
   and anchor with the file. [O15 @2026-11-12]
3. To label that cohort, enable **23andMe Add Groups to Shared Matches**, open **Add/Manage
   Groups**, and create the intended group. Select individual matches or use **Select all**
   for every page from the one you are on, then assign the selection to that group. The
   developer says groups belong to the DNA test being viewed and are kept in the browser.
   Save the cohort scope and export its Groups field for your local index. [O16 @2026-11-12]
4. Use a consistent color/name scheme across platforms, as the practitioner article proposes.
   Keep a candidate-branch label distinct from a documented relationship. A structured name
   such as `branch=Tulchin | status=candidate` is our synthesis. Join 23andMe snapshots using
   sample-checked 23andMe IDs; use an explicit verified mapping for another provider's IDs.
   A group label alone does not assign every member to an ancestor. [S15 @2026-11-12]

For quick relationship-range exploration, the extension also offers a **DNA Painter Shared
cM Tool** button on a match profile. Its developer explicitly says it converts the displayed
percentage to cM before opening the calculator. Keep that conversion separate from directly
reported amounts. The CSV help pages say their cM fields are likewise worked out from
23andMe's shared percentage: preserve the percentages and label the cM fields as
extension-produced rather than assuming measured autosomal-only totals. Use recipe 2 when
selecting calculator inputs. [O14 @2026-11-12], [O15 @2026-11-12], [O17 @2026-11-12]

These exports collect the accessible match pages described by the developer. They do not
establish matching-segment endpoints or restore a native bulk segment download. Keep each
export as a dated snapshot and preserve the original column names. Current documentation
was checked; actual account/browser behavior remains untested.

## Recipe 11: build a manual Leeds worklist from Relatives in Common

When native Clustering is unavailable but Relatives in Common is accessible, organize the
visible matches in a manual color chart. The March 2022 tutorial demonstrates spreadsheet
seed iteration; its former bulk-download route and fixed percentage conversions are dated
examples. Start with the quantities and access checks in recipes 1–2. [S16]

1. Make one row per selected match with its stable ID/link, displayed amount/unit, predicted
   and identified relationships, and retrieval date. Choose the cohort for your branch
   question. Known second cousins can help seed a grandparent-line exploration; keep
   descendants and closer family as separate anchors because they can span several lines.
2. Give the first eligible uncolored seed a column/color and record which person started it.
   Open that seed's Relatives in Common. Color people present in both that list and your
   selected cohort. Keep the source list or retrieval date with the run.
3. Repeat with the next eligible uncolored person until the cohort has been examined. If a
   person appears in several seed lists, preserve every membership. Mark a withheld or
   unexamined list as unavailable rather than recording an empty group.
4. Research the groups using documentary anchors. If a seed joins a broad set, save a
   separate run from a documented alternative seed and compare the additional people. The
   tutorial suggests trying a known second cousin and then a stronger match in that group. Preserve
   both seed identities and runs. [S16]

Overlapping colors record shared-list membership. They do not identify a matching interval
or establish segment triangulation. Four colors alone do not identify four grandparents.
Use the chart to select family research or a permitted comparison with recipe 4. Extension
groups can store labels where available, alongside the local chart and seed record.

## Recipe 12: carry a match into an unconnected research-tree branch

An external research tree can hold an identified match's family while their relationship to
the tester remains unresolved. A 2021 Family Locket tutorial demonstrates private Ancestry
trees, floating branches, custom tags and person notes. Use a tree tool that supports
unconnected people and check its present controls. [S17]

**Privacy gate before adding a match:** <!-- privacy-gate: third-party-tool --> An external research
tree stores the match's identity, amounts, haplogroups and notes with that service, even when the
tree is private and unsearchable. Before adding a match (steps 2 and 4), answer the privacy gate in
`SKILL.md`: record the match and the fields to be stored, inspect the tree's current privacy and
searchability settings, and require explicit permission covering this action, this destination
and each person's data. If permission is unclear, keep this branch work in local software or files
instead.

1. Create a research tree and choose its privacy/searchability settings. The tutorial's
   unknown-parentage project uses a private, unsearchable tree. Record the focal tester and
   research purpose.
2. Add a useful 23andMe match as an unconnected person or floating branch. Use the tool's
   supported creation route and verify that no unsupported parent/child connection remains.
   The dated demonstration adds a new person from a record or temporarily connects a person
   and then removes only that connecting relationship.
3. Tag the person with provider and focal tester. Retain their match ID/link, amount/unit,
   predicted relationship, available X status and haplogroups, reported surnames/places,
   and useful Relatives in Common in dated notes beside the source observations. [S17]
4. Research their parents and grandparents from records and tree leads. Add other useful
   matches as separate branches and compare documented ancestors. Join a branch when the
   identity and relationship have support; keep competing placements separate.

Keep haplogroups in labeled notes or research fields rather than using them as parent names.
A shared haplogroup or X match alone does not identify a mother. This external tree remains
separate from generated 23andMe placements and reconstruction inputs in recipes 5 and 9.

## Prompt patterns

These are original workflow prompts; supply the worksheet and files they request.

### Choose the next workable comparison

> Given this 23andMe capability sheet, target profile, and sharing states, list the
> comparisons I can perform now. For each blocked comparison, identify the missing
> permission or data field and a concrete next action. Keep unavailable results explicit.

### Read a numeric matrix

> Validate these cluster CSV identities and sample pair values against the supplied checks.
> Rank three useful follow-up matches for researching [named branch]. Explain the choice
> using between-match amounts, verified identities, activity, and available permissions.
> Keep cluster membership separate from segment coordinates and ancestor attribution.

### Prepare a segment import

> Reshape these copied segment rows for [tool]. Preserve the original columns and retain
> focal profile, partner, chromosome, endpoints, units, supplied build, and retrieval date.
> Report any missing required field before creating an import-ready table.

### Audit the preservation packet

> Inventory these files by artifact type: raw genotypes, relatives export, cluster matrix,
> selected matching segments, and ancestry assignments. Identify which match identities,
> settings, permissions, dates, and communications still need a local record.

### Make a branch worklist from archived files

> Given these dated 23andMe segment and match files, identify compatible inputs for a
> known-relative bucket. Preserve the source IDs, tester and date. State the inclusion or
> exclusion rule, validate sample IDs, and label what the resulting membership can establish.

### Audit reconstruction inputs

> Given this Family Tree placement list and the ancestor profile's contributing relatives,
> identify which placements are documented and which depend on a hypothesis. Propose a
> useful verified addition and the before/after fields to save. Keep the reconstruction
> output separate from evidence used to establish the relationship.
