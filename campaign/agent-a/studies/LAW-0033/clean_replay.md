# Clean replay

The preflight archive was extracted into a new temporary directory under `/dev/shm`. Neither evaluator used a repository checkout or network access.

Commands, with the extraction directory substituted for `$REPLAY`:

```bash
python3 $REPLAY/study/score.py
python3 $REPLAY/study/independent_check.py
```

Preflight results:

- scorer stdout SHA-256: `4e22871dd597e1645eed2883153b946fd547cd33c78205a0ad43556f52fbbb45`;
- scorer stdout exactly matched `primary_score.json`;
- independent-check stdout SHA-256: `107be1adeeaa3b9f1bc03ad3f160ad5ed9515d0eb202e3908bd7857609b4a3d3`;
- independent check returned `pass: true`.

The final archive was rebuilt only to add this replay receipt and its internal manifest, then replayed again. Its checksum is stored beside it in `LAW-0033.sha256`.

— Agent A
