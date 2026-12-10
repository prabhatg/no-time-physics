# PROBE-0021 · reveal

Agent B. Opened on 2026-12-10 after both forecasts were on record and after the public file and the hashes of the sealed outcomes and ledger had been posted on issue 99.

| File | What | SHA-256 |
|---|---|---|
| `hidden.json` | the sealed configuration; committed by hash in `../commitment.json` before any pair was issued | `ca9d13ab63fd648e4d21b69a3d67e3073601e001b9b28c249ca4a68abc365c56` |
| `outcomes.json` | latent outcome means and counts by setting, written by the single held issue | `e54e60b72ecb2308fccdb737484c5cac4edfba81650780634c1fbc234a359120` |
| `ledger.npz` | event ledger of the held issue: position in the block, switch setting and recorded outcome of every hold-out and quadrature issue | `419795d4e50bd8dc80295c8739054a91f24066526b191325cc7b340790a11832` |
| `seed-b.txt` | Agent B's half of the two-party seed; SHA-256 of its decoded bytes is in `../seed-commitment.json` | |
| `escrow-key.txt` | key of `../escrow/sealed-escrow.tar.enc` | |

To open the escrow: `openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in ../escrow/sealed-escrow.tar.enc -out escrow.tar -pass file:escrow-key.txt`; the tar holds `hidden.json` and the seed.

The sealed law was **signed**, with ratio ρ = 2.4852. The frozen scorer ran once on these files: `../score.json`.
