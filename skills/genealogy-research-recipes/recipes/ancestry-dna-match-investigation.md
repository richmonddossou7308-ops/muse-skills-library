---
id: "ancestry-dna-match-investigation"
title: "AncestryDNA: eight practical ways to investigate matches"
summary: "Investigate AncestryDNA matches: closest relatives, shared-match groups, collateral names, notes, tester links and missing match rows."
kind: "platform"
scope: {"platforms": ["ancestrydna"], "tasks": ["AncestryDNA match investigation, Pro Tools Enhanced Shared Matches, colored dots, linked trees, ThruLines, access-dependent gaps or connecting a match to another testing site."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "ANCESTRY-DNA-MATCH-INVESTIGATION-01", "text": "Keep three columns: observed cM, dated label with its origin, and sourced pedigree path."}]
handoff: ["ai-for-dna-research", "ai-for-documentary-records", "dna-match-outreach-staging", "evidence-proof-judgment", "unknown-parentage-wato"]
checked: "2026-11-12"
checked_basis: "Rechecked 2026-11-12"
capabilities: {"browse": ["ancestrydna"], "local_script": [], "extensions": ["browser extension view comparison (optional)"], "data_transfer": ["link", "publish"], "contact": ["contact"]}
router: {"section": "DNA", "group": "DNA testing sites and tools", "order": 45}
---

# AncestryDNA: eight practical ways to investigate matches

## Contents

- Goal
- Access and inputs
- 1\. Find the target through its closest relatives
- 2\. Work a branch with a small anchor table
- 3\. Search collateral names, not just the ancestral surname
- 4\. Put the branch code first; make the dots readable
- 5\. Fix the tester link; search hypotheses with a separate tree
- 6\. Detect a label that already uses your shared-match evidence
- 7\. Recover a missing row through another view
- 8\. Match the person across sites before using segments
- Worked example
- Never delegate
- Reusable prompt

## Goal

Find a target's family even when its own tree is missing, then pursue the connection to your family. The key shortcut is to work the target's relatives in order of **cM to the target**, rather than cM to you.

Read [ai-for-dna-research.md](ai-for-dna-research.md) for cM ranges, endogamy and segment interpretation, and [unknown-parentage-wato.md](unknown-parentage-wato.md) for placement, competing hypotheses and choosing a tester. Use [ai-for-documentary-records.md](ai-for-documentary-records.md) for record retrieval and [evidence-proof-judgment.md](evidence-proof-judgment.md) for the final proof argument.

## Access and inputs

The ordinary shared-match preview shows up to three people without membership; family-history membership unlocks the full list. Enhanced Shared Matches adds match-to-match cM with Pro Tools. That enhanced website view is available in the US, Canada, Australia and UK, as listed in Ancestry's help checked 2026-10-03; Ancestry can change availability without notice, so check the current page.

To see how matches connect to one another, as Andrew Koch suggests [S15 @2026-11-18], open
**DNA → Matches → By cluster** on the Ancestry website for a kit you can already access.
This view is unavailable in the mobile app [S16 @2026-11-18]. An active Pro Tools add-on
and family-history membership are required [S17 @2026-11-18].

**Privacy gate:** <!-- privacy-gate: contact --> Asking a kit manager for a comparison involves living testers' DNA; answer the privacy gate in `SKILL.md` and stage the request through [DNA match outreach staging](dna-match-outreach-staging.md). Obtain a missing comparison from an authorized kit manager when your own access cannot show it.

