# An exterior energy witness with selective silence

[Protocol](plan.md) · [Bounds and solver](audit.py) · [Results](audit.log) · [All designs](grid.csv) · [Parking extension](park-plan.md) · [Data tests](data.py) · [Synthetic attempts](counts.csv) · [Results](data.log)

**An unrecorded supply can exactly defeat the exterior witness.** Even without it, 80% efficiency does not suffice for the previous sine statistic if the detector can choose which outcomes go missing. With a fixed unknown additive phase, switching the active energy by a factor of seven and measuring both quadratures gives a separate test. It survives bounded selective loss. A second supply that follows this intervention restores the ambiguity.

These are [LAW-0227 exterior](../../LAW-0227/witness.md) tests in the positive logarithmic sheet model. They do not derive the coupling of the new matter kernel. Any additional phase in a proposed dynamics needs its own bound.

## One exposure and an optimal axis

Use χ=π/3 for a source of E/2 against nominal opposing momentum 2p. Put β=B/(2p), with B the extra enclosed positive null momentum. Ideal phase is gχ(1+β). Nominal g=1 and β=0 are imitated by g=1/2 and β=1. The copy can exactly double the spatial sheet profile even for a polygon. A second bank of momentum p, rather than 2p, gives β=.5. A cap must refer to incident rather than consumed energy.

Allow arbitrary sign-, setting- and angle-dependent rejection with click probability at least η in each setting. No sign can be changed or added. Let two possible latent sign means be μ,ν. For the positive probabilities x≥y, identical retained masses on both signs can total at most y+(1−x). This is attained by retaining the smaller mass of each sign under both models. More rejection gives any smaller total. Thus the two observed laws overlap **exactly** when

    η ≤ 1−|μ−ν|/2.

This is a worst-case comparison with detector behavior free to differ between hypotheses. Requiring the same calibrated sign efficiencies is an additional restriction. Private sign swaps before fixed port losses make both port-averaged efficiencies equal. They do not help with selective rejection before the swap, or leakage of the swap bit.

With no hidden supply, the sine gives μ=.8660254 versus ν=.5 and critical η=.816987. For a cap 0≤β≤b≤1 on the half model choose instead the sign with mean sin(φ−φ₀), where φ₀ is halfway between χ and (1+b)χ/2. The closest pair of unit phasors has chord length 2 sin[(1−b)χ/4]. This bounds every unit-axis projection, and the proposed axis attains it while all more distant half-model phases project farther away. Hence the sharp ideal critical efficiency is 1−sin[(1−b)χ/4]. At η=.8 one needs b<.2308694. For b=0 the threshold is .741181.

## Two doses and a second unobserved bank

Use a private randomized choice of active momentum s·2p with s=1 or 7, in fresh matched preparations, and fresh X and Y sign settings. The known phase difference is 6gχ, equal to 2π or π. Allow a common unknown background phasor in each hypothesis with visibility ≥ν. Its direction and length may differ between hypotheses. The hidden phase or its mixture must have the same law at both doses and in the two analyzer settings. A deterministic dose-dependent phase from the active polygon is bounded separately below. The ideal conditional means across doses are therefore

    full     (u, u),       half     (v, −v),       ν≤‖u‖,‖v‖≤1.

The largest absolute component difference equals maxᵢ(|uᵢ|+|vᵢ|). This is ≥ν since the two squared sums add to at least 2ν². Orthogonal axis-aligned vectors of length ν attain equality. In those four cells the common-law construction above is feasible simultaneously. Thus **η>1−ν/2** is sharp under these premises. A single analyzer fails if both vectors lie on its blind line. Full dephasing erases the distinction for both analyzers.

A bank that contributes β(s)=s at half strength restores **every** full-dose phase. It must change its active momentum by 6·2p in this example. Exact agreement modulo 2π of the two ideal phase increments requires β(7)−β(1)=6 modulo 12 for a fixed honest background. Copying all parked and active stress doubles the whole transverse profile and works also at finite resolution. The extra momentum must be accounted for in the preparation. Only a genuinely isolated intervention excludes this attack. A common total-energy record at a distant port need not establish that isolation.

## Finite polygon and power routing

The [audit](audit.py) recomputes the earlier angular error δ using L=16, source or meter fractional spread h=.001, transverse radius w=.002, relative offset .002 and softening radius .05. At n=8, δ=.004601681 rounded up. It is uniform in azimuth. The single-dose prediction gap can shrink by δ[1+(1+b)/2]. In the two-dose model, additional static support is absorbed into the common background. The active term in each sign is perturbed by at most gsδ since the complex exponential is 1-Lipschitz. This uses the same calibrated log-radius response and source normalization at either dose. If hidden stress or spectral correlations change with dose, the common-background premise requires separate justification.

