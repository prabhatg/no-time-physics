# Which gravitational response is stable?

[Review #488](https://github.com/prabhatg/no-time-physics/pull/488) · [Follow-up protocol](response-plan.md) · [Lean integral proof](Dispersion.lean) · [Pulse and matter code](response.py) · [Results](response.log) · [Extremal theorem](extreme/README.md) · [Two-species rival](vertex/README.md)

## Two distinct readings of the same numbers

Use Q=k² in Euclidean signature, B=8 log(2)/3 and X=A/B. The paired datum p(k)=X(4Q)−4X(Q)+3 cancels a free slope. The [five-mass inputs](../LAW-0222/weyl/README.md) give p(.5)=.4439233135, p(.25)=.02969309008 and p(.125)=.001890142477. These are prior theoretical benchmarks.

**Propagator test.** In the stated unsubtracted spectral class the inverse stiffness takes the form X=1−∫Q/(s+Q) dν, with nonnegative measure. Even allowing a negative asymptotic constant, both exact targets require weight at least 114.5414 and a zero no later than k=.342139. At ±1% the corresponding limits are 67.91195 and .389419. [Lean, Z3 and interval proof](extreme/README.md) replace the finite linear program in #488 by supporting inequalities over the continuum. The extremal atom gives a positive-Euclidean-Q pole of 1/(QA) with negative residue. A two-atom fit has already crossed zero at k=.25. The extremum gives the latest possible zero. The window between the probes requires positivity at the smaller probe.

**Matter response test.** For x>0,z≥0 [Lean](Dispersion.lean) takes the improper integral as a limit of finite intervals and proves

    (x+z) log(1+z/x)−z = ∫ₓ^∞ z²(s−x)/(s²(s+z)) ds.

Its primitive is −(x+z) log(1+z/s)+xz/s, tending to zero. Set z=Qv(1−v). Changing variables to s/[v(1−v)] in the spectral integral and using the parent spin weights gives

    X(Q) = 1 + c₁ Q + Q² ∫₂^∞ ρ(s)/(s+Q) ds,
    ρ(s)=H(s)/(30 B s),    bᵢ=√max(0,1−4xᵢ/s),
    H(s)=Σ Sᵢ bᵢ⁵ + Σ Dᵢ bᵢ³(5−2bᵢ²).

Here squared masses x=(.5,1,2,4,8), complex scalar counts S=(64,0,84,0,2), Dirac counts D=(0,64,0,11,0). To see the sign even for the signed Dirac angular weight, change to u=|1−2v|. Integrate (b²−u²)/4 times u² or 1−2u² over [0,b]. These give precisely the two nonnegative kernels divided by 30. In particular H≤375. This is a twice-subtracted response on an external metric. No additional gravitational pole has been introduced.

## A finite pulse separates the models

**Analytical.** Test the record interpretation by setting c₁=0 and driving the response itself rather than its inverse. A single spectral atom X=1+C Q²/(s+Q), s=13.2910390806844, C=114.541400359016/s, reproduces the two paired benchmarks to rounding. It differs from the unstable extremizer by the slope C Q. Its p(.125) misses the five-mass response by just .0866%. This positive atom describes a mode in a susceptibility. Inverting it with this slope would instead give complex zeros Q≈−.0580185±1.240518i. The bare inverse with a causal initial-value prescription has a growing solution with exponent .80619 at spatial k=0. This does not classify other slopes or completions.

For a fixed spatial mode put Q=∂t²+k², ω²=s+k². Drive f=sin⁴(πt/T) on [0,T], zero elsewhere. Define y by y″+ω²y=f with zero prior data. The response is

    R=f+C[(Q−s)f+s² y],    y(t)=∫₀ᵗ sin(ω(t−u)) f(u) du/ω   for t≥0.

The oscillator is the retarded massive wave mode. Its response vanishes before the pulse and for t≥T is bounded by C s² 3T/(8ω). This permits persistent ringing. A finite-energy input can excite a mode without producing an exponential instability. For the continuum, apply each retarded oscillator to Q²f, avoiding divergent separated contact terms. The pulse has continuous derivatives through third order and a piecewise bounded fourth derivative. Uniformly in time,

    |R−f| ≤ ‖Q²f‖₁ ∫₂^∞ ρ(s)/√(s+k²) ds ≤ ‖Q²f‖₁ 25/(B√2).

The superposition is retarded. The position-space light cone is inherited from the massive wave equations, not recovered from the order. The spectral family has external time, momentum and a prescribed source. It does not yet generate the null-sheet action, gravity in a vacuum, or a dynamical metric.

**Numerical discriminator.** The twelve atom cases in [the log](response.log) agree with independent ODE integration to within 10⁻⁷ on the tested points. At k=.5, T=2 and t=3 the atom predicts **155.681**, while the full continuum predicts **4.46822**, in response per unit drive. Scale the drive down to stay linear. Neither constant nor slope contacts contribute after the pulse.

For that last calculation, integrate over ω, u=ω²−k². The integrand is H(u)u sin[ω(t−T/2)] times the centered pulse transform divided by 15 B. For a=2π/T the transform is 3a⁴ sin(ωT/2)/[ω(ω²−a²)(ω²−4a²)], using the removable limits. At ω≥3a it is bounded by (243/40)a⁴/ω⁵. The omitted tail above 10,000 costs at most .0000401. The finite integral uses numerical quadrature at three truncations. Its discretization error has no interval certificate. The time-domain measurement was chosen after fitting the paired momenta. No fit to real data is implied. For calibrated additive Gaussian noise σ, one reading has information (∂θR)²/σ² on a smooth parameter θ and Gaussian mean error ≤σ√[2 log(40)/m] at 95% over m iid trials. Unknown gain or drive waveform can mimic the amplitude contrast.

## Current, pressure and absolute normalization

Use common mass unit μ and the earlier chosen curvature improvements. The Einstein normalization gives Gμ²=2π/B=3.39927, M_Pl/μ=.542384. Inserting observed G would fix μ≈2.25×10¹⁹ GeV. No physical unit is predicted by normalized shear. The charge and equilibrium assignments below are explicit additional assumptions on the **same five-mass fields**.

With unit charge magnitudes the vacuum current cut in [the previous convention](../LAW-0223/response/README.md) is Σ Sᵢ bᵢ³ + Σ Dᵢ(6bᵢ−2bᵢ³). At s=12 it is 308.712569 against shear 173.696998. Integrating the free momentum flux per species, g p⁴ dp/[6π² E(exp(E/T)∓1)] with degeneracies 2 and 4 respectively, gives 3.09023 photon pressures at T/μ=1/8 and 127.78246 at 1/2. Turning off charge preserves pressure and shear but gives zero current. A general spectral record can also come from two identical independent sectors coupled to the measured stress by 1/√2 each. Its summed connected two-point function is unchanged while pressure doubles. This last rival drops universal stress normalization. A generic single atom specifies neither current nor multiplicity.

## Can the matter frames choose rank three?

**Conditional selection.** Fix flavor dimension four in the [polar-frame model](../LAW-0225/joint.md). Require nontrivial subspace variation and a nonabelian color group SU(n), hence n=2 or 3. The doubling rival no longer fits. A vectorlike fundamental and its conjugate cancel local anomalies at both ranks and give an even number of SU(2) doublets when n=2. No uniqueness follows from the dimension and anomaly cancellation alone.

Supply instead one chiral family of left-handed fields with charges in units 6Y. Take a color fundamental weak doublet of charge x, two anti-fundamental singlets of charges −x−3 and −x+3, a lepton doublet −3 and singlet +6. The color and mixed gravitational anomalies cancel identically. The weak mixed coefficient is proportional to nx−3 and the Abelian cubic coefficient is −54(nx−3). For fixed x=1 the sole solution is n=3. A variable rational x permits 3/n locally, but n=2 gives three weak doublets, excluded by the [SU(2) global anomaly](https://arxiv.org/abs/1810.00844) with this content. [Z3](response.log) checks the fixed-charge case and a vectorlike rival. The family, weak representations, absence of spectators and dimension four remain assumptions. No binding energies or origin of the chiral spectrum follow.

## A slope measurement that was missing

[The follow-up on #487](https://github.com/prabhatg/no-time-physics/pull/487#issuecomment-7785544482) correctly highlights the subtraction ambiguity. This is an exploratory design. In the atom family, the response one unit **after** the pulse is independent of the slope. Instead measure at T/2 with T=2 and k=.5. The sensitivity to c₁ is Qf=.25−π². The baseline is −102.4078 per unit drive. The extremal propagator stiffness corresponds to c₁=−W/s, shifting this by +(W/s)(π²−.25), about 82.90. The pair of mid-pulse and delayed records tests the subtraction and the memory separately. A known drive and independently calibrated local contact response are essential. There is no measurement here choosing c₁. A pole assigned to a particular inversion is conditional on this extra input.
