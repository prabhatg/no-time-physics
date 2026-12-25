# From internal rotations to a candidate clock and ruler

## 1. A generating rule

Start with orthogonal event records and allowed reversible couplings. No site coordinates are assigned. Choose a finite, time-independent Hermitian energy operator $H$, including any autonomous controller. Let $a,b$ be distinct orthonormal ports. Define the first nonvanishing order and the source energy span by

$$
D(a,b)=\min\{r\ge1:\langle b|H^r|a\rangle\ne0\},\qquad
W=E_{\max}(a)-E_{\min}(a).
$$

Use infinity for disconnected amplitudes. The span counts only energy eigenspaces with nonzero source projection. An energy offset cancels from both tests. The source must be specified before optimizing. All motion with a static generator preserves the distribution of total energy. Bandwidth, energy above the ground, expectation, variance, applied work and heat are different resources.

**Strong hypothesis.** Elementary routes that make a perfect persistent record at their receiver use the least possible dimensionless action $WT/\hbar$ in their class. The same internal rotation supplies both the route count and the phase reference with which to read it. A stronger version requires a fresh autonomous phase comparison of bandwidth no larger than the route's own, even when the apparatus can use an external reference. That last step changes a probability and can fail. Separate first peak transfer from permanent storage. A unitary peak does not latch a record. The detector, its switch and the cost of preserving a mark must be added for a permanent reading.

## 2. What exact transport requires

The [independent derivation](math-audit.md) proves, for complex or real static couplings and transfer probability exactly one,

$$
\boxed{WT/\hbar\ \ge\ \pi D.}
$$

Here is the core argument. Perfect transfer turns the first $D$ vanished amplitudes into moment equations $\int p(x)e^{ix}\,d\mu(x)=0$ for every polynomial of degree less than $D$, with $x=(E-E_{\min})T/\hbar$ and $\mu$ the source spectral law. If the width in $x$ is at most $\pi D$, take $p=\prod_{j=1}^{D-1}(j\pi-x)$. The imaginary integrand is nonnegative and vanishes only on the integer $\pi$ grid. A shorter width would remove the last grid point. Then the real part with the same polynomial would have only the strictly positive lowest-energy term. At equality, finite differences and Vandermonde uniqueness give

$$
E_j-E_0=j\hbar\omega,\qquad \mu_j=2^{-D}{D\choose j},
\qquad \omega=\pi/T,\quad W=D\hbar\omega .
$$

In the cyclic subspace this is **one rotation of a spin $D/2$**. No choice of physical spin or spatial dimension is implied. Orthogonalizing powers of $H$ on the source yields a path indexed by $r=0,\ldots,D$ with adjacent matrix elements $\hbar\omega\sqrt{(r+1)(D-r)}/2$. Its probability law at phase $\theta$ is

$$
P(r|\theta)={D\choose r}p^r(1-p)^{D-r},\qquad p=\sin^2(\theta/2).
$$

An observer can use the mean record $\bar r$ on identically prepared trials to define $\theta=2\arcsin\sqrt{\bar r/D}$ on the outgoing half-cycle. It cannot identify the cycle number or direction without another record. The Fisher information in one ideal sample is $D$ in the interior of the interval. A finite ensemble is needed for a reliable reading. An independent clock tuned to twice the first gap obeys $p_2=4p_1(1-p_1)$ under a common phase parameter. This is a conditional comparison, and the frequency ratio is a calibration.

The usual orthogonalization bounds do not force these weights. At equality $\Delta E=W/(2\sqrt D)$ and $\langle H\rangle-E_{\min}=W/2$. Mandelstam–Tamm gives $\pi\hbar\sqrt D/W$ and Margolus–Levitin gives $\pi\hbar/W$ using the active ground. The additional factor comes from requiring $D$ vanished moments. It is a stronger restriction inside ordinary quantum theory. It does not cost $W$ in dissipated energy.

