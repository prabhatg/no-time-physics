# A finite decay comparison

[Forecast](protocol.md) · [Finite projection plan](finiteplan.md) · [Fermion amplitude](ferm.md) · [Photon and tensor amplitudes](light.md) · [Massive tensor control](tensor.md)

## Experiment and common action

The [0372 logarithm](../LAW-0372/bridge.md) is not a flight-time observable. Use the *same on-shell vertex* in a different process. Prepare one neutral spin-zero parent S of mass M at rest relative to a preferred foliation in a cold flat laboratory. In 3+1, +−−− and c=ℏ=1 take free canonically normalized fields, a light Dirac species ψ, Maxwell field and extra massless scalar χ. Add
$$
 -Y S\bar\psi\psi - C S F^2/4 + g\chi (2T^{00}-T^\mu{}_\mu),
 \qquad g^2=2\pi G_N a .
$$
T is the symmetric Hilbert stress of **all** matter, including the two interactions. Its conservation on shell requires radiation from the parent, both daughters and contact terms. A free canonical tensor couples to stress with squared coupling $8\pi G_N(1-a/2)$ on the 0371 branch. Use outgoing waves and a zero-temperature initial vacuum except for the prepared parent. At this order the positive massless pole between conserved stresses fixes the radiation sum. There is no need to continue an individual virtual gravity line off shell. We assume minimal metric matter, narrow width, massless daughters unless explicitly varied and lowest order in the parent and gravity vertices. No ordinary gauge interaction of the fermion is required. Photons are read by a separately specified apparatus. Preparing and collecting neutral fermions would require additional interactions.

Normalize separately to each ordinary two-body width, equivalently use the leading branch count per fixed number of prepared parents. A total sample has the two different branching fractions. The comparison below uses equal *effective* exposures in the two samples. The two-body event gets score zero. Before recording a trial fix the mass, preferred rest frame, reference momentum standard, cuts and weights. Each unselected trial contributes zero to the numerator. Every missing detection must be separately monitored or modeled since a missed particle is itself a background. With perfect reconstruction an unweighted selected fraction is the conditional decay probability at leading order relative to that channel. The signed observable is a difference of weighted means.

## A difference with a fixed sign everywhere

Let p and q be visible momenta, k the missing momentum, and put
$$
 s=(p+k)^2/M^2,\quad t=(q+k)^2/M^2,\quad
 w=s+t=2E_k/M,\quad u=1-w,\quad y=\min(s,t)/w,\quad z=y(1-y).
$$
Then $s=1-2E_q/M$, $t=1-2E_p/M$. Here u denotes the visible mass squared in parent units. [light.md](light.md) uses u for w. After full recoil and spin sums, the scalar densities per ds dt relative to the respective Born widths, in units $\mathcal G=g^2 M^2/(16\pi^2)$, are
$$
 D=u\left[\frac{1+u}{2wz}+3-\frac2w\right]^2,\qquad
 B=\left[\frac u{wz}-\frac{2u^2}w\right]^2 .
$$
The identical-photon factor cancels between numerator and denominator. Folding the two branches gives $ds\,dt\to 2w\,dw\,dy$. Direct subtraction gives
$$
 \boxed{D-B=\frac{u}{4z^2}\left[1+4z+(16w-12)z^2\right].}
$$
Since $0<z\le1/4$, the bracket is at least $1+z$. This is a strict inequality of the two normalized *scalar* densities on the open physical domain. The massless transverse tensor rates in units $\mathcal G_T=4(1-a/2)\mathcal G/a$ are $u(1+u^2)/w^2$ and $(1+u^4)/w^2$ respectively. Thus the sign of an unseparated raw difference is **not** protected. Tensor polarization norm is one. The [fermion tensor calculation](tensor.md) reproduces Barman et al. including the mass terms. The electromagnetic contact is essential for the Ward check. Changing fermion field variables moves inverse legs into the contact term and leaves the physical amplitude intact.

### Check against the collinear prediction

Select $h<s<2h$ on one branch, $1/4<x=(1-t)/(1+s)<3/4$. The other branch gives the same rate. The measured probability divided by two is $R_i$, here for scalar emission. In the collinear limit $16s^2(1+s)(D-B)\to4x(1-x)^2$. The x integral predicts $J=32h(R_D-R_\gamma)/\mathcal G\to11/48$.

|h|$R_D/\mathcal G$|$R_\gamma/\mathcal G$|J|
|---|---:|---:|---:|
|1/256|19.140395|17.170594|.24622518|
|1/1024|76.632030|69.163050|.23340562|
|1/4096|306.629938|277.161158|.23022484|

[Two integration variables](window.py) give agreement within the prescribed tolerance. At the withheld smallest h the error is .00105818. Combining $[8J(h)-6J(2h)+J(4h)]/3$ removes linear and quadratic terms and leaves error $7.26\times10^{-9}$. Adding $\pm(1+s+s^2)$ to the regular density keeps it under $1.3\times10^{-8}$ in this check. There is no extrapolation to a physical zero-width measurement. The scalar rate diverges there and the external-particle description requires resolution, formation length and perturbative controls, see [limitations](limits.md).

