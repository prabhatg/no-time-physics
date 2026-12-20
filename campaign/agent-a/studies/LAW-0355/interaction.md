# Does the spectral reconstruction survive a local quartic?

[Pre-score plan](intplan.md) · [Code](interaction.py) · [Scores](interaction.log) · [Free moment definitions](../LAW-0354/bands.md) · [Agent B #751](https://github.com/prabhatg/no-time-physics/pull/751)

**Decision.** Even a charge-preserving quartic breaks the unsubtracted identities as order-by-order statements. A finite two-loop vacuum correction coexists with an unbounded first-order coefficient of each spectral integral as its upper endpoint increases. The shear/current correction is completely degenerate with a refit of the free pole masses at this order. The trace channel has an additional contribution. This is a counterexample for one specified theory, without a general claim about interacting sum rules.

## Common matching across twists

Keep the three-site nearest-neighbor ring, unit hopping mass and uniform kinetic weights. The two independent complex scalar sets Q and T have canonical squared masses $X=(1,1,4)$ at twist π and $Y=(0,3,3)$ at zero twist. The Dirac set has Y throughout. Couple both scalars with $\xi=1/6$. In Euclidean signature add
$$
\lambda\sum_{i=1}^3 (|Q_i|^2-c)(|T_i|^2-c).
$$
The operators are renormalized densities with the common local subtraction described below. Independent species eliminate the exchange contraction at this vertex. The quartic respects the background vector charge and is local in site labels and in spacetime. There is no supersymmetric completion here.

Use $I(x)=x(\log(x/\mu^2)-1)/(16\pi^2)$ for a complex scalar tadpole in dimensional subtraction with $I(0)=0$, and let $I_K$ be its mean over branch K. The mean arises because both scalar mass matrices have equal diagonal propagators on the uniform ring. Set $c=I_Y$ once for both branches. The finite mass subtraction is part of the matching data. Equivalently normal order the two factors against the periodic free state at zero sources, including the common constant. This prescription does not continually subtract the perturbed vacuum as sources vary. The counterterms remove the shared pole of the dimensionally regulated tadpoles before the finite subtraction. Both spectra have mean squared mass 2, so
$$
\Delta=I_X-I_Y=(4\log4-6\log3)/(48\pi^2)=-.00220900505
$$
is finite and μ independent. The alternative $c=I_X$ fixes the twisted masses instead. It is a different matching condition. The same c must still be used in both branches. A further independent twist-dependent volume term would void any reconstruction.

Write $d_K=I_K-c$. The one-vertex figure-eight and its included subtraction terms give $3\lambda d_K^2$ per unit four-volume. The self-energy of either scalar is the opposite-species contraction, a constant pole shift $\delta x_K=\lambda d_K$. There is no wave-function shift at this order. Thus
$$
\delta\rho=3\lambda(d_X^2-d_Y^2)=
\begin{cases}+3\lambda\Delta^2&c=I_Y,\\-3\lambda\Delta^2&c=I_X.\end{cases}
$$
The vacuum graph has two loops. The response of a pair form factor involves one loop, and the corresponding stress or current two-point correction has two loops. The comparison is to first order in the same λ. The positive-coupling examples use perturbation theory around the symmetric vacuum. Vacuum selection on a classically flat direction and higher-order masses are outside this calculation. See [Martin on the two-loop potential](https://arxiv.org/abs/hep-ph/0111209) for the general graph framework.

## What a calibrated shear or current sees

For $W=-\log Z$, the full first derivative in λ in background sources is the spacetime integral of the product of the two free coincident propagators after subtraction, times the metric volume element and summed over sites. When both source derivatives hit one propagator the result is precisely the pole insertion in the free two-point function. The remaining nonlocal contribution is a product of two density-to-source responses. A scalar density has zero linear response to the charge source by charge conjugation. Its metric response has only spin zero by rotations in the timelike rest frame. Thus the remaining nonlocal term vanishes for the transverse current j and spin-two stress a. Local two-source contact terms have no timelike cut. One must retain the explicit volume-element derivatives and matter contact vertices before using the Ward identities. For a single Weyl-factor perturbation $\sigma$ the metric determinant is $e^{4\sigma}$. Its product derivatives with a single density response are included in the pole insertion obtained by varying the complete integrated density. The remaining pure volume term is local.

Use [the earlier F and H](../LAW-0354/bands.md) on each branch, or subtract the periodic reading. Define $F_1(x,S)$ and $H_1(x,S)$ by integrating the single positive scalar-band kernels f and h against $-s/(6240\pi^2)$ and $s/(1440\pi^2)$ respectively from $4x$ to S. The unchanged fermions cancel from the perturbation. Then
$$
\partial_\lambda H_K(S)|_0=d_K\sum_{x\in K}\partial_x H_1(x,S),\qquad
\partial_\lambda F_K(S)|_0=d_K\sum_{x\in K}\partial_x F_1(x,S)+C_K(S).
$$
The direct H measurement uses the measured shear at S as well as integrated shear and current. Its derivative per unit pole shift is
$$
\frac{-8S\beta(S)^3/3+\int_{4x}^S(4\beta^3/3+2\beta)\,ds}{96\pi^2},
\qquad \beta=\sqrt{1-4x/s}.
$$
This tests the integrated kernel against the two actual channels. Right derivatives suffice at x=0. The moving endpoints give zero boundary term at threshold.

## Trace response and contact convention

A pure local curvature term in a **density** is a composite-operator matching choice. It can affect a two-loop cut when multiplied by a second nonlocal response. Choose the conformally covariant massless Wick square and no further local curvature admixture in the massive extension. For background $g_{\mu\nu}=e^{2\sigma}\eta_{\mu\nu}$ the conformal field redefinition moves x to $xe^{2\sigma}$ in the flat propagator. The response of the coincident propagator to σ is a bubble with insertion $-2x$ plus local terms. A constant metric rescaling in infinite flat space cannot change the physical density, so the zero-momentum response vanishes. Fix the remaining local term proportional to s to zero in this subtracted bubble representation. This also makes the massless response vanish. See [Pinamonti on conformal Wick products](https://arxiv.org/abs/0806.0803). The chosen convention gives
$$
R_K(s)=\frac1{8\pi^2 n}\sum_{x\in K} x\int_0^1
\log[1-sr(1-r)/x-i0]\,dr =\frac{P_K(s)-i\pi L_K(s)}{8\pi^2},\quad n=3,
$$
where the massless limit of each weighted term is zero, $L_K$ is the mean of $x\beta$ over all levels with β zero below threshold, and P uses the real logarithm of the absolute value. A finite additional curvature coefficient changes P by a multiple of s. The test of H requires no such choice.

The extra double derivative of W is $2\lambda nR_K^2$. The connected Euclidean correlator has the opposite sign to that derivative up to contacts. The forward Wightman trace spectrum is twice its absorptive part at positive frequency. Thus its extra term is $-4\lambda n\operatorname{Im}R_K^2$. As the trace spectrum is $3B$, $b=48\pi B/s^2$, the extra F derivative is
$$
C_K(S)=-\frac{n}{208\pi^4}\int_0^S P_K(s)L_K(s)\,\frac{ds}{s}.
$$
In particular $C_K=O(\log^2 S)$ in the designated subtraction. This correction is distinct from an ordinary two-source polynomial. Discarding all local terms at the start would not specify the same theory.

## Why the free identity fails

At large s the free kernels have slopes $f'(0)=-15/2$ and $h'(0)=5/2$ in $4x/s$. It follows at fixed subtraction that
$$
\partial_\lambda (F_X-F_Y)|_0=\frac{3\Delta S}{208\pi^2}+O(\log^2 S),\qquad
\partial_\lambda (H_X-H_Y)|_0=\frac{3\Delta S}{144\pi^2}+O(\log S).
$$
The same leading terms hold for the twisted readings alone at $c=I_Y$. No finite vacuum correction can equal these first-order coefficients as S grows. At $c=I_X$ the twisted H derivative is exactly zero, while the true vacuum derivative is negative and the twisted F derivative retains $C_X$. The **relative** H still grows because the reference masses shift. This distinction matters when the interacting reference has a nonzero response. No assertion about interchanging resummation, a UV completion and an infinite cutoff is required.

**Exploratory repair test.** Even a determinant built from measured poles with the assigned subtraction needs interaction energy. Assign a primitive with derivative $2[I(x)-c]$ per scalar pair. Its added common linear term has zero effect on the free difference because the first moments agree. Shifting the masses gives the relative derivative $2n(d_X^2-d_Y^2)$, twice the actual answer. Subtracting one figure-eight contribution repairs this at first order only with the specified interaction and matching supplied. The single-pole shifts by themselves do not justify the old spectral formula.

## Scores and falsifiability

[Full table](interaction.log). The following are first-order changes at λ=.1 under periodic subtraction in fourth powers of the hopping scale. The same table scales linearly at this order. Higher orders have not been bounded.

|S|True relative δρ|Twisted δF|Twisted δH|Relative δF|Relative δH|
|---:|---:|---:|---:|---:|---:|
|32|1.464×10⁻⁶|2.827×10⁻⁵|2.557×10⁻⁶|−4.085×10⁻⁶|2.557×10⁻⁶|
|128|1.464×10⁻⁶|−4.556×10⁻⁵|−2.106×10⁻⁵|−2.847×10⁻⁵|−2.106×10⁻⁵|
|512|1.464×10⁻⁶|−3.464×10⁻⁴|−1.773×10⁻⁴|−1.441×10⁻⁴|−1.773×10⁻⁴|

The [preselected](intplan.md) null was the free partial H at S=128 with all masses held at the original calibration and total normal error $10^{-5}$. With two-sided 5% rejection, the predicted 2.106σ displacement gives **55.82% power**, below the requested 80%. The total error must be at most $7.518\times10^{-6}$ for 80% power at this putative shift. A current power gain error of $+8.7074\times10^{-7}$ alone mimics it. A rival refitting measured poles matches H at this order, so even unlimited H precision gives no extra discriminator at first order beyond mass spectroscopy. With the stated noisy test this rival gives the nominal 5% rejection probability. There is no empirical exclusion.

The [code](interaction.py) checks the finite tadpole by a Euclidean propagator difference, both H evaluations, the Feynman parameter logarithm and the [earlier free intervals](../LAW-0354/bands.csv). A development error omitting a β Jacobian made the free readings falsely independent of S. Correcting the Jacobian restores agreement within $10^{-9}$, allowing for the earlier rounded endpoints. The correction to the free baseline did not affect the differentiated expressions or power design. No interval certification of the interacting calculation is claimed.
