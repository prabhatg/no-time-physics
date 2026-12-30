# Independent phase audit · What does recovering a path require?

I used the [decision record](gate.md), with no fitted data. These extensions are exploratory. The [calculation](phasecheck.py) tests scalar elastic transfer functions. It assumes no inelastic, reflected or unobserved channels. Energies E are signed offsets from a supplied carrier. A scalar channel diagonal in energy and transverse momentum conserves both. Implementing those amplitudes with a recoiling support and finite resources is a further question.

## A broad energy distribution can give perfect erasure

Take the relative response $R=S_+/S_-$. At $\gamma=g$, $D^2=g^2+v^2p^2$,

$$
R=\frac{x-i}{x+i},\qquad x=\frac{E^2-v^2p^2}{2gD}.
$$

With balanced arms the ideal contrast is $|\langle R\rangle|$. Unit contrast requires a single value of R on the populated joint spectrum, by equality in the triangle inequality. For fixed p a pair of energies ±E has the same R. For a variable p one can even achieve **exact π** over many energies by populating only $E=\pm vp$. The conditional traveling states then coincide up to sign. The common outgoing state can still differ from the input.

Example in units $g=v=\hbar=1$. Give E and p identical uniform marginals on the integers −2 to 2. A correlated preparation with E=p has unit contrast. Independently prepared marginals give .48249. These can be coherent sums of orthogonal discrete modes. For two independent continuous degrees of freedom, the ideal lines have measure zero and cannot support a normalizable wave packet. A constraint identifying the variables changes the model. At fixed p on either line, $\hbar\partial_E\arg R=2\hbar E/(gD)$, yet the tangent derivative along the line vanishes. The energy correlation hides the transverse response. It cannot be used to read inertia by an independent change of p.

## A family with the same central delay and apparent inertia

Use n elastic poles per branch. Set $A=g/\sin[\pi/(4n)]$. For $j=0,\ldots,n-1$ choose lower half-plane poles

$$
z_j=A\exp[-i\pi(j+1/4)/n],\qquad
z_{+,j}=z_j+D-g,\quad z_{-,j}=-\overline{z_j}-(D-g).
$$

The transfer for each branch is $\prod_j(E-\overline{z_{\pm,j}})/(E-z_{\pm,j})$. Each factor is a causal one-port response with unit modulus and high-energy limit one. The additional resonances, detuning pattern, and prescribed rigid shifts are real model costs. This construction challenges uniqueness of a scattering explanation. It does not derive the shifts or prove a microscopic implementation. At p=0, pairing the lower poles with their negatives gives

$$
R_n(E)=\frac{E^{2n}-iA^{2n}}{E^{2n}+iA^{2n}}.
$$

Both central delays are $2\hbar\sum_j[-\Im z_j]/A^2=\hbar/[A\sin(\pi/(4n))]=\hbar/g$ by the finite sine sum. At zero energy and momentum the pair therefore gives a relative phase π and $\partial_p^2\arg R_n=-2(\hbar/g)/(\hbar m)$ for $m=g/v^2$, since opposite resonance shifts contribute opposite phase derivatives and $D''(0)=1/m$.

The order $2n$ of the central phase error is maximal within the rational class of at most n such factors per arm. After common denominators, the numerator of $R+1$ has degree at most $2n$ and nonzero leading coefficient from the high-energy limit. Its zero at the origin has multiplicity at most $2n$. Exact constant π on an interval is impossible under those assumptions. A direct branch sign changes that limit. The result concerns local order, without claiming optimal performance over a prescribed finite band.

## Sharp contrast bounds and a pulse cost

At p=0 with $|E|\le B$, let $\alpha=\arctan[(B/A)^{2n}]$. Relative phases fill an arc of angle $2\alpha$. For N separated encounters, preserving the same path alternative and resetting the scatterer between encounters, the worst possible contrasts are

$$
V_{\rm fresh,min}=(\cos\alpha)^N,\qquad V_{\rm reused,min}=\cos[\min(N\alpha,\pi/2)].
$$

For independent packets the average factors. For the same conserved spectral label the average uses $R^N$. Project the arc on its bisector for the lower bound and weight its endpoints equally for equality. Once the arc covers a semicircle choose two antipodal points. Continuous packets approach these discrete optima. For B=g one encounter gives worst contrast .894427 for n=1 and .999770 for n=2. With the same label used four times the minima are zero and .996324. Thus delay and apparent inertia leave large ambiguity about record leakage.

A different bound applies to a normalized temporal envelope vanishing outside an interval of length T. In the full-line envelope model, Cauchy bounds its energy probability density by $T/(2\pi\hbar)$. Center the analyzer on π. The wrong-port probability is the mean of $w(E)=|E|^{4n}/(A^{4n}+|E|^{4n})$. At least half the probability lies outside $|E|<\pi\hbar/(2T)$, so

$$
P_{\rm wrong}\ge\frac{1}{2[1+(2TA/(\pi\hbar))^{4n}]}.
$$

A stronger relaxed lower bound fills the allowed density from the center outward, giving the uniform mean of w over $[-\pi\hbar/T,\pi\hbar/T]$. At $T=4\hbar/g$ this gives about .01808 for n=1 and .00000740 for n=2. This test counts phase bias and visibility loss together. Compact temporal support is a separate assumption from compact spectral support. Real positive-frequency signals have tails, and an RMS duration cannot be substituted. A localized launch and a prior spectral correlation both cost preparation resources.

[Checks](phasecheck.log) cover 2,412 factorizations, 300 sharp examples, the correlated inputs, central derivatives and numerical integral refinement. To discriminate these rivals, measure the phase across a bandwidth comparable to g while independently resolving transverse momentum. Excluding the extra resonances takes spectroscopy away from the central setting.

