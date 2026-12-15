#!/usr/bin/env python3
"""
score_advertorial.py - deterministic advertorial linter + scorecard.

Reads a finished advertorial (a .tsx page from the Lumen scaffold, or a .md/.txt
copy file) and checks it against the rules this skill owns, so a page gets the
same verdict every time and nothing ships with a known defect.

It checks, from references/page-skeleton.md, proof-and-claims.md, copy-system.md:
  - Editorial identity present (masthead / byline / "advertisement" disclaimer)
  - A named mechanism (the breath / fat-vs-carb / Lumen Level signal)
  - All THREE proof layers: mechanism, social, demonstration
  - CTA count >= 4 (the four placements) -> hands off to a quiz/assessment
  - Reading level (Flesch-Kincaid grade) <= 6
  - Zero banned-claim hits (disease claims, fake scarcity, stale offer, drug-replacement)
  - Unresolved [FLAG: ...] placeholders (warn: must be resolved before launch)

Banned claims and unresolved flags are HARD fails (exit 1). Missing skeleton
elements, a thin proof stack, too few CTAs, or a high reading level are
warnings that lower the score. The claims register lives in `lumen-product`;
this script only catches the obvious string-level violations -- it is a safety
net, not a substitute for the human compliance read.

No external dependencies. Stateless.

Usage:
  python3 score_advertorial.py path/to/page.tsx
  python3 score_advertorial.py path/to/copy.md --json
"""

import argparse
import json
import re
import sys

# --- banned claims: clear, string-level violations. Each is a HARD fail. ---
# (pattern, why) -- patterns are case-insensitive regexes.
# Negators that flip a claim into a compliant disclaimer ("does NOT replace your
# medication", "NEVER treats disease"). When one appears just before the match,
# it's a disclaimer, not a claim — don't flag it.
NEGATORS = r"(not|never|no|n't|without|isn't|doesn't|won't|cannot|can't|nor)"
NEGATION_WINDOW = 30

BANNED = [
    (r"\b(treat|treats|treating|treatment)\s+(of\s+)?(diabetes|insulin|thyroid|disease)\b",
     "disease-treatment claim"),
    (r"\bdiagnos(e|es|is|ing)\b", "diagnosis claim"),
    (r"replace[s]?\s+(your\s+)?(ozempic|wegovy|zepbound|glp-?1|medication|prescription)",
     "drug-replacement claim (Lumen works alongside, never replaces)"),
    (r"instead of (your )?(ozempic|wegovy|glp-?1|medication)",
     "drug-replacement claim"),
    (r"only \d+ (left|remaining|in stock)", "fake scarcity"),
    (r"countdown|expires in \d|\bhurry\b.*\b(stock|sell out)\b", "fake-urgency signal"),
    (r"\$299 device", "stale offer ($299 device sold separately)"),
    (r"\$20\s*/?\s*(a\s*)?month|\$20 a month", "stale offer (standalone $20/month)"),
    (r"10th anniversary", "stale promo"),
    (r'code\s+"?LIVE"?', "stale discount code"),
    (r"lost \d+\s*(lbs|pounds|kg)", "before/after weight number in copy"),
]

# Disease-verb claims: only a violation when the verb sits NEAR a disease word
# (so "risk reversal" and "cure for boredom" don't false-positive). Proximity
# window in characters, checked both directions.
DISEASE_VERBS = r"\b(cure[sd]?|revers(e|es|ing)|heal[s]?)\b"
DISEASE_NOUNS = r"\b(diabetes|insulin\s+resistance|thyroid|disease|pcos|hypertension|illness|condition)\b"
DISEASE_WINDOW = 45

