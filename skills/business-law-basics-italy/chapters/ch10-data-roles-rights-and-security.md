# Chapter 10: Data Roles, Principles, Rights, Security and Transfers

Dated theory for Italy and the EU, snapshot 2026-12-04. General information, not legal advice. Every section ends with the instruction to verify the current text. This chapter extends chapter 1 (bases, notices, processors) with roles, the full list of principles, children, rights, security and transfers.

## 10.1 Controller, processor and recipient: roles follow the facts

**Principle.** The controller decides purposes and means of processing; a processor handles data on the controller's behalf; a recipient simply receives data. Roles follow who actually decides, not the labels used in a contract.

**How it works.**
- A small agency is usually controller for its own contacts and newsletter subscribers, while its email, hosting and CRM providers are usually processors.
- When an agency runs a client's customer data on the client's instructions, it is often the processor and the client the controller. The same agency can hold both roles for different data.
- Carriers, payment providers and shop platforms are usually processors for order data, and are bound by contract in that role (chapter 1).
- Each client's data and documents stay separate, so that one client never sees another's information; documents, data or reports of one client are not reused for another without the owner's consent. Separation is built into storage and access, not only into file names.

**Moves (common practice).** Write down, per data flow, who decides purposes and who acts on instructions; re-read the roles when a service grows beyond what the contract describes.

**Evidence.** primary-source for the definitions; general for the agency examples.

**Trade-off.** A role map takes time; a wrong label in a contract does not change the legal role and can leave a duty unassigned.

**Does not hold when.** The facts of a case differ from the usual pattern (a provider that sets its own purposes for the data can become a controller); such cases go to a professional.

Verify the current text before relying on this section.

## 10.2 The processor contract in detail

**Principle.** A processor acts under a written contract or legal act; electronic form is allowed.

**How it works.**
- The contract covers subject and duration, the types of data, processing only on documented instructions, staff confidentiality, security measures, rules for sub-processors, help with data-subject rights, deletion or return at the end, and audits (GDPR Art. 28).
- Providers that transfer data outside the EU usually include standard contractual clauses in their data processing addendum; transfer rules change over time.
- For a customer-relationship tool the same list applies: documented instructions, confidentiality and security, help with data-subject rights, deletion or return at the end of service, and control over its sub-processors.

**Moves (common practice).** Before choosing a provider that handles personal data, compare its data processing addendum with the list above and keep it with the vendor file.

**Evidence.** primary-source.

**Trade-off.** Reading addenda is slow; a missing clause found later is harder to fix.

**Does not hold when.** The provider receives no personal data.

Verify the current text before relying on this section.

## 10.3 The seven principles as a design checklist

**Principle.** Every processing follows seven principles (GDPR Art. 5): lawfulness, fairness and transparency; purpose limitation; data minimisation; accuracy; storage limitation; integrity and confidentiality; and accountability, meaning the controller can demonstrate compliance.

**How it works.**
- Personal data is any information about an identified or identifiable person, including indirect identifiers such as an identification number, location data or an online identifier. Processing is any operation on it, from collection and storage to deletion; keeping a list of names already counts.
- Email addresses, cookie identifiers and IP addresses linked to a person are treated as personal data.
- Each principle turns into a question before a form goes live: is there a legal basis, is the purpose stated, is each field needed, can errors be corrected, how long is the data kept, who can access it.
- Purpose limitation applies to monetisation too: data collected for one purpose is not used in an incompatible way, and a new use needs its own check of purpose and basis. Selling or handing lists to third parties is a separate processing with its own notice and specific consent.
- A simple table, one row per collection point with data, purpose, legal basis and retention, is the starting point of a processing register. An empty cell is a gap that already exists, and a retention period should end with a defined action such as deletion or anonymisation. Formal register duties depend on organisation size and activity.

**Moves (common practice).** Fill the four columns for each form or tool; involve a data-protection officer or a lawyer on real projects.

**Evidence.** primary-source.