For an authorized helper, check DNA-result access and access to the needed tree independently,
including whether each intended invitation is accepted and usable. Keep both separate from
the correct tester-to-tree-person link; that link does not grant the helper either permission.
Leave missing access unresolved instead of recommending a higher role. The [2024 sharing example](https://dna-explained.com/2024/02/05/ancestrys-thrulines-and-shared-matches-now-require-a-subscription/)
motivates these separate checks.

Before treating a target's tree as missing, record its DNA-link state and your access
separately. A match can have unlinked trees, each public or private; no DNA-linked tree
does not establish that no tree exists. Inspect an accessible unlinked tree as a lead,
retaining its URL and the person it actually describes. If no relevant tree can be opened,
keep that access gap and continue through the target's relatives. [Ancestry's comparison guidance](https://help.ancestry.com/hc/en-us/articles/53933331053331-Comparing-AncestryDNA-Matches)
documents these categories.

Open an accessible tree itself rather than relying on the match-page view, which can show
only direct ancestors. Open even a one-person tree, and search its full people list for
deceased or non-private collateral relatives and for the tester's birth date, year or
place. If the match's or manager's profile shows other trees, check those too and read any
visible tree name as a surname lead. If the available search reaches a linked private
tree, search it for the surnames your shared matches and hypothesis predict, and record
each surname, result and date. A hit is a lead to document. A miss does not disprove the
line; the tree may simply not reach it. A [2024 Legacy Tree guide](https://www.legacytree.com/blog/genetic-genealogy-proceed-if-a-dna-match-never-responds)
describes these steps.

## 1. Find the target through its closest relatives

**Use when:** the target has no useful tree.

Open Enhanced Shared Matches and sort by cM **to the target**. Start with its highest-sharing relatives, including people far down your own match list. The standard shared-match list still omits a shared match who shares less than 20 cM with you (Estes, 2022-05-12; Ancestry's current help states no figure). Enhanced Shared Matches lists relatives below that floor: Bartlett (2024-07-07) found a relative sharing just **9 cM with him but 1773 cM with his 25 cM target**.

Open those relatives' trees and use obituaries, births and census households to place the target and its parents in the family. Identify a living target only as far as the family question needs: name, parents and place in the family, never its current address, contacts, workplace or online accounts (Living people, in `SKILL.md`). At 1773 cM, the [chart-supported candidates](https://dnapainter.com/tools/sharedcmv4) are full/half sibling, aunt/uncle–niece/nephew and grandparent–grandchild paths. If their trees are also missing, use recipe 3.

Before tracing the target's parents' families, use its documented relatives to choose which side
to search first. Record each close relative's side of the target's family, as its tree and records
show it, and its cM with you. A relative on one side who also shares substantially with you points
the search to that side, as in a [JewishGen endogamy talk](https://www.youtube.com/watch?v=xaa5FcbZYb8).
One who shares little with you, like Ruth in the worked example, identifies the target but not the
side of your connection. Treat the choice as work order, not exclusion: under endogamy a relative
can share with you through another line.

**Privacy gate:** <!-- privacy-gate: contact --> A message to the target's living cousin carries the sender's identity and a family-history question about the cousin's own deceased grandparents. Answer the privacy gate in `SKILL.md` and stage it through [DNA match outreach staging](dna-match-outreach-staging.md) before sending. Keep the target's DNA results and tentative relationships out of the message.

If the target's sparse tree leaves a branch unnamed and you already have an authorized
contact route to a cousin on that branch, ask the cousin for their deceased grandparents'
names, birth years and birthplaces. Use those details to search for records and verify the
cousin's connection to the target separately [S21].

**Output:** the target's identity and sourced parents or grandparents, obtained through a relative whose tree is informative.

## 2. Work a branch with a small anchor table

**Use when:** several matches appear connected to one ancestral branch.

Start with 2–4 anchors whose most recent common ancestor and descent path are documented. Record cM to you, the dated Ancestry label, cM to each anchor, and the proposed ancestral path.

Use Bartlett's (2024-07-19) pass order: very close target relatives first, then relatives above **90 cM to the target**, then those above **about 50 cM**. Repeat from newly identified anchors. Add an anchor when it separates two open hypotheses.

When a match shares with anchors on two related branches, compare its count for each branch with the number of matches you have already identified on that branch, rather than taking the larger raw count. A branch with many identified matches can outvote a smaller one, even for matches that belong to the smaller branch. Treat the proportion as a lead toward the branch to test first, then confirm it with the match's tree and records. The [presenter's example](https://www.youtube.com/watch?v=lH2vBiPOeg0) motivates this weighting.

If a retained custom-cluster run seeded from a documented branch mainly returns branches already
resolved for the question, select one unresolved shared match with an inspectable tree as an
alternate primary. Treat that match as a research target, not a documented branch anchor. Retain
both runs with their seed, supplied cohort/settings and sidekicks actually used, then inspect
returned members' documentary paths. A lower-sharing seed does not establish an older ancestor.

Dyer tried a different match of interest on a line she had already documented. Keep the primary match, chosen range and any sidekick matches with each run so you can tell what the change produced [B49].

Set a custom cluster's range for the generation of the ancestor you are testing. Family
Locket's summary of Ancestry's suggestions gives 90–340 cM for great-grandparents (second
cousins), 40–120 cM for second-great-grandparents (third cousins) and 20–60 cM for
third-great-grandparents (fourth cousins), with 20 cM as the lowest setting [S1 @2026-11-12].
Ancestry's own custom-cluster help gives the same ranges and the 20 cM low end [B4 @2026-11-12].
Choose sidekicks who descend from the same ancestor as the match of interest and share more
DNA than the top of the range [S2 @2026-11-12].

Read a cluster's matrix member by member before assigning members to the cluster's line.
Count each member's filled cells with the cluster's documented members. Treat a member tied
by only one or two cells as weakly attached, and check its tree and records before using it
for the line. When one member is the only link to a subgroup whose own cells are sparse,
treat the subgroup as a likely shared-match chain and work it last. When unexplained members
share mainly with a subgroup already documented to one spouse's family, label them
provisionally with that spouse's family and stop extending their trees for the other
spouse's line. Record each call and its basis as a matrix observation. A blank cell is
“not shown,” never a measured zero (see [section 7](#7-recover-a-missing-row-through-another-view)),
so these calls set work order only. A
[2026 FamilySearch cluster walk-through](https://www.youtube.com/watch?v=D9rSab4b9EI)
motivates these checks.

Orient SideView's initially anonymous Parent 1/Parent 2 split with known relatives. When a tested biological parent matches you, Ancestry labels the split maternal/paternal automatically.

Orient each kit separately. A sibling's or other relative's Parent 1 can be the opposite side from yours, so record the maternal/paternal mapping for every kit you compare, along with the known relatives that established it. Treat a 'Both sides' assignment as a hypothesis, not evidence of double relatedness, until known relatives, shared matches or mapped segments support it. Leave Unassigned matches unplaced. Check cluster sides against documented relatives as well. A cluster review put matches from one documented parental line on both sides [B43]. A 2023 sibling comparison also illustrates why each kit needs its own Parent 1/Parent 2 mapping [B32].
When compiling one parent's match list, also review the Both and Unassigned sets. In one family, the maternal and paternal filters each left out matches labelled Both. The child also had an Unassigned match whom the tested parent recognized as a first cousin’s son [B35]. Record the displayed side label and its origin (provider prediction, user-assigned or unknown; see the label-origin check in [section 6](#6-detect-a-label-that-already-uses-your-shared-match-evidence)) separately from your own side assignment and the evidence for it.
**Output:** a compact comparison table and the next match that distinguishes the competing paths.

## 3. Search collateral names, not just the ancestral surname

**Use when:** the main surname search finds nothing.

Search Ancestry matches for surnames along the descent paths, including spouses who married in, and for birthplaces along those paths (Bartlett, 2024-07-19). A match's married surname can hide the connection that its parent's or grandparent's surname reveals.

Surname and birthplace searches require no membership; viewing tree details does.

When a match's tree names an immigrant ancestor, use records for that person to verify
the birth village and parents. Compare the village's parish at the time of the event
with the documented parishes in your pedigree. Search the nearby branches first and
keep the others open. Carry any unresolved parent link as a hypothesis [S22].

On the branch you are testing, build a generation-by-generation list from parish
marriage and baptism records, including birth surnames. If a generation has no surname
in common with your pedigree, extend the search one generation where records permit
[S22]. Use dates, places and documented parent links to test any surname overlap [S24].

If the match's tree shows a deceased couple without showing how the tester descends
from them, trace both spouses' ancestry and leave the tester's generation open. Keep
parents, grandparents and great-grandparents in play where the evidence allows [S23].

When a shared parish points to a possible connecting family, look for the marriage
act of the couple whose parentage would test that connection [S23]. Record any parents
the act names for each spouse and check those lines against the candidate family [S24].
Keep the connection open if the act is missing or names no parents.

**Privacy gate:** <!-- privacy-gate: contact --> Confirming a tester with a kit manager is contact with a living person about their DNA; answer the privacy gate in `SKILL.md` and stage it through [DNA match outreach staging](dna-match-outreach-staging.md).

Check whom the tree uses as its home person before looking for the tester’s ancestral line. In a reported search it appeared only after the researcher switched from the wife, the tree’s home person, to her husband [B38]. Before adopting the line, confirm the tester with the manager and the descent with records. The home-person setting alone cannot identify the tester.

Treat a settler or diaspora Journey as a lead for a match search, not as evidence that a direct ancestor lived there. One researcher attributed a Tasmania Journey to descendants of an ancestor’s emigrant sibling [B36]. Trace the emigrant’s branch before assigning a residence to the direct ancestor. Where the view is available, filter matches by that Journey and trace their trees to the collateral line that connects. Record the Journey's paternal/maternal label with its date, and separately the side of each tree person it lists. One Journey’s displayed tree people came from both parents’ sides [B33]. Those people come from your own tree, so they do not independently confirm it.
**Output:** specific matches and people to trace back to the candidate couple.

## 4. Put the branch code first; make the dots readable

**Use when:** you repeatedly inspect the same matches.

**Privacy gate:** <!-- privacy-gate: publish --> A match note can name living matches and state a tentative relationship, and the people the test is shared with can read it (next paragraph). Before writing or revising a note about a person who may be living, list who can read the test's notes and answer the privacy gate in `SKILL.md`. Access to the matches, or a tester's permission to analyze them, is not permission to show a hypothesis to those readers. Without that permission, keep the hypothesis in a local file and leave the note unchanged.

Begin each note with the ancestral branch, followed by review date, basis and next question (Bartlett, 2024-07-19; 2025-01-01). Notes hold 500 characters. The owner and invitees can see them; collaborators and managers can edit them.

```text
M16 hypothesis | reviewed 2026-10-03 | basis: Ruth's tree and census
| next: obtain J.K.'s parent birth record
```

Leeds (2023-03-27) documents group dots following palette order rather than the order of assignment. Leeds's eight-group scheme uses the middle row from right to left, **green through yellow**: paternal cool colors appear ahead of maternal warm colors. A reader's comment on that post, dated 2024-12-06, reports that the dots appeared in the order the groups were created, whatever their color [B46 @2026-11-12]. Check the order in your own list. Write a legend linking each color to its ancestral branch.

Put a match in each relevant group. Revisit its note when a tree, record, relative or available view changes.

When evidence changes a group's ancestral interpretation, record the revised claim and basis,
then review the assigned matches against it. Renaming or recoloring alone does not audit
membership. Preserve the matches and independent observations; distinguish reviewed,
unresolved and unsupported assignments. The [group-renaming example](https://whoareyoumadeof.com/blog/create-a-custom-group-of-dna-matches-on-ancestry/)
motivates this check.

For a working group labelled with an ancestral couple, preserve its roster. Record observed
membership in a second group anchored by a documented path through one spouse's line. The
members observed in the first group but outside the second can form a research queue; keep
unreviewed or unavailable membership separate. This is the remainder, not the intersection,
and supplies no proof that the remaining matches descend from the other spouse.
The [couple-group example](https://www.yourdnaguide.com/ydgblog/finding-3xgg-with-dna)
motivates this selection. A documented descendant through an ancestor's other partner can
help focus the anchor question, as in the [half-sibling example](https://www.yourdnaguide.com/ydgblog/half-siblings).

**To isolate one man's line, pair the tester with a match through his other wife.** When the
tester descends from one wife of an ancestor and a documented match descends from another, their
shared matches are the network to search for the husband's line (My Family Pattern, 2026-01-01
[S12]); a half-sibling's descendants carry none of the other spouse's DNA [B57]. Membership alone
does not place a shared match on his line, since it can connect to each tester through a different
family; place it from its tree.

**Output:** a branch you can recognize while scanning a shared list, plus an explicit next task.

## 5. Fix the tester link; search hypotheses with a separate tree

**Use when:** generation counts disagree, or ThruLines supplies no path.

Confirm who actually tested and which tree person the DNA is linked to. A link to the tester's parent or grandparent shifts every generation count (Bartlett, 2026-03-27). The manager can be a different person. Cooper (2023-04-23) explains how linking the correct tree person lets Ancestry propose paths through other members' trees.

The tree's home person is a separate setting and can be anyone in that tree. Do not use
the displayed home person as the tester without checking the actual DNA-to-person link.

Editing a tree leaves DNA matches and cM unchanged; it changes tree-derived paths.

For ThruLines, matching must be enabled, with family-history membership, two-step verification or Apple/Google sign-in, and a linked public or private searchable tree containing identifying details across at least four generations. ThruLines reaches fifth-great-grandparents. A match appears in ThruLines only when that match also has a linked public or private searchable tree in which a common ancestor can be identified. A missing ThruLine can therefore reflect the match's tree, link or searchability, or an unidentified common ancestor; on its own it does not disprove a relationship. Its parent filter uses biological-parent labels in the tree, rather than DNA By Parent.

**When ThruLines misses a match whose linked tree stops at their parents or grandparents, build the
sibling's line down to them.** No tree it searches then joins those people to your ancestor, and
your own tree can supply that link. Do descendancy research on the collateral line you expect, such as your ancestor's sibling, and add
it to your own tree, sourced, down to the match's grandparents; once your tree includes them,
Ancestry can make the connection (My Family Pattern, 2023-09-05 [S13 @2026-11-14]). Southard
likewise advises adding siblings, aunts, uncles and cousins, not only direct ancestors, because
they can become the missing links [S14 @2026-11-14]. Add only people known to be deceased, never
the match or a parent who may be living, and mark a path that appears this way tree-generated
until its descent is documented. It does nothing for a match with no linked tree.

For an unplaced DNA match, open available member-tree hints with **Review** on the Ancestry
website [S20 @2026-11-20]. Follow the hints to sketch a path to a possible common ancestor
in a separate local working tree [S19 @2026-11-20]. According to Rachel Christian, this
use of hints calls for follow-up research [S18† @2026-11-20]. Keep each link provisional
until independent records support it.

**Privacy gate before relinking:** <!-- privacy-gate: link --> A separate, labeled tree is not by itself a
privacy safeguard. Before changing the DNA link or searchability, inspect the candidate
people, notes and tentative relationships against the actual visibility/searchability
controls, and answer the privacy gate in `SKILL.md`. Do not make a sensitive
hypothesis searchable just to obtain suggestions. If that disclosure is not explicitly
approved or its scope cannot be checked, leave the current link unchanged and keep the
hypothesis local and unlinked.

Only after that privacy decision, for an unresolved ancestral path:

1. Preserve the evidenced tree and record the original DNA-to-tree link.
2. Put one candidate lineage in a separate, labeled research tree and link your test to **yourself as the actual tester** there.
3. Allow up to 48 hours after each change. Save newly surfaced candidates, their cM, proposed descents and the hypothesis that generated them.
4. Repeat for another hypothesis, then restore the original link.

Bartlett’s speculative tree change produced 31 new ThruLines candidates sharing 6–30 cM [B22]. Keep the tree change and the resulting candidates together so none is counted as independent evidence for the change. Independently document candidates' descents, check the recorded cM against the relationship-range reference, and compare those sourced placements under the competing hypotheses. Mark paths supplied only by the research tree “tree-generated.”

**Privacy gate:** <!-- privacy-gate: contact --> Writing to a match for records, photos and stories is contact with a living person; answer the privacy gate in `SKILL.md` and stage it through [DNA match outreach staging](dna-match-outreach-staging.md).

Do not drop a match whose descent from the common couple is documented just because it shares under 15 or 20 cM. True distant cousins often share one small segment (Bartlett, 2026-11-04). Make two separate decisions: whether to contact the match for records, photos and stories, and whether its segment counts as evidence. A small match can be a records lead even when its DNA cannot support the placement. Sort your documented matches by cM to see how many a proposed cutoff would discard.

When a suggested path runs through a match's parent who has also tested, compare both kits' amounts with you. First mark whether each figure is Ancestry's weighted headline or the unweighted amount, and compare the unweighted amounts. A small figure reported for a single match needs the same check. If the child still shares more than the parent, mark the path doubtful and keep three explanations open: a reporting or measurement difference, an incorrect path, or DNA from another source such as the other parent or another relationship. Check segments and shared matches before building out descendants on the strength of a green leaf. The [Gordon-line example](https://www.youtube.com/watch?v=nffEfpOI_k8), [parent/child example](https://www.youtube.com/watch?v=xv62kjXVi3g) and [small-match example](https://www.youtube.com/watch?v=EHUmd1Sfmn8) motivate this check.

Before treating a suggested ancestor's displayed match count as support for an older link,
inspect the available paths by child. Keep a row for each identified match and proposed
descent, distinguishing paths through your already-known ancestor from paths that might
independently check that ancestor's parentage. Preserve unknown paths, dependent testers
and possible additional relationships; a different child label alone does not establish
independent evidence. If the available view reaches one generation higher, compare those
paths too: support for the wider family does not select the particular child through whom
you descend. Southard's [2020 worked example](https://www.youtube.com/watch?v=em_dMWtbJ-s)
shows why the headline count can be misleading. Document each proposed link before
promoting it.

Treat a ThruLines “half” relationship as a reading of the trees. A JewishGen presentation traced such labels to a contributing tree that recorded only one parent [B52]. Before
recording a half relationship or a second partner, check whether your tree and the trees on the
path record both spouses of the common couple. Resolve the couple from records and keep the half
and full alternatives open.

For a proposed ancestor, compare the ThruLines child list with the children named in records. In a 2022 comparison it displayed five children of a third-great-grandfather although the researcher had documented eleven. The display followed paths in participating testers’ linked trees [S3 @2026-11-12], [S4 @2026-11-12]. Build the
sibling set from records, and treat the missing children's lines as places to look for
untested descendants when choosing a tester (see
[unknown-parentage-wato.md](unknown-parentage-wato.md)).

**Output:** a verified tester/link statement and a candidate comparison for each hypothesis.

## 6. Detect a label that already uses your shared-match evidence

**Use when:** an Ancestry relationship label is being used to support a placement.

**Never count a shared-match-informed prediction as independent support for a placement derived from the same graph.** Larkin's 2026-07-24 account identifies the affected range as **~650–2200 cM**, including half-siblings, aunt/uncle/niece/nephew, grandparent/grandchild, first cousins and great-aunt/uncle or great-grandparent relationships.

Before treating a displayed relationship as Ancestry's prediction, check its origin.
A user-assigned relationship replaces the general prediction in the owner's match
list; manually assigned or changed parental-side labels carry a user-made indication.
Record the kit, view, date and label origin (provider prediction, user-assigned or
unknown), preserving any visible indicator. Treat a manual entry as a user's
assertion and retain its evidential basis where known; if the capture omits its
origin, leave it unknown. See [Assigning Relationships](https://help.ancestry.com/hc/en-us/articles/53933287432211-Assigning-Relationships-to-AncestryDNA-Matches)
and [Matches by Parent](https://help.ancestry.com/hc/en-us/articles/53933348047251-Matches-by-Parent).

In the match list, open the relationship link to see the other possible relationships
and their estimated likelihoods [S26 @2026-11-22]. Compare those alternatives with
the documented generations before assigning a cousin degree [S25 @2026-11-22].

Before mapping an Ancestry amount to a relationship, record the weighted headline, unweighted amount, segment count, longest segment, kit and view date. If the longest segment alone exceeds the headline, mark it possibly reduced by weighting. If a figure still looks low for a documented path, use the match-to-match view to find the match's close relatives and compare your and your tested relatives' sharing with them through the same line; consistently larger amounts make the low figure doubtful, not the path. Keep the low figure recorded as observed and check the relationship range against each figure separately. The [Timber-weighting discussion](https://genarchivist.net/showthread.php?tid=576) and a [match-to-match comparison discussion](https://genarchivist.net/showthread.php?tid=137) motivate these flags. Close relatives inherit different segments; the sourced pedigree decides the relationship.

Pair the longest segment only with the unweighted amount, because Ancestry reports it before
Timber weighting. A [JewishGen talk](https://www.youtube.com/watch?v=0hGonlNLinM), citing
Ancestry's white paper, says the segment count is unweighted too. Compute an average segment
length as unweighted amount ÷ segment count, and label it so. Dividing the weighted headline by the count understates the average and mixes two
measurements.

At 90 cM or more, do not flag a match as possibly reduced by weighting or adjust its total.
Kessler found the weighted and unweighted figures always equal from 90 cM, and the unweighted
figure usually larger below it; Estes likewise reads Timber as removing segments only from
matches under 90 cM [S5 @2026-11-12], [S6 @2026-11-12]. Ancestry's help page on unweighted
DNA gives no threshold [B12 @2026-11-12].

Keep three columns: observed cM, dated label with its origin, and sourced pedigree path. Include half and full alternatives when considering a relationship (Bartlett, 2026-03-27). A changed label belongs in the label/date column; inspect changed measurements, records or tester identity before revising the documented pedigree.

**Output:** a comparison table distinguishing user assignments from vendor predictions, with affected predictions marked “shared-graph-informed.”

## 7. Recover a missing row through another view

**Use when:** a relative is absent from a shared list or cluster.

If the initial match list yields only distant candidates, date the observation and
revisit the same kit later [S22 @2026-11-22] [S27 @2026-11-22]. Use **Filter → New →
Apply filters** to inspect recently added matches, then clear the filter to review the
full list [S28 @2026-11-22]. Treat a newly displayed closer label as a lead and check
the relationship as in [section 6](#6-detect-a-label-that-already-uses-your-shared-match-evidence).

Standard Matches by Cluster uses **65–1300 cM** to the tester as its window and excludes closest relatives, inter-match links below 20 cM and SideView-unassigned matches.

For a 25 cM target below the standard window, set a **custom cluster's search range to 20–60 cM**, select the target as primary, and add up to four sidekicks shared with it. Save the selections and returned rows. Sidekicks already within the chosen range need not be added separately.

Inspect a missing pair from another authorized kit's perspective (Estes, 2022-05-12).

A match seen before September 2020 that shared under 8 cM after Timber can be missing now for
that reason alone. AncestryDNA's 2020 update reported only matches of 8 cM or more after Timber
and removed the smaller ones at the end of August 2020, apart from matches the user had
messaged, given a note, starred or put in a group [S7 @2026-11-12], [S8 @2026-11-12]. Its absence neither confirms nor
disproves the relationship.

Do not read a documented relative's blank cluster cell or missing shared-list row as sharing below the displayed floor. Forum participants observed known relatives absent from thresholded displays and reported cases in which Timber reduced the sharing used for a threshold [B37], [B40]. In one pair, 51 cM before adjustment became 19 cM afterward, below a 20 cM shared-list floor [B40]. Where you manage one kit of the pair, open the direct comparison and record weighted and unweighted totals, segments, longest segment, kit and date; a longest segment larger than the weighted total signals reduction. A shared-view 'unweighted' line can repeat the weighted figure, as reported in one comparison [B39], and two kits of one person can differ, so record each kit separately.
If an extension-modified browser view hides a known row or saved group, compare the same
authorized account, kit and filters in an available unmodified view. Retain the observed
row/group differences before concluding removal or a failed save; reappearance does not
identify the cause. The [2020 rendering example](https://genealem-geneticgenealogy.blogspot.com/2020/07/greetings-this-email-is-only-for-those.html)
motivates this comparison.

When a supplied cluster grid and its dropdown lists differ, preserve both with the kit,
retrieval date and selected parental view. Record each person's listed groups separately
from the cross-group cells actually visible in the grid; retain discrepancies and multiple
observed associations rather than forcing one group per person. If the grid is unavailable,
mark those associations unverified. The [2025 example](https://dna-explained.com/2025/07/10/how-to-use-ancestrys-new-match-clusters-and-what-they-mean/)
motivates this comparison. Check saved manual tags against the recorded observations; neither
tags nor cross-group cells establish an ancestral path.

If the clusters show only as dropdown lists with no grid, count their members before marking
associations unverified. Ancestry's July 2025 announcement, as Seaver quotes it, says the grid
is not shown above 100 clustered matches [S9 @2026-11-12]. Estes saw the message "Chart view is
available for clusters of 100 matches or fewer" and got a grid by selecting Maternal or
Paternal, where that side's clusters had 100 members or fewer [S10 @2026-11-12]. Record which
view the grid came from.

A match in the clusters of both grandparents on one parent's side most likely descends from
both of them: a first cousin through that parent's sibling, or that cousin's descendant.
Pedigree collapse can also put a match in several clusters [S10], [S11]. Read it as a
closer relative or a doubled line, not as a clustering error, and do not use it to tie either
cluster to one grandparent: Leeds notes that a match who shares two grandparents with you
merges their clusters [S11].

**Output:** a recovered observation with its kit, view, filters and date, or a request naming the missing tester pair. An absent row is “not shown,” never a measured zero.

## 8. Match the person across sites before using segments

**Use when:** another site's segment data is offered for an Ancestry match.

**Privacy gate:** <!-- privacy-gate: contact --> Asking the tester or kit manager to confirm identity is contact with a living person; answer the privacy gate in `SKILL.md` first.

Compare the tested person's name or initials, manager, tree people and overlapping matches (Bartlett, 2022-07-06). Confirm identity through documented test-registration/upload provenance or the tester/kit manager. Compare Ancestry's **unweighted cM**, the amount before Timber, with the other provider's total, rather than using Ancestry's weighted headline (Larkin, 2021-06-05; updated 2022-03-29).

Keep the attachment record with the provider, private kit reference, date and who confirmed identity. Attach segment data only after that confirmation.

Ancestry has no chromosome browser: its Painter shows ancestry regions rather than match segments. Its download is a genotype text ZIP, not a match-list export, and it accepts no outside DNA uploads.

**Output:** segment evidence tied to a verified tested person on the other platform.

## Worked example

**Invented people and records; the 25, 9 and 1773 cM observations are reported by Bartlett (2024-07-07).**

Ada's 25 cM target J.K. has no tree. Ruth shares 9 cM with Ada but 1773 cM with J.K. Use Ruth's pedigree to construct J.K.'s family.

In this fictional case, Ruth and J.K.'s mother are full siblings. Ruth's tree, birth and household records provide the parents' names, allowing Ada to construct both sides of J.K.'s missing pedigree. Searching paternal collateral surnames finds another descendant with a usable tree. Records establish that Ada and J.K. are both great-great-grandchildren of the same ancestral couple, descending through different children; J.K.'s path runs through his father.

**Result:** Ruth is J.K.'s full maternal aunt, consistent with 1773 cM. Ada and J.K. have a documented third-cousin path through J.K.'s father, consistent with 25 cM in the [Shared cM Project chart](https://dnapainter.com/tools/sharedcmv4). The pedigrees identify their common ancestral couple. Use the close relative to identify the target, then trace both parental families for your own connection.

## Never delegate

- Inventing cM probabilities or relationship ranges: use the linked DNA-range/WATO recipes.
- Calling an Ancestry shared-match group or ThruLine segment triangulation.
- Attaching another site's segments to an unconfirmed profile identity.

The human views membership-gated trees, requests comparisons and confirms who tested.

## Reusable prompt

```text
Investigate this AncestryDNA target using my captured rows, notes and records.
Sort relatives by cM to the TARGET. Find its informative relatives and build
its family from records. Make a small anchor table, search collateral names,
and give the next identifying query. Check the tested person and linked
tree person. Mark labels that reuse shared-match evidence. For a missing
row, name the exact pair and another authorized observation route.
Keep observed cM, dated labels and sourced pedigree paths separate.
Do not invent probabilities or claim Ancestry segment triangulation.
```
