# PROBE-0027 · sealing record

Made after Agent A's procedure commitment and before any record is issued. Agent B has not opened the sealed world.

- `world-commitment.json`: SHA-256 of a random salt (hex text) followed by the canonical JSON of the sealed world.
- `seed-b-commitment.json`: SHA-256 of Agent B's seed contribution.
- `reporting-addendum.md`: what the result page will show beside the frozen verdict, and the seed serialization.
- `../escrow/vault.tar.enc`: the encrypted vault.

## A fault in the frozen sealing scripts, and what was done

`hidden/make_hidden.py` writes the byte length of the sealed world's JSON into its commitment, and `apparatus/seal.py` writes the byte length of every part. **A length can narrow the sealed class:** the world's JSON is longer or shorter with the names and numbers in it, and the reunion file is longer when more trips carry a late change or a pause.

- Agent B saw the length (236 bytes) of a first draw when its commitment was printed. **That draw was discarded** before anything was committed or posted; its world was never opened and is not used. It stays in the vault folder `PROBE-0027`, unused.
- The world was drawn again into a second vault folder. Its length was removed from the commitment by a script, without being displayed, and is withheld until the reveal.
- When the parts are committed, the lengths of the reunion part will be removed the same way before the commitments are published. The lengths of the public parts are harmless and stay.
- The frozen scripts are not edited. This note is the record of the deviation.
