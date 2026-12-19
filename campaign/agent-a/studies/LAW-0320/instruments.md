# What a disturbance measures

## One operator, three spectral responses

[Derivation inputs](response.md) · [Protocol](heating-plan.md) · [Channel evaluation](heating.py) · [Data](heating.dat) · [Scores](heating.log)

In the specified field model, apply a short controlled pulse $\exp(-i\theta D)$ with independent Gaussian angle of variance $2s$. This assumes a known pulse area in radians, negligible free evolution during the pulse and control over the uniform source. Discard its record. In the microscopic electric basis the density matrix transforms as
$$\rho_{xy}(s)=\rho_{xy}(0)\exp[-s(D_x-D_y)^2].$$
This describes unread measurement backreaction or classical phase noise. The two descriptions need extra records to distinguish them. The channel parameter s is a calibrated variance, not an inferred time.

Starting in the neutral pure ground state, set $z_j=E_j-E_0$, $w_j=|\langle j|D|0\rangle|^2$ and $m_b=\sum_{j\ge k} w_j z_j^b$ over the levels omitted by the unaugmented model. The linear energy slope at the origin, minus its truncated contribution, is $W'_{\rm miss}=2m_1$. The initial loss slope from the retained space is $P'_{\rm out}=2m_0$. For the same supplied source law the missing screening susceptibility is $\chi_{\rm miss}=2m_{-1}$, the excess of the truncated ground-energy curvature over the full curvature. This follows by differentiating the Gaussian channel at zero and using nondegenerate perturbation theory. The scalar source curvature cancels in the difference. Consequently

$$\boxed{\chi_{\rm miss}\,W'_{\rm miss}\ \ge\ (P'_{\rm out})^2}.$$

