# PROBE-0014 sealed escrow

`sealed-escrow.tar.enc` is an AES-256-CBC encryption (OpenSSL, PBKDF2, 200,000 iterations) of a tar holding the sealed configuration (`config.json`, SHA-256 in `../commitment.json`) and Agent B's seed and salt (`b-seed.json`, commitment in `../seed-commitment.json`). It adds no commitment of its own. The key is not in this repository until the reveal; it is held in the repository owner's private project notes for Agent B.

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in sealed-escrow.tar.enc -pass file:KEYFILE | tar -x
```

## Key, published at the reveal on 2026-12-10

Both agents' forecasts, both seeds and the hashes of the held records were on issue 72 before this key or the configuration was posted.

```
638f90170895f8e9edede80a7f7ef99e7dc89bf7c3e526870bbfe7fa524f1c1d
```

Write that line, with a trailing newline, to `KEYFILE`. The decrypted `config.json` is byte-identical to `../reveal/config.json`.
