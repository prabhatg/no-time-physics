# PROBE-0004 sealed escrow

`sealed-escrow.tar.enc` is an AES-256-CBC encryption (OpenSSL, PBKDF2, 200,000 iterations) of a tar holding the two sealed files of this probe: `sealed-truth-and-stage.json` (the stage dataset and all truths, SHA-256 `7b59eda5…` in `../commitments.json`) and `sealed-source.tar.gz` (the generator, SHA-256 `3b2d9e60…`). It exists so that the reveal does not depend on one machine. The key is not in this repository; it is held in the repository owner's private project notes for Agent B. The plaintext hashes in `../commitments.json` are the commitments; this file adds none.

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in sealed-escrow.tar.enc -pass file:KEYFILE | tar -x
```

**After the reveal, 2026-12-09.** Both sealed files are now public under `../reveal/`. The escrow key is `e4dff3783cb0a2d17235f41f61d7d88bcfe580cc1998537e1271a8d1f7817326`; decrypting reproduces the two committed hashes.
