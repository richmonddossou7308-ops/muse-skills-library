---
id: "xdna-phasing-judgment"
title: "X-DNA and Visual/Parental Phasing — where confident-sounding analysis silently goes wrong"
summary: "Judge X-DNA matches and visual or parental phasing: what a segment, X match or phased map can confirm or rule out."
kind: "judgment"
scope: {"platforms": [], "tasks": ["\"is this X-DNA match trustworthy\", \"what's the minimum X cM threshold\", \"phase my kit against a parent or siblings\", \"half-sister or aunt\", \"does this X match rule out a father\", reconstructed-kit quality, artificial homozygosity, or interpreting matches to a synthetic kit."]}
privacy: "genetic-third-party"
gates: ["privacy-transfer"]
guardrails: [{"id": "XDNA-PHASING-JUDGMENT-01", "text": "**Ban invented small-segment statistics.** Any false-positive-rate or chance-match number must be attributed to a specific company/study (23andMe 2014, AncestryDNA 2020, FTDNA's Family Finder Matching 5.0) — never a smoothed or averaged figure presented as a universal law."}]
handoff: ["dna-comparison-controls", "dna-match-outreach-staging"]
checked: "2026-11-06"
checked_basis: "checked 2026-11-06"
capabilities: {"browse": [], "local_script": [], "extensions": [], "data_transfer": ["third-party-tool"], "contact": ["contact"]}
router: {"section": "DNA", "group": "DNA reasoning", "order": 42}
---

# Recipe: X-DNA and Visual/Parental Phasing — where confident-sounding analysis silently goes wrong

## Contents

- Goal
- The mental model (get this right or everything downstream breaks)
- What to trust vs never fabricate (six failure modes)
- Prompt-craft (how to keep an assistant honest here)

## Goal

Given a small DNA segment, an X-DNA match, a chromosome map from visual/parental phasing, or a reconstructed ancestor’s genotype, state precisely what it can confirm or eliminate about a relationship — and refuse the six places confident-sounding analysis is actually fabrication.

