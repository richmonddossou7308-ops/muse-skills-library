---
name: community-engagement-plan
description: "Plans how a company's people take part in Reddit, Slack, Discord and forum communities they don't own, without spamming: which communities to join, ranked by audience fit, activity and whether vendors are welcome; each community's self-promotion and link rules quoted; named people posting under their own accounts with the affiliation disclosed; a warm-up period; what to contribute and how often, with at least nine helpful contributions for every product mention; red lines; and how to measure it. Use when someone asks for a community marketing plan, how to get into Reddit, Slack or Discord communities, community seeding, where our buyers hang out online, Discord or Slack marketing, or why our community posts keep getting removed."
license: MIT
compatibility: "Any AI agent. Web search helps to find communities and read their rules; reading Reddit directly needs the Reddit API or pasted threads. Private Slack and Discord communities have to be joined and read by a person."
metadata:
  title: "Community engagement plan"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research (Slate MCP); Brand Kit, Reddit research and Web research in the Slate app"
  homepage: "https://slatehq.com/skills/community-engagement-plan"
  author: "Slate"
  version: "1.0.0"
---

# Community engagement plan

A plan for showing up in the communities where buyers already talk (subreddits, Slack groups, Discord servers, niche forums) as useful people rather than as advertisers. It picks three to five communities worth the time, quotes each one's rules, names who takes part and how they disclose who they work for, sets a warm-up period and a weekly rhythm, and defines what counts as success, including how many contributions survive moderation. Most attempts treat communities as distribution and get removed or banned within weeks; this plan treats the community's rules as the spec. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience and product.

## When to use

- "Community marketing plan", "how do we get into Reddit / Slack / Discord communities?", "where do our buyers hang out?", "community seeding", "our posts keep getting removed", "we got banned from a subreddit".
- Before a launch, when entering a new segment, or when AI answers and search results keep citing community threads in your category.
- Not for building and running your own community.
- Not for drafting one reply to a thread: use `reddit-reply-drafter`.
- Not for the Reddit threads AI engines cite: use `reddit-aeo-playbook`.

## What you need

Required:
- **Product and audience**: what you sell and who buys it, in a sentence each.
- **People who will take part**: names, roles and hours a week each can give. Without at least one person with two hours a week, the plan stops at listening.

Ask for, or assume and state:
- **Goal**: learn the audience's language, be known as helpful experts, get product feedback, or earn traffic and leads. Default: the first two; leads follow.
- **Communities already known**: where customers say they spend time, and any history (posts removed, bans).
- **Constraints**: regulated claims, legal review, languages.

## Data and tools

