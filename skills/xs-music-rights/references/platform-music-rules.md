# Platform music rules (as encoded in rights.py)

Reviewed 2026-12-04. **Not legal advice.** Platforms change these rules without notice; every row
says how sure we are and what to verify in the app. Re-check each quarter, like `platforms.json`.

Confidence: **high** = stated in the platform's own help/policy and stable for years; **medium** =
consistent with platform behaviour and reporting but menu names or scope change; **low** = we could
not confirm a documented rule, treat as a prompt to check.

## Covers and composition rights

| Rule | Platforms | Confidence | What to verify |
|---|---|---|---|
| A cover re-uses a *composition*; you need the publisher's permission even if you re-record every note. | all | high | Who publishes the song (PRO/publisher lookup). |
| Content ID matches on covers are normal. The claimant may monetize, block, mute or restrict by country. Do not plan revenue from a cover, and do not dispute a valid claim. | YouTube, Shorts | high | Studio > Content > "Copyright" column after upload. |
| Cover audio on Instagram, Facebook, TikTok may be muted or removed; business accounts are held to stricter rules because the use is commercial. | Meta, TikTok | medium | Post from a creator account, watch for audio-muted notices. |
| Releasing cover *audio* to streaming services needs a mechanical licence. **Not handled by this pack.** | DSPs | high | Distributor / licensing service. |

## Business accounts and sound libraries

| Rule | Platforms | Confidence | What to verify |
|---|---|---|---|
| Business/brand accounts should use the Commercial Music Library, not the general catalogue of popular tracks. | TikTok | high | Sound picker shows only commercially-cleared tracks for business accounts; confirm per track. |
| Business accounts should use Meta Sound Collection (royalty-free for commercial use) rather than popular tracks. | Instagram, Facebook | medium | Instagram: professional/business account sound picker; menu names move. |
| Creator/personal accounts get a wider library but not unlimited commercial rights. | Meta, TikTok | medium | Account type in settings; switching type changes what is available. |
| X, Threads, LinkedIn have no equivalent library: whatever audio you upload is your responsibility. | X, Threads, LinkedIn | low | n/a |

## AI disclosure (set the toggle, then say it in the copy when it matters)

| Rule | Platforms | Confidence | Setting (names may change) |
|---|---|---|---|
| Disclose realistic content that is altered or synthetic (realistic people, voices, places, events). Clearly unrealistic/animated content and production assistance do not need it. | YouTube, Shorts | high | Studio > Details > **Altered content** = Yes ("altered or synthetic content"). |
| Label AI-generated content that is realistic or significantly AI-edited. | TikTok | high | Post settings > More options > **AI-generated content** ON. |
| "AI info" label for AI-generated or altered content. Meta may add it automatically from industry signals; the poster should add it for realistic content. | Instagram, Facebook | medium | Advanced settings > AI label ("AI info"). |
| Threads follows Meta's labelling; X and LinkedIn have no dedicated toggle we could confirm: say it in the post. | Threads, X, LinkedIn | low | Text disclosure. |

rights.py treats "AI-generated audio or visuals AND realistic people/voices/events AND no disclosure" as
an ERROR, and AI content that is not clearly unrealistic as a WARN.

## XONE-specific wording rules (from company policy, not platform rules)

| Licence being described | Allowed | Forbidden (ERROR) | Confidence |
|---|---|---|---|
| **B2B catalogue licence** | "licensed for your business", "non-exclusive", the real term | "exclusive", "độc quyền", "sở hữu", "ownership", "perpetual/forever/vĩnh viễn", "royalty-free forever", "copyright free" | high (company policy) |
| **Custom-written song** | "exclusively owned by the buyer", "sở hữu độc quyền" (confirm in the contract) | "copyright free" | high |
| **Marketplace licence** | "perpetual licence", "vĩnh viễn" | "exclusive/ownership" (WARN: perpetual is not exclusive) | high for perpetual, medium for the rest |
| **Consumer AI Maker output** | "personal, non-commercial use" | any commercial promotion, ownership/exclusive claims | high (company policy) |

"Non-exclusive" and "không độc quyền" are the correct words for B2B and are never flagged.

## Copyright-free claims

"Copyright free", "no copyright", "không bản quyền", "không lo bản quyền" are not accurate for licensed,
cover or catalogue music: Content ID or a rights holder can still claim a video. Say "licensed music"
and link to the licence terms. For purely original audio it is a WARN (misleading, but you may hold
the rights).

## Known gaps

- No lookup of who publishes a given song; the human checks.
- No coverage of sync licences for third-party productions, mechanical licences, or territory rules.
- Menu names for toggles drift; confidence is stated per row.
