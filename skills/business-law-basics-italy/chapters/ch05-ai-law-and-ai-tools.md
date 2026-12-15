# Chapter 5: AI Law and AI Tools in Work

Dated theory for Italy and the EU, snapshot 2026-12-04. General information, not legal advice. Application dates cited below come from secondary sources and amendments in progress; they are orientation only. Every section ends with the instruction to verify the current text. For governing AI inside a team, see `ai-adoption-in-organizations`.

## 5.1 Roles under the EU AI Act

**Principle.** AI Act obligations depend on role, and one company can hold different roles for different systems.

**How it works.**
- A provider develops, or has developed, an AI system or general-purpose model and places it on the market or puts it into service under its own name or trademark. A deployer uses an AI system under its own authority, except for purely personal, non-professional use (Article 3 definitions).
- Building an assistant on a third-party model and offering it to clients under your own name probably makes you the provider of that system, while the client is the deployer. This is a reading of the definitions, not the regulation's text; edge cases (a modified model, a client's trademark, white-label offers) go to a lawyer.
- AI features inside existing software count as tools in use.

**Moves (common practice).** Keep a register: tool, supplier, purpose, data processed, owner, and the role per system (who places it on the market, under whose name, whether it is used professionally).

**Evidence.** primary-source for definitions; general for the reading.

**Trade-off.** A register is light administration now; undocumented use becomes hard to reconstruct when a client asks.

**Does not hold when.** The use is purely personal and non-professional.

Verify the current text before relying on this section.

## 5.2 Prohibited practices and high-risk areas

**Principle.** Some AI uses are banned outright and others sit in listed high-risk areas with heavier obligations.

**How it works.**
- Prohibited practices include subliminal or deceptive techniques that significantly distort decisions, exploitation of vulnerabilities linked to age, disability or social condition, social scoring, untargeted scraping of facial images to build databases, and emotion recognition in workplaces and schools except for medical or safety reasons. The first set has applied since 2 February 2025; one source states two further bans (non-consensual realistic sexual imagery of identifiable people, and child sexual abuse material) from 2 December 2026.
- High-risk AI is grouped into eight areas in an annex: biometrics, critical infrastructure, education, employment and worker management (selection, CV screening, promotion or dismissal decisions, performance monitoring), essential services such as credit and insurance, law enforcement, migration and justice. One EU policy page places application dates for the annex areas at 2 December 2027 and for product-linked systems at 2 August 2028 after a 2026 amendment; that page is secondary to the Official Journal, so the schedule is re-checked rather than assumed. AI use cases are mapped against the staged deadlines.
- Software that infers mood or emotion from employees or candidates, or that screens candidates, ranks workers or decides on credit or insurance, is checked against these lists before deployment.

**Evidence.** primary-source for the prohibitions; platform-statement for the dates (EU policy page).

**Trade-off.** An early check costs little; a retrofitted check costs more.

**Does not hold when.** An amendment has moved the dates; schedules in this area changed in 2026.

Verify the current text before relying on this section.

## 5.3 Transparency, marking and deepfakes

**Principle.** People are told when they deal with AI or see realistic synthetic content, with separate duties for providers and for those who publish.

**How it works.**
- Transparency duties apply from 2 August 2026 per the sources reviewed: a chatbot used with the public makes clear it is AI unless this is obvious from context; generated content is marked as far as possible; deepfakes are disclosed; AI-written texts published to inform the public on matters of public interest are disclosed unless a human takes editorial responsibility.
- The marking duty is on providers (machine-readable) and the disclosure of deepfakes on those who publish them, with a reduced form for evidently artistic or fictional works (Article 50). A law-firm note reports that the marking deadline for systems on the market before 2 August 2026 moved to 2 December 2026; that was not checked against the Official Journal. Application dates and scope can change with later amendments.
- When a synthetic voice calls real people, the disclosure duty is relevant; rehearsing alone with a tool no one else hears does not raise the same question.
- Platforms separately require labelling of realistic altered content and may limit reach of undisclosed content; content-provenance standards record origin and edits.

**Evidence.** primary-source; platform-statement for platform rules.

**Trade-off.** Visible labels may reduce engagement slightly; undisclosed content risks both legal and platform consequences.

**Does not hold when.** The AI nature is obvious from context.

Verify the current text before relying on this section.

## 5.4 Fines and AI literacy

**Principle.** Fine tiers show where the Act places weight; the literacy duty carries no fixed fine.

**How it works.**
- Platform statement of the tiers, as orientation only: for prohibited practices up to 35 million euro or 7% of worldwide annual turnover, whichever is higher; for operator obligations including transparency up to 15 million or 3%; for incorrect or misleading information to authorities up to 7.5 million or 1%. For SMEs the lower of the two amounts applies. The source page shows previous and amended text, so the Official Journal is the check.
- Article 4 requires providers and deployers to take measures supporting the AI literacy of staff. The EU sets no fixed fine; enforcement lies with national authorities applying proportionate sanctions under national law; missing training weighs more if an incident happens; the Act creates no criminal offence or damages right, though a harmed person can sue under national law. A legal note reports that a 2026 amending regulation keeps this duty with supportive wording; not checked against the official text.
- Clients and partners increasingly ask suppliers what they do about AI; documentation and training records are what gets shown (general reasoning).