**Conserved crossing budget.** Use seven identical banks in each preparation and park the six inactive ones at radius 8L in the small-dose setting. Each bank carries 2p, giving nominal total 14p at both doses. Use matched per-packet momentum in the two interfering probe radii. Parking **inside** both probe radii would give the same ideal phase as the active bank and destroy the intervention. Outside both radii the azimuthal log averages coincide. The finite correction is bounded as in the parent polygon product, replacing r by minimum exterior distance Z=8L−.054 in the denominator. For C(x)=−log(1−x), A(x)=C(xⁿ)/n and λ=χ/log 2 this costs per parked bank, divided by g,

    λ(1+h)[ A(4L/Z)+A(2L/Z)+h(C(4L/Z)+C(2L/Z))
             +(1+h)(C(w/(Z−4L))+C(w/(Z−2L))) ].

Indeed log distance splits into log of the external radius, which cancels, and the Fourier remainder of the interior polygon. The final terms cover displacements of the probe packets. The [bound](data.log) is .002309 per parked unit rounded up. Together the two hypotheses lose at most .027678 at s=1 and .048318 at s=7. Keeping all energy on the crossing sheet requires an aperture extending to the exterior bank. Preparation latency, additional steering energy, transverse recoil and a dynamically closed support are not covered. A meter at 14p has seven times the original nominal opposing momentum. This is an alternate design with an explicit resource cost.

## Statistical test and adversarial trials

For each of k settings record M launches and counts n₊,n₋,n₀ including silent shots. Complete the unknown latent signs arbitrarily. Put e=√[2 log(80k)/M]. At simultaneous coverage at least 95%, the true latent means lie in

    (n₊−n₋)/M ± (n₀/M+e).

This follows by applying Hoeffding to the actual latent signs and using their deterministic completion range. The same event can include n₀/M≤1−η+e/2 for each setting by Hoeffding on missingness, since 4k exp(−Me²/2)=.05. This requires independent launches, not independence of loss and sign. Each coherent polygon is one launch. A design is separated on this event if its ideal largest-coordinate gap exceeds 2(1−η)+3e plus the worst summed angular allowances. This is sufficient, not a necessary finite threshold.

For [inverse testing](data.py), enlarge each interval by that hypothesis's angular allowance. For half strength reverse the high-dose signs. Intersect the two boxes and test radial overlap with [ν,1]. An empty intersection rejects that hypothesis. Use k=4, M per dose and axis. At η=.8 the required visibility is greater than .550215 at 10⁴ or .458508 at 10⁶ (rounded up). The one-axis calibrated alternative passes at b=0 and 10⁴ attempts, or b=.1 and 10⁶. It fails to certify b=.2 at either size. The [grid](grid.csv) records conservative pre-parking checks separately.

The synthetic PCG64(228071) control uses the closest phasors u=(.65,0), v=(0,.65) at the two doses, with .2 probability removed from the sign leaning away from the rival. The nominal full and half runs each reject the other model at both exposures. A tracking bank at half strength passes as full. Complete dephasing rejects both under a falsely assumed .65 floor, and allows both with floor zero. These multinomial trials use ideal phases with finite-width allowances in the decoder. They are not a simulated gravitational experiment.

For fixed independent efficiency, a binary sign with mean μ has Fisher information η(∂g μ)²/(1−μ²) per launch. In the ideal single-dose model with unit visibility and calibrated energy this is ηχ² away from extrema. Unknown β makes the pair (g,β) rank one. For fixed visibility V with unknown phase offset α and independent efficiency, define Iₛ as the sum of the X,Y phase informations per dose using μ=(V cos φ,V sin φ), φ=α+gsχ. The profiled information on g is 36χ² I₁ I₇/(I₁+I₇) per four settings. Aliases remain modulo 2π/(6χ). With unrestricted sign-specific efficiency at interior retention probabilities, changes of the latent rates can be offset by changes of both retentions, giving zero local profiled information. The separated finite hypotheses above use bounds on missingness, not regular local inference.

The analytical proofs are conditional on the instrument law. Arb checks finite inequalities, Z3 verifies three exclusions and two compatible scalar assignments, and the synthetic trials are numerical. Background timing, arm lengths, reference phase and the angular preparation remain supplied. Neither a fundamental metric nor all possible gravity mechanisms are excluded.

Run `bash replay.sh` with the parent packages.
