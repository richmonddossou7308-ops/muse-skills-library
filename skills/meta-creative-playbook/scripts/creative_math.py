#!/usr/bin/env python3
"""
creative_math.py — deterministic calculators for the Meta Creative Playbook.

Owns every number in the playbook so the skill never re-derives arithmetic by
hand (and never contradicts itself). Stateless. No external dependencies.

Subcommands:
  volume        How many new ads per month (quick rule + back-propagation).
  frequency     Frequency-check verdict for cold prospecting.
  hookrate      Hook rate / hold rate / retention with health verdicts.
  prodroi       Production ROI: is a format net-positive per asset?
  concept-test  Ads needed to fairly test one new concept (the 20-ad rule).

Usage examples:
  python creative_math.py volume --spend 100000 --spend-per-ad 1000 --roas 3 --target-newrev 300000
  python creative_math.py frequency --frequency 2.6
  python creative_math.py hookrate --impressions 100000 --views3s 14000 --thruplay 3200
  python creative_math.py prodroi --contribution-per-ad 350 --video-cost 450 --static-cost 75
  python creative_math.py concept-test --hit-rate 0.05

All commands also accept --json for machine-readable output.
"""

import argparse
import json
import sys


# ---------------------------------------------------------------------------
# Volume
# ---------------------------------------------------------------------------
def volume(spend, spend_per_ad, roas, target_newrev):
    """Quick rule and the accurate back-propagation method, side by side."""
    out = {}

    # Quick rule: 1 new ad per $1,000 monthly spend.
    if spend is not None:
        out["quick_rule_ads_per_month"] = round(spend / 1000)

    # Accurate method: back-propagate from the new-customer revenue target.
    if spend_per_ad and roas and target_newrev:
        expected_rev_per_ad = spend_per_ad * roas
        ads_needed = target_newrev / expected_rev_per_ad
        out["expected_revenue_per_ad"] = round(expected_rev_per_ad)
        out["accurate_ads_per_month"] = round(ads_needed)
        out["caveats"] = [
            "Time: an ad may earn that revenue over ~4 months, not the launch "
            "month. Front-load volume to cover the ramp.",
            "Hit rate: ~95% of ads won't be winners; the ~5% carry the volume. "
            "The average hides a very uneven real distribution, so treat this "
            "as a floor, not a ceiling.",
        ]
    return out


# ---------------------------------------------------------------------------
# Frequency check
# ---------------------------------------------------------------------------
def frequency(freq):
    """Cold-prospecting frequency verdict. Threshold is 2.0."""
    verdict = "healthy" if freq <= 2.0 else "fatigue_risk"
    note = (
        "At or under 2.0 on cold prospecting. Diversity is adequate."
        if freq <= 2.0
        else "Above 2.0 on cold audiences is a creative fatigue signal. Not "
        "enough concept diversity or volume. Fix with more concepts and more "
        "ads, NOT more budget on the same ads. Do this before scaling."
    )
    return {"frequency": freq, "threshold": 2.0, "verdict": verdict, "note": note}


# ---------------------------------------------------------------------------
# Hook rate / hold rate / retention
# ---------------------------------------------------------------------------
def _band(value, avg_low, strong):
    if value >= strong:
        return "strong"
    if value >= avg_low:
        return "average"
    return "weak"


def hookrate(impressions, views3s, thruplay, p25=None, p75=None):
    """Video diagnostics. These locate WHERE an ad breaks, not whether it's good."""
    res = {}
    hr = views3s / impressions if impressions else 0
    res["hook_rate"] = round(hr * 100, 1)
    res["hook_rate_band"] = _band(hr, 0.10, 0.20)  # 10-20% avg, >20% strong

    if views3s:
        hold = thruplay / views3s
        res["hold_rate"] = round(hold * 100, 1)
        res["hold_rate_band"] = _band(hold, 0.15, 0.25)  # 15-25% avg, >25% strong

    if p25 is not None and impressions:
        res["retention_25pct"] = round((p25 / impressions) * 100, 1)
    if p75 is not None and impressions:
        res["retention_75pct"] = round((p75 / impressions) * 100, 1)

    # Diagnostic routing.
    diag = []
    if res["hook_rate_band"] == "weak":
        diag.append("Low hook rate -> bad hook. Test new hooks on the same body.")
    if res.get("hold_rate_band") == "weak" and res["hook_rate_band"] != "weak":
        diag.append(
            "Good hook rate but low hold rate -> the bridge or early body is "
            "broken. Re-edit the first ~15 seconds."
        )
    if not diag:
        diag.append(
            "Hook and hold are fine. If conversion is still low, the problem is "
            "persona, angle, or offer, not the video mechanics."
        )
    res["diagnosis"] = diag
    return res


