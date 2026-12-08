# Original forecasts for T29, G94, T30, G95 and T31

These protocols and predictions were recorded on a parallel working branch before held-out scoring. Their actual ancestor is the public T26 checkpoint, `f2727d7749cbf85c145a655048f7aeda77975f02`. The [incremental bundle](../project/B2_T29-T31_locks.bundle) preserves the original tip `f05f61ee9da944750b4087944b67fa394cf2b2db`, advertised as `refs/heads/checkpoint/B2-locks`. Its SHA-256 is `e188839c89676a7d3ac6d607f5dd1ec187761bbedd244746d797ee7736ec2167`. The corresponding reports publish the independent comparisons and the limits of each physical interpretation.

```sh
sha256sum project/B2_T29-T31_locks.bundle
git bundle verify project/B2_T29-T31_locks.bundle
git fetch ./project/B2_T29-T31_locks.bundle refs/heads/checkpoint/B2-locks:refs/heads/recovered-mixed-2
git log --reverse --oneline f2727d7749cbf85c145a655048f7aeda77975f02..recovered-mixed-2
```

[Results and archive replay](B2_T29-T31.md)
