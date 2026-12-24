# Tagged deuterium and invisible charge transfer

**Decision.** An archival calibration check is worthwhile. The fitted cold channel has negligible projected sensitivity. There is no basis here for dedicated beam time or a claim of exclusion.

## Which threshold?

Use a deuteron at rest and a tracked proton. Reconstruct the missing invariant mass from $W^2=(p_d+k_\gamma-p_p)^2$. The lowest allowed photon energy is $[(m_p+W_0)^2-m_d^2]/(2m_d)$ for continuum edge $W_0$. All units below are GeV. The inequalities are conditional edges of different model branches, never two peaks expected together.

|Hypothesis|Stable isolated upper edge|Forward-only abundance lower edge|Minimum photon energies at those edges|
|---|---:|---:|---|
|LAW-0466, outgoing dark pair and massless spectator|1.150728|1.600641|0.225526 and 0.780587|
|LAW-0467, extra neutral S in the vacuum final state|1.886212|2.254101|1.188888 and 1.778970|

LAW-0467 assumes a negligible odd-partner energy splitting **inside** the ball for the isolated-stability comparison. It requires real S production in the free continuum. The illustrative mass point has edge 1.350426. A light bound state or different parity cost changes the comparison. The abundance inequalities require the prior one-direction history, full capture for the most permissive edge and no independent massive component. An arbitrarily weak interaction cannot be excluded by a null result.

## Real data check

The [Jefferson Lab run report](https://www.jlab.org/div_dept/admin/publications/2000_Annual_Report_Physics.pdf#page=196) identifies CLAS **g2a**, including 3.1 GeV electron operation on liquid deuterium in September 1999, tagged photons up to about 2.9 GeV, normalization runs and empty targets. August photons ended near 2.4 GeV. The [published breakup analysis](https://arxiv.org/pdf/nucl-ex/0405019) describes the single charged hadron trigger and selects a single proton before a neutron-mass cut. Its Table II at mean photon energy 2.458 GeV gives $d\sigma/d\Omega=0.250\pm0.125\pm0.017$ nb/sr in the 90°–100° center-of-mass proton bin. Multiplying by the full bin solid angle gives **272.77 ± 136.38 statistical ± 18.55 systematic pb** for ordinary breakup. The 3.2 MeV rms in Fig. 1 is a spread of corrected peak positions. It does not establish a 3.2 MeV event resolution.

The published neutron-window cross sections cannot bound the invisible continuum. Obtain the September g2a charged-trigger stream **before** the neutron cut from Hall B/CLAS, including electron endpoint, tag energy, time and flux counters with live time, trigger prescales, target logs, proton momentum covariance, all charged and neutral hits and veto efficiencies. Event access was not verified. For a forward proton alone, the standard [BGOOD trigger menu, p. 16](https://arxiv.org/pdf/1910.11939#page=16) is a warning. Its noncalorimeter physics trigger also requires an intermediate-angle hit. Establish acceptance or arrange a dedicated single-track path before assuming exposure.

The script includes a cost scale for a *hypothetical* 32 live days with $10^7$ photons/s striking 10 cm of liquid deuterium at assumed density 0.17 g/cm³. At 3.1 GeV electron energy and a pure $1/E_\gamma$ distribution between 0.20 and 0.95 of the endpoint, just 0.361 inverse pb falls in 2.45–2.55 GeV. The annual report and analysis quote different rough tag rates. Use measured, transmitted photon flux by channel for any limit. Neither that scale nor the design exposure below is a measured luminosity.

## Decision rule and reach

Keep the original ten bins, 950–1200 MeV in 25 MeV steps at photon energy 300 MeV for LAW-0466 and 1.90–2.40 GeV in 50 MeV steps at 2.5 GeV for LAW-0467. The low setting needs another sample. Use independent neutron-peak, hydrogen, pion-loss, empty-target and off-time controls. Target event resolution below 10 MeV and absolute bias below 5 MeV. Fit a smooth threshold folded through the calibration, with leading positive excess powers 7/2 and 5 respectively in the absence of nearby poles. Require a second energy and a consistent onset. A pilot excess in one bin does not measure the threshold. In particular the 1.90–2.40 GeV window starts above the lower illustrative edge.

Assume a demonstrated upper background of one event per bin and independent Poisson acquisitions. Six or more events in any bin have family size at most 0.005942 **per ten-bin scan**. Spend additional error probability for any estimated background bound and for combining scans. Requiring 13.10849 mean signal events in a single bin gives at least 99% power, even with zero background. At an assumed 1 inverse pb and 20% net efficiency, the design reach is **65.54 pb per bin**. Unknown neutral losses or acceptance invalidate this conversion.

For comparison only, write $\sigma_{bin}=H_{bin} c^2 R_{bin}$ with dimensionless $c=|C_n|\,{\rm GeV}^2$ for the LAW-0467 odd channel and $|C_n|\,{\rm GeV}$ for the LAW-0466 hadronic vertex. Compute H with the previous reduced unit-response convention, two-body phase spaces and the spectator energy in the missing-system rest frame. R absorbs the full nuclear current, matching, spin and identical-particle normalization relative to this convention. It is unknown. Integration is at nominal photon energy with no smearing and a flat selected efficiency. The script checks two quadrature orders. These are sensitivity scales for effective amplitudes only. A gauge-invariant nuclear calculation and a measured detector response are necessary for a Wilson coefficient bound.

|Edge|Strongest pilot bin|H in pb|Required $c\sqrt R$|
|---|---|---:|---:|
|0466 stable upper, 0.30 GeV beam|1.175–1.200|0.000020728|1778|
|0466 forward lower, illustrative 2.5 GeV high scan|2.35–2.40|0.43179|12.32|
|0467 illustrative, 2.5 GeV beam|2.35–2.40|0.00172054|195.18|
|0467 stable upper, 2.5 GeV beam|2.35–2.40|0.000060216|1043|
|0467 forward lower, 2.5 GeV beam|2.35–2.40|0.00000007694|29187|

At the earlier inverse-fit $c=3.79\times10^{-20}$, R=1 gives only $4.94\times10^{-43}$ expected accepted events in the best illustrative bin at 1 inverse pb. The sufficient single-bin exposure becomes $2.65\times10^{43}$ inverse pb. Extrapolating the large required amplitudes into a physical high cutoff is unjustified. The rate suppression is a feasibility failure. It is separate from the earlier model-dependent halo estimate of $8.72\times10^{-15}$ neutron encounters per 22.5 kiloton water year. Repeated pion signals and a free invisible neutron lifetime do not have the same detection efficiency.
