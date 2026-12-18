# Propagation, stability and a positive alternative

[Secondary forecast after finding the zero](stable-plan.md) · [Complex interval calculation](modes.py) · [Output](modes.log)

**The standard mean kernel fails a stability test at every finite nonlocality length.** This corroborates the numerical instability in [Aslanbeigi, Saravani and Sorkin](https://arxiv.org/abs/1403.1622). We isolate an off-axis zero with an explicit tail estimate. This concerns a translation-invariant mean retarded operator on infinite flat spacetime. It does not prove an unstable eigenvalue of a finite triangular causal matrix.

## Same coefficients, same scale

Continue from spacelike $Z=\ell_k^2(|\mathbf p|^2-\omega^2)>0$ on the principal sheet, with Fourier convention $e^{-i\omega t}$. For $a=\pi/24$, $P(x)=1-9x+8x^2-4x^3/3$ the dimensionless symbol $g=\ell_k^2 B$ is
$$g(Z)=\frac4{\sqrt6}\left[-1+\frac{4\pi}{\sqrt Z}\int_0^\infty s^2 K_1(s\sqrt Z)e^{-as^4}P(as^4)\,ds\right].$$
Poisson averaging the [layer sum](gravity.md) gives $e^{-x}P(x)$ at $x=\mathcal V_{xy}/\ell_k^4$. Integrating the rapidity angle at imaginary frequency gives $K_1(s\sqrt Z)/(s\sqrt Z)$ with radial measure $4\pi s^3 ds$. This explains why changing the averaging length rescales the frequency of a zero without changing its Z.

The bracket is $-1+\sum_{k\ge0} Z^k(b_k+c_k\log Z)$. Set $u=(k+2)/2$,
$$h(u)=-(2u-1)(u-1)(2u-3)/3,\quad
w_k=\frac{4\pi\Gamma(u)}{4a^u 2^{2k+1} k!(k+1)!}.$$
The $K_1$ leading inverse argument integrates to zero since $h(1/2)=0$. The remaining Bessel series gives $c_k=w_k h(u)/2$ and
$$b_k=w_k\left[\frac{h'(u)}4+h(u)\left(\frac{\psi(u)-\log a}4-\log2-\frac{\psi(k+1)+\psi(k+2)}2\right)\right].$$
The log coefficients vanish for k=0,1. The constant cancels and the first term is −Z. Thus
$$g(Z)=-Z+Z^2(b-c\log Z)+O(Z^3\log Z),\quad b\simeq.19640909,\quad c\simeq.38984840.$$
The massless branch remains $\omega^2=|\mathbf p|^2$ exactly. It has zero group delay relative to light. Off-shell nonlocality survives.

## Interval enclosure

Use 90 terms and 256-bit Arb complex arithmetic. The Newton seed refines to the center printed in the log. Take a disk of radius $10^{-20}$ around the stored center. The disk enlarged by one stays off the cut with $|Z|<27$ and $|\log Z|<7$. For k≥90, the cubic h and its derivative are bounded by $4(k+1)^3$, and the digammas in the formula by k+1 from their recurrence. Thus the bracket terms are bounded by $m_k=32(k+1)^4 w_k 27^k$. The ratio
$$m_{k+2}/m_k=\frac{27^2((k+3)/(k+1))^4}{32a(k+1)(k+2)(k+3)}<1/2.$$
Use $2(m_{90}+m_{91})$ for the tail. Cauchy's estimate on radius one gives the same derivative bound. Absolute convergence also justifies the integrated series by the corresponding polynomial majorants on the separate Mellin terms.

Let f be the truncated bracket, z its numerical center, R the disk radius. The box evaluation gives
$$|f(z)|+\text{tail}+R(\sup|f'-f'(z)|+\text{tail})<5.36\times10^{-37}<R|f'(z)|.$$
Rouché's theorem against the linear term gives exactly one zero inside, near $-25.3840413101127+3.79522481694364i$. Its conjugate is a second zero. At zero spatial momentum choose the negative square root of −Z, giving positive growth $0.37559833144/\ell_k$. The e-fold intervals are **3.661 and 3.994 microscopic lengths** at the two passing ratios in units c=1. Direct Bessel quadrature is a numerical cross-check only.

## A constructive rival and a second obstruction

For spacelike Z define $G=-1/g$ and $D=\sqrt6/4$. The original symbol tends to $-1/D$ with correction of order $Z^{-2}$ by rescaling the Bessel integral. Any positive mass spectral measure with that contact and a unit massless atom must obey $G\ge D+1/Z$. At Z=10 the original gives .696027 below .712372. At Z=20 it gives .641388 below .662372. These finite series evaluations are checked against the same majorant in the positive region. Discarding the growing frequencies alone does not supply the positive representation.

Try instead
$$G_+(Z)=D+1/Z+c\int_0^U\frac{ds}{Z+s}
=D+1/Z+c\log(1+U/Z),\qquad U=\exp((b-D)/c).$$
This is a contact, a massless pole and a positive flat continuum. Its retarded continuation has no off-axis poles. The imaginary part away from the real axis has the opposite sign to that of Z, excluding off-axis zeros too. The inverse symbol $-1/G_+$ matches the two subleading infrared terms with **U=.34404341**, or upper continuum mass $.58655214/\ell_k$. The response at Z=10 is .725559. No fitted scale beyond the shared length is needed for this chosen functional form. The change is a new continuum hypothesis. There is no demonstration that a discrete operator has this mean, reproduces the diamond action or induces the observed G.

## Experiments and scope

With the additional choice $\ell=\sqrt G$ in natural units the two illustrative lengths are around $2.2$ and $2.4\times10^{-35}$ m. They lie far below the $10^{-19}$ m collider benchmark discussed by [Belenchia et al.](https://arxiv.org/abs/1512.02083) for a different model. Their [oscillator Hamiltonian](https://arxiv.org/abs/1901.05819) assumes an analytic function of the wave operator, whereas the Z² logarithm here has no finite Taylor coefficient at zero. A massive coupling, trapping potential, quantum state and detector model would be required for a squeezing or atom-interferometer phase prediction. No direct experimental bound on this specific r is inferred. For an illustrative virtual momentum of 1 eV and $\ell_k=2.4\times10^{-35}$ m, $Z\approx1.48\times10^{-56}$ and the fractional inverse-propagator correction is about $7.5\times10^{-55}$. This is not a measured phase. Fermi, CTA and IceCube timing have zero leading shift on the Lorentz-invariant massless branch. The [older D4 proxy](../LAW-0300/joint.md) has a different origin and predicts at most about $4.2\times10^{-67}$ fractional delay at 1 TeV in its conservative convention.
