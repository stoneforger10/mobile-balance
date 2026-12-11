# MobileBalance — Minimum Counterweight Placements from Published Briefs

**Contribution type**

Builder → Intelligent Contracts

MobileBalance computes an exact counterweight plan for a tabletop model. The leader and validators independently fetch the complete commit-pinned brief, verify its SHA-256, and use a language model to extract every installed mass, signed distance, and pocket capacity. Consensus compares the complete source and every normalized value.

The agreed model determines the reachable moments and their minimum counterweight costs. The receipt contains the least number of counterweights, how many placements attain it, and a placement that can be checked by summing signed moments. It reports the least residual moment when balance is impossible.

In the fictional brief, the initial moment is minus ten. Two unit weights can balance it by occupying the pockets at distances three and seven or by both occupying the pocket at distance five.

StudioNet finalized deployment and the live `balance` call. The call found two optimal placements using two weights and returned `[0, 2, 0]` in sorted pocket order. The deployed source matches GitHub. GenVM lint and four local tests passed, including comparison against explicit enumeration for 400 cases.

[GitHub repository](https://github.com/stoneforger10/mobile-balance) · [StudioNet contract](https://explorer-studio.genlayer.com/address/0x486790FbdBc33C300a28CC13A4Dbc05cEE9762D6) · [Live verification](LIVE_PROOFS.md)