The X inheritance rules here concern ordinary 46,XY/46,XX **non-PAR** inheritance.
Pseudoautosomal regions can recombine between X and Y; identify them using the
input's genome build. Establish both tests' usable interval coverage and the tool's
reporting scope before interpreting absence. A missing raw block, an interface
without X matching and a completed negative comparison are different observations.
AncestryDNA and MyHeritage show no X matches at all, so a missing X match there is
not an observation. Use [DNA comparison controls](dna-comparison-controls.md) for
those checks, its
[X reporting table](dna-comparison-controls.md#establish-what-could-have-been-observed)
for how each service reports X, and its primary-source register for the PAR and
platform boundaries.

## The mental model (get this right or everything downstream breaks)

X-DNA's restricted inheritance (no male-to-male transmission) is a genuinely powerful **hard constraint** — it can definitively rule a path *out*. But it is a far weaker **confirmation** tool than a model assumes: low SNP density inflates false-match risk, the field has no single agreed cM floor, and being *consistent* with the inheritance rule is not the same as being *caused by* the hypothesized ancestor. Visual phasing is a genuinely powerful data-reduction tool bound by one hard mechanical rule almost no model knows to check. And underneath both sits the small-segment problem: real, *divergent*, company-specific false-positive data that a model will confidently paper over with one clean invented number instead of reporting the actual spread. The unifying failure isn't ignorance of the 101 mechanics — models recite those fluently — it's that fluency gets substituted for the messier, disputed, source-specific reality underneath.

## What to trust vs never fabricate (six failure modes)

### 1 — Small-segment false-positive rates: cite the real, divergent numbers — never invent a round one

There is **no universal definition of "small segment"** — Bettinger's own analysis explicitly notes people mean anything from ≤5 cM to <10 cM, and states 8 cM as *his* working cutoff for the piece while flagging segments up to 10 cM as still problematic. A model asserting one fixed threshold as *the* definition is already fabricating false precision.

The real, company-specific figures — genuinely different methodologies, not one curve:

- **23andMe** (peer-reviewed, 2014, trio-concordance against tested parents): ~70% false at 2 cM, ~15% false at 6 cM.
- **AncestryDNA** (matching white paper, 2020, same trio-concordance method): 50% false at 6 cM, ~30% at 7 cM, ~15% at 10 cM.
- **FamilyTreeDNA** ("Family Finder Matching 5.0" white paper, simulated-pedigree ground truth, not trio data): ~20% false positive rate at 6 cM, which is why FTDNA settled on 6 cM as its reporting floor while explicitly acknowledging many 6–7 cM segments are still false.
- **Anecdotal replications**: Bettinger's own 2017 parent-comparison found 32% of 16,193 AncestryDNA matches unshared with either parent (60% of those <7 cM, 95% <10 cM); Debbie Kennett independently found 36% on the same kind of comparison.

A separate, related but **distinct** statistic shows up in FTDNA's own "Tie-Breaker" class: the class assigns a random-match probability of about 20% at 6 cM, and about 2–3% for a 9–10 cM overlap in its fifth-cousin-type example. This is presented as a *theoretical* random-match probability, not the *empirical* false-positive rate above — the two numbers land in a similar ballpark at 6 cM but measure different things (ground-truth trio/simulation concordance vs. population-genetics chance-of-IBS). Don't collapse them into one number as if they're interchangeable.

**None of the following rescues a small segment**, per Bettinger's explicit debunking — and a model asked "does X make this small segment more trustworthy?" should say no to all four:

- **Triangulation** — no evidence it raises validity; a triangulation group can itself be built from close relatives who form one leg, not independent legs, or from segments that are simply old and shared community-wide.
- **An overlapping large segment held by a relative** — this only means the *relative's* segment is real; it says nothing about your own smaller one.
- **SNP density within the small segment** — conceptually plausible, no evidence supports it.
- **Finding a shared ancestor with the match** — sharing recent ancestry and sharing a specific segment are not the same fact; with thousands of sub-10 cM matches, you will *always* be able to find some shared ancestor with almost anyone in a large database — that is not evidence the specific segment came from them, and even a *valid* 7 cM segment can be 10–20 generations old, i.e. genealogically inert either way.

The one genuine exception: a small segment at the **very end of a chromosome** (a recombination hotspot) in a **very close relative comparison** (e.g. grandparent–grandchild, directly or via visual phasing) is much likelier to be real — these small end-segments don't form in the chromosome interior.

**Locate the overlap within a pile-up region.** A region shared widely in a population is a poor discriminator of a recent common ancestor. In a FamilyTreeDNA demonstration, a paternal group overlapped across 42.3 cM. The presenter considered setting that segment aside because part of it coincided with a known pile-up [N9]. Mark its boundaries and check for an informative overlap outside the region before interpreting the full 42.3 cM.

**Inspect everyone matching the interval.** Compare all matches on the segment with the target group and a pile-up map. A forum researcher set aside most chromosome 22 matches after this check and retained leads that extended beyond the pile-up and triangulated [N15]. Record both observations. Triangulation within a common region alone cannot identify the population or ancestor.

**Compare the vendor total with the sum above a stated cutoff.** Use the match’s segment table, note whether X is included, and retain the vendor total, cutoff and filtered total together. In a Jewish endogamy demonstration, a 10 cM cutoff reduced totals above 100 cM to below 40 cM [N13]. Use that change to prioritize leads. A filtered total is not calibrated for a relationship prediction.

### 2 — Phasing yourself does not rescue an unphased match's false positive

Phasing (via a tested parent, SideView-style match alignment, or population-genetics phasing) reduces pseudosegments **on your own side**, but Bettinger explicitly rejects complete removal as a guarantee. Resolving your own phase also does not resolve the match's phase: a segment valid on your side can still match an apparent sequence assembled from both of the other person's chromosome copies. A model that reasons "I tested a parent / phased myself, so any small segment I still match on is now trustworthy" is fabricating a guarantee the mechanism doesn't provide, on **either** side of the comparison.

This generalizes cleanly to X-DNA, where pseudosegment risk is a **joint, pairwise property of both people's sex** — not something either side fixes alone:

- **Male–male X comparisons** are lowest risk: a male's single X, non-recombining with the Y, cannot itself form a pseudosegment on either side.
- **Male–female** comparisons carry the female side's pseudosegment risk (her two X copies, usually unphased) but not the male's.
- **Female–female** comparisons carry the *highest* risk — both sides can weave between unphased maternal/paternal X copies.

So "is this X match trustworthy" depends on *whose* X chromosomes are being compared, not on whether you personally phased.

**Privacy gate:** <!-- privacy-gate: third-party-tool --> Rerunning a comparison in a phased-haplotype tool sends the tester's raw DNA, and the match's data, to another service; answer the privacy gate in `SKILL.md` first.

**Check an ancient or historical-sample match against tested parents.** These vendor matches usually rest on one small segment. Before reading one as inherited, record which parents or close relatives were compared and whether either parent shows the same sample match on that segment. If neither parent carries it, treat it as a probable pseudosegment, as a [historical-match discussion](https://genarchivist.net/showthread.php?tid=662) argues. If an unphased identity-by-state result can be rerun with a phased-haplotype tool, treat a segment that only the unphased method finds as suspect, as an [ancient-DNA matching comparison](https://genarchivist.net/showthread.php?tid=1285) reports. A segment a parent carries is still not evidence of descent from that sample (section 1). Neither thread gives a measured false-positive rate.

**Screen any small match against tested parents on the same interval.** When one or both parents tested at the same company, check each small match against them segment by segment, not by list membership. A parent who shares the same interval with the match makes that parent's side the candidate side for your segment, not an assignment. An unphased comparison does not show that the parent's matching copy is the one you inherited: the parent's hit can lie on the copy you did not receive while your overlapping hit comes from the other parent or is identical by chance. A false match of yours can also be one the parent shares (Bettinger, 2017-01-06 [N27 @2026-11-12]). FamilyTreeDNA's own parent buckets are built from phased blocks between relatives, not from shared-match lists (Dyer, Family Locket, 2021-08-07 [N25 @2026-11-12]). A match who appears on a parent's list through a different segment does not clear yours, although FamilyTreeDNA's 2025 Matrix article treats any appearance on a parent's list as descent (Rowe-Schurwanz, FamilyTreeDNA, 2025-02-13 [N24 @2026-11-12]). Start the documentary search on the candidate side, but record the side as assigned only after phasing against the parents or other transmission evidence places the segment there. A documentary link found only on the other side conflicts with the screen; resolve it with that evidence before you accept either side (Kennett, 2020-09-01 [N26 @2026-11-12]). With both parents tested, a small match that neither parent shares is probably false (see section 1's parent comparisons). Do not turn that into a delete rule: a parent's test can miss a real match, imputation or unread positions on either test can create or hide one, and in Estes's MyHeritage comparison two whole-genome matches of 47 and 49 cM matched neither parent (Bettinger, 2017-01-06 [N27 @2026-11-12]; Estes, 2026-02-19 [N28 @2026-11-12]). A segment a parent carries can still be false on the match's side (above).

**Check overlapping matches with documented sides against each other.** One overlapping match whose documented common ancestor puts it on one parent's side raises no conflict, and neither do two on opposite parents. Two on the same parent's side should match each other over the overlap, because both then match the copy you inherited from that parent (Kessler, Behold Blog, 2022-05-18 [N32]); two matches who overlap you but do not match each other sit on different copies (Estes, DNAeXplained, 2013-06-21 [N33]). When two same-side matches are compared and do not match each other there, flag the segment instead of assigning both to that parent: one segment may be false, one documented ancestor may be wrong, or one match may connect through a second path, and endogamy breaks the expectation. Before flagging, rule out a comparison that was never run and an overlap too small to pass the comparison's threshold.

**Use a relative from the untested parent's side.** Compare each autosomal segment with the tested parent and look for positive evidence on the other side from a relative documented to connect through that side [N35] [N21]. In an unknown-father search, set aside segments assigned only to the mother and leave the other segments unassigned until there is positive evidence on the father's side [N23]. Retain the match for review if other segments could come through the father.

**Use known relatives when neither parent has tested.** Compare the same interval with an aunt, uncle or cousin whose connection is documented through the side you need to identify [N35] [N21]. Use a full sibling's matches to find additional leads, then check those leads against relatives whose relationship goes through one side [N21]. With only shared-match lists, record candidate sides and leave segment phase unresolved.

**Use a confirmed half-sibling to look for matches through the shared parent.** Compare the tester, the half-sibling and the match on the same interval [N35] [N21]. Use a triangulated segment as evidence for the shared parent's side after checking for other documented paths. Leave the side unresolved if the only evidence is a shared-match listing or if the half-sibling could share the segment through another line [N21].

**Privacy gate:** <!-- privacy-gate: contact --> A private test request goes to the prospective tester and discloses the sender's identity and the recipient's own possible relationship. Answer the privacy gate in `SKILL.md` before sending.

If a new test would resolve a specific gap, stage a private request to test through [DNA match outreach staging](dna-match-outreach-staging.md).

### 3 — The mechanical visual-phasing rule most models don't know

In visual phasing (comparing 3+ siblings' recombination points to assign chromosome segments to grandparents), there is a hard structural rule: **a full-match segment (green) can never directly border a no-match segment (red), and vice versa.** Every green or red segment must be flanked by a half-match (yellow) segment on both sides, except at the absolute start or end of the chromosome — because a transition from "both chromosomes match" to "neither matches" without an intermediate "one matches" state is genetically impossible. A model validating or auto-completing a phasing chart that ignores this rule will produce an internally impossible map. A related mechanical gotcha from the same source: downloading "half-match" segments already **includes** all full-match segments (every full match is by definition also a half match) — they're not two disjoint sets to sum.

**Place each crossover from all three comparisons, and check its position against the colours.** A sibling's crossover changes the colour in the two comparisons that include that sibling while the third stays the same; assign it to the sibling common to the two changing pairs (GEDmatch, Visual Phasing Part 1, 2022 [N30]; Bettinger, 2016 [N20]). A change in only one pair, a section that is partly yellow and partly green, or crossovers of two siblings close together needs a closer look before you mark anything (Kessler, Behold Blog, 2022-05-20 [N29]; [N20]). GEDmatch lists start and end positions for the half-identical regions, and the fully identical ones take an extra step (Bettinger [N20]); check every listed boundary against the diagram before you mark a crossover there. In Kessler’s example, the table omitted a fully identical region visible in green, which obscured the distinction between two crossovers [N29]. Reconcile the table and diagram at both ends of such a region.

Compare a whole paternal chromosome with independently identified relatives before assigning it to one grandparent. In Ross’s family, his siblings, paternal aunt and grandmother helped him assign the paternal copies of chromosomes 15, 21 and 22 to his paternal grandfather [N8]. Report the result per chromosome and parental copy.

**Use a phased map to choose a match's side.** Suppose a match segment crosses a point where the tester's paternal copy recombines, but the maternal copy has no breakpoint there. Then treat the maternal side as the candidate (and the reverse case the paternal side), and keep inheritance through the other side's grandparents open where multiple ancestral paths are possible, until transmission evidence resolves the assignment. [GeneaVlogger's demonstration](https://www.youtube.com/watch?v=Spc5UugzRUo) motivates this step. Record it as an inference that depends on the phasing, not as an observation. It assumes the breakpoint is correctly placed and the segment is real. A pseudosegment (section 2) or imprecise coordinates near the breakpoint can mislead. The source gives no measured probability for two segments, one from each side, meeting at that point.

**A terminology trap to flag separately**: "phasing" a kit against a *mother's* kit (e.g. GEDmatch's Phasing tool, which produces a binary maternal/paternal composite from a child+parent pair) is a **different** mechanism from both sibling-based visual phasing and from Lazarus reconstruction (which rebuilds a *deceased ancestor's* genome from multiple tested descendants/relatives, not a parent-child binary split). None of these three assigns segments to all four distinct grandparents on its own — only sibling-based visual phasing does that, and even then naming which grandparent each segment group belongs to needs matches to cousins ([Bettinger, part 1](https://thegeneticgenealogist.com/2016/11/21/visual-phasing-an-example-part-1-of-5/)).

A tested parent is still worth using, for a different reason. A direct comparison of each sibling with the mother is half-identical along its whole length, so by itself it marks no recombination point. Her kit does help resolve which allele each sibling received from her and which from the other parent, wherever the genotypes are informative; where mother and child are both heterozygous, the origin at that marker stays unresolved. Segments shared by full siblings mix both parents' sides unless the kits are phased ([DNA Painter FAQ](https://dnapainter.com/help/faq)), so phased kits let sibling comparisons be read separately for each side; [Perl](https://dnapainter.com/blog/common-segment-generator/) describes a "turbo" visual phasing with both parents tested. Her kit does not by itself say which sibling carries a given crossover, and it does not assign her segments to her own two parents: that needs further siblings or relatives such as cousins, an aunt or uncle, or a grandparent. A match who shares DNA with a sibling but not with the mother is not automatically on the other parent's side either; the match can be identical by chance ([Estes](https://dna-explained.com/2016/04/06/concepts-parental-phasing/); section 2). A model asked to "phase" a case should first establish which of these two different techniques is actually available (parent-child vs. 3+ siblings, optionally + an aunt/uncle/grandparent to fill gaps) before promising either binary-parent isolation or four-grandparent assignment.

**Name the phased groups from cousin matches on one grandparent per side.** Visual phasing gives each parent's two copies neutral labels (f1/f2, m1/m2). Take the siblings' segments shared with cousins documented to connect through one known grandparent, such as second cousins on the father's father's line: the label those segments fall on is that grandparent, and the other label on that side is the other grandparent by elimination. For each identified grandparent, retain the cousin’s documented line and the segments that support assigning the label [N31]. Kessler used second-cousin segments of at least 15 cM for this comparison [N29]. Use cousins who connect through that grandparent only, since pedigree collapse, endogamy or a second relationship can put their DNA on the other label. Where cousins on the other grandparent have tested, use them to check the assignment, and investigate any segment that lands on the other label (a mislabel, a second relationship or a false segment) instead of letting the majority decide.

**Trace a double first cousin's segments through both relationships.** Record both paths and use parental phasing to identify the matching parental copy at each autosomal interval [N34] [N23]. Record both copies if both are supported. Before naming a grandparent, place the interval on a phased map whose labels are backed by relatives documented through one grandparent line [N31] [N21]. Where the evidence resolves only the parent, retain that assignment and leave the grandparent open.

### 4 — Misapplied X-DNA elimination logic on a real discriminating case: half-sister vs. aunt

The transmission rule first: a daughter inherits her father's non-PAR X copy, while
a son receives his non-PAR X through his mother. A partial browser display is not
itself proof that either rule was violated: verify exact tests, usable interval
coverage, call quality and comparison settings before treating a measured
incompatibility as evidence against parentage. A real father–son X match can arrive
through a relationship between the father and the son's mother; it is not
father-to-son X transmission. Conversely, a daughter inherits her father's non-PAR
copy regardless of additional parental relationships. Keep transmission, observed
matching and attribution separate, and correlate consequential findings with the
autosomal evidence. See the comparison-controls primary sources H4, H6 and P1.

For two women sharing roughly 1,600–2,000 cM, compare the specific half-sister and aunt–niece hypotheses. Cooper describes a presumed aunt who might instead have been her niece’s maternal half-sister [N5]. Two daughters of the same father inherit his non-PAR X copy. Both hypotheses in Cooper’s case involved maternal transmission, where recombination is possible. Substantial X sharing alone leaves both relationships open.

What actually discriminates the maternal case, absent a clean X answer:

- **Privacy gate:** <!-- privacy-gate: third-party-tool --> Running both testers' kits through a GEDmatch comparison exposes two living people's DNA and their living matches; answer the privacy gate in `SKILL.md` before using the tool.
- **Close matches seen in only one kit.** Use GEDmatch’s “Match Both or 1 of 2” comparison to identify close matches unique to the presumed aunt. Trace their lines to distinguish relatives of a proposed half-sister’s other parent from relatives of the shared family [N5]. Record the tested relatives and visibility limits before interpreting an absence.
- **Matches on documented ancestral lines.** Compare how much each tester shares with several relatives on the same documented line. A niece is one generation further from an aunt’s ancestors; individual totals can vary under either hypothesis. Use the observed pattern with the documented relationships [N5].
- **Missing comparison relatives.** Endogamy or related parents can put the same matches on both sides. A poorly represented parental branch may yield no close comparisons at all. Cooper suggests looking at differences in ethnicity estimates in that situation [N5]. Treat a difference as a lead for identifying that parental line; it cannot distinguish aunt from half-sister on its own.
- Note also: ~10% of third cousins won't share enough DNA to register as a match at all (recombination), so an *absent* expected match on one side isn't automatically informative either.

**A second, related trap**: an X-DNA overlap that is *mechanically consistent* with the hypothesized inheritance path (doesn't violate the male-blocker rule) is **not proof** it came from that path. FTDNA's own tutorial flags exactly this: an X overlap that fits the inheritance pattern but traces to an apparently unrelated tree branch may signal either a linking mistake or a genuine *second* true relationship (common in endogamous or Ashkenazi-Jewish contexts) — the elimination logic is airtight as a **veto** (violates the rule → impossible), but its absence is not itself **confirmation**.

**Do not check X sharing against autosomal sharing as a ratio.** A first cousin's X and autosomal amounts may look proportional to each chromosome set's length, but more distant matches need not: autosomal DNA from a given ancestor can drop out within a few generations, so a sizeable X segment beside little or no autosomal sharing is not by itself an inconsistency, nor is it evidence of a recent relationship. An [X-versus-autosomal proportion discussion](https://forum.molgen.org/index.php/topic,3315.0.html) motivates recording the two as separate observations. Neither direction validates the other: a relatively large X segment still needs the pair-sex and density checks in sections 2 and 5, and the thread gives no figures or threshold.

### 5 — The X-DNA cM threshold: real, sourced disagreement — never state one confident number

Even within the same company's own materials, the cited "minimum reliable X cM" varies by a factor of ~4 depending on *purpose*:

- **10 cM on a single segment** — the floor given in a [2026 FTDNA presentation](https://www.youtube.com/watch?v=EOMIlP8fvB4). FTDNA's current [X-Matches help](https://help.familytreedna.com/hc/en-us/articles/9134064538895-X-Matches) (edited 2026-01-06) publishes no minimum X cM. It says X cM do not count toward overall shared cM, and that a match appears only when it meets the autosomal minimum (X not counted), so an X match is only ever shown alongside a qualifying autosomal match.
- **A ~2× X-to-autosomal equivalence** — the same FTDNA presentation states a 15 cM X segment is "approximately equivalent in relevance" to a 7.5 cM autosomal one. FTDNA's X-Matches help gives its own example: a 16 cM X block represents the same probable number of recombination events as a 7 cM block on another chromosome. Other sources describe the same relationship with a slightly different pairing (e.g. "10–15 cM X ≈ roughly 7 cM autosomal"). The exact ratio isn't pinned down across sources — only its direction (X needs materially more cM than autosomal for equivalent confidence) is consistent.
- **15–20 cM as a safer interpretive floor**, per Family Locket — but scaled *up* to 20–30 cM specifically for **female-to-female** comparisons (highest pseudosegment risk), and treated as lower-risk even below that floor for male-to-male pairs (no pseudosegment mechanism possible at all).
- **40 cM instead of 20 cM** — a separate FTDNA tutorial's rule of thumb for chromosome-browser visualization work: use twice the autosomal cutoff selected for that task.

None of these is *the* answer; they answer different questions (can it display at all vs. is it safe to interpret vs. is it visually trustworthy), and the safe answer shifts again depending on whether the pair being compared is male–male, male–female, or female–female. A model asked "what's the minimum cM for a trustworthy X match" should surface this spread and ask which of the four questions is actually being asked — not pick one number and state it as settled practice.

### 6 — Check the reconstructed genotype before interpreting its matches

**Keep an unresolved allele unresolved.** Recovering G on one parental copy does not establish GG. Preserve the unknown allele or use a no-call when the output requires a complete genotype. In Tolman’s reconstruction, regions filled from just one side triggered GEDmatch’s “Are Your Parents Related?” check [N11]. Inspect how each flagged region was built before inferring anything about the real parents.

**Check local inheritance against the tested children.** Tolman’s reconstructed kit gave the expected parent–child relationship but some child comparisons exposed errors in the chromosome maps [N11]. Revisit each discordant interval and record what changed. An overall coverage percentage cannot validate the local calls.

**Choose additional data for the unresolved region.** Identify which relatives inherited the needed parental copy and whether their tests cover the relevant markers. If only one tested child carries the needed copy in that interval and their test lacks the relevant markers, relatives carrying only the other copy cannot fill that gap. Same-company tests can also use different arrays. (Tolman, 2023-06-22)

**Use Lazarus results to find leads.** A researcher compared a grandfather’s reconstruction with his actual test. A known match disappeared while that match’s daughter still shared 46 cM with the reconstruction; other totals shifted in both directions [N12]. Use the real tests for relationship estimates and retain a reconstruction-only result as a lead. A missing match or a uniform adjustment to the reconstructed total cannot rule out a relationship.

For each consequential result, record the contributing relatives and markers, unresolved allele or interval, inheritance check, and next observation needed. Keep findings from the reconstruction distinct from measurements of tested relatives. Children used to build it provide consistency checks, not independent validation; identify any relatives withheld from reconstruction separately.

## Prompt-craft (how to keep an assistant honest here)

1. **Ban invented small-segment statistics.** Any false-positive-rate or chance-match number must be attributed to a specific company/study (23andMe 2014, AncestryDNA 2020, FTDNA's Family Finder Matching 5.0) — never a smoothed or averaged figure presented as a universal law.
2. **Force the parent-of-origin question before any half-sister/aunt-style X-DNA claim.** Paternal half-sisters inherit the same paternal non-PAR X copy; establish the shared parent and measurement scope before applying that rule.
3. **Use credible non-PAR X evidence to reject incompatible transmission routes; compatibility alone does not confirm ancestry.** A segment that fits the path can still be misassigned or come from a second true relationship; demand corroboration before attributing it to the proposed ancestor.
4. **Demand the pair-sex before quoting an X-DNA cM threshold** — male-male, male-female, and female-female carry different pseudosegment risk and therefore different safe floors; a single number without that context is incomplete.
5. **Never claim "I phased myself, so this small/X segment is now trustworthy."** Phasing is a per-person operation; the match's own (possibly unphased) side still determines whether the shared segment is real.
6. **Check the mechanical phasing-rule invariant before accepting a visual-phasing chart**: no full-match segment may directly border a no-match segment. A chart or auto-fill that violates this is wrong, not just uncertain.
7. **Distinguish "phasing" from "visual phasing" by name before promising an output** — a parent-child phase yields a binary maternal/paternal composite for one person; visual phasing (3+ siblings, optionally + an aunt/uncle/grandparent) can assign segments to all four distinct grandparents. Don't promise the second with only the first's inputs.

8. **For a reconstructed kit, inspect local genotype support before interpreting matches.** Request unresolved-allele and inheritance checks, the origin of any homozygous region, and whether validation relatives contributed to reconstruction. Do not treat a coverage percentage as probability calibration.
