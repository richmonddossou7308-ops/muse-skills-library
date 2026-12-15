# Chapter 1: Personal Data Foundations

Dated theory for Italy and the EU, snapshot 2026-12-04. General information, not legal advice. Every section ends with the instruction to verify the current text.

## 1.1 What counts as personal data, including "public" data

**Principle.** Data protection law follows the data, not the place it was found. Contact details of a person stay personal data in a business-to-business setting; a pseudonymous history of one user is still personal data; and data that is publicly visible stays covered, because lawfulness, purpose limitation and minimisation still apply.

**How it works.**
- A name, email, voice, birth date, comment author or event history tied to one user is personal data. Being visible on a web page does not, by itself, give permission to contact the person or to reuse the data for a new purpose.
- Public comments gathered for analysis can contain personal data. Scraped public comments are covered too.
- A robots exclusion file manages crawler traffic. It is not an access control and it does not grant permission to collect data. Whether collecting a given site is lawful depends on that site's terms, database rights and data-protection rules, which a robots file does not settle.
- Individual user histories in analytics tools are personal data even when pseudonymous; deleting one user's data is irreversible, so deletion is normally limited to the roles that need it.
- Sales and customer exports contain personal data. Reporting code that needs only totals has no reason to carry names, emails or addresses.

**Moves (common practice).**
- Before a flow that uses public personal data, write the purpose and the legal basis, and collect only the fields the question needs.
- Keep analysis on defined questions; delete raw collected data after the analysis; avoid storing author identities of commenters.
- Keep credentials and exported files in restricted locations and remove temporary copies.
- Keep personal data out of URLs and event parameters, where it spreads into logs and third-party requests; the site owner carries that responsibility.

**Evidence.** primary-source for the rule that public data stays covered; general for the practices; platform-statement for the robots file role.

**Trade-off.** Narrow collection loses some analytical richness; open-ended collection of whole profiles is the pattern the rules target.

**Does not hold when.** Data is truly anonymous (not merely hashed or pseudonymised; hashing is not anonymisation). Whether that threshold is met is a technical and legal judgement per case.

Verify the current text of the GDPR and of the Italian data-protection code before relying on this section.

## 1.2 The six legal bases and the processing inventory

**Principle.** Each processing of personal data needs one legal basis for each purpose. The GDPR (Art. 6) lists six: consent, contract, legal obligation, vital interests, public interest and legitimate interest.

**How it works.**
- The basis attaches to the purpose, not to the data. The same email address can be processed under contract (an order) and under consent (a newsletter).
- Legitimate interest applies only where the processing is necessary and the controller's interest does not override the rights and freedoms of the person, especially a minor. It is not a shortcut around consent. Common practice describes a three-step assessment: the interest, the necessity, the balancing.
- Direct marketing can be considered a legitimate interest in the GDPR recitals, but only after the interest is balanced against the person's reasonable expectations from the relationship. Italian electronic-marketing rules sit alongside this and are stricter for email and SMS (see chapter 3).
- For cookies and similar tracking tools, Italian guidance holds that the controller's legitimate interest cannot justify their use; those go through consent (see chapter 4).
- Data flows can be separated by type: server logs kept for security or fraud prevention can usually rest on legitimate interest; a remarketing pixel generally cannot; analytics is a case-by-case question.

**Moves (common practice).**
- Build an inventory first, not a template: one row per collection point (form, checkout, chat, pixel, embedded map), with data, purpose, legal basis, retention. A small shop with shipping, a newsletter and an advertising pixel has at least four activities: order, invoicing, newsletter, advertising.
- Write the legitimate-interest balancing test before relying on it, and file it with the inventory.
- Re-check the inventory when a plugin, pixel or tool is added.

**Evidence.** primary-source (Art. 6 and recitals); general for the flow classification.

**Trade-off.** An inventory takes time and has to be maintained; a copied template is fast but drifts from what the site really does.

