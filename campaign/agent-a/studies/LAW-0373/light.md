# Resolved scalar emission from a recoiling two-photon decay

[Forecast and extensions](lightplan.md) · [Tensor and rate checks](light.py) · [Log](light.log) · [Prior UV coefficient](../LAW-0372/spin.md)

I received the preferred stress coupling and proposed parent vertex. I derived the scalar amplitude before the grid tests. The signed projection came after those tests, and a first numerical tensor comparison motivated the subsequent symbolic identities. This is a tree calculation in the supplied matter action, with canonical external states and ideal momentum reconstruction. It is a distinct observable from the virtual logarithm.

## Which decay?

In signature +−−− take a canonical real scalar S of mass M at rest in the preferred frame, Maxwell theory, and interaction $-c S F_{\mu\nu}F^{\mu\nu}/4$. Here c is the decay coupling. Set light speed and ℏ to one. Couple the canonical massless χ through $g\chi(T^{00}+\sum T^{ii})$ using **all** the matter stress. In particular the Maxwell stress is multiplied by 1+cS. This fixes the contact $gcS\chi(\mathbf E^2+\mathbf B^2)$. No new direct coupling of χ is needed.

Scale momenta by M. Label photons k,l with transverse unit polarizations e,f. The missing momentum q is inferred by recoil from $p=k+l+q=(1,0,0,0)$. Require positive missing energy and zero missing mass. Put
$$
 t=2k\cdot q,\quad b=2l\cdot q,\quad s=2k\cdot l=1-t-b,\quad u=t+b,\quad y=t/u,\quad z=y(1-y).
$$
Thus $E_k/M=(1-b)/2$, $E_l/M=(1-t)/2$, $E_\chi/M=u/2$. An invisible graviton can give exactly this missing mass. Use the angular distribution to discriminate.

## Tensor before projection

Write $D=(k\cdot l)(e\cdot f)-(k\cdot f)(l\cdot e)$, with Born amplitude $cM^2 D$ up to common phase. For the Maxwell stress define $F(k,e)=ke^T-ek^T$, $X=F(k,e)\eta F(l,f)^T$, $C(k,e;l,f)=X+X^T-\eta\,\mathrm{tr}(X\eta)/2$. With $h=k+l$ the tree stress insertion stripped of $cM^2$ is
$$
 T=C(k,e;l,f)+\frac D u[p h^T+h p^T-\eta(p\cdot h-1)]
 +\frac{C(k,e;-K,J)}{t}
 +\text{second photon emission},
$$
where $K=k+q$, $J=(l\cdot K)f-(f\cdot K)l$. Only the last fraction is repeated with the photon labels interchanged. The parent denominator is $h^2-1=-u$. Every photon vertex annihilates a longitudinal polarization and $K\cdot J=0$. The sum also obeys $q_\mu T^{\mu\nu}=0$. Omitting the first term leaves an electromagnetic gauge-invariant but stress-nonconserving amplitude. At t=.2 and x=s/(1−t)=.5 the omitted contact leaves a largest absolute stress Ward residual of .0894427.

Choose l along negative axis 3, k in plane 13 with $k_3=x-(1-b)/2$, $k_1=\sqrt{tx(1-x)}$. Each photon has one transverse polarization in that plane and one along axis 2. For the scalar the contraction is the ordinary matrix trace. Mixed polarizations vanish and both diagonal amplitudes divided by $gcM^2$ are
$$
 A=\frac{su}{2tb}-\frac{s^2}{u}=\frac{s}{2uz}-\frac{s^2}{u}.
$$
The two contact entries are $\pm tb$. Their difference cancels the polarization splitting between the photon emission graphs. At fixed interior x, $4t^2 A^2\to x^2$. After using the limiting intermediate energy M/2 this reproduces the shape $16x^2$ in the previous photon loop. The real pole remains. Neither the total integral over t=0 nor the soft integral at u=0 is an infrared-safe branching ratio. For instance at t=b the limit of 2tA is one.

