# Chapter 8: Building with AI Agents and App Builders

## Purpose
Describing what you want and letting a model write the code is now a normal way for non-developers to make small tools and sites. It works when the person keeps control of scope, data, access and verification. This chapter is the marketer-level method; deeper agent mechanics sit in `coding-with-agents`. Evidence labels: primary-source, platform-statement, practitioner, general.

## 8.1 What vibe coding fits

- **Principle**: Vibe coding means describing what you want in natural language and letting a model write the code, often with little line-by-line review. It fits low-risk internal tools with few known users and recoverable errors.
- **How it works**: The risk is not that the code fails visibly but that it looks correct on screen while hiding faulty access rules, insecure permissions or silent errors. Long sessions can make later changes timid and local, and a rebuild from scratch can lose an edge case the earlier version handled.
- **Moves**: Use it for prototypes and small internal tools where a mistake is easy to undo. Decide before starting whether the tool will hold sensitive data. Test with fake data, check edge cases and permissions by hand or by an independent review, and compare any rebuild with the previous version on the cases it used to handle.
- **Risk**: Publishing AI-generated software with real data before any independent test. Safe alternative: fake data and an independent review first.
- **Evidence**: general; practitioner (long-session and rebuild effects; no statistics).
- **Trade-off**: Speed against understanding: what you cannot read, you cannot vouch for.
- **Does not hold when**: See 8.2.

## 8.2 Where to stop doing it alone

- **Principle**: Do not build with AI alone any system that handles health data or payments, that others must maintain for years, or whose failure has legal consequences; involve a developer who understands the code, and report internal tools to whoever manages security.
- **Moves**: Before starting, classify the tool by data sensitivity, lifespan and legal exposure. Above the threshold, involve a developer from the start. Automated checks find common problems but do not guarantee security; a professional review is needed when an app handles sensitive data or critical tasks. The threshold is the team's decision.
- **Evidence**: general. Data-protection and payment duties are regulated: snapshot 2026-12-04, Italy/EU; verify the current text.
- **Trade-off**: Earlier cost, fewer incidents.
- **Does not hold when**: A prototype that will never see real data.

## 8.3 The control-first loop

- **Principle**: Reliable AI-built software comes from a loop: tell the agent what it cannot see by itself, explore and plan before building, build in small pieces, give it a check to run (a test, a command, running the app), then review and correct.
- **Moves**: Write the facts the agent cannot read (rules, files not to touch, expected results). Build one small piece, run its check, then continue; when something goes wrong, the check shows where. Stop the agent as soon as it takes the wrong path, return to an earlier point if needed rather than patching a bad direction, and keep a permission level that shows each change while you are a beginner. Keep the working files under version control with a commit before each AI change, in a dedicated folder rather than on the whole computer (ch01).
- **Evidence**: platform-statement (a vendor best-practices guide for coding agents; the effect on quality is not measured). Mode names and shortcuts change with updates.
- **Trade-off**: More steps up front; fewer large rewrites.
- **Does not hold when**: A throwaway one-liner.

## 8.4 The brief and the four questions