- **In Slate:** Brand Kit gives the audience, products and competitors. Reddit research (app only) searches Reddit for problem phrases and reads threads with their comments, which shows which subreddits your buyers post in and how vendors are received. Web research runs Google searches for Slack and Discord communities, forums and their published rules.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` (for example "<topic> slack community", "site:reddit.com <problem phrase>") and `action: "scrape"` to read a community's rules page. Reddit research isn't available through MCP: use the app or paste threads.
- **Without Slate:** web search, Reddit's own search, community directories, and a short question to customers ("which communities do you ask for advice in?"). Private Slack and Discord groups must be joined and read by the person who will take part; never scrape their member lists or messages.

## Procedure

Every step holds to each community's rules, because spam and fake participation get found out and the cost outlasts any campaign:
- **Bans**: moderators remove posts and ban accounts; Reddit can also ban a domain site-wide as spam, which hides every link to it. Slack and Discord admins remove members, and a removal is rarely reversed.
- **Brand damage**: screenshots of sock puppets, planted reviews or brigading travel further than the posts did, and get quoted for years.
- **Law**: in the US, the FTC requires people with a material connection (employees, contractors, paid partners) to disclose it when they recommend the product, and bans fake or undisclosed insider reviews. Other countries have similar rules.

1. **Write the brief**: product, audience, goal, people and hours. Confirm before researching.
2. **List 15–30 candidate communities** where the audience asks questions: subreddits found through problem phrases, Slack and Discord groups found through search and customers, niche forums, groups around tools your buyers use. Note how each was found.
3. **Read before ranking.** For each candidate:
   - **Rules**, quoted word for word: self-promotion, vendors, links, direct messages, job posts, any required flair or minimum account age.
   - **Activity**: posts in the last seven days, and the share of questions with two or more useful answers.
   - **Fit**: sample 20 recent posts; how many are from people like your buyers?
   - **Vendors**: are there any, and how are they received?
   - **Moderation**: are moderators active and visible?
4. **Score and choose.** Score fit, activity, help culture and vendor welcome 0–3 each. A community whose rules forbid vendors scores 0 on vendor welcome and is dropped from active participation (you can still read it). Choose three to five; working a few properly beats visiting fifteen.
5. **Name the roster.** Each participant uses one account under their own name, with their employer in their profile where the platform allows. Match people to communities by real expertise: a support engineer answers setup questions, a founder answers business questions. No shared personas, no second accounts, no bought or aged accounts.
6. **Warm up for two to four weeks.** Read, then answer questions in the participant's area with no product mention. Meet any karma or account-age gates through real participation.
7. **Define the contributions**, in order of value: answering questions; detailed how-we-did-it posts with real numbers; templates and checklists posted in full inside the community; support answers when someone mentions your product; moderator-approved AMAs or office hours; paid sponsorships only through the moderators and labelled. Customer stories come from customers themselves.
8. **Set the mention rules**: name the product only when it answers the question asked; disclose in the same comment ("I work at Example Co, so I'm biased"); give honest alternatives; link only where rules allow and the person asked; at least nine helpful contributions for every mention, per person, per community, per month.
9. **Talk to moderators first** before any AMA, sponsorship, survey or announcement. Ask what's welcome and accept "no".
10. **Set the rhythm**: per person, two or three sessions a week of 20–40 minutes, three to five helpful contributions a week per community, and replies to anyone who answers them within a day.
11. **Plan for criticism**: thank, acknowledge what's true, give facts and the fix, and move on. Never argue with moderators, never ask colleagues to vote or pile in.
12. **Measure monthly** and review at eight weeks: keep, change or leave each community.

## Output

```markdown
## Community engagement plan: <product>, <period>
Goal: <…>. Participants: <n>, <hours/week total>.

### Communities
| Community | Platform | Fit | Activity | Help culture | Vendor welcome | Rules (quoted) | Link policy | Owner |

### Roster
| Person | Role | Account | Expertise | Communities | Hours/week | Warm-up ends |

### Contributions and mention rules
- <what each person contributes, where>
- Disclosure wording: "<…>"
- Ratio: at least 9 helpful : 1 mention

### Weekly rhythm
| Day | Person | Community | Activity |

### Red lines
- <list>

### Measures (monthly)
| Community | Contributions | Removed | Replies earned | Unprompted mentions by others | "Heard about us here" | Decision at 8 weeks |
```

## Quality checks

- Every chosen community's rules are quoted, not summarised from memory, with the date read.
- Every participant is a real, named person with one account; no community relies on a shared persona.
- Disclosure wording is written out, and every mention rule requires it.
- The calendar keeps the 9-to-1 ratio and starts product mentions only after the warm-up.
- Removals and warnings are a tracked measure, with a decision rule.

## Common mistakes

- **Treating communities as a channel.** Drop-in links get removed. Answer questions where they are asked.
- **Too many communities.** Fifteen communities visited monthly earn nothing. Three visited weekly do.
- **Hiding the affiliation.** Someone always checks the profile. Disclose first.
- **Brand accounts where people are expected.** Most communities want to talk to a person.
- **Coordinated help.** Colleagues upvoting or "agreeing" is vote manipulation and gets everyone banned.
- **Cold direct messages** to members who posted a problem. Reply in the thread, or not at all.

## Related skills

- `reddit-reply-drafter`: draft a disclosed reply to a specific thread.
- `social-listening-digest`: find the threads worth joining each week.
- `reddit-aeo-playbook`: the Reddit threads AI engines cite for your prompts.
- `community-question-mining`: turn the questions people ask into content.
- `employee-advocacy-kit`: help the same people share on their own profiles.
- `product-hunt-launch`: a launch that needs community support without vote rings.
