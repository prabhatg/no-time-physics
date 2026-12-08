# Original forecasts for T27, G91, T28, G92 and G93

The [incremental Git bundle](../project/B1_T27-G93_locks.bundle) preserves the actual local protocol and forecast commits. These record selection and prediction before scoring. They were published with the finished five-experiment batch. Required public base is `f2727d7749cbf85c145a655048f7aeda77975f02`, original lock tip is `027f8e34071bad13da6685dd42be8adfe1a4f499`, and bundle SHA-256 is `b9c28c59d57de005e2722459c3085566e46135ffbe0c131043781b50aa632714`.

Run from a checkout that contains the required base:

```sh
sha256sum project/B1_T27-G93_locks.bundle
git bundle verify project/B1_T27-G93_locks.bundle
git fetch ./project/B1_T27-G93_locks.bundle refs/heads/checkpoint/B1-locks:refs/heads/recovered-mixed-1
git log --reverse --oneline f2727d7749cbf85c145a655048f7aeda77975f02..recovered-mixed-1
```

[Experiment results and replay](B1_T27-G93.md)
