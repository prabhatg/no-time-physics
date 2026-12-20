# What survives a mass split?

[Review #747](https://github.com/prabhatg/no-time-physics/pull/747) · [Parent conventions](../LAW-0352/spectrum.md) · [Replay](soft.py) · [Results](soft.log)

Run `python soft.py` with [pinned dependencies](requirements.txt). Arb at 140 decimal digits checks signs, the series residual and exact moment identities for these inputs. Log values are rounded. This is an exploratory calculation.

## The visible spectrum

Use the unbroken gauge phase of the [MSSM](https://arxiv.org/abs/hep-ph/9709356), with vanishing Higgs expectation values. Keep the earlier common scalar curvature coupling ξ and Feynman-gauge weights. A chiral component has two real scalars and one Weyl, hence $(V,C)=(0,3-12\xi)$. A vector with its ghost pair has $(2,-4)$, and adding a gaugino gives $(0,-3)$. Eight gluons with eight gluinos contribute −24 to C. There are $3(6+3+3+2+1)+4=49$ chiral components and 12 vector multiplets. This confirms B's **111 − 588ξ**, or **120 − 624ξ** with three extra singlet chiral multiplets. At ξ = 1/6 the respective C values are 13 and 16. These are flat-space balance tests with assumed curvature weights. Supersymmetry on a generic curved metric has not been established.

Hold the sharp proper-time cutoff $t\ge\ell^2$ fixed across all TeV rows. Set $m=1$ TeV and $h=(m\ell)^2=13(m/M_P)^2/(12\pi)$ using the same ordinary Planck mass as B. This calibrates the massless ξ = 1/6 row. The minimal-coupling rows change induced G at this same cutoff. For each $r=M_i^2/m^2$ group sum the signed multiplicities $V_r$ and curvature weights $C_r$. With $E_j(x)=\int_1^\infty e^{-xt}t^{-j}dt$,

$$
C_*=\sum_r C_r E_2(rh),\quad V_*=\sum_r V_r E_3(rh),\qquad
\rho G_{\rm ind}^2=-9V_* /(2C_*^2).
$$

Require $C_*>0$ and no independent volume or Einstein term for this last interpretation. The script checks $E_3(x)=1/2-x+x^2(3/2-\gamma-\log x)/2+O(x^3)$ after summation. Define $S_j=\sum_r V_r r^{j/2}$. All rows have $S_0=0$. Further cancellations are imposed spectral conditions. General soft terms do not enforce them.

Unlisted masses vanish, including the supersymmetric Higgs mass μ except on the last row. Count complex scalar components including gauge multiplicities. Results below use ξ = 1/6.

|Case|Assigned nonzero r|$S_2$|$S_4$|$C_*-13$|$\rho G_{\rm ind}^2$|
|---|---|---:|---:|---:|---:|
|exact|none|0|0|0|0|
|common|49 scalars and 12 gauginos at 1|74|74|−2.10e−30|4.56e−33|
|heavier|49 scalars at 1, gauginos at 5|−22|−502|−1.03e−29|−1.36e−33|
|S2|49 scalars at 1, gauginos at 49/12|0|−1813/6|−8.41e−30|1.60e−63|
|S24|Both Higgs doublets and two slepton doublets at 3, gluinos at 1, electroweak gauginos at 4|0|0|−4.14e−30|−1.37e−66|
|cross|One generation of squarks and all gauginos at 1|0|0|−2.10e−30|0|
|mu|Common row plus four higgsinos at 1, using μ = m and zero Higgs soft masses|66|66|−2.80e−30|4.07e−33|

The S2 row retains a large cutoff logarithm missing in a pure fourth-power estimate. Even S24 has $V_{0,1,3,4}=(8,-16,16,-8)$, so the finite log of mass ratios survives. Its magnitude exceeds the [parent reference](../LAW-0352/spectrum.md) by about $10^{57}$. In contrast, cross cancels each mass group **without** pairing fields within their own multiplets. Its determinant cancels for every common cutoff. Its gauge interactions distinguish the color triplets from the adjoints. There is no demonstration of radiative protection. These illustrative soft spectra omit the breaking sector, electroweak vacuum, running, confinement and phenomenology.

A separate threshold stress test raises the common mass of the mu row at fixed cutoff. Here $C_*=-3+16 E_2(h)$ changes from +2.226 at $h=.5$ to −.624 at 1. Positivity at zero mass need not persist. If fixed volume removes the constant source, supersymmetry is unnecessary for that removal. Thresholds in C and changes of energy between physical states still matter.

## Does the open ring stay empty at two loops?

This separate test uses flat-space $\overline{\rm DR}'$ with equal renormalized volume terms in two compared models. It cannot be added directly to the sharp-cut numbers. At the uniform open link shift the neutral field to $X=0$ at the cut. The bilinear at the seam has disappeared, but $\lambda X T_n(Q_1-Q_n)$ remains with the specified transport. Take canonical kinetic terms, all other interactions zero, and no stabilizer. Transport $Q_1$ and its auxiliary field with a minus sign, its Weyl field with a plus. For real orthonormal open-path eigenvectors $u_i$, the scalar coupling is proportional up to overall sign to $S_i=u_{1i}+u_{ni}$ and the fermion difference to $D_i=u_{1i}-u_{ni}$. Write $x_i=M_i^2/k$ for the open Q spectrum.

Compare with a supersymmetric reference using the same scalar combination in the entire cubic superpotential. Eliminating auxiliaries gives identical scalar interactions in the two models. The Yukawa with scalar Q is also identical. The other two Yukawas, with scalar X or $T_n$, replace squared overlap $S_i^2$ by $D_i^2$. Each contains one massless fermion, so the double mass insertion vanishes. Each contributes once by the two Weyl orderings and the two real scalar components with coupling magnitude divided by $\sqrt2$. Using [Martin, Eqs. (2.28), (4.4), (4.14)](https://arxiv.org/pdf/hep-ph/0111209), $f_{FFS}(y,0,0)=y I(0,0,y)$. At $a=\mu_R^2/k$ the difference is

$$
\delta V_2=\frac{2|\lambda|^2 k^2}{(16\pi^2)^2} B(a),\quad
B(a)=\sum_{x_i>0}(D_i^2-S_i^2)x_i^2
\left[-\tfrac12\log^2(x_i/a)+2\log(x_i/a)-\tfrac52-\tfrac{\pi^2}6\right].
$$

For three sites the spectrum is $(0,1,3)$ and the overlap differences are $(−4/3,2,−2/3)$. Thus $B(1)=10+2\pi^2/3-12\log3+3\log^2 3=7.01724$. The correction is $0.0005628|\lambda|^2 k^2$. More generally the jth overlap moment equals $-4[(B_{\rm open}/k)^j]_{1n}$ for the open mass-squared matrix. It vanishes for $j<n-1$ by path length. The logarithms evade this argument. For four sites even the second moment vanishes while the bracket changes sign between $a=.5$ and 1 at fixed parameters.

The comparison challenges an all-orders inference from the free determinant. It does not predict an absolute cosmological constant or the shifted interacting minimum. Matching of kinetic mixing, running masses, vacuum counterterms and gravitational terms is outstanding. Gauging a common charge also requires checking gaugino couplings across the twist. No chiral Standard Model embedding follows from a vectorlike pair.