# --- signals for the checks (case-insensitive substring groups) ---
IDENTITY_SIGNALS = [
    "advertisement", "advertorial", "editorialmasthead", "narrativeheader",
    "min read", "contributor", "byline",
]
MECHANISM_SIGNALS = [
    "lumen level", "fat-burn", "carb-burn", "fat vs carb", "fat-vs-carb",
    "fuel", "respiratory exchange", "morning reading", "morning fuel",
    "breath", "burner type",
]
PROOF_MECHANISM = [
    "inputs", "outputs", "co2", "carbon dioxide", "because", "the reason",
    "how it works", "fuel-partition", "metabolic flexibility",
]
PROOF_SOCIAL = [
    "300,000", "300000", "members", "trustpilot", "reviews", "time best",
    "best inventions", "80m", "80 million", "study", "participants", "peer-review",
]
PROOF_DEMO = [
    "week 1", "weeks 2", "weeks 4", "week 12", "timeline", "longitudinaldiary",
    "day-by-day", "diary", "visibility", "fat adaptation", "the flip",
]
CTA_SIGNALS = [
    "corecta", "stickycta", "60-second", "60 second", "free 60", "take the",
    "assessment", "find your burner", "find out if", "quiz",
]


def read_text(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def strip_to_prose(src):
    """Best-effort strip of JSX tags, markdown, and code to readable prose so the
    reading-level estimate reflects what a visitor reads, not the markup."""
    t = src
    t = re.sub(r"//.*", " ", t)                 # line comments
    t = re.sub(r"/\*.*?\*/", " ", t, flags=re.S)  # block comments
    t = re.sub(r"import .*", " ", t)             # import lines
    t = re.sub(r"<[^>]+>", " ", t)               # JSX/HTML tags
    t = re.sub(r"[{}[\]`]", " ", t)              # braces/brackets/backticks
    t = re.sub(r'(href|src|alt|label|ratio|location)=\"[^\"]*\"', " ", t)  # attrs
    t = re.sub(r"#+\s", " ", t)                  # md headings
    t = re.sub(r"[*_>|]", " ", t)                # md emphasis/tables
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def count_syllables(word):
    word = word.lower()
    word = re.sub(r"[^a-z]", "", word)
    if not word:
        return 0
    vowels = "aeiouy"
    count = 0
    prev_v = False
    for ch in word:
        is_v = ch in vowels
        if is_v and not prev_v:
            count += 1
        prev_v = is_v
    if word.endswith("e") and count > 1:
        count -= 1
    return max(1, count)


def flesch_kincaid_grade(prose):
    sentences = [s for s in re.split(r"[.!?]+", prose) if s.strip()]
    words = re.findall(r"[A-Za-z']+", prose)
    if not sentences or not words:
        return 0.0
    syll = sum(count_syllables(w) for w in words)
    wps = len(words) / len(sentences)
    spw = syll / len(words)
    grade = 0.39 * wps + 11.8 * spw - 15.59
    return round(grade, 1)


def has_any(haystack_lower, signals):
    return any(s in haystack_lower for s in signals)


def count_ctas(src_lower):
    # Count the strongest CTA markers; prefer component count if present.
    comp = src_lower.count("<corecta") + src_lower.count("<stickycta")
    if comp:
        return comp
    # Fall back to counting CTA-like lines in a prose/markdown file.
    n = 0
    for line in src_lower.splitlines():
        if has_any(line, ["take the free", "60-second", "free 60", "find your burner",
                           "find out if you", "tap below", "take the quiz"]):
            n += 1
    return n


def analyze(path):
    src = read_text(path)
    src_lower = src.lower()
    prose = strip_to_prose(src)

    def negated(start):
        """True when a negator sits just before `start` — i.e. it's a compliant
        disclaimer ('does not replace your medication'), not a claim."""
        lo = max(0, start - NEGATION_WINDOW)
        return re.search(NEGATORS + r"\b", src[lo:start], flags=re.I) is not None

    # Hard checks
    banned_hits = []
    for pat, why in BANNED:
        for m in re.finditer(pat, src, flags=re.I):
            if negated(m.start()):
                continue
            banned_hits.append({"match": m.group(0), "why": why})
    # Proximity disease-verb check
    for vm in re.finditer(DISEASE_VERBS, src, flags=re.I):
        if negated(vm.start()):
            continue
        lo = max(0, vm.start() - DISEASE_WINDOW)
        hi = min(len(src), vm.end() + DISEASE_WINDOW)
        if re.search(DISEASE_NOUNS, src[lo:hi], flags=re.I):
            banned_hits.append({
                "match": src[lo:hi].strip(),
                "why": f"disease claim ('{vm.group(0)}' near a disease term)",
            })
    flags = re.findall(r"\[FLAG:[^\]]*\]", src)

    # Quality checks
    identity = has_any(src_lower, IDENTITY_SIGNALS)
    mechanism = has_any(src_lower, MECHANISM_SIGNALS)
    proof_layers = {
        "mechanism": has_any(src_lower, PROOF_MECHANISM),
        "social": has_any(src_lower, PROOF_SOCIAL),
        "demonstration": has_any(src_lower, PROOF_DEMO),
    }
    proof_count = sum(proof_layers.values())
    cta_count = count_ctas(src_lower)
    grade = flesch_kincaid_grade(prose)

    # Score: 100 baseline, deductions for quality gaps. Hard fails are separate.
    score = 100
    quality_issues = []
    if not identity:
        score -= 20; quality_issues.append("No editorial identity (masthead/byline/disclaimer).")
    if not mechanism:
        score -= 20; quality_issues.append("No named mechanism detected.")
    if proof_count < 3:
        score -= (3 - proof_count) * 12
        missing = [k for k, v in proof_layers.items() if not v]
        quality_issues.append(f"Proof stack thin: missing {', '.join(missing)} proof.")
    if cta_count < 4:
        score -= (4 - cta_count) * 6
        quality_issues.append(f"Only {cta_count} CTA(s); want >=4 placements.")
    if grade > 6:
        score -= min(20, round((grade - 6) * 4))
        quality_issues.append(f"Reading level grade {grade}; target <=6 (max grade 6).")
    score = max(0, score)

    hard_fail = bool(banned_hits) or bool(flags)

    return {
        "file": path,
        "passed": (not hard_fail) and score >= 80,
        "score": score,
        "hard_fail": hard_fail,
        "banned_hits": banned_hits,
        "unresolved_flags": flags,
        "identity_present": identity,
        "mechanism_named": mechanism,
        "proof_layers": proof_layers,
        "proof_layers_present": proof_count,
        "cta_count": cta_count,
        "reading_grade": grade,
        "quality_issues": quality_issues,
    }


def emit(r, as_json):
    if as_json:
        print(json.dumps(r, indent=2))
        return
    verdict = "PASS" if r["passed"] else ("HARD FAIL" if r["hard_fail"] else "NEEDS WORK")
    print(f"{verdict}  score {r['score']}/100   {r['file']}")
    print(f"  identity:   {'yes' if r['identity_present'] else 'NO'}")
    print(f"  mechanism:  {'named' if r['mechanism_named'] else 'NOT named'}")
    pl = r["proof_layers"]
    print(f"  proof:      {r['proof_layers_present']}/3  "
          f"(mechanism {'y' if pl['mechanism'] else 'n'}, "
          f"social {'y' if pl['social'] else 'n'}, "
          f"demo {'y' if pl['demonstration'] else 'n'})")
    print(f"  CTAs:       {r['cta_count']}  (want >=4)")
    print(f"  reading:    grade {r['reading_grade']}  (target <=6)")
    if r["banned_hits"]:
        print("  BANNED CLAIMS (must fix):")
        for h in r["banned_hits"]:
            print(f"    - '{h['match']}'  -> {h['why']}")
    if r["unresolved_flags"]:
        print("  UNRESOLVED [FLAG] PLACEHOLDERS (resolve before launch):")
        for f in r["unresolved_flags"]:
            print(f"    - {f}")
    if r["quality_issues"]:
        print("  Quality issues:")
        for q in r["quality_issues"]:
            print(f"    - {q}")
    if r["passed"]:
        print("  -> Clean. Still do the human compliance read and the chiefing pass.")


def main():
    p = argparse.ArgumentParser(description="Advertorial linter + scorecard")
    p.add_argument("file", help="path to the advertorial page (.tsx) or copy (.md/.txt)")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()
    try:
        r = analyze(args.file)
    except FileNotFoundError:
        print(f"file not found: {args.file}", file=sys.stderr)
        sys.exit(2)
    emit(r, args.json)
    sys.exit(0 if r["passed"] else 1)


if __name__ == "__main__":
    main()
