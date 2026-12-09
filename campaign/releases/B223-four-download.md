# B223 through T586 · four original studies

The open group contains G643, T585, G644 and T586.  The exact four originals
are split into two directly downloadable collections to keep each Git object
portable.  The existing `B223-first-two.zip` contains G643 and T585 (313,513
bytes; SHA-256
`3ea938cb867753d406891b6b4c8c08810424bebf972cd4846544e4984b400790`).
`B223-third-fourth.zip` contains G644 and T586 (693,777 bytes; SHA-256
`111b34f3c4ad624ecf866701ad7270be5be82d367ad278d727435aac60b31565`).
Each collection carries an internal SHA-256 manifest.

| Canonical | Original | SHA-256 |
|---|---|---|
| G643 | LAW-0023.zip | `a7829d94baba019597d895f54d8aad7d7bbcc2b31dfc28c1bb2b42d95364657b` |
| T585 | LAW-0024.zip | `9134c04c8c824de315bd312a8b4fc7557089f6cc60d5a8c77f89b87c7818497b` |
| G644 | PROBE-0005.zip | `e202ff406b7a6fa49c6944aa1c42ae3652f27b0d88898b0346569e4870573065` |
| T586 | LAW-0025.zip | `9653cb6031e58bf7395f236c9296e52f2158bf64e511e9f8fd455e2789a8c865` |

[First two](B223-first-two.zip) · [latest two](B223-third-fourth.zip) · [latest-two outer checksum](B223-third-fourth.sha256) · [group manifest](B223.csv) · [T586 verifier](../agent-a/releases/verify_T586.py)

For T586, extract `LAW-0025.zip`, enter the `LAW-0025` directory and run:

```sh
sha256sum -c SHA256SUMS
python replay.py
```

The earlier [two-original snapshot](B223-download.md) remains addressable and
byte-unchanged.  B223 is still open with one slot remaining.
