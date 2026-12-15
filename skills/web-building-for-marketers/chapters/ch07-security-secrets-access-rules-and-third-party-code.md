# Chapter 7: Security Basics: Secrets, Access Rules, Escaping and Third-Party Code

## Purpose
Small sites and tools are rarely attacked cleverly; they leak through keys in the wrong place, tables without access rules, unescaped input and pasted scripts nobody owns. This chapter is a basic layer, not an audit. Data-protection duties that follow from these risks are regulated: snapshot 2026-12-04, Italy/EU; verify the current text. This is theory, not legal advice. Evidence labels: primary-source, platform-statement, practitioner, general.

## 7.1 Keys are credentials

- **Principle**: An API key is a credential: anyone holding it spends your quota or reads your data, so it is stored as a secret, not in a shared document, a prompt, a spreadsheet others can edit or client-side code.
- **How it works**: Anything sent to the browser can be read by any visitor. Properties of a script are visible to everyone with edit access to it, so a secret manager with access logs is safer for high-value keys.
- **Moves**: Keep keys in environment variables, a private property store or a secret manager. Set a spending limit where the provider offers one. If a key leaks, create a new key, switch to it, then disable the old one, and rotate any key that appeared in a shared file. Keep environment files out of version control; a secret committed stays in history even after deletion, so replace the credential too.
- **Risk**: Pasting keys into prompts, articles or shared sheets. Safe alternative: user-scoped store or secret manager plus rotation.
- **Evidence**: platform-statement; general. Interface steps change.
- **Trade-off**: Secret stores add a step to deployment.
- **Does not hold when**: Keys designed to be public (restricted, browser-scoped) are a different object; confirm the provider says so.

## 7.2 Public versus private keys, server versus browser

- **Principle**: The privileged key must never reach the browser; the browser may hold only credentials meant to be public.
- **Moves**: Add authentication with the provider's official set-up rather than hand-written keys or code; verify it with the provider's check and test a sign-up. Run calls that need the privileged credential on the server. Public environment variables are embedded at build time, so a missing or changed value needs a new build (ch01).
- **Risk**: Hard-coding secret keys in browser code or the repository. Safe alternative: server-only environment variables.
- **Evidence**: platform-statement. Set-up commands and file names depend on framework version.
- **Trade-off**: A server function or route is more work than calling directly from the page.
- **Does not hold when**: Public-by-design keys.

## 7.3 Sign-in versus access rules

- **Principle**: Logging a user in identifies them; it is the data-level access rules that decide what each user may read or change.
- **How it works**: In a managed database, rules must be applied inside the database. A table exposed without rules can be read and written by any role that has permissions; once protection is enabled with no rules, nothing is accessible until rules exist for each operation. The privileged service key bypasses these rules.
- **Moves**: Enable row-level protection on every table exposed to the browser; write a separate rule for read, insert, update and delete and state the role each applies to; connect the user identifier from the sign-in provider to the rule. Test with two different accounts and with no account: each must see only its own data.
- **Risk**: Relying on sign-in alone, or placing the service key in browser code. Safe alternative: rules on every table, key server-side.
- **Evidence**: platform-statement (database vendor documentation); practitioner (the two-account test). Syntax and key names differ by platform.
- **Trade-off**: Rules need care; a wrong rule is a silent leak or a silent lockout.
- **Does not hold when**: Data that is deliberately public.

## 7.4 A published risk list as questions

- **Principle**: Security review can start from a published list of common web risks (broken access control, misconfiguration, supply-chain problems, cryptographic failures, injection), read as questions about your own app.
- **Moves**: Who can see what? Where are the keys? Which libraries were installed? What happens with bad input? Answer each with a test or review.
- **Evidence**: primary-source. The list is versioned; check the current edition.
- **Trade-off**: A question list is a start, not an audit.
- **Does not hold when**: Sensitive data or critical tasks: a professional review is needed (ch08).

## 7.5 Escape what users send

- **Principle**: Escape user-supplied data before it is placed in HTML so it cannot be interpreted as markup; send it to a database as parameters, not text.
- **Moves**: Use the template engine's automatic escaping; if composing HTML by hand, escape every user value. A value from outside must reach a database query as a parameter, never concatenated into query text, or the query can be altered (injection). Treat all submitted data as untrusted.
- **Evidence**: primary-source.
- **Trade-off**: None meaningful.
- **Does not hold when**: Never.

