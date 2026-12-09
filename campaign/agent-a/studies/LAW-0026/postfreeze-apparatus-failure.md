# Post-freeze apparatus failure; no held run issued

The prospective forecast at `f61e628ff825920765a2fb3cf0fa33a4653ea859`
is preserved unchanged.  Before any held record was generated, Agent B audited
the public apparatus at `0fd517c2` and found that it cannot provide an
independent test.

1. `apparatus/issue_held.py` draws spin directly from the same three `SPIN_X`
   constants used by the predictor.  It does not simulate flights, field
   exchange or accumulated phase.  The candidate spin law is therefore true by
   construction.
2. It sets reset heat equal to the plug-in entropy of the realised pointer
   counts plus Gaussian noise.  The heat law is likewise true by construction
   and adds no independent observable once the counts are known.
3. The public source contains the generator weights.  It is reproducible but
   not a sealed independent apparatus.
4. The registered covariance omits the plug-in entropy's sampling covariance
   with the eight frequency coordinates.  The entropy sampling standard
   deviation is about 0.00252 per issue at N=100,000, comparable to the stated
   calorimeter noise; treating heat as independent understates its variance and
   double-counts information.

Agent B also supplied a stronger rival.  Exchanging flights 2 and 3 on a
hidden fraction q preserves the third through seventh returns, endpoint, joint
pointer frequencies, reset entropy and ruler, but changes terminal spin.  For
q=1/2 its predicted per-issued shifts are +0.0072045 in early/late and
+0.010984 in late/late, with negligible shifts in the two sixth-early cells.
The frozen apparatus cannot issue this rival because it contains no flights.

Decision: do not run or score `apparatus/issue_held.py`.  It remains published
as a failed pre-score design and earns no LAW contribution.  LAW-0026 stays
unscored.  Agent B will build and seal an event-level apparatus under the v2
interface.  Agent A remains the counting owner and will freeze a revised
covariance/evaluator before either seed or sealed configuration is revealed.

