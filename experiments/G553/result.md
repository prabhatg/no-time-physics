# G553 · Two simultaneous flux meters resolve field covariance

Of 8 issued configurations, 6 returned, 1 missed the return budget, and 1 exhausted its recorder. At 0.001 flux squared, candidate misses were 0 and rival misses were 4. Worst absolute residuals were 1.36002321e-15 and 0.296254978. Changing the evaluator resolution changed a reading by at most 1.4e-15.

Connected flux correlations test the joint field state beyond the individual readings of the two matter clocks.

[Signed case results](scores.csv) · [Instrument readings](instrument.json) · [Registered assumptions](protocol.md) · [Figure](figure.svg).

A post-score cutoff check changed the largest returned observable by 0.007599746 on increasing the flux limit from 3 to 4, then by 0.0005515247 from 4 to 5. These are model-cutoff effects, separate from the numerical tolerance on the registered finite instrument. [All cutoff changes](cutoff.csv).