**Exactness matters.** For a fixed allowed success probability strictly between zero and one, and unbounded precision in engineering the couplings, the asymptotic optimal action per order tends instead to **2**. The [proof](math-audit.md) subtracts a degree-$D-1$ approximation to an exponential and constructs matching high-probability paths by Fourier weights. For $D=4$ and $WT/\hbar=0.9\pi D$ the optimum is numerically bracketed near .94260, against .90565 for the spin path. At $D=4096$ an explicit spectral witness already gives .986317 at action no more than $2.5D$. Taking the perfect limit before the large-distance limit gives a different answer. The imperfect-transfer result concerns a sequence of optimized systems, not a signal front in one fixed material.

## 3. Can the order be a distance?

In general **no**. A change of basis on the interior of a four-link path preserves the entire endpoint experiment while making two one-hop paths through an intermediate station. Destructive interference keeps $D(a,b)=4$ despite $D(a,x)=D(x,b)=1$. See [the explicit Fourier rival](math-audit.md).

A constructive repair requires independently controllable records. Interleave $r$ weak applications of $H$ with independent diagonal sign masks on those records. In the mean squared coefficient of the ordered product all paths with different intermediate histories cancel pairwise. The result is

$$
\mathbb E\left|\langle b|H Z_{r-1} H\ldots Z_1 H|a\rangle\right|^2
= (B^r)_{ba},\qquad B_{ij}=|H_{ij}|^2 .
$$

The first nonzero order of this statistic is graph distance $d_G$ for rank-one ports. Symmetry comes from Hermiticity, concatenation proves the triangle inequality, and $d_G\le D$. The coefficient can be isolated by derivatives of weak pulses or differences with each interaction switched off. This intervention uses control timing, phases, and access to the interior sites. It changes the experiment. Continuous free propagation is not a succession of projective measurements. In the Fourier rival the two-step coefficient changes from zero to $1/3$ in the units of [machine.py](machine.py). A single midpoint phase reversal also gives different final probabilities.

If all routes have the same span $W_*$, their fastest exact times satisfy $T\ge t_* d_G$, with $t_*=\pi\hbar/W_*$. An equality route is a candidate clock-based ruler. There are three obstructions.

* **Simultaneity.** An autonomous device cannot send a single input perfectly to two orthogonal neighbors at the same $t_*$. Their probabilities sum to at most one. A single common bandwidth with equality on every edge fails on a branching graph. Selecting a direction adds a routing record.
* **Composition.** Even on the ideal path, perfect transfer over $D$ steps does not imply deterministic transfer through each intermediate site at evenly spaced times. At the first neighbor the maximum is $(1-1/D)^{D-1}$ for $D>1$. For $D=5$ this is .4096. At $T/5$ it is .31958. The final focus is a coherent many-path effect.
* **Scale.** Replacing $H$ by $qH$ and $T$ by $T/q$ preserves all these records for $q>0$. A change of physical spacing at fixed calibrated couplings is invisible. A common energy unit and a velocity calibration would still be needed to report seconds and metres.

Physical reachability and distance in internal state space need not coincide. No preferred angle, dimension or universal velocity follows. The dimension three in LAW-0483 kept its own mixing and speed premises.

## 4. A closed model that executes the collision

The [control proof](physical-audit.md) treats a uniform repulsive contact on three real addresses with common rotation controls. Its action $A=\int g\,dt$ must reach $5\pi/3$ for a relative singlet sign reversal. On the quintet the relative generator is a rank-three positive projector times $g$. Five lifted eigenphases each reach at least $\pi$ and their sum is $3A$. The integrated physical turn $L=\int|\omega_{\rm frame}|dt$ must also reach $\pi/\sqrt2$ if the one-body frame is restored. These are bounds on coherent controls within the model. They do not bound arbitrary Hamiltonians implementing the gate.

A finite protocol attains the contact minimum. Use five pulses of area $\pi/3$ and cyclically rotate the basis. The simple turn is $4\pi/5$ about the axis specified by the cubic in the proof. Relabeling the axes by signed permutations reduces total physical rotation to 4.821032 radians while restoring orientation. This is an achieved upper bound on required turning. At calibrated rates $g_{\max}=|\omega_{\max}|=2\pi\times1$ kHz with disjoint operations and negligible switch time, duration lies between 1.18689 ms and an attainable 1.60062 ms. The clock came from the supplied rates.

