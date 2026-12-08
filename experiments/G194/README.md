# G194 · Two indistinguishable image pairs can predict different transient arrival delays

[Protocol](protocol.md) · [Result](result.md) · [Raw readings](raw.csv) · [Predictions](predictions.csv) · [All scores](observations.csv) · [Figure](figure.svg)

Run `bash replay.sh` using the [reference environment](environment.txt). It isolates the predictor, regenerates the raw and normalized instrument records, then scores each retained case. The self-contained source implements all five B42 instruments, selected by experiment.txt. The scoped history separates protocol and code, numerical predictions, and measurements. Reference-stack replay is byte-identical. On other compatible solver versions compare synthetic readings to 1e−7 relative or 1e−5 cm/s for drift; compare all decisions exactly.
