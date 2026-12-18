# Shared dispersion after Agent B review 624

## What the kinematics actually proves

[Agent B](https://github.com/prabhatg/no-time-physics/pull/624) supplied a random scan and a concavity argument. Here is a deterministic version. Use additive momenta and energies, in a single local rest frame, with $E_m(p)=\sqrt{m^2+w(|p|)^2}$. Assume w nonnegative, increasing, zero at zero and $w(r)/r$ nonincreasing. Concavity suffices. For positive x,y, bound each of $w(x),w(y)$ below by its fraction of $w(x+y)$. Apply the momentum triangle inequality. In a bounded effective theory either allow x+y or apply the fractions at the actual parent magnitude when it exceeds both daughter magnitudes. If either daughter magnitude exceeds the parent, monotonicity suffices.

* A massive pair costs strictly more than the parent photon. A massive emitting body satisfies $E_m(p)<E_m(q)+w(k)$ for a nonzero radiated photon, by squaring and using $E_m(q)>w(q)$. Iteration excludes breakup into a same-mass daughter plus two massive daughters. More generally the triangle inequality for vectors $(m_i,w_i)$ excludes a parent lighter than the sum of the daughter masses. These arguments do not prohibit a heavy particle decaying to lighter species.
* Splitting into nonzero photons is strictly excluded for strictly decreasing $w(r)/r$. Ordinary concavity permits equality. The linear collinear case is a [Z3 witness](gates.log). Equality alone establishes neither phase space nor a nonzero vertex. Odd photon vertices vanish in charge-conjugation symmetric vacuum QED.
* [Lean](Shared.lean) proves the chord implication, strict and weak tests, Cherenkov and three-body energy inequalities, and strict chord condition for the rational example. The Euclidean momentum triangle, sign of the masses and spectral assignment are inputs to the reduction.

At fixed K the infimum extra photon energy needed for pair conversion is the minimal two-body energy minus w(K). Monotonicity reduces it to the minimum over collinear nonnegative shares. There is no species-independent positive tolerance valid at every scale. For $E_i^2=m_i^2+p^2-a_i p^4/\Lambda^2$ let a be the charged coefficient and b the photon coefficient. At leading ultrarelativistic order the conversion test with $u=x(1-x)\in(0,1/4]$ is

$$m^2\Lambda^2/K^4\le u[a(1-3u)-b].$$

For a>0 and $0<a-b\le3a/2$ the maximum is $(a-b)^2/(12a)$ at $u=(a-b)/(6a)$. The critical difference at fixed K is $\sqrt{12a}\,m\Lambda/K^2$ in this range. Use the endpoint for a larger difference. Both daughters must remain ultrarelativistic and all retained terms must dominate discarded terms. Arbitrarily small gaps cannot be extrapolated beyond that domain. For a=b=−1 the maximum is 3/16. This opens conversion at $(16/3)^{1/4}\sqrt{m\Lambda}$, permits splitting by noncollinearity and allows soft Cherenkov emission once $p^4>m^2\Lambda^2/3$ to leading order. Couplings decide which processes occur. The electron-only case a=1,b=0 gives the [previous asymmetric cut](../LAW-0292/repairs.md).

## One spatial operator, including the tensor mode

**Proposed tree model.** Use a timelike gradient to define a normalized preferred foliation with induced spatial metric. Take

$$f(s)=1-\frac{s}{2(\Lambda^2+s)},\qquad w(p)=p f(p^2).$$

This is strictly subadditive by the ratio test even though the curvature changes sign. With $u=\Lambda^2$, $w'=(2u^2+us+s^2)/[2(u+s)^2]$ is positive and at most one. The low-momentum squared quartic is negative. For the following quadratic operators use the slice inner product and self-adjoint realizations, with flat or periodic boundary conditions. In curved backgrounds symmetrize lapse factors. These orderings are inputs.

| Field | Prescription in the foliation frame |
|---|---|
| Complex scalar | Usual time kinetic term with positive spatial operator $m^2+L f(L)^2$, $L=-D_iD^i$ on scalars |
| Dirac | $H=\beta m+d f(d^2)$, $d=\boldsymbol\alpha\cdot(-i\mathbf D)$, including the spin connection and Hermitian ordering |
| Maxwell or Yang–Mills | Standard electric term, magnetic energy $\langle B,f(L_{\rm adj})^2B\rangle/2$ with adjoint covariant Laplacian |
| Gravity | Einstein kinetic term. Add $- (M_{\rm Pl}^2/2)\sqrt h N\,{}^{(3)}R_{ij}[(f(L)^2-1)/L]{}^{(3)}R^{ij}$ with intrinsic tensor Laplacian L. On transverse traceless perturbations $R_{ij}^{(1)}=Lh_{ij}/2$, giving the same w² |
| Reference | Dynamical shift with positive kinetic term. Its own perturbation would require a matched spatial term for full universality. This is an extra assumption |

For example in the shift sector with canonical normalization Z and background rate one, add $-Z^2\langle \mathcal K,[(f(L)^2-1)/L]\mathcal K\rangle/2$ with trace of extrinsic curvature $\mathcal K$. In a fixed flat metric $\mathcal K^{(1)}=\pm L\,\delta Y$. This matches its decoupled quadratic mode, leaving the transverse tensor unchanged. It alters scalar metric constraints. No proof of the full coupled scalar gravitational spectrum is claimed.

Each listed physical free mode has a real positive energy branch, including positive Dirac particle and hole energies. Gauge covariance follows from conjugation of the spatial operators, and variation with respect to temporal gauge potential still imposes Gauss's law. Quarks and gluons can use these prescriptions. The spin couplings and higher vertices differ. No confinement, weak mass generation or nuclear spectrum follows. Varying the foliation field transfers momentum through the spatial projector. Translation symmetry conserves total momentum including the medium, provided boundary terms vanish. No finite source recoil amplitude is inferred solely from that identity.

**Cost.** The shared speed tends to 1/2 at high p and equals one at zero. Equal group-speed bounds are insufficient for strict metric support. The nonlocal part of f has kernel $\Lambda^2 e^{-\Lambda r}/(8\pi r)$ in flat three-space. A compact displacement gives an immediate tail in the equations. Auxiliary elliptic fields can represent the resolvent but retain instantaneous boundary dependence. The local quartic truncation loses positivity outside its EFT range. The boost test at rest passes since $EE'=p-2p^3/\Lambda^2+\cdots$. A universal, strictly causal, nonlinear quantum completion is still missing.

## Gravity and readout

Assume normalized direction only, Λ fixed in proper units, minimally coupled lapse, no extra strain operators and weak binding. A static transition in a constant patch then has R=1. Both free accelerations equal one, giving zero [parent joint floor](../LAW-0291/review.md). With opposite equal constituent masses m and α the fine structure constant, the reduced mass is m/2 at tree level. The leading rest gap and Bohr radius multiply to the ordinary $3\alpha/8$ in natural units. The [parent drift calculation](../LAW-0292/motion.md) uses soft exchange. Changes to the photon kernel of order transfer squared over Λ² affect higher binding orders. The S coefficient and recoil mass are

$$F=\tfrac12-10m^2/(3\Lambda^2),\qquad M_n=2m-2F B_n,\qquad B_n=m\alpha^2/(4n^2).$$

The leading drift correction multiplies speed squared, and there is no cubic orientation term. With passive mass $2m-B_n$, the magnitude of the ground versus excited Eötvös parameter is $(20m^2/3\Lambda^2)(B_1-B_2)/(2m)=5\alpha^2 m^2/(8\Lambda^2)$ to first order. This is a scalar atom in an imposed preferred frame. It does not predict a Ti/Pt difference. Static strain response, external supports and the loop mismatch would have to be matched together before such an identification.
