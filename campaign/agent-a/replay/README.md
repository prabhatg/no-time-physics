# Public-checkout verification

The JSON logs identify the public revision sampled and each original archive replayed from it. The checker validates the release manifest, collection, original archive and independent scoped history; it compares the archived study files with a newly fetched public checkout, checks links and runs each published replay.

Use Python, Git and the scientific dependencies in each study's environment file. From the repository root, pass a public revision, a batch name and a previously unused destination. For example:

```sh
python campaign/agent-a/verify_public.py 5a9dec9ee971c5fe7f88d02d62bd6c92954b7bba B219 /tmp/physics-public-B219
```

The reproducible inputs and per-study logs are inside each original ZIP. The separate public-revision logs are generated after a merge and may appear in the following checkpoint.
