# Founder

Test a business idea before the user spends money on it, with a board, a consumer panel, pricing, a CFO view, marketing, brand, operations and a launch plan.

Source: founder-skill by Jake Schincariol (Jakeschincariol/founder-skill on GitHub), MIT license, free, no signup, no API key, nothing to connect. The full pack of eleven sub-skills lives in `references/founder-skills/`. The Python tools the pack uses live in `scripts/` and inside the matching sub-skill folders. They use only the Python standard library and never touch the network.

Work in the language the user speaks. The user here speaks French, so run the whole pack in French unless the user asks for English.

## Start with the idea file

- Use this skill when the user says test my business idea, would this work, pressure-test this, what would a board say, is this a good business, or starts a new business idea.

- Write the idea first in `founder/idea.md` in the user's project, from the conversation, in this shape: business name or working name, what it is in one sentence, who it is for as specifically as possible, what it sells and at what price, where and how customers find it and how it is delivered, budget and constraints.

- If the name, the customer, the product or the price is missing, ask for those in at most three questions in one message, then write the file.

- Do not invent a budget, a market size or a competitor.

## Run the board

- Read `references/founder-skills/founder-board/SKILL.md` and `references/founder-skills/founder-board/lenses.md`, then follow them.

- The board is three members, each reading the idea through one published framework only: the Offers lens, the Monopoly lens and the Product lens.

- The members are not the people behind those frameworks, never speak as them, never quote them and never claim they would endorse anything. Write the Offers lens, never a person's name as a speaker.

- Launch three subagents in parallel with `subagent.spawn`, one per lens, each told to read the brief and its lens file and write its memo. A subagent cannot see this conversation, so write a standalone brief first at `founder/board/brief.md`.

- Each memo scores the idea from 1 to 10, names the top three things that would kill it with the most dangerous first, and votes FUND, FUND IF or PASS.

- Then read the three memos and write `founder/board.md` with the vote, the risks more than one member raised first, every condition merged as a checklist, and one paragraph describing the strongest version of the business the board can see.

- A PASS is a result, not a failure. Say it plainly. Score the business, not the founder. Keep the members disagreements.

## Run the rest of the pack in order

- Follow this order: board, competitors, consumer, pricing, offer, CFO, marketing, brand, operations, launch, plan.

- Every sub-skill can also run on its own. Each one reads whatever is already in `founder/`.

- `founder-competitors` maps who is already there. `founder-consumer` runs the idea past 100 simulated buyers with `scripts/panel.py`. `founder-pricing` tests prices with `scripts/van_westendorp.py`. `founder-cfo` models margins, break-even and cash needs with `scripts/unit_economics.py`. `founder-plan` assembles the full business plan with `scripts/compile.py`.

- Run each Python tool with `python3` and the arguments its sub-skill file names. Read the tool output before writing the next step.

- If a step needs a number nobody has yet, such as market size or cost of acquiring a customer, name it as an open question and say which sub-skill answers it. Never make the number up.

## Present the verdict

- End with one line stating the vote and the single biggest risk, then suggest the next step in the pack.

- Keep every file the pack writes inside the project's `founder/` folder so the user can reopen the work later.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Run the board first on a rough idea before the consumer panel, because the board kills weak ideas cheaply and the panel costs the most effort.

- When the user only wants a quick gut check, run the board alone and stop there.
