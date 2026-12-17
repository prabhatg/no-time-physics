# A thermal rival for LAW-0183

**Failure of the proposed speed test.** At fixed matter gap, a slower layer repeated less often reproduces both thermal energy and uniform susceptibility per volume. Even the same-layer potential missed the [registered](protocol.md) 1% separation. A [follow-up](contrast.md) that drives layers of opposite parity distinguishes this pair in the model. It requires additional structure and calibrated response.

This is a continuum challenge conditional on the parent normalization. Use one unit-charge four-component Dirac field with two particle states and their antiparticles on the plane, dispersion $E^2=m^2+v^2k^2$, zero chemical potential, and infinite bulk Maxwell field with $c=1$, $K=54.93/(4π)$. For the stack repeat that plane every H, with no tunneling. Compare free thermal energies above vacuum, a one-loop density response resummed in the static photon propagator, and a separate interaction free energy. No fit of v, extrapolation of dynamical velocities or simulation of thermal equilibration is involved.

## Thermal energy and charge

Write $a=m/T$, $f(x)=1/(1+e^x)$, $I_2=\int_a^\infty x^2 f(x)dx$, $J=\int_a^\infty -x f'(x)dx=\ln(1+e^{-a})+af(a)$. Counting two photon polarizations in three spatial dimensions gives $u_γ=π^2 T^4/15$. Using $k\,dk=E\,dE/v^2$ and differentiating the particle minus antiparticle density gives, per sheet area,

$$
e=\frac{2T^3}{πv^2}I_2,\qquad χ=\frac{2T}{πv^2}J.
$$

In the gapless case $I_2=3ζ(3)/2$, $J=\ln 2$, so $e/(χT^2)=2.6013023$. More generally this ratio is a tail average of $x/(1-f(x))$ under weight $-xf'(x)$. The averaged function has derivative $1+(1-x)e^{-x}>0$, so the ratio increases strictly with a. This identifies a single gap under the assumed dispersion. Both $e/H$ and $p=χ/H$ see only $Hv^2$ for one species. Thus (H,v) = (8,1) and (12.5,0.8) agree at every T. Unknown multiplicity adds another degeneracy. Extracting the photon coefficient requires separating the sheet energy. The “heat” columns report thermal energy.

At β = 32 and v = 1 the calculation gives

| m | H | $e/(H u_γ)$ | χ | $q_s$ | κ | $ΔF H^2/T$ |
|---|---|---|---|---|---|---|
| 0 | 8 | 6.97827 | .013790 | .001577 | .019718 | −.00007560 |
| 0 | 32 | 1.74457 | .013790 | .001577 | .009873 | −.00043093 |
| .1 | 8 | 2.89684 | .003288 | .000376 | .009636 | −.00001158 |
| .1 | 32 | .72421 | .003288 | .000376 | .004836 | −.00006811 |

## Screening and the stack

With Euclidean static convention $D^{-1}=D_0^{-1}+Π$, combining the two Dirac denominators with parameter u and subtracting the vacuum contact gives

$$
Π(q)=\frac{2T}{πv^2}\int_0^1\!du\left[\ln(2\cosh z)-\frac{m^2}{4T^2}\frac{\tanh z}{z}\right],
\qquad z=\frac{\sqrt{m^2+u(1-u)v^2q^2}}{2T}.
$$