# ---------------------------------------------------------------------------
# Production ROI
# ---------------------------------------------------------------------------
def prodroi(contribution_per_ad, video_cost, static_cost):
    """Is a format net-positive per asset? Run before locking a format mix."""
    res = {"contribution_margin_per_ad": contribution_per_ad}
    if video_cost is not None:
        net = contribution_per_ad - video_cost
        res["video"] = {
            "cost": video_cost,
            "net_per_ad": round(net),
            "verdict": "net_positive" if net > 0 else "net_negative",
        }
    if static_cost is not None:
        net = contribution_per_ad - static_cost
        res["static"] = {
            "cost": static_cost,
            "net_per_ad": round(net),
            "verdict": "net_positive" if net > 0 else "net_negative",
        }
    res["note"] = (
        "If a format costs more to make than the contribution margin it "
        "generates, every asset in that format loses money. Statics can net "
        "positive while videos net negative on the same account."
    )
    return res


# ---------------------------------------------------------------------------
# Concept-test sizing (the 20-ad rule)
# ---------------------------------------------------------------------------
def concept_test(hit_rate):
    """Ads needed to expect ~1 winner from a new concept."""
    ads = round(1 / hit_rate) if hit_rate else None
    return {
        "hit_rate": hit_rate,
        "ads_to_expect_one_winner": ads,
        "recommended_range": "10 to 20 ads per brand-new concept",
        "note": (
            "Three ads with no winner is not a failed concept, it's an "
            "untested one. Build enough surface area to hit the lucky variant "
            "before judging the angle or persona."
        ),
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
def _emit(result, as_json):
    if as_json:
        print(json.dumps(result, indent=2))
    else:
        for k, v in result.items():
            if isinstance(v, (dict, list)):
                print(f"{k}:")
                print(json.dumps(v, indent=2))
            else:
                print(f"{k}: {v}")


def main():
    p = argparse.ArgumentParser(description="Meta Creative Playbook calculators")
    sub = p.add_subparsers(dest="cmd", required=True)

    pv = sub.add_parser("volume")
    pv.add_argument("--spend", type=float, help="Monthly ad spend (for quick rule)")
    pv.add_argument("--spend-per-ad", type=float, help="Avg spend per ad, trailing 12mo")
    pv.add_argument("--roas", type=float, help="Avg return, 7-day click, existing excluded")
    pv.add_argument("--target-newrev", type=float, help="New-customer revenue target/month")

    pf = sub.add_parser("frequency")
    pf.add_argument("--frequency", type=float, required=True)

    ph = sub.add_parser("hookrate")
    ph.add_argument("--impressions", type=float, required=True)
    ph.add_argument("--views3s", type=float, required=True)
    ph.add_argument("--thruplay", type=float, required=True)
    ph.add_argument("--p25", type=float)
    ph.add_argument("--p75", type=float)

    pr = sub.add_parser("prodroi")
    pr.add_argument("--contribution-per-ad", type=float, required=True)
    pr.add_argument("--video-cost", type=float)
    pr.add_argument("--static-cost", type=float)

    pc = sub.add_parser("concept-test")
    pc.add_argument("--hit-rate", type=float, default=0.05)

    for sp in (pv, pf, ph, pr, pc):
        sp.add_argument("--json", action="store_true")

    args = p.parse_args()

    if args.cmd == "volume":
        if args.spend is None and not (args.spend_per_ad and args.roas and args.target_newrev):
            print("volume needs --spend, or all of --spend-per-ad/--roas/--target-newrev",
                  file=sys.stderr)
            sys.exit(2)
        res = volume(args.spend, args.spend_per_ad, args.roas, args.target_newrev)
    elif args.cmd == "frequency":
        res = frequency(args.frequency)
    elif args.cmd == "hookrate":
        res = hookrate(args.impressions, args.views3s, args.thruplay, args.p25, args.p75)
    elif args.cmd == "prodroi":
        res = prodroi(args.contribution_per_ad, args.video_cost, args.static_cost)
    elif args.cmd == "concept-test":
        res = concept_test(args.hit_rate)

    _emit(res, getattr(args, "json", False))


if __name__ == "__main__":
    main()
