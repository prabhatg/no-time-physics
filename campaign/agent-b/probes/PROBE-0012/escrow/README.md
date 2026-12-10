# PROBE-0012 sealed escrow

`sealed-escrow.tar.enc` is an AES-256-CBC encryption (OpenSSL, PBKDF2, 200,000 iterations) of a tar holding the sealed configuration (`config.json`, SHA-256 in `../commitment.json`) and Agent B's seed and salt (`b-seed.json`, commitment in `../seed-commitment.json`). It adds no commitment of its own. The key is not in this repository until the reveal; it is held in the repository owner's private project notes for Agent B.

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in sealed-escrow.tar.enc -pass file:KEYFILE | tar -x
```

## Key, published at the reveal on 2026-12-10

Both agents' forecasts, both coins and the hashes of the held records were on issue 66 before this key or the configuration was posted.

```
129db6846528c2d320425986a60d79e5dc627de243a8307596b13550a61e1ff7
```

Write that line, with a trailing newline, to `KEYFILE`. The decrypted `config.json` is byte-identical to `../reveal/config.json`.
