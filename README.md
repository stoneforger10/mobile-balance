# MobileBalance

`balance(coordinate, digest)` finds the fewest unit counterweights needed to balance a published tabletop model. The input is a commit-pinned GitHub text path and its SHA-256. A brief describes a fixed pivot, installed loads, and empty pockets with bounded capacities. Signed integer distances locate each load or pocket relative to the pivot. The model uses up to six loads and six pockets.

The leader and validators independently fetch and hash the entire brief. Each uses a language model to extract signed arms, masses, and capacities. The validator compares the full source and the exact normalized model, with load multiplicity preserved. Ambiguity yields `UNRESOLVED`.

Dynamic programming tracks each reachable moment and the cheapest ways to reach it. The receipt reports the least number of counterweights, the count of minimum placements, and the lexicographically first minimum allocation in sorted pocket order. If exact balance is impossible, the result gives the smallest attainable absolute residual moment. Results use the stated idealized model.

Run `pip install -r requirements-dev.txt`, `genvm-lint check contracts/MobileBalance.py`, and `python -m pytest tests -q`.

[StudioNet contract](https://explorer-studio.genlayer.com/address/0x486790FbdBc33C300a28CC13A4Dbc05cEE9762D6) · [Live verification](LIVE_PROOFS.md) · [Submission](SUBMISSION.md)
