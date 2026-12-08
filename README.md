# Physics without fundamental time

This project tests whether time emerges from local events and material records. Distance may also emerge and is a separate research question. Each experiment identifies the clocks, spatial structure and physical laws still supplied by its simulator.

- [Research goal](RESEARCH_GOAL.md)
- [Live evidence index](docs/evidence.md)
- [Event, field and geometry experiments](docs/evidence.md#new-experiments-on-event-records-field-response-and-causal-growth)
- [Reader overview](docs/overview.md)
- [G86 report](experiments/G86/G86_result.md) and [replay instructions](experiments/G86/README.md)
- [G85 report](experiments/G85/G85_result.md) and [replay instructions](experiments/G85/README.md)
- [Project files](project/) and [import manifest](docs/import-manifest.json)

The G86 import manifest lists 466 historical research artifacts, including 133 archives. The historical archive transfer is in progress. The latest experiment directories include their replay data. The G20 and G24 handoff packages include research records and updated checksum manifests. Project documents use repository links, and historical experiment archives retain their frozen evidence. The paper is on hold.

## Verify or reproduce

Run these commands from the repository root. See the experiment's environment.txt for the reference numerical environment.

```sh
python3 tools/collateral.py verify
bash experiments/G86/replay.sh
```

The gentle_push_experiment.zip archive is stored as numbered parts because the original exceeds GitHub's regular file limit. To recreate the verified original outside the checkout, run:

```sh
python3 tools/collateral.py restore gentle_push_experiment.zip ../gentle_push_experiment.zip
```

For subsequent checkpoints follow [AGENTS.md](AGENTS.md). The repository owner supplied the [license](LICENSE).
