# Chapter 15: NFTs, Tokenised Items and Token-Based Rewards

> Educational concepts on what a non-fungible token proves, how to check one, and when a token-based game or loyalty programme makes sense. Not advice, not a valuation and not a legal opinion. Dated Italy/EU snapshot 2026-12-04; market data are contested and tax, consumer and intellectual-property rules vary, so verify the current text and take qualified advice.

## Core Idea
In this model, a non-fungible token is **a record on a ledger that links one unique identifier to one address**. It can prove who controls that record. It does not by itself prove who made the work, who owns the copyright, where the file lives, or that the issuer is trustworthy. Most disappointments with NFTs, play-to-earn games and branded token programmes come from mixing these questions. The recurring test: remove the token and ask what remains of value.

## 15.1 Fungible and non-fungible tokens
- **Principle**: fungible tokens are identical and interchangeable; non-fungible tokens are each unique and their uniqueness can be proven on a chain.
- **How it works**: a standard defines the base functions of an NFT: minting, assignment to an address, a unique identifier and metadata. Minting makes the contract assign the token; claiming usually asks the contract to assign it to your own address. Other token standards exist and each defines its own functions.
- **Moves**: decide whether the use case needs uniqueness. A currency unit does not; a ticket, certificate or one-off item does. After a claim, confirm in a block explorer that the token appears under the expected contract.
- **Evidence**: platform-statement.
- **Trade-off**: provable uniqueness versus fees, wallet set-up and a smaller audience.
- **Does not hold when**: a plain database entry gives the holder the same thing. Verify the current text.

## 15.2 What owning a token means
- **Principle**: an NFT is a record of ownership of the token. The artwork or file is usually stored off-chain at a link that can break, and buying the token normally does not transfer copyright.
- **How it works**: a contract maps a token ID to an owner (ch07, 7.7). The file and metadata may sit on a conventional server or on decentralised storage; if the link rots the token points to nothing. Rights depend on the licence the project grants.
- **Moves**: before paying for a digital item, check where the file and metadata are stored, whether the link is permanent, and which rights the seller grants. Treat ownership of the token and ownership of the content as separate questions.
- **Evidence**: general.
- **Trade-off**: verifiable provenance of the token versus dependence on off-chain storage and terms.
- **Does not hold when**: the licence expressly assigns rights and the file is on durable storage you can verify. Rights terms differ by project; verify the current text.