**Does not hold when.** A special-category or child-related context applies; these carry stricter conditions not covered here. Also not when a national rule overrides the general GDPR reasoning, as with Italian email marketing.

Verify the current text before relying on this section.

## 1.3 Information notices

**Principle.** At collection the controller informs the person; when the data comes from elsewhere, the information duty still applies, on a deadline.

**How it works.**
- At collection (GDPR Art. 13) the notice states: identity and contact details, purposes and legal basis, recipients, transfers outside the EU, retention period, the rights of the person, the right to withdraw consent and to complain to a supervisory authority, and whether providing the data is mandatory. If the purpose changes, the person is informed before the new use.
- When the data does not come from the person concerned, the notice also names the source and the right to object. It is due within one month of collection, or at the first contact if the data is used to contact the person.
- The privacy policy is that notice in written form: reachable from the footer and from every collection point, listing the actual processing, including third-party providers (hosting, email, payments, analytics).
- Terms and conditions are a different document from the privacy policy; they govern the commercial relationship (chapter 7).
- A birth date is personal data. The notice tells why it is collected; an optional field with a stated purpose (for example sending a gift) is the usual pattern.
- Events that collect registrations and photos carry the same duties; notice and legal basis belong to the event design, not to the clean-up after it.

**Moves (common practice).** Put a link to the notice next to each collection point; update the notice before each new use; put source and a working objection route in the first message to a person whose data was obtained elsewhere.

**Evidence.** primary-source.

**Trade-off.** A detailed notice is accurate but long; layered notices shorten the first view without removing content.

**Does not hold when.** A narrow statutory exception to the information duty applies; its conditions are interpreted narrowly.

Verify the current text before relying on this section.

## 1.4 Third-party tools, processors and client data

**Principle.** Sending personal data to an external service makes that service a recipient or a processor, and the law attaches conditions to that.

**How it works.**
- A provider that processes data for you needs a written processor contract covering documented instructions, staff confidentiality, security, prior authorisation of sub-processors, deletion or return at the end of the service, and audit rights.
- Uploading customers' records, client photographs or guest audio to an external service sends the files to a third-party server; local processing keeps them on the machine. A privacy assessment comes before the upload, and anonymised or aggregated extracts avoid the question.
- Client data is business data that needs a written agreement, and each client's data stays separated from the others'. Real protection comes from access boundaries, not only from a software filter.
- Shared sheets that hold excerpts of customer conversations are personal-data stores with their own risks: access, copies and retention.

**Moves (common practice).** Decide and record whether a tool processes locally or on a server; read its terms on storage and reuse; limit what an automated agent can reach to what the task needs; set the retention period before creating the store.

**Evidence.** primary-source for the processor clauses; general and practitioner for the rest.

**Trade-off.** Local tools protect data but may lack features; approved business accounts add administration cost.

**Does not hold when.** The material contains no personal or confidential data.

Verify the current text before relying on this section.

## 1.5 Recording calls, guests and interviews

**Principle.** A voice recording and its transcript contain personal data, so recording brings information and, where the rules require it, consent.

**How it works.**
- Participants are informed before recording; where the rules require it, their consent is obtained; the transcript is kept only as long as the purpose needs and with limited access.
- Uploading a guest's recording to an external service generally needs the guest's consent, especially for confidential content, and a check of where the service processes and stores the audio.
- Reusing recordings in AI tools requires permissions: third-party voices need consent before reuse, and confidential client material needs the client's approval and a check of the tool's data handling.
- Rules on recording calls vary by country and by case.

**Moves (common practice).** Tell participants before recording; record the basis and the retention period; keep written consent for guests; obtain approval before uploading client material, or keep it in local tools.

**Evidence.** general.

**Trade-off.** Consent steps add friction to informal conversations; skipping them risks breach and reuse limits later.

**Does not hold when.** A private recording for purely personal use falls outside business processing; the line between personal and business use is a legal question.

Verify the current text of the GDPR and the Italian data-protection code before relying on this section.