## 7.6 Development mode is not production

- **Principle**: A built-in development server is for testing only, and debug mode must never be on for a server reachable from the internet.
- **Moves**: Run the development server locally; deploy behind a production-grade server; keep debug off outside development. Debug mode can let a browser run code on the server.
- **Evidence**: primary-source. Framework-specific; re-check the current documentation.
- **Trade-off**: Production set-up is more work.
- **Does not hold when**: Never expose debug.

## 7.7 Spend limits and unauthenticated routes

- **Principle**: Each paid cloud service needs its own spend limit and alert, and routes that need no sign-in must not be able to write data or trigger paid calls.
- **Moves**: Set an alert and limit per service. List which routes can be reached without signing in and what each can write or call.
- **Evidence**: practitioner. Limit features differ between providers.
- **Trade-off**: A limit can stop a legitimate spike; choose it with that in mind.
- **Does not hold when**: Free tiers with hard caps.

## 7.8 Third-party scripts and tags

- **Principle**: Custom code in a tag runs with the site's full privileges, so prefer built-in templates and keep an inventory of every third-party script with its owner and reason. Third-party scripts also add work to the browser's main thread and can worsen responsiveness; measure it.
- **Moves**: Use sandboxed templates with explicit permissions where possible; limit who can publish; review the inventory when an agency or vendor changes. For tracking selectors choose ones that survive redesigns: a unique ID or a data attribute made for tracking lasts longer than an automatically generated class, and attribute selectors that match the start, end or part of a link value are precise; check in preview that the selector matches only the intended element. An ID must be unique on the page.
- **Risk**: Pasting unreviewed code into the container gives it access to the whole site. Safe alternative: review it and prefer a template with permissions.
- **Evidence**: platform-statement (permissions and main-thread cost); general (selectors).
- **Trade-off**: Review slows launches; an unreviewed script can leak data or break the site.
- **Does not hold when**: A trusted vendor snippet still enters the inventory.

## 7.9 Owner-based rules and privileged server code

- **Principle**: An access rule must compare the signed-in user with the owner stored in each row. Checking only that someone is signed in shows that somebody logged in, not who, and lets every signed-in user read other users' rows. Server code that uses a privileged database role skips these rules, so it must check permissions itself.
- **How it works**: A table without rules can be read and written by any role that has table permissions. Enabling rules and then writing a policy that accepts any signed-in user gives a false sense of safety.
- **Moves**: Keep the structure of data and access under version control: review schema changes as SQL before they run, save them as migrations, and give each record that belongs to a user a reference to that user. Start from the entities (user, project, item), then their relations; keep the schema small, because a small schema is easier to protect. Write the rule for each table and operation as "this user can read or change the row only if they are its owner or an admin". In every server function that uses the privileged key, check the caller's permissions first. Test with two accounts, each trying to open the other's data.
- **Risk**: A rule that accepts any signed-in user; a privileged key in code the browser can reach. Safe alternative: owner comparison, two-account test, privileged key server-only.
- **Evidence**: platform-statement. Rule syntax belongs to the database provider; the testing principle does not.
- **Trade-off**: Per-operation rules take time to write and to test.
- **Does not hold when**: Data that is deliberately public.

## 7.10 Public and private files

- **Principle**: A downloadable file on a public site needs a publicly reachable storage location, while private files are reached through signed links that expire after a set time.
- **Moves**: Decide which files are public, store those in a public location with a permanent link, keep everything else behind access rules and signed links, and validate uploads against the documented limits of format, size and aspect ratio of the place where the content will be published.
- **Evidence**: platform-statement. Expiry times and default visibility are product-specific.
- **Trade-off**: Signed links add a server step; public files are simple and visible to anyone with the address.
- **Does not hold when**: Everything is public by design.

## 7.11 Payments: restricted keys, test versus live

- **Principle**: A payment integration should use an API key limited to the permissions it needs, stored as a server-side secret, and test and live modes must be kept apart: a preview that uses a live key processes real payments.
- **Moves**: Create a restricted key with only the needed permissions and connect it through the platform's secure connection form, never by pasting it into a chat or frontend code. Use test keys in previews. Before going live, switch to live keys and live price identifiers, then verify with one real purchase. Calls that use privileged store credentials run on the server; the frontend uses only credentials meant to be public.
- **Risk**: A live key in a preview environment; an admin-level token in frontend code. Safe alternative: test keys in previews, server-only privileged calls, one verified live purchase at go-live.
- **Evidence**: platform-statement. Key types and permissions are provider-specific; payment duties are regulated: snapshot 2026-12-04, Italy/EU; verify the current text.
- **Trade-off**: Two sets of keys to manage.
- **Does not hold when**: Payment is fully handled by a hosted page that never touches your code.

