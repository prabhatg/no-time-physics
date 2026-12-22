# Can the same bath respond here and fluctuate everywhere?

This exploratory extension uses the independent [physical audit](physical419.md) and gives a stronger vacuum distance law and a finite-band test. The stations are compact, at rest and separated by R. They sense the same component with identical calibrated local couplings. A distributed light path needs a separate support calculation. The pointlike clock comparison is the cleanest case.

## A test without equilibrium

Use centered Hermitian pump generators X,Y at two stations with equal variance V and symmetrized correlation ρ. Let B be a witness with variance W. Write $r_X=i\langle[X,B]\rangle$ and likewise for Y, with the sign set by the drive. Cauchy–Schwarz gives

$$
 |r_X-r_Y|^2 \le 4\,\mathrm{Var}(X-Y)W=8VW(1-\rho).
$$

Use an experimentally calibrated *derivative* with respect to a weak drive, not a finite phase modulo 2π. If the Y intervention is entirely spacelike to B then $r_Y=0$ under local commutation. Thus exact sharing forbids a local response. With unequal variances normalize the pumps first, including their drive calibration. Subtract independent detector noise only to the extent established by calibration. A shared classical source immune to the pump can be exactly synchronous. A model with a responsive local part and an additional common passive part need not saturate ρ.

## Vacuum bound with cubic falloff

Take dimensionless time t in gate units T and $r=R/(cT)>1$. Suppose each compact station has a flat unit two-sided symmetric spectrum across **all** frequencies and the joint system is stationary in a ground state without a zero-frequency atom. These idealized hypotheses apply to mathematical smeared fields. Let f be a real zero-integral function on [0,1], with squared norm V, extended by zero. Define $g(t)=\int f(u)f(u+t)du$. Normalize the cross spectrum of the symmetric correlation to m, so |m|≤1 by spectral positivity. Take the real even part for identical simultaneous windows, equivalently average both station orderings. In the Fourier convention $\hat g(x)=\int g(t)e^{-ixt}dt$, the target is

$$
 V\rho=\int m(x)\hat g(x)\,dx/(2\pi).
$$

Positive-frequency support makes the commutator divided by 2i the Hilbert transform of this symmetrized correlation, up to sign. This follows by splitting the ordered spectrum into its positive and reflected negative parts. Its multiplier is therefore bounded by one in modulus. Its time distribution vanishes for |t|<r by microcausality. Pair it with Hg, the Hilbert transform of g, to recover Vρ up to sign. Since g is an autocorrelation, its Fourier transform is integrable. The pairing is valid by approximation in Fourier L¹.

Choose $u_0=1+\lambda(r-1)$ for $0<\lambda<1$. Let χ rise linearly from zero at |t|=u₀ to one at r and stay one outside. Replace Hg by $h=\chi Hg$ without changing the pairing. To justify the boundary, first finish the ramp strictly inside r, then take the limit in the norm of a square-integrable function and its first derivative on the exterior. The compact removed part is in the Fourier algebra and can be approximated there by smooth convolutions supported inside the gap.

Outside [−1,1], Hg is the double integral of $f(u)f(v)/[\pi(t+u-v)]$. Subtract the kernel along each midpoint line and add back its central value. These operations integrate to zero. Bound the double difference by the supremum of the second derivative times $|u-1/2||v-1/2|$. Since $\int |u-1/2||f(u)|du\le\sqrt{V/12}$, with d=|t|−1,

$$
 |Hg(t)|\le V/(6\pi d^3),\qquad |(Hg)'(t)|\le V/(2\pi d^4).
$$

With $b=u_0-1$, integration of both tails gives

$$
 \|h\|_2/V\le X=\frac{\sqrt{2/5}}{6\pi b^{5/2}},\qquad
 \|h'\|_2/V\le Y=\frac{X}{r-u_0}+\frac{\sqrt{2/7}}{2\pi b^{7/2}}.
$$

Cauchy–Schwarz with weight $a^2+x^2$, followed by Plancherel and optimization over a, gives $\int|\hat h|dx/(2\pi)\le\sqrt{\|h\|_2\|h'\|_2}$. Thus

$$
 |\rho|\le\min(1,\sqrt{XY})=\min(1,0.1564715572\ldots/(r-1)^3)
$$

where the decimal is given approximately at λ=.85. At r=4 the bound is .005796 rounded up. The [earlier single-subtraction estimate](physical419.md) also handles thermal equilibrium. For .05T smoothing replace T by the total support 1.05T in the distance ratio. The plotted bound uses the full support as its time unit.

### Can that power of distance be improved?

At each positive frequency use a two-by-two one-particle Gram matrix with diagonal entries one and real off-diagonal $\sin(rx)$. In the symmetric spectrum extend the latter evenly as $\sin(r|x|)$. The eigenvalues are nonnegative. A continuum of oscillator pairs realizes this matrix by taking square roots frequency by frequency. The odd extension in the commutator is sin(rx), so the cross commutator has support only at ±r. This is a causal two-station construction. No extension to a covariant field for arbitrary networks is asserted.

The symmetric equal-gate correlation is

$$
 \rho=\frac1{\pi V}\iint f(u)f(v)\frac{r}{r^2-(u-v)^2}\,du\,dv
 =-\frac{2(\int u f(u)du)^2}{\pi V r^3}+O(r^{-5}).
$$

The first equality follows by Abel damping the sine transform and using r>1. For the unsmoothed midpoint restart, the first moment is −1/8 and V=π²/12. At r=4 the example gives −.0001930124. [Exact rational moments](causal.py) through order 48 bound the truncation error. The exponent three is therefore optimal for this two-station vacuum class, while the coefficient is still open. Neither the example nor the upper bound requires a globally synchronous layer.

## A test when the detector misses frequencies

Use two identical **compactly time-gated** stationary observables with known spacelike delay gap D>0. For ideal point stations D can be R/c minus the gate support. Average both directions. Let μ be the positive-frequency *real signed* symmetric cross measure, with the same normalization as the auto measures, and assume joint equilibrium. The odd response is proportional to the sine transform of $\tanh(\hbar\omega/2k_B\Theta)d\mu$. Integrate it against $(1-t/D)/D$ on [0,D]. The result must vanish,

$$
 \int \tanh(\hbar\omega/2k_B\Theta)
 \frac{x-\sin x}{x^2}\,d\mu(\omega)=0,\qquad x=\omega D.
$$

The kernel is strictly positive at x>0, at most 1/2 by its integral representation and at least 3/16 on [2,4] by $\sin x\le1$. This rules out a nonzero real cross measure of one sign away from DC. A band-limited measurement alone can miss the cancellation. For equal autos and in-band real coherence ≥.9 on [2,4], the missing **auto** mass relative to in-band mass must be at least

$$
 0.3375\,\tanh[\hbar/(D k_B\Theta)].
$$

Use the geometric mean of the two missing auto masses for unequal devices by spectral Cauchy–Schwarz. This assumes the given in-band mass is the geometric spectral overlap for unequal devices. The bound concerns the entire unmeasured spectrum of the gated observable. An ideal frequency filter with infinite temporal support cannot itself define the spacelike gate. Estimate spectra offline after compact gating. If independent limits on missing power fail, the experiment cannot reject locality. [Lean](Work.lean) checks the sine inequality and scalar implications. The analytic distribution argument is outside Lean.
