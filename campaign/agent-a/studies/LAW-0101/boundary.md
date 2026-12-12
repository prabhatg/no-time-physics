# Quantum boundary conditions and the energy zero

## Start with the action

In the 3+1 dimensional four-form model of [LAW-0100](https://github.com/prabhatg/no-time-physics/blob/4517af1817949b77fe24eb18b41df4435effc06d/campaign/agent-a/studies/LAW-0100/gravity.md) take a spatially closed oriented cell, no charged membranes crossing it, fixed boundary polarization, metric signature $(-+++)$ and $c=\hbar=1$. Let $q=\int_\Sigma A_3/\mu^4$ and $r=\int_\Sigma \widehat A_3/M_*^2$. Their dimensions are mass to powers −4 and −2. After the spatial gauge constraints enforce spatially constant $\Lambda,K$, the zero-mode action is

$$
S=S_m+\int \left[\Lambda(\dot q-v)+K(\dot r+j/2)-U(K)v\right]dt,
\quad v=\int_\Sigma N\sqrt h,\quad j=\int_\Sigma N\sqrt h R.
$$

Here K has units of mass squared and is measured as $M_P^2$. The independent function U tests a gravitational counterterm. We assume no further K-dependent boundary variation. Choices of surface terms matter when gravity is dynamical. We reduce the topological sector only. We do not quantize all metric constraints or construct a measure for arbitrary spacetime topology. Compare [local sequestering](https://arxiv.org/abs/1505.01492), [canonical constraints](https://arxiv.org/abs/1812.11625) and [integrated time variables](https://arxiv.org/abs/2011.07055).

The gauge potentials impose constant momenta, and the other variations give

$$
\Delta q=V=\int v\,dt,\qquad
\Delta r=-J/2+U'(K)V,\qquad J=\int j\,dt.
$$

Fixed flux specifies **changes** of coordinates. A difference of boundary values, an instantaneous coordinate eigenstate and a momentum eigenstate are different data. On noncompact coordinates the canonical representation has $[q,\Lambda]=[r,K]=i$ and vanishing cross commutators on a common test domain. The usual spread bound $\sigma_r\sigma_K\ge 1/2$ concerns a coordinate and momentum in a state. There is no automatic bound of this form on a prescribed increment and K. For instance, with U zero and a prescribed geometry, the translation operator advances r by a c-number regardless of its initial spread. In a gravitational superposition J itself can fluctuate. Also, restricting K to the positive half-line precludes a global self-adjoint generator of arbitrary translations of K. A narrow packet far from zero is a local approximation.

For a uniform matter shift d and U independent of the shift, $\Lambda\mapsto\Lambda-d$ leaves only $-d\Delta q$ in the action change. In the noncompact representation a multiplication by $\exp(-idq)$ translates the momentum of a wavefunction by −d. The transformed boundary state must be in the same allowed domain. Omitting this last condition can create a spurious symmetry.

## Compact quantization gives a counterexample

Let $q=q_0 x$, $x\sim x+2\pi$, with $\psi(x+2\pi)=e^{2\pi i\theta}\psi(x)$. Then $\Lambda=(n+\theta)/q_0$, n integer. It is the **momentum** that lies on a lattice. With angle separation φ the lifted increment is $q_0(\phi-2\pi w)$ for winding w. Choosing a sector or restricting to positive oriented volumes is additional information. The second rotor works the same way for K, with its own scale and characteristic. Only shifts $d q_0$ integral preserve a given first-rotor domain. Otherwise they change θ. No membrane spectrum or charge lattice is inferred. For related four-form flux quantization see [Bousso and Polchinski](https://doi.org/10.1088/1126-6708/2000/06/006).

In dimensionless units take $q_0=1$ and a Gaussian envelope of width parameter t. This is a regulated spectral probe, not the Hamiltonian of the universe. Poisson summation gives

$$
\sum_n e^{-t(n+\theta+d)^2/2+i(n+\theta)\phi}
=\sqrt{2\pi/t}\sum_w
e^{-(\phi-2\pi w)^2/(2t)-id(\phi-2\pi w)+2\pi iw\theta}.
$$

A single winding has a common shift phase. Two equal branches one winding apart, with envelope and apparatus phases equalized, give a plus-port probability $\cos^2[\pi(\theta+d)]$. This requires an operation able to compare windings. In [direct sums](rotor.csv) the two representations and the angle average agree to $4.6\times10^{-16}$. The modulus squared of the unnormalized kernel at t=12, φ=.71, θ=0 changes from 1.00753 to .17509 under a half shift. A full shift restores it. This kernel is not a probability.

[An exploratory comparison](twist.log) averages over 512 uniformly spaced θ values. At t=12 the mixture of squared kernels gives .55030. Coherently averaging first and then squaring gives .50206 because it selects zero winding. Both are shift independent. Changing θ together with d recovers the original modulus as well. These are three different state prescriptions. No observation here selects one.

## Which observer sees a shift?

Label alternatives by i with four-volume $V_i$ and assume the sole change is the unitary $D(d)_{ii}=e^{-idV_i}$. For all density matrices, every permitted outcome E is invariant at all real d exactly when

$$
D^\dagger E D=E\quad\Longleftrightarrow\quad
(V_i-V_j)E_{ij}=0\quad\text{for every accessible pair}.
$$

Differentiate at zero for necessity. Exponentiate for sufficiency. The statement applies to the effective outcome after all operations, including the reference. Each connected component of accessible interference edges must have a single V. If every matrix element can be compared, the only protected support has one total V. If all accessible effects are block diagonal, even a coherent superposition of totals looks like its dephased mixture. See [quantum reference frames and restricted operations](https://arxiv.org/abs/0711.0043).

**Constructive mechanism.** Give the laboratory and its reference complementary allocations n,m. Allow local number operators and exchanges $a^\dagger b+b^\dagger a$. All finite compositions commute with $N=n+m$. A boundary charge constraint can enforce this restriction. Then a shift $dN$ is unobservable inside the laboratory, while $b_0(n-m)/2$ changes a measurable relative phase. Opening a reference capable of supplying a net increment reverses the conclusion. This is a sufficient law of operations. The three-form action alone has not derived this specific allocation dynamics or a superselection rule on spacetime histories. In particular the oscillator occupation in the simulation represents a positive allocation, distinct from the compact rotor momentum.

In [the two-region test](quantum.py) take $N=0,\ldots,32$ with binomial weights at p=.45. Split each total equally in amplitude using a balanced beam splitter. With $J_z=(n-m)/2$, apply phases from $dN+b_0J_z+4\chi J_z^2$ with $\chi=.037$, and a record factor $\exp[-\eta(n-n')^2]$ on the density matrix. A final rotation by π/2 around x reads out $2J_z/N$ with zero assigned to the empty sector. The predicted mean for $N>0$ is

$$
e^{-\eta}\sin b_0\,(\cos 4\chi)^{N-1}.
$$

The step between adjacent levels is $b_0+4\chi(2J_z+1)$. The binomial sum over the other N−1 quanta gives the power. The matrix calculation agrees within $1.5\times10^{-15}$. At $b_0=.35$ the weighted mean is .29608 without a record and .10892 at η=1. It does not move with d. The entire measured distribution at 561 dimensions agrees with the mixture within $7\times10^{-18}$ in the direct no-record test. [Results](internal.csv) · [checks](quantum.log).

The initial pure state has quantum Fisher information $4\,\mathrm{Var}(N)=31.68$ for d with unrestricted access. The restricted readout has zero. A supplied shift operator between neighboring total sectors, after undoing known internal operations, gives real coherence .98432 at d=0 and .75285 at d=.7. A drive of amplitude .08 across totals changes the mean count divided by 32 from .45020 to .46238, while the mixture stays .45020. A reference included inside the original total cannot implement that same operation on the whole system. This is the physical access assumption behind the counterexample.

### The limit of the argument

In a Lorentzian fixed-weight superposition a density shift can be a phase. In a positive Euclidean sum the same term instead multiplies weights by $e^{-dV_i}$. Even if all measurements are diagonal, the distribution of V can change. In general write the observed expectation as $\sum_V p_d(V)\langle E\rangle_V$. Commutation protects the second factor only. The first must be fixed or inaccessible to the measurement. The [fluctuating gauge test](transfers.md) makes the distinction operational.

## Gravity-dependent corrections

For a function U of K alone the following local canonical redefinition removes it from the bulk:

$$
\Lambda'=\Lambda+U(K),\qquad r'=r-U'(K)q,\qquad
\Lambda\,dq+K\,dr
=\Lambda'\,dq+K\,dr'+d[(K U'-U)q].
$$

The boundary term is essential. If the measured endpoints are those of r, then $J=-2\Delta r+2U'V$. A rule imposing the old numerical difference on the new coordinate has changed the boundary problem. The map need not preserve a compact identification lattice either. In a K representation a phase $e^{-iU(K)V}$ shifts the conjugate coordinate by $U'V$. Keeping K fixed and removing the second constraint avoids the derivative condition, at the price of losing its selection of mean curvature. A fixed volume by itself also does not predict a unique integration constant without endpoint or state data.

| Term in the effective action | What survives the proposed protection |
|---|---|
| Constant density independent of fields and K | Common phase per fixed V on the noncompact domain |
| Vacuum threshold U(K) | Common at fixed V and K, but changes the r boundary condition through its slope |
| Constant coefficient times Ricci scalar | Common at fixed J, otherwise changes the gravitational coefficient or the curvature weighting |
| Curvature squared, spin connection or gauge kinetic terms | V and J do not fix their integrals. Independent response remains |
| Higgs, mass or profile dependence | Changes equations of motion or production thresholds, even at fixed V |
| Nonlocal discontinuities, holonomy and thermal populations | Neither removed by a constant nor canceled by free spectral matching |

For an illustrative threshold $U=m^6/K$, use the LAW-0100 reference cell $V=.25/H_{\rm ref}^4$, $K=M_P^2$. The relative K separation producing a one-radian phase at fixed V is approximately $K/(m^6V)$. At 125.2 GeV this is $2.63\times10^{-143}$. A spread of $2.2\times10^{-5}$ is merely an illustrative laboratory precision scale near the [CODATA G uncertainty](https://physics.nist.gov/cuu/Constants/). It is **not** an inferred quantum uncertainty. Nothing here bounds the state's actual width. [Scaled Gaussian quadrature](relational.log) evaluates the full reciprocal near the onset of dephasing, giving .6065306594 visibility at unit rms linear phase. It does not numerically integrate the enormously oscillatory laboratory-scale example.

As a second stress test assign every listed heavy mass logarithmic slope one with respect to K, keeping the subtraction scale fixed. Differentiate the one-loop sum of $n_i m_i^4[\log(m_i^2/\mu^2)-c_i]/(64\pi^2)$ with signs, $c_i=5/6$ for massive vectors and 3/2 otherwise. The partial list h, W, Z, top, portal scalars and net heavy threshold has multiplicities 1,6,3,−12,80,−12. At $\mu=m_h$ the derivative is $-2.398\times10^{11}$ GeV⁴, verified by differences. Zero slopes give zero. No such K scaling or counterterm value is established.

An exploratory finite test assigns eight volume units among three K labels. Number of distinct pairs indistinguishable by total volume alone, also first moment, and also second moment is 990, 50 and 0 respectively. At labels 1,2,3 the two allocations (1,0,7) and (0,2,6) give the same total and first moment but second moments 64 and 62. [Outputs](moments.log). In general, cancellation against every function of a finite label requires equal volume in each label bin, as seen by choosing indicator functions. The labels here represent distinct copies or alternatives. K is constant within each connected source-free history.
