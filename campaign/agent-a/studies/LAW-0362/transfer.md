# A null test for charge and stress in the same final state

[Prospective protocol](protocol.md) · [Evaluation](meter.py) · [Expectations](meter.log) · [All 24 trials](counts.dat) · [Independent amplitudes](cut.md) · [Additional quadratures](residual.log)

## One action, two derivatives and a subtraction

Consider a generating functional in a background metric and gauge potential. Its first source derivatives insert the current and the Hilbert stress. Its second derivatives contain two insertions and local variations of the vertices. Use the positive-frequency part for pair creation, with a vacuum initial state and the normalization in [cut.md](cut.md). For each resolved final bin the two insertions form a positive Gram matrix after summing over spins. Source interference can measure the off-diagonal entry even where the inclusive angular integral vanishes. This statement uses quantum superposition and Born probabilities as inputs.

The test seeks a constraint on this matrix beyond positivity. In flat 3+1, +−−−, use the standard minimally coupled complex Klein–Gordon and symmetrized Dirac actions with derivative $\nabla_\mu+iqA_\mu$, allowing a scalar curvature improvement. The source convention absorbs the factor 1/2 of metric variation. Take the total timelike four-momentum along z, with positive-charge particle transverse momentum $(k_x,k_y)$. Use upper spatial components, $J=(J_x+iJ_y)/\sqrt2$ and $T=[(T_{xx}-T_{yy})/2+iT_{xy}]/\sqrt2$. The two derivative vertices in the [independent derivation](cut.md) give, for each spin,
$$
 T=wJ,\qquad w=(k_x+i k_y)/(2q)=u e^{i\phi}.
$$
Indeed the transverse shear of either vertex is the symmetric product of the transverse current and the relative momentum divided by $4q$ when both terms are written out. The trace and the improvement proportional to $Q_\mu Q_\nu-\eta_{\mu\nu}Q^2$ drop out. This is an on-shell free-pair identity. A gauge Ward identity alone does not equate a vector and a tensor.

The same improvement changes the **real** Einstein coefficient in the [gravity calculation](sign.md). A local pure metric term proportional to $\int\sqrt{|g|}R$ can change the slope of the response at fixed cut. Even if an experiment measured the entire cut exactly, the slope would remain free without a subtraction condition. A stronger adversary adds $R_{\mu\nu}$ contracted with the symmetric matter kinetic tensor, with further derivatives on curvature. For transverse traceless strain the linearized Ricci tensor is proportional to s times the strain. Two such coefficients can realize $H(s)=1+s(s-25)/10000$ multiplying T to linear order, keeping all flat matter data and the calibration at s=25 fixed. This is a source expansion over the test range, with no high-energy completeness claim. An extra neutral scalar has no J and adds shear probability .0000161673 at energy 5 if its pair is collected. A charged-only trigger misses it.

## Measurement design

Supply matched spectral exposure, phase reference, known sign and magnitude of charge, transverse momentum calibration, and a coherent relative source strength $g=0.1$ in reciprocal mass units. Timelike metric modulation requires a supported source with measured stress. A free on-shell gravitational plane wave cannot drive this vacuum pair channel. The two preparations must have indistinguishable recoil states and the same final modes. Distinguishability suppresses interference. The energy, angular momentum, phase and torque budgets of the source are external. There is no dynamical solution for this source here.

Let the integration measure include exposure and acceptance. Write $M=\int u^2|J|^2$. Record all starts. A silent start has weight zero, and the probability of silence is one minus the integrated success probability in each setting. The pure shear arm gives $P_T=g^2 M$. With equiprobable sign $b=\pm1$, amplitude $J+bgT$, and score $b u\cos\phi$, the signed mean is $2g\int u^2\cos^2\phi\,|J|^2$. It equals $gM$ under axial or fourfold symmetry. Losing charge orientation cancels the harmonic. Twofold acceptance .8+.16 cos(2φ) makes it 10% too large relative to $g M$. Using the actual weighted second moment repairs it.

In [meter.py](meter.py) a gamma trace and a separate symmetric tensor contraction give the two positive rates and their interference. The prescribed unit-charge scalar and Dirac masses are 1 and 1.7. The integrated current weight is .002 times the sum in units $s/(24\pi)$. The 8 by 32 quadrature was doubled in both dimensions. All nominal differences obey the protocol. Independent spinors confirm the factors and give an alternative binary angular classifier. Four massless complex scalars and one Dirac particle can agree on the total current spectrum and disagree by 25% in shear.

|Energy|Current probability|M|Shear probability|Signed mean|Alternative H|Expected signed difference in counting SE|
|---:|---:|---:|---:|---:|---:|---:|
|2.5|.000432|.0000486|.000000486|.00000486|.98828|−.115|
|3.5|.003900|.000536|.00000536|.0000536|.98438|−.509|
|5|.008762|.005484|.00005484|.0005484|1|0|
|10|.009839|.035904|.00035904|.0035904|1.75|181.69|

These are synthetic design sensitivities for $10^8$ starts per arm with independent calibration statistics and known apparatus. No significance is assigned to an observation. The largest absolute standardized error in the seed-36204 trials was 2.281. A five-SE rule is only a screen, especially at 0.486 expected events. For an actual sparse experiment use the discrete likelihood. The [additional budget](residual.py) allows ±1% independent coherent and current exposure factors, ±1% relative source amplitude, ±1% shared momentum scale, visibility .98–1, charge misassignment up to 1% and phase error ≤.03 rad. Under symmetric acceptance the harmonic ratio divides by one momentum factor and includes visibility, orientation factor and cosine. Deterministic ranges [.9223,1.0409] and [1.6140,1.8215] remain disjoint. Energy migration, unknown frequency response, unmatched backgrounds and indistinguishability beyond these allowances can invalidate this comparison.

