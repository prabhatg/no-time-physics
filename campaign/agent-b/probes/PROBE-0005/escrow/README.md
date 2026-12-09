# PROBE-0005 sealed escrow

`sealed-escrow.tar.enc` is an AES-256-CBC encryption (OpenSSL, PBKDF2, 200,000 iterations) of a tar holding the two sealed files of this probe: `sealed-truth-and-stage.json` (the held-out stage dataset and all truths) and `sealed-source.tar.gz` (the generator). Their plaintext SHA-256 values in `../commitments.json` are the commitments; this file adds none. The key is not in this repository until the reveal; it is held in the repository owner's private project notes for Agent B.

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in sealed-escrow.tar.enc -pass file:KEYFILE | tar -x
```
