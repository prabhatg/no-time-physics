# From a conversion to a mechanical step

[Overview](README.md) · [Empirical tests](data.md) · [Counterexamples and finite apparatus](challenge.md) · [Numerical inversion](spectral.py) · [Output](spectral.log)

## What two interactions generate

Start with two sets of distinguishable local input and output ports A and B, no coordinates. Let two perfectly converting interactions exchange pairs along bijections f and g from A to B. A degenerate pair admits a number- and energy-preserving swap up to phases. The word f then g acts on A by

$$P=g^{-1}f.$$

On B it gives $g f^{-1}$, the inverse motion under identification by g. Independent relabelings u,v send the maps to $vfu^{-1},vgu^{-1}$ and P to $uPu^{-1}$. Splitting one conversion through extra ports with the same composite leaves P unchanged. A tagged port i and its orbit $P^j i$ now have relative addresses. An infinite free orbit has a signed integer index. A finite orbit gives only j modulo its period. Recovering turns needs a seam detector or a history. A coprime power can generate the same ring. Counting inserted intermediate encounters would give an arbitrary new distance. Only the passage of a named cut or the endpoint of the specified word survives that refinement. Unmatched ports can reflect, as the [open implementation](challenge.md) shows. Equal populations on the two rails cancel directed current. Starting on A is physical preparation.

A shared output feeding an input supplies local precedence. Independent disjoint swaps commute. Direction, incoming excitations and repeated application of the word remain inputs. A clocked stream of ancillas counts as a clock. A stationary filled band with a frozen scalar potential has zero mean group current by periodicity. A persistent current in a differently prepared ring would require an initial current or flux and supplies no pump cycle. A finite autonomous controller can move the problem into a prepared moving packet. A full account then needs the packet, its energy, its consumption or return, and its records. There is no derivation here of a first event, duration or common rate.

## Mechanical meaning and a failed hypothesis

Let x be the carrier position, X its support, m and M their masses. Work relative to the center of mass with $r=x-X$, $p=(M p_x-m p_X)/(m+M)$ and $\mu=mM/(m+M)$. At fixed center a relative step a gives $\delta x=Ma/(m+M)$ and $\delta X=-ma/(m+M)$. The support matters even when final momenta return to their starting values. The [finite-time implementation](challenge.md) displays the transient work and opposite impulses. For ordinary kinetic velocity the integrated excess relative momentum must be $\mu a$. A common uniform gravitational acceleration gives no relative force for equal gravitational to inertial mass ratios. A differential force or gradient is needed.

A mechanical impulse $K(q)=\exp(iqr/\hbar)$ gives momenta $(+q,-q)$ relative to their previous values. The relative translation $T(a)=\exp(-iap/\hbar)$ satisfies

$$K(q)T(a)K(-q)T(-a)=\exp(iqa/\hbar).$$

For a sharp step, the first positive full turn is $q_*=h/a$. Comparing two phase slopes at common q gives a length ratio without a marked scale. Inferring metres needs independently calibrated momentum and action. For an ensemble of classical displacements D the characteristic function is $\langle \exp(iqD/\hbar)\rangle$. Its phase slope at zero gives the mean divided by ℏ. Finite phase need not equal q times the mean divided by ℏ. A coherent interferometer additionally needs matched final states and explicit readout operators.

[H](gate.md) identified the one-turn **free** recoil energy $q_*^2/(2\mu)$ with the minimum band excitation gap Δ. With $E_R=h^2/(8ma^2)$ this requires $\Delta/E_R=4m/\mu$. No free parameter. The [exact dimer pump](challenge.md) preserves transport while changing its gap by any positive factor. The [optical comparison](data.md) also fails. This extra law is discarded. A free isolated pair with no imposed array would need a separate mechanism for a gap.

## A conditional reconstruction from transitions

The alternative uses the entire excitation response. Assume a scalar continuum Hamiltonian in one dimension with ordinary kinetic energy, a smooth periodic potential of pitch a, uniform population of one isolated lowest band, no interactions or loss, and an adiabatic external pump. At quasimomentum P, now a dimensional momentum variable, write

