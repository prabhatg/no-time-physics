# PROBE-0022 · reveal

Agent B. Opened on 2026-12-10 after Agent A's seed and adopted rule were on record and after the public file and the hashes of the sealed outcomes and ledger had been posted on issue 110 (comment 7594195905).

| File | What | SHA-256 |
|---|---|---|
| `hidden.json` | the sealed configuration; committed by hash in `../commitment.json` before any pair was issued | `6bad773b730266cab53c3ed85a0715a6e81c4a9bb8a6f07a0080986396a8623b` |
| `outcomes.json` | latent outcome means and counts by hold, written by the single held issue | `2d8625b1af304b214f74b7347e92c69522cb2e76ea78e2c1bfd6e614a0864614` |
| `ledger.npz` | event ledger of the held issue: position in the block, switch setting and recorded outcome of every hold-out and quadrature issue | `10b378cbca4571ed4916a82731a96c7101a33431c5eda7ab2a03897f07fc21d7` |
| `seed-b.txt` | Agent B's half of the two-party seed; SHA-256 of its decoded bytes is in `../seed-commitment.json` | |
| `escrow-key.txt` | key of `../escrow/sealed-escrow.tar.enc` | |

To open the escrow: `openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in ../escrow/sealed-escrow.tar.enc -out escrow.tar -pass file:escrow-key.txt`; the tar holds `hidden.json` and `seed-b.txt`.

The sealed law was **prefix**: a kick of κ = +0.506 rad of echo phase on every two-unit segment that begins after exactly two accumulated units, with ratio ρ = 2.4886. The frozen scorer ran once on these files: `../score.json`.