## 15.3 Identifying a token: contract address and token ID
- **Principle**: identical images do not make identical NFTs. A token is identified by its contract address and token ID, and the contract address identifies a collection.
- **How it works**: copies of an image can be minted under any contract. Marketplace verification badges are an aid, not proof.
- **Moves**: take the contract address from an official source (the project site or the artist's own profile), not from the listing where you found the work. Open the contract in a blockchain explorer and check total supply, number of holders and transfer history, and confirm that the token ID exists under that contract.
- **Evidence**: practitioner.
- **Risk and safe alternative**: trusting the listing where the item was found; take the address from an official source and verify it in full. An explorer shows on-chain facts only; it does not prove that the deployer is the real artist or holds the rights.
- **Trade-off**: extra checks versus speed.
- **Does not hold when**: you reach the item through a channel you opened with the creator. Verify the current text.

## 15.4 Faked provenance and look-alike transfers
- **Principle**: a transfer can be made to look as if it came from a known creator. A fraudster mints a token in the creator's wallet and takes it back, so the sender shown in the event log differs from the address that really sent the transaction.
- **How it works**: attackers exploit visual similarity too: look-alike addresses trick a user into copying the wrong one, and unexpected NFTs appear in a wallet with a famous name attached.
- **Moves**: compare the address that actually sent the transaction with the sender field of the transfer event, confirm the current owner through the contract's own lookup, and check whether the work was minted directly from the creator's wallet or from a controlled contract. Compare the complete destination address on the device screen, not only its first and last characters (ch03, ch10). Treat unexpected tokens or transfers attributed to a famous creator as possibly fake, and do not interact with them.
- **Evidence**: practitioner.
- **Risk and safe alternative**: accepting a provenance claim from the event log alone, or copying an address from history or chat; check the transaction sender and confirm with the creator's official channel.
- **Trade-off**: more verification effort.
- **Does not hold when**: attack techniques change, so keep the checks, not the exact steps. Verify the current text.

## 15.5 Tokens as credentials
- **Principle**: a token credential proves that someone issued a certificate, not that the issuer is trustworthy.
- **How it works**: the public record shows the transaction, not the issuer's standing. Verification still depends on trusting whoever issued it.
- **Moves**: when an NFT serves as a certificate or proof of identity, verify the issuer through an independent channel before accepting it.
- **Evidence**: general.
- **Trade-off**: tamper-evident records versus an unchanged trust problem.
- **Does not hold when**: the issuer is already known and verified through another route. Verify the current text.

## 15.6 What an NFT is worth, and what distorts it
- **Principle**: value comes mainly from scarcity, speculation and status, and also from the rights the project grants, the utility it provides and the community that holds it. It is worth using only when verifiable, unique ownership and transfer are the actual value of the experience, not when the label makes an ordinary product look new.
- **How it works**: wash trading (one party trading with its own wallets), rug pulls (developers selling their stake or withdrawing liquidity after building hype), link rot, and fees above the value of low-priced works recur. Market volume figures after 2021 are disputed between sources and are omitted here. Energy use of one major network fell sharply after it moved to proof of stake (ch07, 7.6).
- **Moves**: ask what the holder can do that a plain database entry or a screenshot cannot, who else holds it and why, whether volumes are real, who controls the contract (ch13, 13.1) and what the fee is relative to the price point. Check the team's track record. Avoid designing a token whose value depends on resale; a utility-first design is the safe alternative.
- **Evidence**: general.
- **Trade-off**: speculative upside versus a market that can become illiquid.
- **Does not hold when**: the item is part of a verified, long-lived project with a public contract and independent liquidity. Verify the current text.

## 15.7 Portability of virtual items
- **Principle**: putting an item on a blockchain does not make a closed platform open. Items can stay usable only inside the platform that sold them.
- **How it works**: portability needs an open standard and other platforms that accept it. One review found such standards still lacking at the time.
- **Moves**: check whether the item can be used outside the platform that sold it and whether an open standard exists. In blockchain games also check which parts (rules, state, assets) actually run on-chain; many projects keep most logic on ordinary servers, so the ledger guarantees of persistence and transparency do not apply automatically (platform-statement).
- **Evidence**: general and platform-statement.
- **Trade-off**: provable ownership of an item versus an item with no use elsewhere.
- **Does not hold when**: the standard is adopted by several independent platforms. Verify the current text.

## 15.8 Play-to-earn and token-based games
- **Principle**: in play-to-earn models, token rewards depend on a steady inflow of new participants; when that inflow slows, the token economy can collapse. Earning money from playing is a financial claim, separate from the game, and is evaluated separately.
- **How it works**: ask where the value comes from: new buyers, paid assets, or demand from players who do not need the token. A virtual world has a reason to exist beyond speculation only if the experience works without its token.
- **Moves**: remove the token mentally. If the game or world is still worth using, the layer holds value; if not, the earnings offer is the real product and it is financial speculation presented as a game. Ask whether rewards can be sustained without new entrants. The pattern was reported across several projects and does not hold for every token-based game (practitioner).
- **Evidence**: general.
- **Risk and safe alternative**: promises of earnings from play are often unverified; request in writing the source of rewards and every cost of entry before spending anything. Peer-to-peer trades arranged on third-party markets are a common scam route; trade only through the official interface and verify the counterparty and the address before sending.
- **Trade-off**: fun and ownership versus a token economy that needs growth to survive.
- **Does not hold when**: players value the game itself and the token is optional. On-chain assets add frictions: transaction fees, wallet and network set-up and moving funds between networks, which change over time. Verify the current text.

## 15.9 Brand, loyalty and phygital projects
- **Principle**: a reward works only when the customer understands what it gives and uses it, so define the benefit before choosing technology. Design a phygital project (a physical product with a digital counterpart) from objectives such as loyalty, authenticity or in-store experience, not from the technology.
- **How it works**: points, tiers, codes, membership cards, NFC tags and QR codes reach the same effect with less friction: no digital wallet and no network fees. A token adds complexity, costs, tax and consumer obligations, and a branded programme can close, leaving participants with nothing usable unless items can move elsewhere.
- **Moves**: before a launch check: a measurable goal (sign-ups, repeat purchases, sales); whether the audience already has a wallet or must learn to use one and what that barrier costs; who pays the fees; what participants keep if the programme closes; and whether a non-blockchain alternative reaches the same goal. Start with a small pilot and a clear metric. An NFT in marketing makes sense only when authenticity verification and portable ownership are the value; justify any token by a real use such as access, authenticity or community, and assess audience, cost and reputational risk first. Review phishing and contract flaws as known risks.
- **Evidence**: general. Reported closures and participation figures vary by source and are omitted.
- **Trade-off**: novelty and verifiable ownership versus friction and regulatory load.
- **Does not hold when**: the audience already uses wallets and authenticity or portable ownership is the core benefit. Legal, tax and consumer aspects need a separate review in the relevant country (`personal-finance-italy`, `business-law-basics-italy`). Verify the current text.

## 15.10 Safety around tokens
- **Principle**: most NFT losses come from phishing, contract vulnerabilities and user error such as exposing private keys. A legitimate claim never needs your recovery phrase or private key.
- **How it works**: cloned wallet software and fake airdrop sites ask for the phrase or for approval of unknown contracts.
- **Moves**: install wallet software only from its official source, write the phrase down offline, connect only the public address, compare the site address with the one officially communicated, and use a dedicated wallet with few funds. Refuse any request for the phrase and revoke contract permissions you no longer need (ch10, 14.10).
- **Evidence**: platform-statement.
- **Trade-off**: a separate wallet is less convenient.
- **Does not hold when**: practices change with wallets and networks; re-check. Verify the current text.

## Common mistakes
- Treating token ownership as copyright ownership.
- Taking a contract address from the listing where the item was found.
- Believing the sender shown in an event log.
- Judging a game by its earnings rather than by whether it is worth playing without the token.
- Starting a loyalty programme from the technology instead of the benefit.

## Links
- ch03 keys and phrases; ch07 contracts, approvals and pools; ch10 scams and impersonation; ch13 token controls and rug pulls; ch14 oracles, dapps and decentralisation; `ux-ui-expert` for onboarding friction; `marketing-mba` for loyalty design.
