# StudioNet verification

Deployment and the `balance` call both reached `FINALIZED` with `SUCCESS` and `MAJORITY_AGREE`. The call receipt records three agreeing votes and validator execution. The deployed source matched commit `b56ae87d5a8e9a22fccb44d3ec7e4da7f24921c1`.

- [Contract](https://explorer-studio.genlayer.com/address/0x486790FbdBc33C300a28CC13A4Dbc05cEE9762D6)
- [Deployment transaction](https://explorer-studio.genlayer.com/transactions/0xcaeb53c6211edbb58a067660e6573a2762b01faebf8c45a9fae184769eeea641)
- [Balance transaction](https://explorer-studio.genlayer.com/transactions/0xbb3efb654927f48bd0f8c70112380b4e7ebefd90921c7e2bc840b8ad7cdc859d)
- [Deployed source](https://github.com/stoneforger10/mobile-balance/blob/b56ae87d5a8e9a22fccb44d3ec7e4da7f24921c1/contracts/MobileBalance.py)
- [Pinned design brief](https://github.com/stoneforger10/mobile-balance/blob/b56ae87d5a8e9a22fccb44d3ec7e4da7f24921c1/fixtures/brief.txt)
- [Recorded receipts and result](PROOFS.json)

The fixture's two loads produce an initial moment of `4 × (−3) + 2 × 1 = −10`. The available unit-weight pockets have arms `3`, `5`, and `7` and capacities `2`, `2`, and `1`. No single pocket contributes `10` with one weight. Two weights reach `10` as `5 + 5` or `3 + 7`. The return value is `BALANCED` with two optimal placements and a selected allocation of `[0, 2, 0]`.
