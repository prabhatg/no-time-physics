# Detector data and attribution

This study used the Gravitational Wave Open Science Center (GWOSC), provided by the LIGO Scientific Collaboration, Virgo Collaboration and KAGRA. Credit the collaborations and [Abbott et al., SoftwareX 13, 100658 (2021)](https://doi.org/10.1016/j.softx.2021.100658). The detector data are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) under [GWOSC terms](https://gwosc.org/acknowledgement/). The numerical products here are our modified reductions. The collaborations have not endorsed this analysis.

|Event|Data release and original file identifiers|Local products|
|---|---|---|
|[GW150914](https://gwosc.org/eventapi/html/GWTC-1-confident/GW150914/v3/)|[GWTC-1](https://doi.org/10.7935/82H3-HH23), H1 and L1 v3, 4096 Hz, GPS 1126259447, 32 s|strain.npz|
|[GW170814](https://gwosc.org/eventapi/html/GWTC-1-confident/GW170814/v3/)|Same catalog and rate, H1 and L1 v3, GPS 1186741846, 32 s|170814.npz|
|[GW170817](https://gwosc.org/eventapi/html/O1_O2-Preliminary/GW170817/v2/)|[Cleaned v2](https://doi.org/10.7935/K5B8566F), H1 and L1, 4096 Hz, GPS 1187007040, 2048 s|170817.npz|

Each NPZ contains the tapered event Fourier series in strain seconds and one-sided noise power estimates in strain squared per Hz, detector order Hanford then Livingston. The first also contains six control segments. Original strain was truncated, demeaned, tapered, Fourier transformed and frequency restricted. The PSD uses separate Hann periodograms. These are frozen analysis inputs. SHA-256 checks on each original HDF5 file and all download URLs are in [prepare.py](prepare.py) and [extra.py](extra.py). See [primary source checks](prepare.log) and [additional source checks](extra.log). The [GWTC-1 documentation](https://gwosc.org/GWTC-1/) records why the v3 Livingston glitch near GW170817 is important. We used v2 for both sites in that event.

Use **bash verify.sh --skip-lean** for a replay from the packaged numerical inputs. To independently reprocess the original HDF5 data, set **GWOSC_CACHE** to an absolute writable cache directory before running the same command. Missing originals are downloaded from GWOSC. The script checks their hashes before use, then verifies agreement with the packaged arrays. Original files stay at their source or in the designated cache. Rebuilding depends on the availability of those public endpoints.
