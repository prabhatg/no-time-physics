# Where to look for the edge

[Calculation](edge.py) · [Arb intervals](edge.log) · [Torque transfer](gravity.md) · [Source selection](source.md)

For $R=r/L$ write the potential and inward force relative to Newton as $1+P_c$, $1+Q_c$. Mass m is in units $1/L$, and the following measure excludes the unit massless pole. The four models are the free cone (zero), the spring
$$ h(m)dm={\sqrt{(m^2-.25)(2.25-m^2)}\over .75\pi m}dm,\qquad .5<m<1.5,$$
the [two-pole rival](../../LAW-0388-handoff.md) with weights $(w,1-w)/3$ at masses $\sqrt u,\sqrt v$, and the unit-mass pole of weight 1/3. Here $u=.562002588989$, $v=1.57077962955$, $w=.565813461845$. For the exact values let $r_1=3[G(1)-1]$, $A=r_1/(4(2r_1-1))$, $B=A-5/4$, take the roots of $s^2-As+B$, and $w=(v-1)/(v-u)$. The rival matches total weight, the next two s moments and z=1. At z=2 its response is larger by .0000377427335.

$$ P_c=\int e^{-Rm}d\nu,\qquad Q_c=\int(1+Rm)e^{-Rm}d\nu .$$

For the probability $3d\nu$ the mean mass is .967687511260, mean squared mass one. Convexity and support give $e^{-.967687511260\ldots R}/3\le P_c\le e^{-R/2}/3$. Use the exact mean for the inequality. The same Jensen step with squared mass applies to positive Laplace kernels in s. Force and instrument functionals need their own test.

## Asymptotics with a finite error bound

Set $m=.5+y$. The density is $(8\sqrt2/(3\pi))\sqrt y\,g(y)$, with $g=\sqrt{(1-y^2)(1+y/2)}/(1+2y)$ on [0,1], zero above. On the entire positive half-line
$$1-7y/4\le g\le1-7y/4+4y^2.$$
Square the lower bound only through 4/7, where it is positive. For the upper use $\sqrt{1+y/2}\le1+y/4$ and multiply through by the positive denominator. [Z3](gates.log) checks the polynomial inequalities. Integrating the two bounds gives, with $C=(4/3)\sqrt{2/\pi}=1.06384608107\ldots$,
$$1-\frac{21}{8R}\le {P_c\over C e^{-R/2}R^{-3/2}}\le1-\frac{21}{8R}+\frac{15}{R^2} .$$
The leading force is $(C/2)e^{-R/2}R^{-1/2}$ by the same expansion. The competing tails start at .74967… and one in mass. The ratio to the leading potential term is .805 at R=10 and .940 at R=40. Fitting only the leading power at moderate R would bias the inferred edge.

|R|Spring $P_c$|Pair $P_c$|Unit pole $P_c$|Spring / pair|Spring $Q_c$|Pair $Q_c$|3σ target on Q|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|.130680|.130449|.122626|1.002|.249043|.249056|4.51e−6|
|6|.0025584|.0021779|.0008263|1.175|.0132782|.0122110|3.56e−4|
|10|.00018238|.00010518|.00001513|1.734|.0013328|.00089633|1.45e−4|
|20|4.804e−7|5.808e−8|6.871e−10|8.271|5.953e−6|9.289e−7|1.67e−6|
|40|8.150e−12|1.788e−14|1.416e−18|456|1.829e−10|5.542e−13|6.08e−11|

Last column is the combined one-standard-deviation error in units of the Newtonian force, for expected 3σ separation of two fixed predictions. It includes calibration, baseline, geometry, systematic effects and L uncertainty. It does not assume unit power in an actual detection test.