**Trade-off.** A register is light to start and needs upkeep; an outdated register misleads more than none.

**Does not hold when.** Data is truly anonymous (chapter 1).

Verify the current text before relying on this section.

## 10.4 Age threshold for consent online

**Principle.** Under the Italian data-protection code, the age threshold for a person's own consent to online information-society services is 14 years.

**How it works.** A service that can reach people under 14 needs an age check or a different consent route, such as consent from the person with parental responsibility. The threshold is a national choice within the EU framework, so other member states differ. Child-related contexts also carry stricter conditions in legitimate-interest balancing (chapter 1), and session-recording tools are not used on sites aimed at minors (chapter 4).

**Evidence.** primary-source (checked against the official text on 2026-12-03, not reopened on 2026-12-04).

**Trade-off.** An age gate adds friction and records; no gate leaves the consent question open.

**Does not hold when.** The processing rests on a basis other than consent.

Verify the current text before relying on this section.

## 10.5 Rights of the person, objection and breach

**Principle.** A person can obtain access (with a free copy), portability where the basis is consent or contract, rectification, erasure and objection. Objection to direct marketing, including linked profiling, is always available.

**How it works.**
- A request is answered within one month, extendable by two further months for complex requests (platform-statement).
- The right to object is presented clearly and separately from other information, at the latest at the first contact; once a person objects, the marketing use stops.
- A personal-data breach is notified to the authority within 72 hours where there is a risk to people, and to the individuals concerned where the risk is high (platform-statement).

**Moves (common practice).** Put the objection route in the first message and in the notice, separate from other consents; keep a request process and a breach procedure ready in advance.

**Evidence.** platform-statement and primary-source.

**Trade-off.** Preparing procedures costs time before any request arrives; improvising under a deadline costs more.

**Does not hold when.** A statutory exception to a specific right applies; its conditions are read narrowly.

Verify the current text before relying on this section.

## 10.6 Security measures suited to the risk

**Principle.** Controllers and processors adopt technical and organisational measures suited to the risk (GDPR Art. 32).

**How it works.** The examples named include pseudonymisation and encryption; confidentiality, integrity, availability and resilience; the ability to restore after an incident; and regular testing of effectiveness. Pseudonymised data stays personal data.

**Moves (common practice).** Map each personal-data flow to its risk, choose measures for it, and test them periodically.

**Evidence.** primary-source.

**Trade-off.** Stronger measures cost effort; they scale with the risk of the flow, not with the size of the organisation.

**Does not hold when.** No personal data is processed.

Verify the current text before relying on this section.

## 10.7 Transfers outside the EU and analytics identifiers

**Principle.** Sending visitor data to a country without an adequate level of protection is a data-protection question, and a shortened IP address can still be personal data.

**How it works.**
- A 2022 decision of a national authority treated the transfer of visitor data (IP address, browser, operating system, language, time) by an analytics tool to a third country as unlawful in the circumstances, and held that an IP address stays personal data even when truncated, because the provider could enrich it with other information.
- Sources disagree: the 2021 cookie guidance (chapter 4) treats analytics like technical cookies only if, among other conditions, the IP is masked, while the 2022 decision treats a truncated IP as still identifiable in the provider's hands. The two are read together: masking is one of several conditions, not a guarantee of anonymity.
- The decision is from 2022; later transfer frameworks were not verified in the sources.
- Event parameters (search terms, page addresses) carry no personally identifiable data; responsibility lies with the site owner (chapter 1).

**Moves (common practice).** Before installing a tracking tool, check where the data is sent, whether IP addresses are stored, and what consent is required; assess the transfer and the provider's extra measures.

**Evidence.** primary-source for the decision; platform-statement for event parameters.

**Trade-off.** Tools hosted in the EU or configured to avoid transfers reduce the question and can have fewer features.

**Does not hold when.** A later adequacy framework or guidance changes the assessment.

Verify the current text before relying on this section.