$$
H(P,\theta,\phi)=\frac{(p+P)^2}{2m}+V(x-\alpha\theta,\phi),\qquad \alpha=a/(2\pi).
$$

The drive φ changes the shape or relative phase. A separate control θ rigidly slides the entire potential. Both phases are measured in radians. Set $H_b=\partial_b H$ and $D_j=E_j-E_0>0$. Define per particle, with a normalized uniform zone average,

$$
I_{bc}(\phi)=2\hbar^2\left\langle
\sum_{j>0}\frac{\mathrm{Re}[(H_b)_{0j}(H_c)_{j0}]}{D_j^3}
\right\rangle_P .
$$

This positive semidefinite matrix has units of mass times length squared. Weak modulation along θ, φ and the sum of both gives the real cross term by subtraction of the two individual intensities and division by two. One needs transition strengths corrected for drive amplitude, occupation, observation time, detection and line shape. Energies alone cannot do this. The imaginary part of a general cross response is absent from these three probes.

**Rigid response.** Translation covariance gives $H_\theta=-i\alpha[p,H]/\hbar$, so $(H_\theta)_{0j}=-i\alpha D_j p_{0j}/\hbar$. Nondegenerate perturbation theory gives

$$
\partial_P^2 E_0=\frac1m-\frac{2}{m^2}\sum_{j>0}\frac{|p_{0j}|^2}{D_j}.
$$

Its zone average vanishes because the derivative is periodic. Substitution gives $I_{\theta\theta}=m\alpha^2$ at every phase. A narrow packet would retain the curvature term. For a free two-body reduction, replace m consistently by μ in the kinetic energy and the result.

**Signed motion.** In a parallel-transport gauge the first adiabatic correction to the instantaneous state is $-i\hbar\dot\phi\sum_{j>0}|j\rangle(H_\phi)_{j0}/D_j^2$. Insert it in the expectation of $(p+P)/m$. The group contribution integrates to zero. The remainder gives $I_{\theta\phi}=m\alpha\,d\bar x/d\phi$ for the continuously unwrapped mean motion per occupied particle. Thus

$$
\boxed{a=2\pi\sqrt{I_{\theta\theta}/m}},\quad
\boxed{C=\frac{\Delta\bar x}{a}=\frac{1}{2\pi}\oint\frac{I_{\theta\phi}}{I_{\theta\theta}}\,d\phi},\quad
q_*=\hbar\sqrt{m/I_{\theta\theta}} .
$$

The last equality refers to a sharp pitch translation. H would require $2\Delta I_{\theta\theta}/\hbar^2=1$ in the same mass convention. Cauchy–Schwarz bounds the total absolute motion by $\int\sqrt{I_{\phi\phi}/m}\,|d\phi|$. The missing cross contribution is bounded by the geometric mean of the two missing diagonal strengths. Missing low gaps are dangerous. For several genuine rigid translations per radian $r_b$, the same integrated Hessian argument yields $I_{bc}=m\,r_b\cdot r_c$ in a filled band. Its rank measures the span of the probes conditional on the kinetic law. It cannot determine the dimension of the universe.

## Finding the rigid control without fitting the transported count

Exploratory extension after the [response protocol](spectral-gate.md). Suppose a fixed unknown linear mixture of two probe channels gives measured matrices G at each φ. A genuine rigid direction v satisfies $v^TG(\phi)v=A$ independent of φ. Subtract a reference matrix. Each difference must annihilate the same three-component vector $(v_1^2,2v_1v_2,v_2^2)$ under the pairing with $(\delta G_{11},\delta G_{12},\delta G_{22})$. **Rank two** of those difference rows fixes the direction up to scale and sign if the null vector has the rank-one form above. Rank three rules out any exact rigid direction. Rank less than two loses this uniqueness argument. The scale still needs a primitive phase period and orientation. This test never requires C to equal one.

