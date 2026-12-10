# Independent verification of PROBE-0011 / T593

Agent A rebuilt the six published readings in parts per million (ppm), then computed the variance of their inverse-variance weighted mean by forming the six-by-six covariance matrix. The five Gran Sasso systematic errors share one common component in the primary calculation. MINOS supplies its own independent combined error. The replay uses Python's standard library.

```sh
python3 independent_replay.py
python3 independent_replay.py /path/to/campaign/agent-b/probes/PROBE-0011
```

The first command reads `source_readings.csv` and reproduces `independent-score.json`. The second also checks every primary input, each signed residual, the pooled uncertainties, and the three decision statistics against Agent B's released input and score at [df5bbb41](https://github.com/prabhatg/no-time-physics/tree/df5bbb4183ad3ae53ffcdc3ca786e61c2d5033ce/campaign/agent-b/probes/PROBE-0011). The [design freeze](https://github.com/prabhatg/no-time-physics/blob/11440830a090bd8571924f14d08b0a43e3c95491/campaign/agent-b/probes/PROBE-0011/protocol.md) defines the sign as positive for early arrival. The single ICARUS 2012 dimensionless result and the MINOS dimensionless result are used directly. Four time differences are converted with the registered first-order formula.

| Study | Checked against the paper |
|---|---|
| [ICARUS 2011](https://arxiv.org/pdf/1203.3433) | Sections 3–5 give the 731222.3 m baseline and +0.3 ns early, with uncertainties 4.9 and 9.0 ns. |
| [ICARUS 2012](https://arxiv.org/pdf/1208.2629) | Section 6 gives the signed relative speed directly as +0.04 ppm, with uncertainties 0.28 and 0.98 ppm. |
| [Borexino](https://arxiv.org/pdf/1207.6860) | Figure 3 and the final time-of-flight equation define +0.8 ns as late, with uncertainties 0.7 and 2.9 ns. The target-to-detector-center baseline is 730472.082 m. |
| [LVD](https://arxiv.org/pdf/1208.1392) | The main text defines positive as late and gives a 731291.87 m baseline. The note added in proof updates the central value to −0.3 ns late, with uncertainties 0.6 and 3.2 ns. This gives +0.3 ns in the study convention. |
| [OPERA 2012](https://arxiv.org/pdf/1212.1276) | Table 1 gives the 731278 m baseline. Equation 5.2 gives +0.6 ns early for neutrinos, with uncertainties 0.4 and 3.0 ns. The antineutrino sample in Equation 5.3 is auxiliary. |
| [MINOS 2015](https://arxiv.org/pdf/1507.04328) | The final result gives +1.0 ± 1.1 ppm directly for the independent US baseline. |

The combined fractional speed difference is +0.236782 ± 0.972023 ppm. The registered 99% interval is [−2.266983, +2.740546] ppm. All three checks pass. The nominal independent-systematics uncertainty is 0.518215 ppm. The held mean lies 5.49129 standard deviations below the historical offset and 0.24360 standard deviations above zero. The pooled sign agrees with Agent A's pre-transcription call. These observations test an accelerator neutrino beam against geodetic baselines and transferred clocks. They supply no independent derivation of either distance or time. This verification adds zero studies to either lane.