**Evidence.** platform-statement for tiers; primary-source for Article 4.

**Trade-off.** Training records cost little to keep; their absence is mostly a commercial risk.

**Does not hold when.** National sanctions for the article differ; not checked.

Verify the current text before relying on this section.

## 5.5 The AI Act and the GDPR together

**Principle.** The AI Act does not replace the GDPR; personal data in prompts stays subject to its principles.

**How it works.**
- Lawfulness, purpose limitation, minimisation, accuracy, storage limitation, integrity, confidentiality and accountability apply to prompts. Public data remains covered.
- A tool that processes personal data for you needs a processor contract (chapter 1). Personal data enters prompts only with a legal basis, a defined purpose and an adequate contract, and only the minimum needed.
- Guidance on AI from one national authority says minimisation does not forbid large datasets, but data is selected and cleaned, retention is justified, and people are informed and can exercise access, rectification, objection and erasure. It is one authority's recommendation, not a binding rule for every country.
- Consumer AI accounts are the typical place where passwords, identity documents, health data and confidential client material do not belong: approved business accounts with verified settings, anonymised inputs and only the connections a task needs are the safer alternative.
- Before using a tool on work data, the terms are read in writing for each vendor and plan: whether provider data is used for training, how long feedback or logs are retained, and whether zero-retention terms apply and which features fall outside them. Terms change.

**Evidence.** primary-source for the GDPR points; platform-statement for terms.

**Trade-off.** Business accounts cost money and administration; consumer accounts do not suit client data.

**Does not hold when.** Data is properly anonymised.

Verify the current text before relying on this section.

## 5.6 Rights in AI output and in tool terms

**Principle.** Ownership and permitted use of generated material depend on law that is still evolving and on the licence of the tool and the plan.

**How it works.**
- Copyright in generated video or images depends on human creative control: purely AI-generated material may be unprotected; human selection, arrangement and creative modification may be protected case by case. One 2025 US government report covers US law only; Italian and EU positions were not checked.
- Terms of use differ by vendor and plan; commercial use and output ownership depend on them. Free tiers generally allow non-commercial use only; paid tiers allow commercial use under the service's policy. Some vendors offer indemnity for commercial use; whether a plan includes it has to be checked. "Commercially safe" claims describe training data and may be incomplete; the rights you can rely on are in the licence terms. Sources disagree about at least one vendor's training data (a vendor claim versus a press report that some images were not clearly declared).
- Voice cloning rests on recordings of your own voice or of one you are authorised to use; consent for another person's voice is written. Recognisable real people and third-party marks are avoided without consent.
- Responsibility for AI output usually falls on whoever uses and publishes it; the split with the provider depends on contracts, to be settled with a lawyer.
- Provenance register: for each generated asset, model and version, prompt, date, reference images, licence of each asset and who approved it. Proof of an active plan at the time of creating commercial material is kept.

**Evidence.** primary-source for the US report; platform-statement for terms; general for the register.

**Trade-off.** Provenance records cost minutes per asset and make later rights questions answerable.

**Does not hold when.** A client brief or contract sets its own AI rules.

Verify the current text before relying on this section.

## 5.7 Risk levels, client data in AI tools and generated style

**Principle.** The AI Act sorts systems into four risk levels, and client work adds a layer of client acceptance and tool terms.

**How it works.**
- The four levels are unacceptable, high, transparency-risk and minimal. Obligations apply in phases: some prohibitions first, high-risk and general-purpose model obligations later. Application dates stated on an official EU page at the snapshot were revised by a later simplification package, so the schedule is re-checked.
- Each AI use in a project is mapped to the level it falls under and to the date its obligations apply. A voluntary AI risk-management framework can sit beside the legal timeline as an internal reference.
- Personal AI subscriptions are usually not suited to client data; team or business plans normally add administrative controls and data settings. When working for a third party, the client's acceptance of AI tools is confirmed, together with the plan in use and the provider's data-use terms.
- Before prompting, names, contact details and sensitive information not needed for the task are removed or anonymised; the purpose is recorded; AI output stays unverified until a person has checked it. An AI-generated text is not a legal check of an offer or a guarantee.
- Some generators can imitate the style of a named living artist, a contested practice with court cases ongoing; style references or the tool's style settings are the alternative to artist names in prompts. A record of how each image was generated is kept, and "commercially safe" statements are read against the licence terms of the plan (5.6).
- A synthetic voice calling real people announces that the caller is an automated assistant at the start, before any question, as the transparency rule indicates (5.3).

**Risk.** Pasting client or personal data into a general-purpose AI tool, and naming living artists in prompts for commercial work. Safer alternatives: minimised and anonymised data with a provider whose terms fit, and own style references.

**Evidence.** primary-source for the levels; general for the client-work practice; platform-statement for the dates.

**Trade-off.** Mapping use cases takes an hour per project and avoids retrofitting.

**Does not hold when.** An amendment changed the levels or the dates.

Verify the current text before relying on this section.
