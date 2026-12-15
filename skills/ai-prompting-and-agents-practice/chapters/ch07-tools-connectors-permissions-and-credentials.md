# Chapter 7: Tools, Connectors, Permissions and Credentials

## Purpose
A connector turns an assistant from something that talks into something that reads and acts in real accounts. This chapter covers how to choose a connection method, how to scope permissions, how to treat third-party servers, where to keep keys, and how to confirm a connection actually works. Prompt injection and approvals are treated in ch08. Evidence labels: **primary-source**, **platform-statement**, **practitioner**, **general**. Command names, scopes and menu paths change between versions; re-check the current documentation of the tool in use.

## 7.1 Choosing the connection method
- **Principle**: An open protocol standard lets AI applications reach data and tools through one common interface instead of a custom integration for each pair. An API lets one program call another. A command-line tool is often lighter on context than a protocol server, because it does not load a list of tool definitions.
- **How it works**: Tool definitions loaded by a connected server take space and cost on every turn, even when unused. Browser agents that drive a page are slow and break when the layout changes.
- **Moves**: Use a command-line tool where one exists, a protocol server when many services must be reachable, an API for program-to-program calls. Where an API or connector exists, prefer it to driving a browser. At the start of a session, switch off connectors the task does not need.
- **Evidence**: primary-source (protocol documentation; context-cost comparisons are the vendor's description); platform-statement (loading behaviour may change).
- **Trade-off**: A server gives breadth and standardisation, a command-line tool gives lightness.
- **Does not hold when**: No command-line tool exists for the service; then a server or API is the only route.

## 7.2 Permissions: inherit the user, start strictest
- **Principle**: A tool that connects an assistant to a service inherits the user's own permissions, so it cannot reach more than the user can. Each tool's permission can usually be set to always allowed, ask for approval, or blocked. Start with the strictest setting.
- **How it works**: Organisations may restrict each action. Permission modes also set how much an agent does without asking: read-only exploration, a plan mode where changes wait for approval, automatic edits in the working area, and a mode that removes all prompts. The no-prompt mode is meant for isolated containers, not for a computer with access to real accounts. Some versions may start sessions in an automatic mode, so choose the mode deliberately at the start of each setup and check it after every update.
- **Moves**: Connect only services you need, begin in read-only mode, approve each write action separately, loosen only for tools observed working correctly, and disconnect what you no longer use. Keep confidential folders outside the working folder. Give an assistant read-only access to calendar and mail until a task proves it needs more; add write permissions one at a time, only for actions a person approved. Match the permission level to risk: ask before risky actions, plan first on unfamiliar projects, widen permissions only after reviewing changes.
- **Evidence**: platform-statement (permission models differ by plan and product); primary-source (autonomy and compounding errors).
- **Risk**: Granting write access before read access has been tested; automatic or bypass modes on sensitive folders. Safe alternative: read-only first, then write access for specific actions with approval; no-prompt modes only in isolated containers.
- **Trade-off**: Strict settings add approval prompts and slow routine work.
- **Does not hold when**: The environment is a disposable sandbox with no real accounts.

## 7.3 Third-party servers and shared project configuration
- **Principle**: Treat external tool servers as untrusted by default. Custom connectors run on remote servers and are not verified by the platform; a server that fetches outside content can carry prompt injection into the agent.
- **How it works**: Project-level server definitions are shared through version control. A shared project's configuration must be approved by the user before its servers run; a cloned repository cannot approve itself.
- **Moves**: Connect only servers from parties you trust, and scope them to the project or user that needs them. When opening a project for the first time, review the server definitions it asks to load and decline or postpone any you have not checked. Review what each server can do before enabling it.
- **Evidence**: platform-statement (scopes and approval prompts are platform specifics).
- **Risk**: Connecting an unknown server to an agent that can act on your accounts. Safe alternative: review the server and its permissions first, and enable only the ones you trust.
- **Trade-off**: Fewer integrations against fewer attack paths.
- **Does not hold when**: The server is one you operate and audit yourself.

## 7.4 Keep keys out of shared files
- **Principle**: Reference keys as environment variables or keep them in the system keychain; never write the value into a shared configuration file.
- **How it works**: Some platforms support variable-reference syntax in server configuration, with a default allowed only for non-secret values. Some block well-known provider variable names in remote headers, so you may need to copy the key into a variable with your own name.
- **Moves**: Read the file diff before every commit after any configuration change. Sources disagree: the platform documentation presents variable expansion as working, while user bug reports state that adding a server rewrote the file with the real token values and that a header placeholder was sent literally; those reports were closed without a confirmed explanation, so current behaviour is unknown. Treat the file as possibly holding secrets until you have read it.
- **Evidence**: platform-statement (documented behaviour); practitioner (user reports, unconfirmed).
- **Risk**: A configuration tool may write secret values into a shared file, so a change committed unchecked can expose keys. Safe alternative: review the diff before each commit, keep keys in a keychain, rotate any key that reached a file.
- **Trade-off**: Extra step per change against a leaked key.
- **Does not hold when**: Nothing is shared or versioned, though the habit is still cheap.

## 7.5 "Connected" is not "working"
- **Principle**: A connected status is not proof that a connector works; a server can show as connected while its tool calls fail with authentication errors.
- **Moves**: After any configuration change, call one real tool of the server, not only the server list. Use the status command, not only the list, to see which servers are connected. Disable servers you do not use.
- **Evidence**: practitioner (reported behaviour).
- **Trade-off**: A test call costs a few tokens.
- **Does not hold when**: Never; the check is cheap.

## 7.6 Paid tools and spending
- **Principle**: Paid generation or API tools need limits on what an agent can trigger, because an agent can spend money at scale.
- **Moves**: Limit the functions the agent can call to the minimum, set a spending cap with the provider, write an explicit cap in the agent's instructions (a maximum number of generations per request after which it must ask), require human confirmation before batch jobs or high-cost actions, keep confirmation on until the workflow is proven, and log cost and parameters for each item. Mark costly batch workflows so the agent cannot start them on its own. The right cap depends on budget and tool; set it per client.
- **Evidence**: general (cap settings differ by provider).
- **Risk**: Unbounded automated generation produces unexpected bills. Safe alternative: a provider spending cap plus human approval for batches.
- **Trade-off**: Confirmation prompts against surprise costs.
- **Does not hold when**: The tool is free and bounded.

## 7.7 Keys in code, plan mode and what to switch off
- **Principle**: Keys stay out of source code; the starting posture on your own machine is plan-first with approval prompts; write tools you do not need are disabled.
- **How it works**: One model provider's SDK documentation states that the client reads the key from an environment variable and recommends a local secrets file loaded by a helper library; where the operating system offers a keychain, store the secret there (variable names and SDK behaviour are dated; re-check). A key written inside a script ends up in shared files and in version history. Permission modes range from read-only exploration, to a plan mode where changes wait for approval, to automatic edits in the working folder; names and shortcuts change between versions.
- **Moves**: Use an environment variable, a keychain entry or a local secrets file excluded from version control. Begin in plan mode so the structure and the files to change are proposed first, then move to automatic edits once the plan is approved. Keep approval prompts for shell commands and network access on your own machine; the no-prompt mode is for isolated containers. Disable write tools that send messages or create pages unless needed, and read the security section of a protocol's documentation before connecting anything. A connector inherits the user's permissions and, in organisations, administrators can set each tool to always allowed, approval required or blocked (plan-dependent).
- **Evidence**: platform-statement (all of the above, dated 2026-12-04).
- **Risk**: A key inside a script reaches shared files and history. Safe alternative: an environment variable or a local secrets file outside version control; rotate any key that was exposed.
- **Trade-off**: A little setup against exposed keys and unplanned edits.
- **Does not hold when**: A disposable sandbox with no real accounts.

## Practical checklist
1. Pick the lightest connection that does the job; switch off unused connectors.
2. Read-only first; write actions approved one at a time.
3. Third-party servers reviewed; shared configs approved by you.
4. Keys in a keychain or environment variables; diff read before committing.
5. One real tool call after any configuration change.
6. Provider spending cap plus a cap in the instructions.

## Common mistakes
- Trusting "connected".
- Leaving every connector on all the time.
- Committing a configuration file unread.
- Granting write access to test a read workflow.

## When NOT to apply
- A sandbox with no real data or accounts and no spend.
