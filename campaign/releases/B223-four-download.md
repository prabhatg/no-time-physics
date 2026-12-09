# B223 through T586 · four original studies

The open group contains G643, T585, G644 and T586.  The combined collection
`B223-first-four.zip` is 1,007,095 bytes with SHA-256
`6336fa02355a8510c9410f3a0ced2e83f523212ee900f0ee54d5f501617155d3`.
It contains the exact four original archives and an internal SHA-256 manifest.

| Canonical | Original | SHA-256 |
|---|---|---|
| G643 | LAW-0023.zip | `a7829d94baba019597d895f54d8aad7d7bbcc2b31dfc28c1bb2b42d95364657b` |
| T585 | LAW-0024.zip | `9134c04c8c824de315bd312a8b4fc7557089f6cc60d5a8c77f89b87c7818497b` |
| G644 | PROBE-0005.zip | `e202ff406b7a6fa49c6944aa1c42ae3652f27b0d88898b0346569e4870573065` |
| T586 | LAW-0025.zip | `9653cb6031e58bf7395f236c9296e52f2158bf64e511e9f8fd455e2789a8c865` |

[Collection](B223-first-four.zip) · [outer checksum](B223-first-four.sha256) · [group manifest](B223.csv) · [T586 verifier](../agent-a/releases/verify_T586.py)

For T586, extract `LAW-0025.zip`, enter the `LAW-0025` directory and run:

```sh
sha256sum -c SHA256SUMS
python replay.py
```

The earlier [two-original snapshot](B223-download.md) remains addressable and
byte-unchanged.  B223 is still open with one slot remaining.
