# Chapter 9: Usage Rules, Data Handling and an EU AI Regulation Snapshot

## Core Idea
This chapter covers the written rules that let people use AI tools without leaking data, and a dated theory snapshot of EU rules on AI literacy and transparency. **Dated theory, Italy/EU, snapshot 2026-12-04.** It describes what sources say, not what an organization is required to do; it is not legal advice. Application dates and wording have been amended and platform terms change: **verify the current text** with the official source and a professional. For general business law (contracts, liability, data-protection basics) see `business-law-basics-italy`.

## 9.1 Plan terms decide where data may go
- **Principle**: Whether data entered into an AI tool is used for training depends on the plan and its settings. Consumer plans may use content to improve models unless the setting is turned off; business, enterprise and API plans do not use inputs for training by default. On some free tiers, submitted content may be used to improve the provider's products, so the tier's data-use terms decide what client material may be sent. Assuming a company is automatically protected is a false belief.
- **How it works**: For each tool, record in a register: does the provider use data for training, how long inputs and outputs are kept, where they are processed, and whether a data processing agreement exists. These terms differ by plan and change over time.
- **Moves**: Check plan, privacy settings and processing terms before entering personal or client data; prefer business accounts with verified settings; re-check terms before each renewal; read the data-use terms of a tier before pasting client content into it, and keep client material out of shared sheets and prompts unless the terms clearly allow that use.
- **Risk**: Using personal accounts for company data pushes use onto unmanaged devices and accounts. Safe alternative: an approved business plan, a written policy and data-processing terms; practitioners report that an approved option reduces hidden use.
- **Evidence**: platform-statement for the plan differences; general for the register.
- **Trade-off**: Business plans cost money; unmanaged personal use costs control.
- **Does not hold when**: The data is already public.
- Verify the current text: provider terms and data-protection law (Italy/EU, snapshot 2026-12-04).

