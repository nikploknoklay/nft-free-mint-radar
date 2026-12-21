# Web3, Crypto, and NFT Learning Roadmap

A step-by-step roadmap from foundations to security. The order is practical:
each stage has a goal, core material, and hands-on practice using this repo
(**NFT Free Mint Radar**) and our focus chains: **Robinhood Chain**, **Base**,
and **BSC**.

Ground rules while learning:
- Use a **burner wallet** for practice, funded with just enough gas.
- **Simulate before broadcast** for any transaction.
- Never paste your **seed phrase/private key** anywhere.
- A "FREE" label on a project site is not proof — verify on-chain.

---

## Stage 1 — Foundations: Internet and Blockchain

**Goal:** understand why Web3 exists and how a blockchain works.

Material:
- Web1 (read-only) → Web2 (big platforms) → Web3 (users own assets).
- Distributed ledger, transparency, immutability.
- Proof of Work vs Proof of Stake consensus.
- Wallets: public address, private key, seed phrase, hot vs cold wallet.

Practice:
- Create a new burner wallet; write the seed phrase on paper (offline).
- Look up your address on a Robinhood Chain/Base/BSC block explorer.
- Read section 1 of the [Web3 Theme Map](web3-theme-map.md).

## Stage 2 — Smart Contracts and EVM Chains

**Goal:** understand the contract that governs a mint, and Layer 1 vs Layer 2.

Material:
- Smart contracts: automated rules with no intermediary.
- Layer 1 (Ethereum, BSC) vs Layer 2 (Base, Arbitrum, Optimism) and gas fees.
- The ERC-721 NFT standard and OpenSea's SeaDrop mint contract.
- Mint phases: GTD/allowlist, FCFS, public; per-wallet limits.

Practice:
- Run the radar on one collection and read the output:
  `python3 radar.py --chain robinhood --nft 0x... --wallet 0x...`
- Compare the on-chain price with the label on the project site.

## Stage 3 — NFTs: Collectibles, Utility, Community

**Goal:** judge an NFT collection, not just join every mint.

Material:
- PFPs, digital art, proof of ownership and owner history.
- Utility: tickets, membership, whitelist passes, digital identity.
- Creator economy and automatic royalties.
- DAOs and token/NFT-based voting.
- Clear-project criteria: sensible name, official links, project description.

Practice:
- Build a `config.json` watchlist from official sources only.
- Score each collection against the clear-project criteria before watching
  its mint.

## Stage 4 — Finance: DeFi, Tokenomics, Stablecoins

**Goal:** understand the money side of the ecosystem and its risks.

Material:
- DEX, lending/borrowing, staking, yield farming.
- Tokenomics: supply, distribution, utility, burning.
- USDT/USDC stablecoins for payments and hedging.
- Trading: technical analysis, on-chain analysis, risk management,
  bull/bear market psychology.

Practice:
- Watch supply and mint speed in the radar output as on-chain data.
- Study how a DEX works on Base (Uniswap) and BSC (PancakeSwap) read-only
  first — don't swap large funds right away.

## Stage 5 — Trends: AI x Crypto, RWA, DePIN, GameFi

**Goal:** know where the ecosystem is heading, with its opportunities/risks.

Material:
- AI agents transacting autonomously and decentralized compute markets.
- RWA: tokenized property, gold, and bonds.
- DePIN: physical infrastructure with crypto incentives.
- GameFi/metaverse: game items as tradable NFTs.

Practice:
- Pick one project per trend and write a short risk summary.
- Design safe automation: watching and reporting can be automatic;
  executing transactions still needs simulation and guardrails.

## Stage 6 — Security, Privacy, Regulation

**Goal:** assets safe, personal data protected, rules followed.

Material:
- Self-custody: seed phrase, burner vs main wallet, token approvals.
- Common scams: phishing, rug pulls, fake airdrops, clone mint sites.
- Privacy: Zero-Knowledge Proofs and digital identity.
- Crypto regulation and tax in your country.

Practice:
- Read [SECURITY.md](../SECURITY.md) and apply every point.
- Audit your habits: any unlimited approvals? Mint sites always from
  official links? Seed phrase offline only?
- Keep mint/sale records for tax purposes.

---

## Summary order

1. Blockchain and wallet foundations
2. Smart contracts, SeaDrop, and EVM chains (Robinhood Chain, Base, BSC)
3. NFTs: collectibles, utility, community, clear-project criteria
4. DeFi, tokenomics, stablecoins, risk management
5. AI x Crypto, RWA, DePIN, GameFi trends
6. Security, privacy, regulation — repeated continuously, never "done"

Back to the [Web3 Theme Map](web3-theme-map.md) for detail on each theme.
