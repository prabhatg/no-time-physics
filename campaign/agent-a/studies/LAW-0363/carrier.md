# Can a positive quantum carrier produce the measured means?

[Exploratory after the direct-link calculation](null.md) · [Interval and product checks](phase.py) · [Output](phase.log)

The inverse mismatch leaves a possibility. The measured linear signal could be a projection of a larger, charge-conserving system. Here that interpretation has **an exact realization in radiation and a counterexample in a smooth expanding patch**. The test constrains a normalized transmission hypothesis. Retarded field commutators themselves need not be positive Gram kernels.

## Radiation admits a continuum of hidden phases

Assume a fixed normalized transmitted mode at each station, with flat spreading, conformal dilution and known phase removed. For affine positive scale factor, let $x=\log(a_j/a_i)$ and $z=(a_j-a_i)^2/(a_i a_j)=2\cosh x-2$. The [direct amplitude](null.md) satisfies
$$
 H^{-2}=1+\tfrac45 z+z^2/7=(1+z/c_+)(1+z/c_-),
 \qquad c_\pm=(14\pm\sqrt{21})/5 .
$$
For each c put $\theta=\arccos(1-c/2)$. The [sine product](https://dlmf.nist.gov/4.22#E1) at $(\theta\pm ix)/2$ gives the absolutely convergent identity
$$
 1+z/c=\frac{\cosh x-\cos\theta}{1-\cos\theta}
 =\prod_{j\in\mathbb Z}\left(1+\frac{x^2}{(2\pi j+\theta)^2}\right).
$$
Each inverse square root is the characteristic function of the product of two independent standard normals divided by $2\pi j+\theta$, by conditioning on one normal. The independent sum X over both families converges in mean square because the variances sum. Consequently $E[e^{ixX}]=H(x)$ on **every** pair of stations. For truncation to |j|≤N the log error is at most $x^2/[2\pi^2(N-1/2)]$ by $\log(1+y)\le y$ and the integral test. The calculation checks N=5000. Positive definiteness of this class of hyperbolic functions is established mathematics, see [Kosaki](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/26710/PS2013-1.pdf). The application here uses the specific radiation polynomial.

* **Fixed random X per preparation.** A passive phase shift on the transmitted mode with the same X on all legs preserves every single excitation. The complex mean seen by a coherent reference is H. Resetting X independently on each leg would incorrectly multiply the two means. Memory is physical input.
* **Coherent hidden modes.** On the one-particle space of square-integrable functions of X, launch and collect the constant unit vector. The unitary between stations multiplies by $e^{ixX}$. It composes exactly. The coherent return amplitude is H and the single-excitation probability in that output is $H^2$. Extend by second quantization for bosons or fermions. Orthogonal modes carry the remaining probability. A charge-conserving realization assigns them the same charge. Degenerate energies and external switching can preserve the free number and energy in this idealized model. Redshift and work of the actual apparatus still need a background and a pump.
* **Only the mean retained.** Treating H alone as a canonical bosonic output multiplier would give commutator $H^2$ instead of 1. The passive unitary gives the missing port with squared coefficient $1-H^2$. With independent equal-occupation hidden modes the mean number is $H^2 n_{\rm in}+(1-H^2)n_{\rm bath}$. This thermal relation requires the preparation specified here.

At a scale ratio of two the two positive completions give the **same first moment** .83457619 and probabilities **1 versus 140/201**. Count every herald including non-detections. The test needs separately calibrated efficiencies, a fixed collecting port, source number and a matched change of expansion. At unit efficiency and with independent preparations, nine consecutive returns have probability $(140/201)^9<.04$ in the coherent projection and one in the phase-only model. A missed event excludes the ideal phase-only model. Unknown common losses change both conclusions. If dephasing is coupled to an arbitrary loss channel, adding the appropriate loss can reproduce a number reading but also changes the coherent mean. Under the one-particle norm bound, exact equality of survival with squared mean requires the return amplitude to be constant almost surely by the variance identity. The causal link expectation itself gives no unique click probability.

For a prescribed internal transport $U_i$ the same construction tensors with $U_j U_i^\dagger$ on a ray. Fixed calibrated phases and oriented color matrices are preserved, and tracing unobserved modes can suppress the visible amplitude. This is a conditional extension to internal representations. It gives no dynamical gauge action, mass gap, color confinement or nuclear force. The one-ray phase generator X is unbounded in both directions. It is a generator for changes of log scale, with no claim to be a positive physical Hamiltonian or a local relativistic field.

## A different expansion forbids this explanation

A single unitary system with transitive evolution and a common normalized launch and collection state at each station gives $H_{ij}=\langle v_j,v_i\rangle$ by transporting the states to a common reference. Mixtures retain positivity. This also holds if the states carry inaccessible internal labels. In particular
$$
 |H_{01}-H_{02}|^2\le 2(1-\Re H_{12}).
$$
Cross-calibration of launch and reception at station 1 is indispensable. A distinct receiver and emitter there need not supply a Gram matrix.

Set $1/a(t)=1+(1-t)_+^8$ on [0,2]. This is positive, convex, nonincreasing and seven times continuously differentiable. Use stations 0,1,2 on one ray. The expansion stops at 1. Every pair passes the individual passive bound $H\le1$. The last interval is flat so $H_{12}=1$. Monotonicity of $a^4$ bounds each of 8192 subinterval integrals using its two endpoints and the exact Beta mass. [Arb](phase.log) gives
$$
 .535275<H_{01}<.535310,\qquad .509330<H_{02}<.509349 .
$$
The real Gram determinant is $-(H_{01}-H_{02})^2<-.000671$. Even absolute complex errors ≤.0001 in each transfer leave the discrepancy larger than the allowed distance. Errors .0005 no longer pass this sufficient exclusion test. The strict violation persists under sufficiently small uniform smoothing of the scale factor. This history is a prescribed geometry. No realistic equation of state has been assigned to it.

This disproves a common passive identification **across the full family**. Independent per-path environments, changing ports, a state-dependent readout, or a response with additional propagation terms can evade it. A retarded Green function normalized by different resources at different endpoints need not obey this inequality. The [four-arm ratio](null.md) is less restrictive about gain calibration but cannot exclude the radiation phase mechanism.
