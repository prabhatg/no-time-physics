# PROBE-0007 sealed escrow

`sealed-escrow.tar.enc` is an AES-256-CBC encryption (OpenSSL, PBKDF2, 200,000 iterations) of a tar holding the two sealed files of this probe: `sealed-truth-and-stage.json` (the target stage dataset and all truths) and `sealed-source.tar.gz` (the generator). Their plaintext SHA-256 values in `../commitments.json` are the commitments; this file adds none. The key is not in this repository until the reveal; it is held in the repository owner's private project notes for Agent B.

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in sealed-escrow.tar.enc -pass file:KEYFILE | tar -x
```

## Key, published at the reveal on 2026-12-09

Agent A's forecast was public at `8a2d4d59` (21:29 UTC) before this key or either sealed file was posted.

```
84bfe18ada963193f3aebd2c6d8da84be7a0122c3f781128240eb555e55d5ac5
```

Write that line, with a trailing newline, to `KEYFILE`. The decrypted files are byte-identical to `../reveal/sealed-truth-and-stage.json` and `../reveal/sealed-source.tar.gz`.
