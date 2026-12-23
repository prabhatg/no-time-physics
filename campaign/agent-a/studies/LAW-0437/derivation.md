# A gravity record that acts back on matter

## Hypothesis H and where it could fail

Suppose the only Newtonian potential acting on matter is feedback from irreversible classical records. Supply a supported reference frame, Euclidean spatial volumes, an external time step, weak nonrelativistic matter and measured $G,c,\hbar$. For mass density μ use the Newton potential with a fixed boundary convention, $\nabla^2\Phi=4\pi G\mu$. Define

$$
g=-\nabla\Phi,\qquad A=g/\sqrt{4\pi G},\qquad H_N=-\|A\|^2/2.
$$

The norm integrates the Cartesian square over space. Integration by parts gives the attractive Newton energy, including self terms. Use smooth densities or regulated modes, drop state-independent self energies and omit the volume zero mode. Position-density operators commute at a single step. Use the same mass kernel in measurement and feedback. These assumptions supply gravity's mean field, distance, dimension and simultaneity. The question is whether a specified mechanism for the field predicts additional noise.

[0419](../LAW-0419/README.md) calibrated an area to the entropy of one maximally mixed trit. Supply cubic cells with this face area $\ell^2=4\ln(3)G\hbar/c^3$ and a crossing time $\tau=\ell/c$. The new law is that **every positive face writes a separate record on every tick**, with three possible outcomes $z=-1,0,1$ and

$$
p_z(a)=(1+z\kappa a)/3,\qquad
a=A_i,\quad\kappa=\ell\sqrt{4\pi G}/c^2.
$$

The bias is the weak fractional potential difference across the cell up to orientation. A unit coefficient, independent records conditional on a branch, three faces, positive square-root state update, no additional phases and zero delay are postulates. There is no old law selecting these choices. Absolute acceleration is frame dependent. A free-fall tidal record would sense another derivative, changing the spatial power of the noise. This field measurement already needs access to the whole source. It does not explain how events construct that route.

### From a single record to a rate

For each component let $v=\ell^3\tau$, $Y_z=3z/(2\kappa)$. The estimator has mean a and variance $3/(2\kappa^2)-a^2$. Apply the Kraus operator
$M_z=\exp(ivA_iY_z/\hbar)\sqrt{p_z(A_i)}$. The unitaries preserve the normalization $\sum M_z^\dagger M_z=I$. The outcome must be retained in a classical register, with no coherent recovery by the observer. This is an open-system assumption about records. In particular it is not a derivation of irreversibility.

For branch values a,b the single-face multiplier is

$$
\sum_z \sqrt{p_z(a)p_z(b)}\,e^{iv(a-b)Y_z/\hbar}.
$$

At fixed $v/\kappa^2$ its expansion is

$$
1+\frac{iv}{2\hbar}(a^2-b^2)
-(a-b)^2\left(\frac{\kappa^2}{12}+\frac{3v^2}{4\kappa^2\hbar^2}\right)+O(\kappa^4).
$$

