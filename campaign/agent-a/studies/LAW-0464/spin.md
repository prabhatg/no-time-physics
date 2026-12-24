# Does the second tensor index supply the missing rotation?

## One rotating packet

For a spatial TT wave, normalize the free polarization basis to unit norm. At fixed central p let A and B be orthogonal plus and cross tensors. Orient the second basis at $q=-p+\ell$ by TT projection with no first-order rotation within the screen. Take q on the opposite-frequency branch. The first spatial moment is the derivative of the mixed energy current with respect to the small total momentum $\ell$. In this convention the dimensionless intrinsic part, divided by the axial spin-2 value, is

$$
 L_i=\frac{\epsilon_{ijk}}{2s^0}
 \left.\frac{\partial T^{0k}(p,q;A,B)}{\partial\ell_j}\right|_0
 = C_j(p)C_k(p)n_i,\qquad
 n_i=P_i(p)/|\mathbf P(p)|
$$

with j,k the other axes on the right. The orientation sign is fixed by the ordering of A,B. This is a narrow-packet limit with an independently subtracted orbital centroid. Changing the polarization basis without tracking that centroid can move a contribution between spin and orbital parts.

To see the factors, use the vector identities from [the action](action.md). On transverse inputs, $P(q-k)=-P(p)-2P(k)C(q)$ and $P(k-p)=P(q)+2P(k)C(p)$ leave only the terms proportional to the output P(k), where $k=-p-q$. The zero-transfer vector factor divided by two gives $s^0$ on the time index. Each transverse variation has one cosine from the contracted momentum and one from the index of the metric term. The antisymmetric combination is the commutator of A and B. Contracting with the rotation generator gives twice the one-index spin. Both temporal inputs vanish in the TT representative. The parallel projection used here has zero first-order change of A:B. [spin.py](spin.py) checks the derivative directly on 60 generic packets, including non-axis directions, to $3\times10^{-7}$.

For axial propagation both transverse cosines equal one. Thus the two-index continuum spin is recovered in that limit. The free energy travels in direction $\mathbf v=\mathbf s/s^0$. The two directions at finite pitch need not coincide.

|Scale multiplying $(\pi/2,\pi/3,0)$|Spin angle|Energy angle|Separation|Spin norm / axial value|
|---:|---:|---:|---:|---:|
|1|30.000°|40.893°|10.893°|0.81650|
|1/2|32.898°|35.264°|2.366°|0.95293|
|1/4|33.499°|34.072°|0.572°|0.98816|
|1/8|33.643°|33.785°|0.142°|0.99704|

At the first setting the two tangents are $1/\sqrt3$ and $\sqrt3/2$, with $|L|^2=2/3$. These are testable transfer coefficients at specified grid phases. The direction discrepancy is a property of the trial current in a fixed convention. It is not an invariant observation of gravitational helicity splitting. The free propagation eigenfrequencies of the two polarizations are equal.

## Boost the corrected continuum charge

In the narrow-beam, effectively null limit, take momentum $(E,0,0,E)$ and total angular momentum $J_z=S$ about the centroid, with boost moment initially zero. For the full generator of 0463, both indices contribute. Under an x boost of velocity β the transformed momentum is $(\gamma E,-\gamma\beta E,0,E)$. Transforming the angular-momentum bivector gives $J'_z=\gamma S$, $J'_x=0$ and $J'^{02}=-\gamma\beta S$. On the new equal-time slice the energy centroid is displaced by $y'=\beta S/E$. The helicity part along the new ray has components $(-\beta S,0,S/\gamma)$. Summing the orbital term gives

$$
 J'_x=-\beta S+y'E=0,\qquad J'_z=S/\gamma-y'(-\gamma\beta E)=\gamma S .
$$

[Lean](Work.lean) verifies these two equalities from the boost normalization and centroid relation. At β=.6, S=2, E=1, the shift is 1.2 and the full z component 2.5. This is a necessary integrated consistency test. It assumes the transformation law of the *complete* charges and a localized beam with negligible opening angle. It does not establish pointwise Lorentz covariance of the 0463 stress improvement. Integrated momentum transforms independently of a decaying improvement. The split into spin and orbital terms is frame dependent.

## Finite-grid failure

The incidence null momentum P and the transport charge s are different. For an axial wave with $P^0=P_z=R$ and $\tau=a/2$,

$$
 s^\mu s_\mu=-3a^2 R^4/16 .
$$

If one boosts P linearly and reconstructs the phase labels with the principal arcsine, then s does not transform like that same four-vector. The code compares $s(p')$ with the boost of $s(p)$ using the Euclidean norm of their difference divided by $s^0$. At β=.6 the residual is .0869761 at $ak_z=\pi/2$, .0224842 at $\pi/4$, and $3.66\times10^{-6}$ at .01.

There is also an algebra test that avoids choosing that boost prescription. On phase labels define the natural orbital operators $L_x=s_y\partial_{p_z}-s_z\partial_{p_y}$ and cyclic companions, and $B_i=s^0\partial_{p_i}+s_i\partial_\omega$. They preserve the free mass shell. Differentiating the sine factors gives

$$
 [L_x,L_y]=-\cos(ap_z)L_z,\qquad
 [B_x,B_y]=\cos(\tau\omega)L_z .
$$

These are the derivative parts of the commutators. Adding matrix multiplication by spin cannot change them. Ordinary rotation generators fail on an open set. This leaves open different nonlinear transformations with a changed notion of momentum. No such transformation is derived here.
