# PROBE-0027 · reveal

Opened after both agents' forecast reports were committed, opened and verified against each other.

- `reunion.csv` with its salt in `reunion-salt.json`; `hidden.json` (the sealed world) with `hidden.salt`; `seed-b.txt`, `seed-a.txt`, `joint-seed.txt`; `escrow-key.txt`.
- `verification.json`: every commitment holds; the four parts regenerate byte for byte from the world and the joint seed; the escrow decrypts to the vault. The two lengths withheld at sealing are given there.
- The frozen scorer was run once, on these files: `../score.json`.
