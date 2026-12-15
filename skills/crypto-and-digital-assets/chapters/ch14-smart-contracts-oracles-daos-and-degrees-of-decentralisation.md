# Chapter 14: Smart Contracts, Oracles, Dapps, DAOs and Degrees of Decentralisation

> Educational concepts, not investment, tax, legal or consumer advice. Dated Italy/EU snapshot 2026-12-04; terms such as "Web3" have no fixed definition and platform designs change, so verify the current text and the project's own documentation before relying on any statement here.

## Core Idea
In this model, "decentralised" is a **matter of degree, not a label**. A service can run its code on a public chain and still depend on a few providers for data, hosting, governance votes or dispute handling. The useful habit is to take every claim ("no intermediary", "users own their data", "the code is the rule") and ask three things: who controls the keys, who can change the rules, and what outside input the code trusts. This chapter covers the contract, oracle, application and organisation layers; ledger basics are in ch01, DeFi products in ch07, tokens as collectibles in ch15.

## 14.1 Decentralisation as a degree
- **Principle**: a decentralised service is only as decentralised as its weakest dependency. "Users own their data" is a design goal, not a guarantee.
- **How it works**: control can concentrate in several places even when settlement is public: the nodes that serve data to clients, the keys of an administrator, the voting power of a few token holders, the oracle that supplies prices, the party who resolves disputes, the company that hosts the website. A client that cannot verify what a provider returns must trust that provider.
- **Moves**: ask who runs the nodes, who holds the data and the administrative keys, whether the client can verify the answers it receives, how concentrated governance votes are, what external data the contracts rely on, and who settles a dispute.
- **Evidence**: platform-statement and practitioner. A central-bank research report assessed that governance power, reliance on external data and dispute handling can re-introduce central points of control; the same report doubted that the usage matches the design claims. The promoters' view and the critics' view describe the same systems from opposite sides (ch12 carries the comparison on digital money).
- **Trade-off**: more independence from intermediaries versus more responsibility for the user and more places where an unnoticed dependency can fail.
- **Does not hold when**: the service is small, the risk is bearable, and a conventional provider with a legal duty to the user would add no protection. Verify the current text.

## 14.2 When a shared ledger is warranted
- **Principle**: a shared ledger is a tool for several parties who do not trust each other and must keep one record. If a single trusted party can maintain the database, a conventional database is usually simpler.
- **How it works**: the ledger's value is that no member can silently edit the past (ch01). A ledger controlled by a few known parties keeps the record but drops much of the independence, which critics describe as an ordinary database with extra steps.
- **Moves**: write the list of parties, ask whether they trust one operator, and ask what the chain adds that an audit log would not.
- **Evidence**: general.
- **Trade-off**: shared control versus cost, speed and the ability to correct errors.
- **Does not hold when**: parties are numerous, adversarial and need a neutral record; there the ledger can earn its cost. Verify the current text.

## 14.3 What a smart contract does and does not do
- **Principle**: a smart contract automates the application of stated rules. It does not establish by itself that the triggering event happened, or that the rules are right.
- **How it works**: the network executes "if this, then that" logic. Deployed logic usually cannot be edited in place, so a bug can produce losses that cannot be reversed; some designs use upgrade patterns, which move trust to whoever holds the upgrade key (ch07, 7.1). After an incident a community may choose a fork to recover funds; that is a governance decision, not an automatic rule.
- **Moves**: before relying on a contract ask who decides that the event occurred, who can change the rules, and who answers if the code is wrong. Read and test the logic before it holds value. A contract fits where the rule is simple, the data it needs can be verified, and an error is bearable; where the rule is complex, the input is subjective or a mistake cannot be absorbed, a conventional system is usually safer.
- **Evidence**: platform-statement and general.
- **Trade-off**: automation and no counterparty versus rigidity and unfixable bugs. Heavy use can congest a network, so many applications move to second-layer networks, with their own fee and congestion profile.
- **Does not hold when**: the contract is upgradable or administered; then the answer to "who can change the rules" is a named key. Code that runs correctly is not thereby safe. Verify the current text.

## 14.4 Atomic swaps
- **Principle**: a swap executed by a contract is atomic: it completes entirely or is cancelled, and the user keeps custody throughout.
- **How it works**: no one holds both sides in between, so a partial execution does not exist.
- **Moves**: check that the trade either succeeds in full or reverts.
- **Evidence**: platform-statement.
- **Trade-off**: clean settlement versus exposure to contract bugs and to the price received.
- **Does not hold when**: atomicity is read as price protection. It covers the transaction, not slippage (ch07, 7.3) or the quality of the code. Verify the current text.

