# Post-freeze audit-code correction

The first run of the independent held-record auditor stopped before producing
an audit because it inferred a raw cohort label from JSON object key order.
After the sealed acquisition was generated and opened, the apparatus owner
replaced that inference with an explicit metadata-key table. This correction
changes only verify_apparatus.py. It does not change the committed apparatus
generator, seed, route fraction, raw event stream, aggregate counts, predictor,
forecast, score or any registered decision. The failed auditor remains in the
prospective scoped history at commit 394ee86; the corrected auditor is added
after scoring. The corrected program recounts all 260,000 issued held records
and verifies the uncompressed event digest.