At zero chemical potential a free equilibrium bath multiplies the greater pair cut by $(1\pm n)^2$, the reverse by $n^2$ and net absorption by $1\pm2n$ for bosons or fermions. The reverse ratio is $e^{-E/T_{\rm bath}}$. The common weighting preserves transfer at bath temperature .8 in the tested rest frame. This does not extend automatically to collisions, stimulated sources out of equilibrium or spacelike transport. Binary trigger entropies are in [meter.log](meter.log).

## Exploratory measurement without angular symmetry

Choose $\delta=0,\pi/2$ equally and use $J+bg e^{i\delta}T$. Score $b\bar w e^{-i\delta}$ on success. Summing over b cancels the diagonal rates. The average over δ cancels the conjugate interference term. Thus the complex mean Z and the real residual obey
$$
 Z=g\int\bar w J^*T,\qquad
 \mathcal R=\frac{P_T+g^2 M-2g\Re Z}{g^2 M}
 =\frac{\int|T-wJ|^2}{M}\ge0.
$$
For $M>0$ this tests the *whole vector* of unresolved amplitudes on accepted support. Zero requires equality almost everywhere with the calibrated phase. A common channel selection and a stationary preparation are essential. Additional events with no defined charge orientation require a separate inclusive arm. A finite-sample estimate may fluctuate below zero.

[Tests](residual.py) with nonuniform acceptance give 0 for the free pair, .5625 for H=1.75 and 2 for H=i at identical pure rates to H=1. Complete dephasing of the minimal source gives the same zero interference as the real projection for H=i. Measuring both components distinguishes those examples. Even the real residual .04 can arise from either a 2% visibility deficit or an orthogonal amplitude of relative size .2. The pure rates separate the latter two if calibrated. The design SE near the null is .01133 at $10^8$ starts in this toy apparatus, already larger than the pion floor below. No pion event rate follows from this example.

An extra reference channel with known $H=1$ permits cancellation of common complex visibility. For constant H within each bin the ratio of $Z/M$ to the reference $Z_0/M_0$ gives H for nonzero shared visibility. A simulated phase of −.10 rad survives .63 visibility and .70 rad common offset, but .10 rad of differential drift erases it. Test that assumption by switching reference and sample and monitoring both phases. A coherent conventional continuum theory reproduces these tests. A random mixture with no sign correlation fails at nonzero harmonic. Neither quantization of the metric nor a unique microscopic carrier follows.

## A finite-band strong-interaction challenge

For the charged pion [crossing](pion.md) gives $T=wJ H$ with $H=A_\pi/F_\pi$. The trace-related D **form factor** drops out. The isoscalar D **partial wave** fixes the phase of the tensor amplitude. Elastic unitarity and time reversal in isospin-symmetric QCD fix the vector phase by the isovector P wave. Write $H=r e^{i\Delta}$ with r any real number including either sign and $\Delta=\delta_2^0-\delta_1^1$. Then
$$
 |H-1|^2=(r-\cos\Delta)^2+\sin^2\Delta.
$$
The lower bound survives unknown magnitudes, zeros of A and integration with any nonnegative common acceptance in the specified band. At zeros of F the unnormalized inequality holds by continuity. Sign-changing subtractions, differential phase offsets and leakage from other energies need separate control.

[Arb evaluator](phase.py) · [Enclosures](phase.log). Use GeV, $m_\pi=.13957$, $m_\omega=.78266$. Evaluate [Peláez, Rabán and Ruiz de Elvira, Eqs. 11–15 and 21, Tables I and II](https://arxiv.org/pdf/2412.15327) and [García-Martín et al., A7 and A9, Tables VII and VIII](https://arxiv.org/pdf/1102.2183), including the real πω correction for the three newer fits. The code also compares the loop with its independent Feynman parameter integral at three energies. Divide .485–.515 into 600 closed intervals. Propagate each fit's listed coefficient errors independently at multipliers 0, 1 and 2, fixing the conventional masses and mapping scales as specified in code. This is an input sensitivity box. Fit correlations, model, isospin and electromagnetic uncertainty are outside it.

|Fit|P minus D in degrees at .500 central|Central point floor|Band lower bound with twice quoted errors|
|---|---:|---:|---:|
|Global I|5.6504|.009694|.005911|
|Global II|5.4517|.009026|.005400|
|Global III|5.5303|.009288|.005531|
|Earlier CFD|5.4726|.009096|.006038|

Hence **$\mathcal R\ge .0054$** conditional on this union of boxes, elastic phases and calibrated coherence. The fits share information. This is neither independent replication nor a measured stress response. A smaller upper limit in a controlled experiment would challenge the joint assumptions. A phase error comparable to 4.21 degrees could erase the weakest gap. One degree adverse phase error leaves a floor of roughly .0031. A phase-resolved experiment is preferable to trying to see a small difference of rates. A lattice comparison must recover infinite-volume partial waves with operator normalization and common phase conventions. Existing two-photon and electromagnetic signals cannot simply be labelled a pure metric perturbation.