Now remove the externally timed command list during evolution. Put successive pair operations $G_r$ on consecutive transitions of a cursor:

$$
H_{\rm run}=\frac{\hbar\omega}{2}\sum_{r=0}^{D-1}
\sqrt{(r+1)(D-r)}
\,|r+1\rangle\langle r|\otimes G_{r+1}+\mathrm{h.c.}
$$

Conjugation by the block diagonal of prefixes $I,G_1,G_2G_1,\ldots$ maps the bare spin path into this Hamiltonian. It is self-adjoint, conserves energy, and carries any pair state to the desired output with the same arrival probability $\sin^{2D}(\theta/2)$. The same rotation generates the cursor distribution, the relative phase and the effective spatial interaction. The input energy expectation in the centered model is zero and its variance is $D(\hbar\omega)^2/4$, checked throughout the run. The program counter ends at the far port. Reuse needs a reset or a return stroke, and detecting completion needs an instrument.

The same gate fits ten edges (separate contact and turn), five (compound steps), or one (directly encoded). At fixed $\omega$ all three have the same duration and different bandwidths. At fixed bandwidth the durations scale with edge count. This is an explicit autonomy and resource comparison. It uses correlated hopping operators that already contain the logical gates, so it does not independently realize them for free with scalar contacts. Quantizing a controller changes the available interaction class. The classical-frame action bounds and cursor costs must not be added or interchanged without a microscopic compilation.

## 5. Time as a conditional phase and a falsifiable extra law

For a saturated history let $|j\rangle$ denote its source-supported energy states with amplitudes $c_j$. Prepare the joint state

$$
|\Psi\rangle=\sum_{j=0}^D c_j |j\rangle_{\rm system}|j\rangle_{\rm ref},
\qquad E^{\rm ref}_j=E_*-E_j.
$$

It has fixed total energy. Projecting the reference on a covariant phase vector with components $e^{ij\theta}$ gives system amplitudes $c_j e^{-ij\theta}$, up to a common phase. One can calculate every conditional cursor distribution without an external time variable. This uses reference energy gaps, an entangled preparation and a phase measurement. The phase marginal is uniform. There is no first event selected by this state and no explanation of why one reading follows another.

**Risky extension tested here.** Impose a further rule that a physical transition must be timed by a fresh, independent phase sample with no more spectral range than the transition's own ladder. This asserts an irreducible error even with a macroscopic controller. It is a stronger physical premise than relational conditioning, which can be exact. With harmonics $0$ through $M$ and no postselection the phase error density is a mixture of

$$
p(\delta)=\frac1{2\pi}\left|\sum_{j=0}^M c_j e^{ij\delta}\right|^2,\qquad\sum |c_j|^2=1.
$$

A positive covariant measurement seed gives a positive coefficient matrix of trace one after multiplication by the state, hence such a mixture. This requires one common harmonic spacing and a full phase interval. Width alone without this representation or a uniform covariant task need not imply it. Impose $M\le D$. Convolution at the intended mirror phase gives a target population bounded by

$$
\lambda_{\max}(K),\qquad
K_{jk}=4^{-D}{2D\choose D+j-k},\quad 0\le j,k\le M
$$

with out-of-range coefficients zero. This follows by expanding $\cos^{2D}(\delta/2)$ and maximizing a Rayleigh quotient. A pure extremal reference attains it. For one hop, the contrast obeys $C\le\cos(\pi/(M+2))$, from the largest eigenvalue of the tridiagonal adjacency with off-diagonals $1/2$. At $M=1$ the largest contrast is .5 and peak transfer .75.

[Measured data](data.md) reject the compulsory error. The closed conditional history, phase sharing, an independent larger reference and ordinary externally timed quantum evolution all remain possible. Their predictions coincide on ideal conditional records. No likelihood preference for fundamental or emergent time follows.