In the worked example the first probe is really $\partial_\theta+\epsilon\partial_\phi$ and the second is pure $\partial_\phi$. Fit $G_{11}=A+2\epsilon G_{12}-\epsilon^2 G_{22}$ linearly on alternate phases, treating both coefficients as free. Test their quadratic relation and the constant response on the other phases. Then use $G_{12}-\epsilon G_{22}$ for the cross channel. The Lean lemmas uniqueAxis and tagCancel prove the two independent linear constraints and the exact cancellation. They do not prove numerical conditioning. In data, scale each row by experimental uncertainties and test the smallest singular value and stability under exclusion of individual phases. Validate the recovered direction independently with a kick.

## What the simulation actually checks

Use the two harmonics of the [rubidium experiment](data.md), $V=4s E_R\cos^2(2\pi x/a)+L E_R\sin^2(\pi x/a-\phi/2)$ at θ=0. Translate the long and short harmonics by phases θ and 2θ. In long recoil units drop the constant. The Fourier diagonal is $(2n+u)^2$, $-1\le u<1$, with lower off-diagonals $-L e^{-i\phi}/4$ and s. In units $I_0=m\alpha^2=\hbar^2/(8E_R)$ the spectral prefactor is 16. This simulation already knows a through the recoil scale. It validates algebra, resolution and inversion under assumptions. It supplies no independent ruler measurement.

The [code](spectral.py) uses 15, 21 and 29 modes, 8, 16 and 24 momenta, 32, 128 and 512 phases. To concentrate near narrow gaps set $\phi=\arg(\cos t+i z\sin t)$ with uniform t, $z=\min(1,\sqrt{2D_{\rm edge}/L})$ in recoil units and the corresponding Jacobian. Independently sum signed link phases around plaquettes of the ground-state overlap grid, closing the momentum seam with $c'_n=c_{n+1}$. Both computations use the same Hamiltonian. Reversal and retracing in the log are algebraic sign and cancellation checks.

| s, L | First excited band fraction of rigid response | First three fraction | Mean shape response / I₀ | Apparent cells with .001 admixture |
|---|---:|---:|---:|---:|
|0, 25|.99622|.99976|1.000|.9990|
|4, 25|.77956|.99177|2.696|1.0007|
|8, 25|.34637|.98935|28.848|1.0268|
|12, 25|.01539|.98858|285.400|1.2825|
|15, 25|.00314|.99008|1299.649|2.2921|
|10, 20|.02430|.98690|128.988|1.1266|

The last column uses the ratio of integrated responses $(1+\epsilon K)/(1+2\epsilon+\epsilon^2 K)$ where K is column four. This estimator equals the mean of the pointwise ratios for an ideal constant denominator. Leakage breaks that equivalence. At s=15 the pitch error is only +.165% while the count more than doubles. For this case the first-order tolerance on uncorrected leakage for a 1% count is about $7.7\times10^{-6}$. Fitting the direction recovers .001 and C=1 to $10^{-8}$ in all five noiseless two-harmonic cases. A sliding single harmonic makes both controls identical and defeats the fit. Interleaved phases are a numerical consistency check within one model.

At s=15 a coarse grid gave 1.556 for the normalized integrated cross response. A preliminary 512-phase map with z proportional to the gap gave 1.00053. With the square root mapping the fine grid gives unit rigid and cross averages and the overlap count +1 within $10^{-8}$ in all six cases. A further 31-mode, 32-momentum, 768-phase check confirms the deep matrix within $10^{-7}$. Printed small residuals have floors indicated in the code.

## Why this still falls short of emergent space

One can encode each Fourier mode n as an internal level, program the same diagonal and transitions, and scan u as a control. At finite truncation this device reproduces the full spectral calculation and the apparent rigid direction exactly. The [independent challenge](challenge.md) goes further and copies completed mechanical kicks and both final momenta if the impulse has a label-dependent phase response. Neither a spectral invariant nor a closed phase loop alone certifies spatial transport. The physical input is the identification of the rigid generator with momentum acting on actual mass. That is the assumption the next experiment has to test.