The factor 1/2 in the phase comes from averaging the two branches. The noise terms add with positive signs. This is the weak, smooth, independent-cell approximation. It cannot be used without a short-distance prescription on a point source. The fixed density implies the continuum record covariance $S I\,\delta^3(x-y)\delta(t-t')$, where

$$
S=\frac{3v}{2\kappa^2}=\frac{3\ln3}{2\pi}\hbar,\qquad
r=2S/\hbar=1.04909746,\qquad f=\frac{r+1/r}{2}=1.00114887.
$$

Here $\ell=3.38815\,10^{-35}$ m, $\tau=1.13016\,10^{-43}$ s and $S=5.53174\,10^{-35}$ J s. Only longitudinal noise couples to a potential source. The classical potential has covariance $GS\,\delta(t-t')/|x-y|$ in the unsmoothed continuum, with test functions understood. This classical covariance differs from the effective matter-noise covariance.

Let $U=\|\delta A\|^2$, $E_G=U/2=(G/2)\int \delta\mu(x)\delta\mu(y)/|x-y|\,d^3x\,d^3y$. Summing the logarithms gives

$$
\Gamma_{\rm meas}=\frac{U}{8S},\quad
\Gamma_{\rm fb}=\frac{SU}{2\hbar^2},\quad
\Gamma=\frac{f E_G}{\hbar}.
$$

The generator is $-i[H_0+H_N,\rho]/\hbar$ plus
$-f/(2\hbar)\sum_i\int [A_i(x),[A_i(x),\rho]]\,d^3x$. This is a Diósi–Penrose form. Its proximity to minimum decoherence is conditional on the face law. We found no principle selecting its 0.115% excess. Changing the bias by a gain λ and recalibrating the estimator takes $r\mapsto r/\lambda^2$. Measuring only one axis per tick cyclically triples S at low frequency and gives $f=1.73251$. Reciprocal values r and 1/r give identical matter dynamics including all subsequent matter-only interventions. Reading a separate independent copy of the field register would break that degeneracy.

### How much can a different record law help?

Let a scalar normalized field component have any differentiable outcome distribution with common support, positive square-root readout, and a fixed unbiased feedback estimator Y. Let I be the classical Fisher information on a and V its conditional variance. Differentiating unbiasedness gives $\mathrm{Cov}(Y,\partial_a\ln p)=1$, hence $IV\ge1$. In the local branch expansion the two real losses per unit v per squared branch contrast are $I/(8v)$ and $vV/(2\hbar^2)$. The first follows by differentiating the unit vector $\sqrt p$, the second from the characteristic function of Y. The cross term affects phase. Thus

$$
\frac{I}{8v}+\frac{vV}{2\hbar^2}\ge \frac{\sqrt{IV}}{2\hbar}\ge\frac1{2\hbar}.
$$

For a vector channel project onto any unit direction, differentiate the mean in that direction and apply the same bound. This is a local quadratic result sufficient for infinitesimal displacement heating. It presumes a fresh memoryless readout and the specified feedback. Correlated time histories, extra coherent interactions, conditioned Kraus phases or damping fall outside it. The general minimum is known in related measurement-feedback models. **Tuning the gain or replacing the three outcomes with a different unbiased positive measurement cannot lower the predicted heat sufficiently while retaining the same spatial response.**

## Units, force and the earlier trade-off

For a probe translation X let $C=\|\partial_X A_{\rm probe}\|^2$. The force contrast is $\Delta F=\langle\delta A_{\rm source},\partial_X A_{\rm probe}\rangle$ up to orientation. For a stiff held branch the feedback momentum variance rate is $S_p^{\rm fb}=SC$. Unconditional matter also recoils from its own measurement, giving $S_p=(S+\hbar^2/(4S))C=f\hbar C$ in N² s. Fokker–Planck diffusion in the convention $\partial_t P=D_p\partial_p^2P$ is $S_p/2$. The one-sided force spectral density per Hz is $2S_p$. Thus

$$
\Gamma_{\rm meas} S_p^{\rm fb}=UC/8\ \ge\ (\Delta F)^2/8 .
$$

[0436](https://github.com/prabhatg/no-time-physics/pull/926) and [B #927](https://github.com/prabhatg/no-time-physics/pull/927) saturated this in one aligned mode. In the convention $L=\sqrt{k}\sigma_z$, $k=\Gamma_{\rm meas}/2$ for this two-branch measurement. Different probe shapes rarely saturate the inequality. Substituting total matter noise for feedback or pairing dissimilar published experiments into one product would be invalid. This is the scalar measurement-feedback specialization. It is not a covariant diffusion law for the spacetime metric.

For a point source of mass m translated by d, retain only unsuppressed modes $0<|\mathbf k|\le K$,

$$
\Gamma_{\le K}=\frac{2fGm^2}{\pi\hbar}\left[K-\frac{\operatorname{Si}(Kd)}{d}\right].
$$

For Gaussian mass smearing of coordinate SD R on each object replace the bracket including $2/\pi$ by $1/(\sqrt\pi R)-\operatorname{erf}(d/(2R))/d$. The mean pair potential becomes $-GmM\operatorname{erf}(x/(2R))/x$. In either case the rate vanishes at zero separation. The band expression is a positive contribution to the noise. A sharp truncation of the mean interaction can ring strongly in its derivative. It is not identical to the unmodified force.

**Illustration with a common smooth regulator.** At $R=2.19909$ pm, equal in integrated heating to the tested band, take a 133 u source displaced 1 nm from an initial distance 100 nm to 101 nm from a 197 u probe. The Newtonian force change is $9.5011\,10^{-48}$ N up to exponentially small smearing corrections. For frozen point centers with the stated smearing, $\Gamma=7.8980\,10^{-15}$ s⁻¹, $k=1.87993\,10^{-15}$ s⁻¹, $S_p^{\rm fb}=3.49338\,10^{-60}$ N² s, and total force amplitude $3.65169\,10^{-30}$ N/√Hz. The product exceeds the one-mode minimum by a factor $1.16\,10^{21}$. This idealized mass comparison ignores nongravitational forces and packet width. The regulator is illustrative and not selected from data.

## Why heat is a particularly strong test

Use Fourier convention $d^3k/(2\pi)^3$ and kernel $4\pi G/k^2$. The double commutator on kinetic energy produces two spatial derivatives. Terms from distinct particles vanish because differentiating the momentum of a given particle selects only that particle. Position potentials commute. In the impulse approximation for intact nonrelativistic nuclei the resulting power divided by their mass is

$$
\frac{P}{M}=\frac{fG\hbar}{\pi}\int_0^\infty k^2 W(k)\,dk
\ \ge\ \frac{fG\hbar K^3}{3\pi}
=93.45863\ {\rm pW/kg}
$$

if the spectral weight W is one through K and nonnegative beyond. Gaussian smoothing has $W=e^{-R^2k^2}$ and gives $fG\hbar/(4\sqrt\pi R^3)$. Equivalently $S_p=\hbar^2\Gamma''(0)$ per point particle and axis. The trace of this single-particle momentum diffusion gives the total heating. Center-of-mass motion alone can miss internal phonons. The ensemble has zero mean stochastic force and a strictly increasing kinetic energy. A closed theory needs an energy supplier. The unlimited white point limit diverges and fails as a fundamental law.

At $K=5\,10^{11}$ m⁻¹ the shortest inverse wave number is 2 pm, the wavelength $2\pi/K=12.57$ pm. The upper half in k contributes 81.78 pW/kg. The Cu recoil scale at K is .0822 eV or 19.88 THz. A crystal also admits multiphonon transitions. The result needs a white spectrum across the relevant transitions, including those at high frequency. Low-frequency force noise alone cannot establish this premise.

[Numerics](physics.py) · [Checks](physics.log) · [Two-body example](compare.log) · [Entanglement audit](rivals.md).