## 7.12 A leaked key that is already in history

- **Principle**: Rotating a key stops its use but does not remove it from the version history; the history must be cleaned as well when the repository is shared.
- **Moves**: Create a new key, switch to it, disable the old one, then clean the history; make storage buckets private with signed links where needed. Public keys in the frontend are normal only when the access rules are correct.
- **Evidence**: platform-statement.
- **Trade-off**: History rewriting disturbs collaborators' copies.
- **Does not hold when**: The key was public by design.

## 7.13 Packages, install scripts and runtime permissions

- **Principle**: Installing a package runs its code on your machine, so every package is part of your security surface; some install scripts execute code during installation.
- **How it works**: Version ranges decide which updates are accepted (a caret allows changes that keep the leftmost non-zero digit, a tilde allows only patch changes), and a lockfile pins the exact dependency tree so installs are identical. Some runtimes deny file, network and environment access by default and require explicit permissions. Some package managers expose only declared direct dependencies, so code cannot import undeclared packages.
- **Moves**: Before installing, check the package's maintenance activity, popularity and declared install scripts. Allow install scripts only for a list of trusted packages. Run scripts you trust little with only the permissions they need. Commit the lockfile and install from it in automation; keep runtime dependencies separate from development tools. Install a runtime from the official download or a version manager, not from unvetted scripts or an unwritable-by-others location. Keep the package manager that ships with the runtime unless there is a concrete reason (disk use, several projects in one repository, automation speed); preferences reported by practitioners are habits, not measured results.
- **Risk**: Installing an unmaintained or unknown package; running unknown scripts with full permissions. Safe alternative: review maintenance and scripts first, explicit permissions, an allow-list of install scripts.
- **Evidence**: platform-statement (runtime and package-manager documentation); general (checks reduce risk and do not remove it).
- **Trade-off**: Checks and allow-lists slow down adding a dependency.
- **Does not hold when**: A throwaway script in an isolated environment with nothing to lose.

## 7.14 Submitted values written to a spreadsheet

- **Principle**: Submitted data is untrusted; a value that starts with a formula character can be read as a formula when it is written to a spreadsheet.
- **Moves**: Store user input as plain text, for example by escaping a leading `=`, `+`, `-` or `@`, before writing it to a sheet or displaying it. Check the platform's behaviour and settings.
- **Risk**: Writing raw submissions into a sheet so a value like a formula is executed. Safe alternative: neutralise the leading character before storage.
- **Evidence**: general.
- **Trade-off**: The stored text differs slightly from the input; keep the original where it matters.
- **Does not hold when**: The cell is intentionally a formula written by you, not by a visitor.

## 7.15 Three goals of data security

- **Principle**: Data security protects information and systems from unauthorised access, use, disclosure, disruption, modification or destruction. Standards bodies describe three goals: confidentiality (access limited to authorised parties), integrity (protection from improper change, including authenticity) and availability (timely access for those entitled).
- **Moves**: Treat security as a requirement of every data choice: before storing or collecting something, write down who may access it, with which controls, and what happens if it leaks, changes or disappears.
- **Evidence**: primary-source (definitions from a standards-body glossary; no specific control set is endorsed here).
- **Trade-off**: Raising one goal can cost another: tighter access (confidentiality) can slow the people who need the data (availability).
- **Does not hold when**: The data is public by design; the questions about integrity and availability still apply.

## Practical checklist
1. No secret in code, prompts, shared files or the repository; private key server-only.
2. Rules on every exposed table; two-account and logged-out test passed.
3. User input escaped and parameterised; debug off in production.
4. Spend limits set; tag inventory current.
5. Rules compare user with row owner; payment keys restricted, test and live apart.
6. Packages reviewed, lockfile committed, install scripts on an allow-list.

## Common mistakes
- "It requires login, so it is safe."
- The same key everywhere.
- A tag nobody owns.
- Debug on in production.