## 9.2 Anonymise before sending, label what remains
- **Principle**: Remove personal details of clients, customers, commenters and third parties before material goes to an external AI service, and label every figure with its year and origin, because a model cannot know which source is the most recent unless told.
- **Moves**: Replace names, company names, contacts, billing data and confidential figures with placeholders in transcripts, notes, exports and questions. Keep only the fields needed for the analysis and ask the assistant to say when the data is not enough. Write year and origin next to each figure in the prompt. Share only your own performance data; performance exports can contain third-party and client personal data (for example commenters' names). Evaluate an external service before uploading anything, and check the provider's training settings.
- **Benchmarks and public content**: Benchmark only public content, respect the platforms' terms on automated collection, use public aggregated figures, document the source of each, and ask the assistant to separate what comes from the material given from what it infers, keeping that label in the output. Collecting or loading users' personal data can breach platform terms and data-protection rules.
- **Risk**: Sending unredacted client data to an external service; anonymise first and use a service whose terms you have checked.
- **Evidence**: general.
- **Trade-off**: Anonymising costs time and can remove context the answer needs.
- **Does not hold when**: Processing is permitted by a legal basis and an agreed approved tool; the rule then moves to that tool's terms.
- Verify the current text: data-protection rules (Italy/EU, snapshot 2026-12-04) and the client contract.

## 9.3 Client data and tools the client has not approved
- **Principle**: The AI proposes, the person decides, and the decision needs a name. Do not paste lead lists, customer emails or confidential client material into tools that the client has not authorised.
- **Moves**: Before using an external tool with client data, check the client agreement and the tool's data terms; otherwise use anonymised or invented examples. Keep one conversation per task so context does not mix, verify facts and numbers at the source, and record who approved each AI-assisted output.
- **Evidence**: general.
- **Trade-off**: Examples built from invented data are less realistic.
- Verify the current text of the client contract and the applicable data-protection rules.

## 9.4 Persistent instructions and secrets
- **Principle**: Persistent instructions (global profile or memory settings) are not a safe place for confidential data. They may be used to improve a model unless you opt out, appear in data exports, and third-party plug-ins may receive them.
- **Moves**: Keep confidential data out of persistent instructions; check training and sharing settings before saving any personal or client detail; store such data in an approved, access-controlled location and refer to it. Never paste passwords or keys into a prompt; keep them in a system keychain or secret store and refer to them by name.
- **Evidence**: platform-statement. Settings and retention terms change.
- Verify the current text of the provider settings and terms.

## 9.5 Integrations: read, write and publish are different permissions
- **Principle**: Integrations that let people start agents from a chat app and integrations that publish outputs are different permissions and need separate review. Grant the minimum.
- **Moves**: Before connecting, list what the integration may read (mentions, thread history, files) and what it may write (messages, files). Keep human approval before anything is published; try first on a test channel with no sensitive data.
- **Evidence**: platform-statement. Plan requirements and app names change; re-check them.
- **Trade-off**: Approval and test channels slow the first rollout.
- See ch06 section 6.3 for deny-by-default access.

## 9.6 Social accounts: drafts by the agent, publishing by a person
- **Principle**: Giving an agent direct access to social accounts is a separate and sensitive decision, not a default step. The agent prepares drafts; a person publishes and replies.
- **Moves**: Downloadable archives often lack engagement metrics, so enter them by hand or from analytics. Decide deliberately and separately whether any agent may read a live account. Platforms state that they limit automated commenting, engagement groups and unauthorised third-party tools, because these create artificial conversations.
- **Risk**: Automated commenting or engagement groups, which platforms restrict. Safe alternative: human-written replies.
- **Evidence**: general for the decision; platform-statement for the restrictions. Access rules and platform terms change; re-check before automating any interaction.
- See `ai-assisted-content-and-automation` for content pipelines and approval gates.

## 9.7 The one-page usage rule and the internal policy
- **Principle**: A short usage rule names the approved tools, the forbidden data, mandatory human review, source citation and a reporting channel. An internal policy adds who is responsible for output, how AI content is labelled when required, how incidents are reported and what training is planned. It is useful only if it can be enforced.
- **Moves**: Forbid credentials, health data and secrets in any tool. Require human review before results go out. Apply least privilege and human approval for high-impact actions. Name who receives error reports. Write the policy as a short, applicable document, communicate it and review it periodically; a policy that nobody checks does not show that the rules are followed.
- **Risk**: Sensitive data entered into tools that are not approved. Safe alternative: an approved-tool list and a forbidden-data list written into the rule.
- **Evidence**: general. A policy is not a legal requirement in the sources read; a certificate or AI officer is not required.
- **Trade-off**: A longer policy covers more and is read less.
- Verify the current text for any sector-specific duty.

## 9.8 EU AI Act snapshot: AI literacy (Article 4)
- **Principle**: Article 4 asks providers and deployers to take measures to promote AI literacy among staff and others who operate AI systems for them, taking into account their knowledge, experience, education and the context of use. A 2026 amendment changed the wording from ensuring a sufficient level to promoting its development, an obligation of means rather than of result.
- **Sources disagree**: ch06 section 6.7 and ch02 section 2.7 describe regions requiring training with documentation; the guidance read for this chapter treats the duty as one of means and says certificates, measured knowledge levels or a mandatory AI officer are not required. Both are kept; read the current official text.
- **Moves** (as a practical reading, not an instruction): plan role-based training for everyone who uses or manages AI tools, including contractors who operate systems on the organization's behalf, and document what was done. Staff who use high-risk systems also need training on human oversight.
- **Training register**: optional under EU guidance, but the simplest way to show what was done. Suggested columns: date, recipients by role, content, duration, trainer or source, outcome, next review date. Fill the first rows for the roles that use AI daily and set the next review date.
- **Evidence**: platform-statement (an EU guidance Q&A and a summary of the amendment). The obligation applied from 2 February 2025 and supervision from 2 August 2026, according to those sources.
- **Does not hold when**: The organization neither provides nor deploys AI systems under the Act's definitions; then the question is whether the Act applies at all, for a professional.
- Verify the current text.

## 9.9 EU AI Act snapshot: transparency for generated media (Article 50)
- **Principle**: Under the transparency article, providers of generative AI mark outputs in a machine-readable way, and deployers disclose deepfakes. AI-generated or manipulated images that resemble real people, places or events and could seem authentic are declared as artificial; for evidently creative, artistic or satirical works the disclosure is lighter and must not hinder the work. The article also covers certain AI-generated text on matters of public interest.
- **Sources disagree on timing**: one source gives 2 August 2026 as the date of application and another notes that the timing has been amended, with later amendments not checked. Do not state a date as settled; check the official EU source for Article 50.
- **Moves**: Before publishing an AI-generated image, decide how it will be labelled and whether it could count as a deepfake. Keep a record of which tool produced which asset. Platform labelling policies are separate from the law and change; check each platform's current policy.
- **Evidence**: primary-source.
- **Trade-off**: Labelling can reduce reach on some platforms; the legal and platform questions are separate.
- **Does not hold when**: The content is not AI-generated or manipulated, or the work is evidently artistic; the lighter rule then applies, as read by a professional.
- Verify the current text, including national implementing rules.

## 9.10 A seven-step compliance check
- **Principle**: A practical check, built from the sources above and no substitute for legal review.
- **Steps**: 1. Inventory all AI tools with their role. 2. Check them against prohibited practices. 3. Plan role-based training and a log. 4. Approve and communicate a policy. 5. Check each vendor's data terms and processing agreement. 6. Require human approval and labelling for outputs that leave the company, where required. 7. Review periodically with a named person.
- **Moves**: Work through the steps in order, record the result of each in the register, and assign one person to the periodic review.
- **Evidence**: general.
- **Does not hold when**: The tools are used only for personal, non-professional purposes.
- Verify the current text.

## Common Mistakes
- Assuming a company account is private without reading the plan terms.
- Saving client details in persistent instructions.
- Treating a policy as done once written.
- Quoting a regulation date as settled when it has been amended.
- Letting an agent publish or reply on a live account.

## Checklist
- [ ] Per-tool register: training use, retention, location, processing agreement
- [ ] Anonymisation step and year/origin labels in prompts
- [ ] No secrets in prompts, persistent instructions or shared config
- [ ] Integration read/write rights listed; approval before publishing
- [ ] One-page usage rule communicated
- [ ] Training log kept with next review date
- [ ] Labelling decision for AI-made media recorded
- [ ] Official EU text re-read before relying on any date

## Connects To
- ch02 (training), ch03 (local vs public), ch06 (access, regulation pointer), ch08 (pilots and calendar).
- `business-law-basics-italy` for general contract and data-protection basics; `ai-assisted-content-and-automation` for labelling and publishing workflows; `coding-with-agents` for secret handling in agent configuration.