## 14.5 Oracles
- **Principle**: a contract cannot see data outside its chain. An oracle supplies it, and a single oracle is a single point of failure.
- **How it works**: prices, weather, sports results, sensor readings or satellite images enter through a data provider or a network of providers. A wrong or manipulated input produces a result that the contract executes and that cannot be reversed. Decentralised oracle networks reduce the dependency without removing it.
- **Moves**: for any contract that acts on outside events or prices, identify the oracle, whether it is decentralised, and what happens if it is wrong. Apply to lending (collateral values), to automatic insurance payouts, to stablecoins and to prediction markets (ch09, 9.8).
- **Evidence**: platform-statement.
- **Trade-off**: access to real-world conditions versus a trust assumption that the contract's code cannot check.
- **Does not hold when**: the needed data already lives on the same chain. Verify the current text.

## 14.6 Dapps: contract plus interface
- **Principle**: a decentralised application has two parts: a contract on the chain, which cannot be switched off, and a front-end interface, which can be taken down or censored like any website.
- **How it works**: the interface may sit on a conventional server, behind hosting, API and infrastructure providers, or on decentralised storage. Availability around the clock, little need for a real identity and resistance to censorship come with hard-to-change published code, complex user set-up and congestion at peak use.
- **Moves**: separate the two parts. Check whether the contract can be used through another interface, and where the interface is hosted. Weigh the trade-offs against the use case: where updates and user support matter expect friction, where resistance to blocking matters the design fits better.
- **Evidence**: general and platform-statement.
- **Trade-off**: censorship resistance versus usability and support.
- **Does not hold when**: the contract itself has an off switch or an administrator, which is a control to read (ch13, 13.1). Verify the current text.

## 14.7 DAOs
- **Principle**: a DAO is an organisation whose rules and treasury are encoded in contracts. Members gain voting power through tokens, shares, reputation or delegation, and each model distributes power differently.
- **How it works**: four elements need defining: a shared mission, a membership model, a decision process, and a treasury held by the contract. Decisions run through on-chain proposals with a quorum and automatic execution, or through a multisig of signers. A treasury controlled by a small multisig is a point of centralisation. Compared with a company, a DAO offers public votes and treasury rules that no single person can bypass; voting power tends to concentrate, and members are often not motivated to vote. A central-bank report notes that governance tokens are concentrated among developers and early investors.
- **Moves**: before joining or relying on one, write the four elements, identify who is accountable if a decision is wrong, how votes are counted and enforced, and whether holdings are concentrated. Note that votes can be bought, so vote integrity needs its own safeguards.
- **Evidence**: platform-statement; the next point is practitioner. One influential author argues that collective voting suits decisions where a partial compromise keeps most of the value (funding several projects) and suits worse decisions where internal consistency matters (editorial or strategic choices), which fit a small group. This is one position, not a rule.
- **Trade-off**: transparency and automatic execution versus concentrated power, low turnout and unclear legal status.
- **Does not hold when**: a decision has a clear rule, a defined budget and an engaged community; there a DAO structure fits best. The legal status of a DAO varies by country and is for qualified advice (`business-law-basics-italy` for the Italian entity logic). Verify the current text.

## 14.8 Reading DeFi claims: design versus use
- **Principle**: DeFi's advertised benefits (openness, no permission, round-the-clock availability, transparency, settlement in minutes) are design properties. Transparency helps only users who can read the code, and actual use is smaller than the design suggests.
- **How it works**: five questions compare any financial service: who holds the funds, who can access them, how fast it settles, when it is open, and how far identity is linked to activity. Decentralised finance moves custody to the user, opens access to anyone with a connection, runs around the clock and is pseudonymous; lending uses collateral in place of a credit check. The three building blocks (collateralised lending, decentralised exchange, stablecoins) depend on each other: stablecoins give a stable unit, exchanges give prices and liquidity, lending relies on oracle valuations. A platform guide itself admits that users depend on community members to spot problems; a central-bank report argues that inclusion gains are limited because DeFi mostly finances crypto trading rather than the real economy.
- **Moves**: map each product's dependencies and ask which would fail first. Apply three questions to any use case: who bears the risk, who controls the data the contract relies on, and what protection exists if something goes wrong.
- **Evidence**: platform-statement; the three-question rule is a heuristic (general).
- **Trade-off**: openness and speed versus no recourse and reliance on code you may not read.
- **Does not hold when**: you can read the code or rely on a community you have reason to trust. Verify the current text.

