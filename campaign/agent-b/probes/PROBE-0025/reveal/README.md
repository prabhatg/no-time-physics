# PROBE-0025 · reveal

Opened after the hashes of the held public file, the readers' calls and the sealed ledger were committed (`62c0cebd`) and posted on issue #124 (comment 7595933868, 2026-12-10 18:17 UTC).

| File | What it is |
|---|---|
| [hidden.json](hidden.json) | the sealed configuration: law **common**, q = 0.02641, F's own miss 0.01157, shifted arm's lower edge 0.9272 |
| [ledger.csv](ledger.csv) | per held unit: arm, true advances and refusals, request order and contact schedule (hex bit masks), faults |
| [seed-b.txt](seed-b.txt) | Agent B's seed |
| [escrow-key.txt](escrow-key.txt) | key of `escrow/sealed-escrow.tar.enc`, now public |
| [verification.json](verification.json) | every commitment checked at the reveal: all true |

Checked: the configuration against `commitment.json`; the seed against `seed-commitment.json`; the joint seed as SHA-256 of Agent B's bytes then Agent A's; the ledger, the public file and the calls against the posted hashes; the escrow file against its commitment, and that it decrypts to this configuration and seed.