## A finite angular observable with no extrapolation

Use $1/4\le w\le3/4$, ordered y bins with edges (.02,.05,.15,.30,.50). Assign the event score $b_j z^2$ with coefficients (76.72790173, −19.18730152, 5.45279693, −1.00513220). The exact [rational solve](moment.py) uses $\sum_j b_j\int_j z^n dy=\delta_{n0}$ for $n=0,1,2,4$. Thus only the constant coefficient in the weighted polynomials survives. In particular massless tensor radiation cancels separately in each channel. An additive z-independent scalar amplitude at fixed w changes the linear and quadratic coefficients after squaring and weighting. An orthogonal amplitude proportional to z adds a fourth power. All three changes cancel. A general new amplitude need not have these forms.

With $W_i$ the sum of scores per Born exposure,
$$
 \frac{\langle W_\gamma\rangle}{\mathcal G}=2\int_{1/4}^{3/4}\frac{(1-w)^2}{w}\,dw=2(\log3-3/4),\quad
 \frac{\langle W_D-W_\gamma\rangle}{\mathcal G}
 =\frac12\int_{1/4}^{3/4}w(1-w)\,dw=\frac{11}{192}.
$$
In the candidate this gives a finite fifth reading of the [0372 chain](../LAW-0372/README.md),
$$
 \boxed{\langle W_D-W_\gamma\rangle=\frac{11G_N M^2 a}{1536\pi}
 =-\frac{11G_N M^2\alpha_1}{6144\pi}.}
$$
The ratio of the excess to the photon mean is $(11/192)/[2(\log 3-3/4)]$, independent of the total scale if the signal is nonzero. The individual means are .7545162440 and .6972245773 times the scalar factor. [Direct quadrature](moment.log) includes both tensor terms at two a values, independently of the photon reviewer's projection. The two finite integration rules here use the same derived formulas. The matrix checks in [ferm.py](ferm.py), [light.py](light.py) and [tensor.py](tensor.py) supply distinct validation. Lean verifies the polynomial identities, positivity and algebra of the moment conditions. The integrals and physics are separate.

## How this fails

* **Precision.** The two tensor second moments are .01399191 and .02126314 in their respective tensor units. Cancellation of the expectation leaves this counting variance. In a hypothetical 1 PeV parent at $a=10^{-5}$, $\mathcal G=2.66936\times10^{-33}$. The excess is $1.5293\times10^{-34}$. With independent Poisson exposure, negligible normalization error and no background beyond these two modes, a mean five times its standard deviation requires about $4.02\times10^{40}$ Born decays **per channel**. This is a sensitivity estimate, not an achievable experiment or significance claim. Worst-case angular efficiency errors in the tensor contribution alone can equal the signal at about $6.35\times10^{-7}$ relative. An illustrative fractional error proportional to z in the fermion channel needs slope .000395. Extra ordinary radiation is worse, see [limits.md](limits.md).
* **Mass.** At $m/M=.01$ a finite-mass tensor term alone contributes about .307 times the target for the same a, normalized to the massless Born width, growing to 4.90 at .02. It must be calculated and subtracted, along with the mass dependence of the scalar rate. The finite-mass examples retain $z(1-w)>(m/M)^2$ over the selected region. A boosted composite is not automatically a massless leg. [Improved stress](composite.md) can imitate an integrated spin weight.
* **Unknown vertices.** The C-odd derivative vertex in [ferm.md](ferm.md) multiplies the projected excess by $1+d^2$ while keeping the Born and forward tests. A higher angular contact also survives through a third moment. A nongravitational massless field coupled to the identical stress with an independent coupling reproduces these decay records. One can split the squared amplitude between two invisible species at fixed sum. This leaves the attribution to gravity unresolved without testing its orbital response. A kinetic correction can move a pole and alter phase space. The preferred perturbation must remain small compared to the resolved invariants.
* **Inclusivity.** Neither unresolved emission nor virtual corrections to a two-body event populate the selected ideal bins at the computed order. The separation from all three boundaries matters. Detector loss, extra soft quanta, ordinary gauge showering, non-asymptotic source and detector fields, and the infrared behavior of charged or gravitating states require further work. The derived rate is for a resolved leading channel, with a closed momentum budget at the vertex and a separate detector model. No complete all-orders inclusive apparatus calculation is claimed.

### Exploratory mass subtraction

The tensor term left after angular projection for a fermion of mass fraction μ is proportional to $\mu^4(1-4\mu^2)/w$ per dw (massless Born normalization). When the whole acceptance remains open, an extra weight $H(w)=w-1/(2\log 3)$ integrates this term to zero. The massless scalar contrast coefficient becomes $(11/192)(1/2-1/(2\log3))=0.002571272154\ldots$. [Quadrature](moment.py) checks both integrals. This loses most of the contrast, leaves the finite-mass scalar correction and does not cancel tensor noise.