**Best separation for constant fractional force noise.** Write $\Delta Q=Q_{c,\rm band}-Q_{c,\rm pair}$ and $H=\int m^2 e^{-Rm}d(\nu_{\rm band}-\nu_{\rm pair})$. Then $\Delta Q'=-RH$. The fourth-order operator $(\partial_R+\sqrt u)^2(\partial_R+\sqrt v)^2$ applied to H gives a strictly positive integral over the band because it annihilates the rival and multiplies the remaining integrand by two squares. Each first-order factor is differentiation conjugated by a positive exponential. Four applications of Rolle's theorem bound H by four real zeros counted with multiplicity. H(0)=0 is simple with [certified positive derivative](edge.log). H is eventually positive from the lighter lower edge. Its positive zeros therefore have even total multiplicity, at most two. The sign brackets (1.04350,1.04352) and (5.72456,5.72458) give both. Since $\Delta Q$ vanishes at zero and infinity, comparing the extrema proves a global absolute maximum of **.001073254 ± .000000001** at **5.72457 ± .00001**. The other extremum is about −.00001364. The midpoint enclosures allow Taylor error $4\times10^{-10}$ using $|\Delta Q''|\le\int m^2|Rm-1|e^{-Rm}d(\nu_1+\nu_2)\le2/3$.

A point experiment with independently known L could scan 5–10 L for separation, then 15–40 L to test the power law. At L=50 μm these are .25–.50 mm and .75–2 mm. The latter requires much smaller errors. Use a stationary conducting shield, reverse the source modulation, vary the gap and measure null harmonics to constrain electrostatic and Casimir-related backgrounds. Extended plates need the integrated kernel. A free gain or unknown L requires multiple separations. At 50 μm the ideal Lee-like harmonic gap between these two predictions requires about .000527 fN m precision, well below the reported .0395 fN m.

## Time and interacting thresholds

Remove the common massless zero-momentum impulse t. For point spatial momentum zero the remaining signal is $\int h(m)\sin(mt)/m\,dm$ in natural units t measured in L. Expand at both endpoints using $\int_0^\infty y^{1/2}e^{ity}dy=e^{3\pi i/4}\Gamma(3/2)t^{-3/2}$ with Abel damping and smooth cutoffs. The interior integrates by parts. This gives
$$t^{-3/2}\left[2C\sin(t/2+3\pi/4)+{\sqrt6\over3.375\sqrt\pi}\sin(3t/2-3\pi/4)\right]+O(t^{-5/2}).$$
The envelope has this power, not a pointwise relative error at interference zeros. At t=100 the exact massive impulse is .001906 against −.14294 for the pair. The latter beats indefinitely in the ideal lossless model. Finite chains recur, and instrumental dephasing, damping and momentum spread can imitate continuum decay. A controlled resonator array can test the mathematical transfer without asserting that laboratory gravity has this port.

For a Hermitian boundary cubic $g\phi^3/3!$, assume ordinary continuum Feynman quantization, positive spectral states and a calibrated timelike probe. The two-body cut of the self-energy in positive absorption convention is $g^2 I(S)/(32\pi)$, where
$$ I(S)=\iint {\sqrt{(S-u-v)^2-4uv}\over S}\,1_{\sqrt u+\sqrt v\le\sqrt S}\,d\sigma(u)d\sigma(v),\quad d\sigma=\delta_0+d\nu_s .$$
This follows from two-body phase space and identical-particle symmetry. It is the positive sum in the perturbative optical theorem. For $.25<S<u_{\rm pair}$ only massless–massive channels add to one, giving $I-1=2\int_{.25}^S(1-s/S)\rho(s)ds$ for the spring and zero for both pole rivals. Near onset it grows as $8(8\sqrt2/(3\pi))(S-.25)^{5/2}/(15\cdot .25)$. At S=.5 [interval integration](edge.log) encloses the excess between .02804 and .02816. A combined σ below .00934 on I would discriminate the two hypotheses at nominal 3σ. This is a source-channel cut. The massless inclusive forward cross section still needs infrared treatment. Finite-order state positivity and an interacting asymptotic limit have not been proved.

## Certification

Set $s=1.25-\cos\theta$ and integrate the periodic average of $2\sin^2\theta\, f(\sqrt s)/(3s)$. For $|\Im\theta|\le.2$, $\Re s>.229$, $|s|<2.271$ and $|\Im\sqrt s|<.22$. The absolute integrand is bounded by $200e^{.22|t|}$ for all functions used, including $R\le40$. Shift the Fourier coefficient contour to either strip edge. Summing nonzero multiples of n gives quadrature error at most $400 e^{.22|t|}/(e^{.2n}-1)$. The code adds this radius to the Arb sum. The cut instead uses 16,384 interval cells with $s=.25+(S-.25)x^2$. No claim of interval certification for measured data, force-template interpolation or random draws.
