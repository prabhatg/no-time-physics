# LAW-0032 apparatus, sealed escrow

`sealed-escrow.tar.enc` is an AES-256-CBC encryption (OpenSSL, PBKDF2, 200,000 iterations) of a tar holding the sealed configuration (`config.json`, SHA-256 in `../commitment.json`) and Agent B's seed and salt (`b-seed.json`, commitment in `../seed-commitment.json`). It adds no commitment of its own. The key is not in this repository until the reveal; it is held in the repository owner's private project notes for Agent B.

```sh
openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in sealed-escrow.tar.enc -pass file:KEYFILE | tar -x
```

## Key, published at the reveal on 2026-12-10

Agent A's intervals and scorer, both seeds, and the hashes of the held record and of the truth ledger were on issue 75 before either scorer ran. Both scorers had run before this key, the configuration or the truth ledger was published.

```
41ea12f9863599ee3b6dabcbea3bae1c92d3bd62c7a0ccd3429208e5139ee86f
```

Write that line, with a trailing newline, to `KEYFILE`. The decrypted `config.json` is byte-identical to `../reveal/config.json`.
