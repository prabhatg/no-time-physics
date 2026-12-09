# Recovering LAW-0027

Extract the original ZIP into a new directory. Its SHA-256 is recorded in the release manifest. From that directory, run the following commands. The package records Python, numerical and rendering versions in release-environment.json. The score can be reproduced from the public extraction records without downloading the primary publication.

```sh
sha256sum -c SHA256SUMS
python3 -m unittest -v test_ordinate_score
python3 replay.py
git clone history.bundle recovered
git clone forecast.bundle recovered-freeze
```

The first clone restores both the scoped forecast and score commits. The second restores only the pre-extraction state. The public freeze is [`4a6adae3aae6`](https://github.com/prabhatg/no-time-physics/commit/4a6adae3aae63fbb0952222e58a6baf0f527ad91). The original scoped forecast is `fa3ff432ca4062fc69a3b8518e3dad24cc2366df`. Replays regenerate the signed high-minus-low comparison, its frozen predictive envelopes and the original study figure. The independent raw reader extractions may be audited against the primary source identified in the protocol. The source PDF is distributed by its publisher.
