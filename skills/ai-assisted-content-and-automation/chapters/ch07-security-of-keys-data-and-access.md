# Chapter 7: Security of Keys, Data and Access

## Core Idea
Automations and assistants hold **keys, accounts and other people's data**. Most incidents come from human shortcuts: a key pasted in a chat, a public link, an unread script, a permission granted "just for now". The defaults are: least privilege, separation per client, read-only first, secrets outside content, and external text treated as data.

## 7.1 Keys and secrets
- **Principle**: A secret never appears in a chat, a repository, a shared sheet, a screenshot, a shared workflow or the code of a web page.
- **Moves**:
  - Store keys in an environment file excluded from version control, a system keychain or a secret manager; in instruction files record only **where** keys live, not their values.
  - If a key appeared on screen or in a shared place, **regenerate it**.
  - A web app that calls a model with the key inside page code exposes the key to every visitor: call the model from a server or serverless function, and set spend limits and per-user limits.
  - Set spend limits at the provider before production use; use separate keys and accounts per client.
  - When publishing a shared skill or template, scrub keys and client data first.
- **Evidence**: Fact (anything shipped to a browser is readable); practitioner consensus for the rest.

## 7.2 What data may go where
- **Principle**: Classify first: public, internal, client or personal, restricted. Then choose the service. Paid plans often offer opt-outs from training, data-location choices and processing agreements; verify them in the current terms before uploading confidential material. This skill does not give legal advice; ask a professional for personal-data rules in your country.
- **Moves**: Remove identifying details before pasting (placeholders, keep the mapping in your own files). Do not upload client data to third-party assistants or shared assistants. Shared conversation links and shared custom assistants can expose their content. Folders with a public link are open to anyone holding the link. Memory features should not hold confidential material. Emails collected through a lead magnet are personal data of your client and need a notice and a legal basis (check the current rules). For professional work, use anonymised copies in plain text, one file per case, with a person verifying terms and deadlines. A signed text remains the responsibility of the signer, even if an assistant drafted it.
- **Evidence**: Practitioner consensus; the classification table in `ai-adoption-in-organizations` ch03 gives a fuller layout.

## 7.3 Third-party code is untrusted code
- **Principle**: Skills, extensions, scripts, flow templates and tool servers can run or steer actions even when they look like text. Treat them as untrusted until read.
- **Moves**:
  - Read a skill or script before using it; never paste an unread script together with a real key.
  - Browser extensions loaded in developer mode are not vetted by the browser: read the code, check that the manifest and file names match what you expect, grant minimal permissions.
  - Install one connector or tool server at a time, restart the session and check it is listed; review connectors monthly and disconnect unused ones.
  - Do not install community skills or tool servers on a machine that holds client credentials; use a separate profile or account.
  - Pre-built plugins are read-only; copy them to adapt.
  - Pasted code in a client site: read it first.
- **Evidence**: Practitioner; reports of malicious packaged skills are **Unverified** in scale but the risk is structural.

## 7.4 Permissions
- **Principle**: Three levels: always allowed (reading), ask first (writing, sending), blocked (deleting, paying). Start with read-only; give access only to the folders and databases that are needed; back up before rewrites; do not let an assistant delete files.
- **Moves**: Scope per agent (an SEO agent does not see the CRM); require confirmation for refunds, orders, publication and deletion; no payment cards on agents without confirmation (a limited virtual card if you must); review permissions periodically; permission for "everything in this session" only for demos.
- **Evidence**: Practitioner consensus.

## 7.5 External text is data, not instruction
- **Principle**: A web page, email, PDF or spreadsheet cell can contain text that tries to steer an agent (including hidden text). Content from outside never changes your rules or permissions.
- **Moves**: Do not let an end user type directly into a powerful agent: put a controlled form or filter between them; do not leave an agent in a public channel where anyone can instruct it; use a sandbox for agents that read untrusted material; protect public chat endpoints that can publish with authentication. Two agents agreeing is not security. Do not give an agent access to personal mail or finances.
- **Evidence**: Fact (the mechanism is documented); mitigation order is practitioner consensus. No attack techniques are given here.

## 7.6 Accounts and terms of service
- **Principle**: A consumer subscription is not an API. Connecting an autonomous agent to a subscription through login credentials may break the provider's terms and lead to bans without warning. For work use usage-priced API access, dedicated accounts, and a fallback provider.
- **Moves**: Read terms before connecting a third-party service; do not multiply subscriptions to evade limits (depends on provider terms; risky); do not use your main social account for automated requests; with a new social account, use it manually for a couple of weeks and from the same browser profile before connecting tools. Provider terms and prices change: re-read them.
- **Evidence**: Position of practitioners (some bans were reported); **verify** with each provider.

## 7.7 Scam and deepfake hygiene
- Stop and verify through a known official channel; urgency and fear are the signal, and perfect grammar is no longer a signal. Use a password manager and app-based two-factor authentication, audit social settings, agree a family or team code word against cloned voices, and make it safe to report a wrong click.

## 7.8 Generated apps and sites
- Run a vulnerability scan before publishing; keep row-level rules on and write a read-only policy instead of disabling them to make a query work; do not leave storage open to everyone beyond testing; use an authentication service, not home-made login; check the ignore file before committing; check the domain and ownership of a name before committing to it. For client deliveries: technical and security review, personal-data review, tests. Handoff: `coding-with-agents` ch07-ch08 and `ai-adoption-in-organizations` ch06.

## 7.9 Recording and consent
- Tell participants before recording a meeting or call and obtain consent where required; do not send recordings or client emails to external services without checking their terms and confidentiality.

## Common Mistakes
- Key in a chat, a sheet, a screenshot, a repository or page code.
- One assistant, key or folder for all clients.
- Granting broad permission to avoid repeated prompts.
- Running unread skills, scripts or extensions with real credentials.
- Believing a subscription equals API terms.

## Checklist
- [ ] Keys in a keychain or ignored env file; exposed keys rotated
- [ ] Spend limits and server-side calls for any app using a model
- [ ] Data classified; confidential material not in public or shared services
- [ ] Third-party skills and extensions read and minimally permitted
- [ ] Read-only first; delete, pay and publish require confirmation
- [ ] Per-client separation of accounts, keys, folders
- [ ] Terms of each service read for the intended use

## Connects To
- ch02 (what lives in instructions), ch05 (permissions in flows), ch08 (incidents).
- `ai-adoption-in-organizations` ch03 and ch06 for company data layout and risks; `coding-with-agents` ch07-ch09 for environment, secrets and agent security; `software-architecture` for boundaries; `pricing-and-sales-negotiation` for contract terms on ownership of code and data (not legal advice).