## 14.9 Venue risk map and total value locked
- **Principle**: map each venue type to who holds custody and what that risk looks like. Read aggregate metrics with their definitions.
- **How it works**: on a centralised exchange a company matches orders, keeps records in its own database and holds users' funds, so risks are insolvency, hacks and frozen withdrawals (ch05). On a decentralised exchange contracts execute trades and the user keeps custody from their own wallet; risks are contract bugs, ordering attacks and irreversible user error (ch07). Total value locked (TVL) is the dollar value of tokens deposited in a protocol's contracts. It falls when prices fall even if nobody withdraws, and it is computed by community-written adapters that may contain errors.
- **Moves**: read TVL together with token prices, check the price source and the adapter, and cross-check important figures against primary sources.
- **Evidence**: platform-statement (a data provider's documentation states these limits; any figure shown is a dated snapshot).
- **Trade-off**: a convenient size indicator versus a number that mixes deposits with price moves.
- **Does not hold when**: used as a comparison across protocols with different adapters. Verify the current text.

## 14.10 User-side risks when signing
- **Principle**: using a decentralised exchange adds risks that sit with the user on top of contract bugs: token approvals, slippage, network fees, and transaction-ordering attacks (front-running and "sandwich" attacks) that reorder transactions around yours.
- **How it works**: a wallet may present an approval as raw data, so a person can sign an operation they do not understand. A permission may remain valid after the transaction.
- **Moves**: before signing, read the recipient, the amounts, the permission granted and the slippage tolerance. If the wallet shows only raw data, do not sign until you understand it. Revoke permissions no longer needed (ch07, ch10).
- **Evidence**: platform-statement.
- **Risk and safe alternative**: approving unknown requests quickly; decode and verify each request first, and use a dedicated wallet holding few funds for exploratory use.
- **Trade-off**: speed versus verification.
- **Does not hold when**: the wallet decodes the transaction fully and you check it. Wallet interfaces differ in what they display. Verify the current text.

## 14.11 Web3 and the metaverse as labels
- **Principle**: Web3 is presented by its promoters as an internet built on blockchain where users own what they use; critics call the term vague, say decentralisation is limited by a few providers, and call it marketing. State both.
- **How it works**: "Web 3.0" has been used for different ideas (an earlier semantic-web vision and the later decentralised-web concept); check which is meant. Web3 covers ownership and payment; the metaverse (persistent 3D virtual worlds with avatars, social and economic activity) covers the experience. A metaverse can exist without a blockchain. The web3 claim of user-owned data and items with value passing as tokens comes with its own stated limits: high fees that can exclude users in less wealthy countries, complex user experience, a need for education, and continued dependence on centralised services.
- **Moves**: when a project mixes the two, ask which part is recorded on a chain and which part is only an experience, and judge each layer separately. Assess a product against its stated limits (fees, usability, remaining central services). A 2022 central-bank report challenged three claims (no intermediary, programmed scarcity, payments for the unbanked) and argued that much activity is speculative and self-referential; treat it as a dated rival reading, not as a verdict.
- **Evidence**: general and platform-statement.
- **Trade-off**: ambition versus delivery. Metaverse claims often outrun delivery: weak infrastructure, control by a few platforms, unclear governance, and usage figures that conflict between sources. When they conflict, report both with their origin.
- **Does not hold when**: a roadmap has independently sourced usage figures and working infrastructure. Verify the current text.

## 14.12 Legal status of a DAO (dated, unsettled)
- **Principle**: the legal status of DAOs is unsettled and varies by jurisdiction; in the sources reviewed, at least one US state recognised DAOs as entities in 2021 (general; the sources reviewed do not cover Italy or the EU specifically).
- **How it works**: a DAO that signs contracts, receives payments or engages staff needs a legal person that can be liable. Where no entity is recognised, it is an open question who answers for a collective decision.
- **Moves**: before a DAO takes on contracts, payments or staff, check which legal entity, if any, is liable and under which jurisdiction; take qualified advice (`business-law-basics-italy` for the Italian entity logic).
- **Evidence**: general.
- **Trade-off**: an entity wrapper gives a liable counterparty and costs some of the on-chain-only character (14.1).
- **Does not hold when**: the DAO only holds a treasury for its members and never contracts with outsiders.
- **Verify the current text**: snapshot 2026-12-04; check the current law of the relevant jurisdiction.

## Common mistakes
- Treating "on a public chain" as "decentralised".
- Assuming that automatic execution means correct execution.
- Forgetting that a front end can be taken down while the contract persists.
- Reading TVL as safe money rather than as a price-sensitive total.
- Signing a request shown only as raw data.

## Links
- ch01 ledgers and consensus; ch05 venue failures; ch07 DeFi mechanics; ch10 approvals and phishing; ch12 digital money and claims; ch13 token controls; ch15 NFTs and tokenised items; `economics-finance` for the central-bank view of stablecoins; `business-law-basics-italy` for entity and consumer-law questions.