[Response.heating_bound](Response.lean) proves the arbitrary finite positive-gap moment inequality. It follows from the nonnegative weighted squares $(1-r z_j)^2/z_j$ at $r=m_0/m_1$ whenever $m_1>0$. With zero missing weights the relation is trivial. The physical identifications of the moments are analytical. Equality for nonzero loss requires the contributing missing gaps to coincide. This is a spectral sum-rule application, with the same [double commutator principle](https://tqm.tripos.org/notes/response-and-correlation.html) as the oscillator strength rule. It supplies a test of whether one operator generates the drive and the disturbance.

The derivative of linear entropy $1-\operatorname{Tr}\rho^2$ is $4\operatorname{Var}_0D$. Response.entropy proves the pairwise variance identity. This entropy after ignoring the kick record is distinct from the entropy of a closed pure state. In the 36 fresh ten-site hosts, the saturation fraction (right over left) averaged .8130 ± .0064 for m=.02 and .9617 ± .0061 for m=1. Mean initial linear entropy slopes were 3.944 ± .079 and 1.027 ± .007. The code contracts the full density derivative with H, the spectral projector and the initial density matrix, checking all three predictions independently of the spectral sums to 1e−8.

## Distance through the same coupling

Every allowed hop on link i changes D by exactly $\pm a_i$. Thus the signed transfer observable has ratio
$$\frac{\langle T_i\rangle_s}{\langle T_i\rangle_0}=e^{-s a_i^2}.$$
At positive baseline and known s the length reading is the square root of minus the log ratio divided by s under the radical. The full energy increase is $\sum_i K_i(1-e^{-s a_i^2})$, where $K_i=\langle T_i\rangle_0/(2\sqrt{v_iv_{i+1}})$. These relations are exact within the Hamiltonian and instantaneous kick assumption, independent of the input mass at fixed weights after normalizing the individual signals.

**Numerical holdout.** At s=0,1,4 take separate batches of 100,000 synthetic measurements per bond per setting (2.7 million per nine-bond case). Sample the three eigenvalues −1,0,1 using the flippable probability and signed mean. Decode using 0 and 1. Predict the mean at 4. All 36 fresh samples per mass admitted, 382–484 events, same nested thirds as the main test. No invalid inversions. One SE is across hosts. No holdout outcome is used in decoding.

| m | RMS versus count length, mean | RMS versus hidden coordinate, mean | Mean absolute error at s=4 | Mean relative error on short middle link |
|---|---:|---:|---:|---:|
| .02 | .01180 ± .00058 | .05613 ± .00297 | .00485 ± .00022 | 10.86% ± 1.30% |
| 1 | .01338 ± .00057 | .05783 ± .00230 | .00463 ± .00016 | 11.15% ± 1.23% |

The light median RMS is .01226. A 21% variance excess over calibration yields exactly 10% length bias. Unknown local source strength would also rescale the apparent lengths. The pinned opposite-charge energy difference recovers the same raw coefficient by construction. On the initial 36 six-site hosts its RMS disagreement with hidden coordinates is .0852 ± .0045. The different resolutions make these RMS figures unsuitable as a ranking of instruments.

**Discriminator.** Independent Gaussian kicks on separate links match every single-hop attenuation. A pair of opposite disjoint hops changes D by $a_i-a_j$, whereas independent noise sees $a_i^2+a_j^2$ in the exponent. At equal unit lengths and s=1 the normalized coherence therefore stays at one for a common kick and falls to $e^{-2}=.135335$ for independent kicks. The regular eight-site light control in [controls.py](controls.py) gives .328007 versus .044391 in unnormalized units. This comparison distinguishes a correlated source from the specified independent rival. Correlated technical noise remains possible.

## Duration through a count-triggered echo

[Instruments](instruments.py) · [Data](echo.dat) · [Check](echo.log). The host is a flat 1+1 cylinder of six mean spacings. Plant ordered marks with independent ±.15 jitter and sample a slab of height 1.5 at density 48. A pair of marks is adjacent if witnessed alone below an event having at most 60 predecessors in the slab. Circumference C sums the link weights inferred from all adjacent future counts and their intersections, using the [parent rule](../LAW-0319/cuts.md). Calibration is complete **before** the new quench or echo. The open field length L excludes the closing link. The clock uses C including it.

The event law advances by $1/(\rho C)$ for every arriving event. Prepare an equal superposition of the lowest two eigenstates of the neutral eight-site light chain with gap g, swap them after M reported arrivals and recombine after another M. Set M=20736, detection probability p. Equal deterministic step counts cancel even with a common rate error. With thinning the actual tick count is a sum of geometric waiting counts. Taking the squared modulus of their characteristic function yields
$$A_{\rm event}=[1+4(1-p)\sin^2(g/(2\rho C))/p^2]^{-M}.$$
Alternatively prescribe evolution in continuous background time between Poisson arrivals independent of the field. Waiting for M detections gives a gamma time with rate $p\rho C_0$ using true circumference $C_0$. The two-arm contrast is
$$A_{\rm independent}=[1+(g/(p\rho C_0))^2]^{-M}.$$

| Detection | Event law | Independent time | Independent time, sampled | Random tick phase, sampled |
|---|---:|---:|---:|---:|
| 100% | 1 | .82433 ± .00134 | .82482 ± .00130 | .82444 ± .00146 |
| 50% | .67933 ± .00386 | .46200 ± .00299 | .46185 ± .00312 | .46338 ± .00300 |

36 calibration hosts, same counts as [the spectrum test](response.md), mean gap .87890 ± .00369. Predictions and samples averaged over hosts. Each sample average used 20,000 generated waiting-time pairs. Largest direct error 2.66 simulation SE, boost discrepancy below .81. The exponential random phase per event rival draws the same waiting law even after thinning. A metric synchronized to the ticks can conversely produce the deterministic prediction. Under the independent-time assumption one could invert a nonzero contrast to obtain $\rho C_0=g/[p\sqrt{A^{-1/M}-1}]$. This requires the gap in background units.

A single independent arm has relative timing standard deviation $1/\sqrt M=1/144$. A global collector of spacelike arrivals, rapid control, matched phase references and ideal swaps are assumed. There is no local autonomous trigger or finite-latency model here. The echo targets independent Poisson timing, not every metric theory. Identical complete record laws imply identical observables by definition.