- **Principle**: Before an app builder writes code, answer four questions: what the product is, for whom, why they will use it, and the one key action. A brief also covers the problem, must-have and excluded features, the sensitivity of the data, where it will be published and a concrete scenario that shows it works.
- **Moves**: Write the answers, ask the model to read the brief back and list what is unclear before any code, and when the model repeats a mistake ask which context was missing. Use a planning step to break the project into verifiable parts and approve the plan before code is written.
- **Evidence**: platform-statement (one builder's guide); general.
- **Trade-off**: Writing costs time; vague briefs cost more later.
- **Does not hold when**: Exploring an idea where the point is to see something quickly.

## 8.5 Small steps, saved versions, sample data first

- **Principle**: Iterating in small steps, with a working version saved before each risky change, keeps errors recoverable. Build screens with sample data first and add a database only when data must survive a reload or be shared.
- **Moves**: Build one component at a time, check the preview after each change, test every button and the mobile view, and keep a saved version to return to. Leave login and storage out of the first version; connect storage once the product has proved its use, then test with two users that private data stays private.
- **Evidence**: platform-statement. Version-history mechanics vary by tool; the sequence is from one builder's guide and the right timing depends on the project.
- **Trade-off**: A first version without storage cannot be used for real work.
- **Does not hold when**: The product is a data tool from day one.

## 8.6 Choosing among tool styles

- **Principle**: Coding tools fall into three styles: terminal or editor agents that work inside a project you control, hosted all-in-one builders that lower the entry barrier, and cloud coding agents. Choose by how much control and growth the project needs. A second model used as an independent reviewer can find defects in the first model's code.
- **Moves**: For a project that must grow on a repository you control, use an agent inside the project; for a quick start without technical tools, a hosted builder. Test the same small task with two tools and compare result, time and cost. Build on one versioned repository so tools can be switched and damage rolled back (ch01).
- **Evidence**: general. Prices, limits and features change monthly and are not compared here.
- **Trade-off**: A hosted builder is quick and can be hard to leave.
- **Does not hold when**: A tool is mandated by the client or team.

## 8.7 Least privilege for agents

- **Principle**: Give coding agents least-privilege access: a test project rather than production, and secrets outside source code and out of the agent's context where possible.
- **Moves**: Create a separate test environment for AI work, store keys in a secrets manager or environment settings rather than files, and disconnect servers not in use. Keep the test version separate from the live one so users receive only tested versions.
- **Risk**: Giving an agent production keys or writing secrets into the repository. Safe alternative: a test project and secrets kept outside the code.
- **Evidence**: general. Mechanics depend on the hosting platform.
- **Trade-off**: Extra environment to maintain.
- **Does not hold when**: Never give production keys.

## 8.8 Reproduce before you fix

- **Principle**: When a bug appears in a live tool, reproduce the error before asking the model to fix it.
- **Moves**: Write the steps that reproduce the error, paste the exact error message, ask for a fix in the test environment, and deploy only after the fix is confirmed. Keep code under version control with a test environment separate from the real one.
- **Evidence**: general.
- **Trade-off**: Slower than "just fix it"; faster than three wrong fixes on live.
- **Does not hold when**: An outage where rolling back is the first move (ch01).

## 8.9 Review before publishing

- **Principle**: Code written by an agent needs a human review before publication, using a fixed checklist; the live site is tested by following the real user path.
- **Moves**: Check that keys live only in environment variables, that forms work, that pages look right at several widths, and that access rules hold under the logged-out and second-user tests (ch07). Test in a preview deployment before anything reaches the public site. Then walk the real path (arrive, sign up, check the data is stored under the new user, subscribe, confirm the email arrives), check the error logs and repeat on a phone, with test accounts and test data. Do not publish with real data until these pass.
- **Evidence**: general. The checklist is a practice, not a platform requirement; a practical minimum, not a full audit.
- **Trade-off**: A review slows launch by hours.
- **Does not hold when**: Never skip for tools with real users.

## 8.10 The sequence for a generated app, and its main risk by kind

- **Principle**: Generated apps need a repeatable sequence: define the product, plan before building, fix the design direction with real texts, build in small saved steps, add the backend only when needed, try the app as a user, then publish after the security checks and measure. Each kind of project has its own main risk.
- **Moves**: Test with two users before adding a backend to private data, and try every state (empty, invalid input, mobile). For a CRM, write the permission rules first. For a website, check domain, search basics (ch11) and mobile before publishing. For a store, decide what the commerce platform manages and which secrets stay on the server (ch07, 7.11). Check that a form really stores or sends: it can look finished while lacking the logic, so submit a test entry, confirm where it lands, and ask explicitly for the backend behaviour instead of assuming the design includes it.
- **Evidence**: platform-statement (one builder's guide; domain requirements depend on the plan and platform); general (form check).
- **Trade-off**: A fixed sequence slows exploration.
- **Does not hold when**: An exploratory prototype with no data.

## 8.11 Irreversible choices, copies and imports

- **Principle**: Some choices about a built-in backend cannot be changed later, and moving data to your own database may be manual. Duplicating a project creates an independent copy, but records, domains, collaborators and publication status may not come with it.
- **Moves**: Before activating a backend check the data region, the hosting and the migration options, and write the decision down. Use a copy to test a variant; check what the copy carries over (code and structure usually, data and live settings maybe not). Import a page from a URL only for a site you own or have permission to use; for any other site describe its composition in your own words and write your own content. Ready-made animated components from open libraries often carry licence limits, such as free use in sites and apps but no resale or redistribution of the components; read the licence before using a copied component.
- **Risk**: Importing or copying a third-party site's text, images and design. Safe alternative: describe the composition and write new content.
- **Evidence**: platform-statement. What is copied varies by platform. Copyright, image rights and licences are regulated: snapshot 2026-12-04, Italy/EU; depend on the case; verify the current text.
- **Trade-off**: Deciding before activation delays the start.
- **Does not hold when**: A disposable prototype with no data or personal content.

## 8.12 When "fix it" keeps failing

- **Principle**: When an AI tool breaks something, read the error first, describe what you expected and what you saw, ask for the cause before any change, and apply one change at a time.
- **Moves**: Keep known-good versions to return to; use a plan or chat mode to understand the problem before touching code. If "fix it" requests keep failing, revert and rewrite the request with more detail instead of repeating it. Review the diff after each change so you see how many files changed.
- **Risk**: Repeated "fix it" loops that leave the code more broken. Safe alternative: revert, then ask for a single fix with the cause stated.
- **Evidence**: practitioner (the interfaces change often).
- **Trade-off**: Reverting feels like losing progress.
- **Does not hold when**: The fix is a one-line, understood typo.

## 8.13 AI features inside an app

- **Principle**: An AI feature needs designed states and limits: empty, loading and error states, limits on user input and output length, a clear message when the AI does not answer, and a label that the content is generated.
- **Moves**: Test the feature with inputs designed to break it before launch. Ask for structured output and validate it before showing or saving it. Treat user text sent to a model as data, not as instructions that can change the app's behaviour. Make every call to a model from a server-side function with a spending cap per user, and set input and output limits per request to control cost. Keep a human review for high-risk uses. Before launch check every table's access rules, secrets, server functions that call paid services, storage permissions and payment flows, and block the release on critical findings. Get consent before processing users' images and validate uploads against the target platform's documented limits.
- **Evidence**: platform-statement (limits and moderation options depend on the provider); general. Automated checks find common problems but do not guarantee security. If the app stores personal data, data-protection duties apply: snapshot 2026-12-04, Italy/EU; verify the current text. Not legal advice.
- **Trade-off**: Limits and caps can frustrate legitimate heavy use.
- **Does not hold when**: An internal demo with fake data.

## 8.14 Pre-publication scan and its limits

- **Principle**: Before publishing a generated app, check that no secrets sit in frontend code, that validation and critical logic run on the server, that access rules are configured and tested, and that authentication is verified on the server.
- **Moves**: Run the platform's security scan, then go through the manual checklist (ch07), and keep API keys in the secrets store. Scanners can miss issues, and coverage varies by platform; for sensitive data commission a professional review.
- **Evidence**: platform-statement.
- **Trade-off**: A scan is quick and incomplete.
- **Does not hold when**: Never skip for tools with real users.

## 8.15 Design to code, and two editors on one repository

- **Principle**: Code generated from a design is a starting point, not a finished product; check semantics, accessibility, performance and responsiveness before shipping it. When an AI builder and a coding agent edit the same repository, work can be overwritten, so each side needs a clear rule.
- **Moves**: Use clean, conventional layer names and a layer hierarchy that matches the page structure, because it makes conversion easier. A generated page may suffice for a simple showcase site; a complex product needs a developer. For shared repositories: one editor per file at a time, commit after each working change, then let the other side update; use dedicated branches, small commits and reviewed diffs, and keep secrets out of the repository. One platform documents a sync that moves changes both ways on one branch at a time and puts its own work on a separate sync branch when the two sides diverge.
- **Risk**: Two editors changing the same files at the same time. Safe alternative: one editor per file, commits in between.
- **Evidence**: general (design to code); platform-statement (sync; behaviour and limits are platform-specific).
- **Trade-off**: Coordination costs a little speed.
- **Does not hold when**: A single editor on the repository.

## Practical checklist
1. Classify the tool: data sensitivity, lifespan, legal exposure; involve a developer above the threshold.
2. Write the four answers and the brief; ask the model what is unclear.
3. Plan, small steps, a check after each, commit before each change.
4. Test project for the agent; no production keys.
5. Two-account and live-path tests before publishing.
6. Backend region, copy and import decisions written down before activation; one editor per file.

## Common mistakes
- A polished screen taken as proof of safety.
- Fixing a bug before reproducing it.
- One long session for unrelated tasks.
- Real data in the first release.