Checks include $Π(0)=χ$, the zero-temperature gapless limit $q/(8v)$ and the gapped small-q limit $q^2/(6πm)$ at zero temperature. Compare the conventions for [thermal graphene response](https://arxiv.org/abs/1406.5819) and [gapped Dirac polarization](https://arxiv.org/abs/0808.0931), with spin multiplicity and charge factors accounted for. Independently, `bands` integrates the spectral sum with measure $2d^2k/((2π)^2v^2)$ in energy momentum units. For energies E and F at k and k+vq and D the cosine between (k,m) and (k+vq,m), the integrand is

$$
(1+D)\frac{f(E/T)-f(F/T)}{F-E}+
(1-D)\frac{1-f(E/T)-f(F/T)}{E+F}.
$$

Eight checks at β = 16 with 128 and 256 angles agree within two parts per million.

One plane gives $1/(2K|q|+Π)$. At positive T its cusp produces a $K/(πχ^2r^3)$ tail away from the contact. Thus $q_s=χ/(2K)$ marks a crossover. Summing the bare exchange $e^{-|n|qH}/(2Kq)$ over plane index n with phase φ gives $D_0=\sinh(qH)/[2Kq(\cosh(qH)-\cos φ)]$. With $t=\tanh(qH/2)$ the uniform and alternating inverse responses are

$$
A=Π+2Kqt,\qquad B=Π+2Kq/t.
$$

The same-plane potential averages the propagator over φ to $1/\sqrt{AB}$, checked by direct integration. It lies strictly between the two responses. At q = 0 this becomes $1/\sqrt{χ(χ+4K/H)}$.

The in-phase pole solves $Π(iκ)=2Kκ\tan(κH/2)$ below both $π/H$ and $2\sqrt{m^2+π^2 T^2}/v$. The left side decreases there since the integrand increases in $z^2$ even for imaginary z below the first tangent singularity. The right side increases. B remains positive at this zero so the same-plane kernel has a branch edge. All 32 roots have relative denominator residual below $10^{-8}$. Seven deviate over 1% from the homogeneous proxy $\sqrt{p/K}$, reaching −2.588% at β = 8, v = .8, m = 0, H = 32. Only eight κ and zero sheet crossovers exceed $2π/256$. This resolution comparison does not implement finite-volume dynamics.

## Static photon exchange

Subtract the isolated-plane determinant from the static free energy per plane per area,

$$
ΔF=\frac T2\int\frac{d^2q}{(2π)^2}
\left[\langle\ln(1+ΠD_0)\rangle_φ-\ln(1+U)\right],\quad U=Π/(2Kq).
$$

For $r=(1-U)/(1+U)$ and $w=e^{-2qH}$ the bracket equals $\ln[(1+rw+\sqrt{(1-w)(1-r^2w)})/2]$. The square root exceeds $1-w$ and falls below $1-rw$ by comparison of squares. Integration gives $-ζ(3)/(16π)<ΔFH^2/T<0$. Truncation at qH = 24 has exponentially small tail by the same bound. The 64 and 96 point polarization rules agree on ΔF to relative $10^{-5}$. This includes only the zero Matsubara electrostatic interaction between layers. Nonzero frequencies, transverse fluctuations, self-energy and vertex corrections can change the thermal rival.

## What breaks the ambiguity

At β = 32, q = 1/8, m = 0 the same-plane response changes from .894027 to .890504, only −.394%. At m = .1 it changes by −.0155%. The follow-up uses the alternating to uniform response ratio $ρ=A/B$ with equal applied charge amplitude and common gain. Extrapolate from nonzero q or supply neutralization and a reservoir. At zero momentum,

$$
ρ=χ/(χ+4K/H),\quad H^2=4Kρ/[p(1-ρ)],\quad v^2=2TJ/(πpH).
$$

At β = 32 the gapless rival changes ρ from .006270 to .015170, a factor 2.420. At $q=2π/256$ this factor remains 2.396. With m = .1 the factors are 2.436 and 2.406. The synthetic zero-momentum inversion recovers the inputs throughout the rival scan. Absolute extrapolation can be poor even at $2π/4096$ for the coldest gapped layer. Independent pickup gains can absorb the contrast.

**Time.** β, energy units and c are supplied. A dimensionless response cannot choose the duration unit. **Distance.** Plane parity needs only labels, but H reconstruction uses a calibrated volume susceptibility, Maxwell law and known K. Momentum and volume already presume a spatial standard. A fundamental metric reproducing these records remains possible. No common-speed mechanism follows.

Run `bash replay.sh` with Lean 4.19 and Python with NumPy, SciPy and z3-solver. Six Lean integer identities and 11 UNSAT plus three SAT checks in Z3 cover reduced algebra and rival consistency. Numerical integrals, physical inputs and analytic continuation remain outside those proofs. The protocol hashes record contents, without external timestamps.