The transverse traceless (TT) tensor comparison uses a plane normal to q with basis R in the emission plane and Y along axis 2. Contract with $(RR^T-YY^T)/\sqrt2$ and $(RY^T+YR^T)/\sqrt2$. The first gives both diagonal entries $(1+s^2)/(2\sqrt2 u)$, the second gives opposite mixed entries $\pm(1+s)/(2\sqrt2)$. The polarization sum is $(1+s^4)/(2u^2)$. The [code](light.py) checks these results at generic kinematics by clearing denominators and reducing exact polynomials modulo $k_1^2-tx(1-x)$. The stress Ward test uses this same symbolic reduction. The ordinary tensor energy spectrum has the familiar $[1+(1-u)^4]/u$ shape after angular integration. Compare the gauge channel in [Mukaida and Tsuji](https://arxiv.org/abs/2609.01480). No priority claimed.

## Rate and finite bins

Integrated over overall orientation, $d\Phi_3=M^2dt\,db/(128\pi^3)$, $\Phi_2=1/(8\pi)$. These follow by splitting off a two-body decay into l and K and integrating the azimuth in the K decay. The 1/2! symmetry factor cancels against the Born width $c^2M^3/(64\pi)$ with polarization sum 1/2 in the stripped units. The labelled Dalitz density relative to Born is
$$
 \frac{M^2}{16\pi^2}\left[g^2 4A^2+\frac{1}{f_{\rm grav}}\frac{1+s^4}{u^2}\right]dt\,db .
$$
The second term assumes the 0371 normalized tensor action with $1/f_{\rm grav}=8\pi G_N(1-a/2)$. Its final state is orthogonal to χ. At x in [.25,.75] and t in [.001,.002] the integral of $4A^2dt\,db$ is 67.32306, .99431 of the leading collinear integral. Doubling only the contact through an independent scalar probe changes that rate by a fraction $1.87\times10^{-11}$. A physical cut must remain above line widths, finite formation and resolution scales. The perturbative rates require a small emission probability in the selected bins.

## A signed measurement without extrapolating to zero angle

Sort the photons so $y=\min(t,b)/u$ and include the factor two from ordering. Use $.25<u<.75$ and the y bins bounded by .02, .05, .15, .30 and .50. All soft and collinear boundaries are excluded. The event weight is $w_j z^2$. Solve $\sum_j w_j\int_j z^n dy=\delta_{n0}$ at $n=0,1,2,4$. The code solves with fractions. The weights are approximately 76.728, −19.187, 5.453 and −1.005.

Allow an arbitrary equal diagonal deformation $D(u)$ and opposite diagonal additions $\pm d(u)tb$, including a scalar parent improvement or local scalar contact. For real amplitudes the weighted scalar kernel before w becomes
$$
 [s/u+2z(D(u)-s^2/u)]^2+4d(u)^2u^4z^4 .
$$
The same cancellation holds with modulus squares. Only the constant survives. The TT term is removed by the n=2 condition. Since $dt\,db=u\,du\,dy$, the signed event sum divided by the Born count has expectation
$$
 \frac{g^2M^2}{8\pi^2}\int_{1/4}^{3/4}\frac{(1-u)^2}{u}du=
 \frac{g^2M^2}{8\pi^2}(\log 3-3/4).
$$
This is a subtraction of measured bins. It is not a probability for a single preparation. The large test contact $D=7+u$, $d=2-u$ changes the unweighted integral from 16.729 to 69.209, leaving the weighted integral at .34861229. An added equal term $z^2$ violates the assumed shape and changes the result to .34882496. Uncorrected efficiency variation can also defeat the projection. The bin cuts remove the soft boundary for the leading real event. Virtual corrections, unresolved extra emission and detector-inclusive definitions beyond this order are open.

For an ideal independent Born exposure N and negligible denominator uncertainty, divide the variance of the weighted ratio by $g^2M^2/(8\pi^2 N)$. This gives $.18218047+(4/a-2)\,.01063157$ for minimal scalar and untagged tensor radiation. The program checks the scalar second moment by integrating the square of the weight against the event density. The tensor term uses $\int w^2z^4dy\int(1+s^4)du/u$. A scalar-only signal-to-noise ratio of five requires $2959/(g^2M^2)$ Born trials. At $a=9.19128\times10^{-7}$ the untagged exposure rises to $7.515\times10^8/(g^2M^2)$. Ordinary gravity cancels in the mean but dominates the fluctuations. No realistic sensitivity or detector construction follows.
