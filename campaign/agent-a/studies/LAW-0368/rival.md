# What can evade the static positivity test?

[Independent plan](rivalplan.md) · [Standard-library evaluator](rival.py) · [Exact output](rival.log)

I was given the zero-frequency GR angular kernel and the proposed passivity objection. I used a separate contraction with rational stress components. These tests concern an inferred static interaction energy. Arrival times from an imposed source by themselves need not measure that energy.

## Sharp error bound and best positive rival

Use signature (−+++), wave vector along z, with $T^{z\mu}=0$ by conservation. Define $e=T^{00}$, $\tau=T^{xx}+T^{yy}$,

$$
 p=(e+\tau,T^{xx}-T^{yy},2T^{xy}),\qquad
 n=(\tau,2T^{0x},2T^{0y}).
$$

For two such modes, in units where rest dust self-attraction is 1/2,

$$
 K(T,S)=T^{\mu\nu}S_{\mu\nu}
 -\tfrac12 {\rm tr}(T){\rm tr}(S)
 =\tfrac12(p_T\cdot p_S-n_T\cdot n_S).
$$

The opposite unit-energy beams give $K_{++}=K_{--}=0$ and $K_{+-}=4$. Their difference has quadratic form −8. Any positive semidefinite attraction residue with maximum absolute entry error $\epsilon$ has $0\le -8+4\epsilon$. The lower bound **2 is sharp** even with the entire dust row fixed. One scalar with charge $(e+\tau)/\sqrt2$ gives beam entries 2 at every angle. It fits the whole dust calibration and reaches that bound. For the 12 unit directions given by integer points of radius 5, plus dust, all 169 ordered pairs were checked.

One does not need negative-energy beams. Modulate counterpropagating positive streams with opposite small cosine perturbations about equal positive baselines. The resulting signed test mode is pure current. The streams are stationary conserved external stresses in this plane-wave idealization. A periodic domain requires subtracting or separately supporting the homogeneous component. Assume weak fields at each nonzero q before taking any long-wavelength limit. Actual emitters, mirrors and finite beams add stresses. A measurement with no access to the difference mode has not tested the bound.

## Rival 1 · Separate sources and detectors

For external sources take the six real scalar charges $(p,n)/\sqrt2$ and for detectors $(p,-n)/\sqrt2$. Positive free massless scalar mediators with energy $|\nabla\phi|^2/2-J\phi$ per channel give the complete desired source-to-detector block upon minimizing the energy. The full attraction matrix is a Gram matrix. Even reciprocity of the cross response holds. The beam self-entry **within** a family becomes 5. The unit dust charges are identical in both families. This alternative costs species-dependent vertices and a preferred frame. Calibrate same-species interactions or swap the same physical carriers through both roles. Independent emitters and receivers without that test leave the obstruction open.

## Rival 2 · Finite wavelengths and contact terms

Let the measured attraction be the negative Hessian of minimum energy times $z=q^2$. Keep free massless scalars coupled to $p/\sqrt2$. Add three unit-gap independent oscillators X and include the local energy density, in fixed reference units,

$$
 \tfrac12(X^2+\Pi_X^2)
 - X\cdot P(-\nabla^2)n/\sqrt2+B n^2/4.
$$

At fixed external stress the oscillator Hamiltonian is bounded below. Minimizing gives the coefficient $z[P(z)^2-B]$ multiplying $n_T\cdot n_S/2$ in the attraction. The oscillator contributes positive susceptibility. The last direct source term contributes a regular repulsion. Take $B=625$ and interpolate a degree-four polynomial with values $24,20,15,7,0$ at inverse wave numbers $7,15,20,24,25$. This matches **every angular pair exactly at all five scales**, including the self-entries. At inverse wave number 50 the error on a beam diagonal is at least $5(1-625/2500)/2=15/8$. The exact held-out error is larger. In the true residue limit the maximum error tends to 5/2. Here $B\ge1/q_{\min}^2$ is necessary for an exact finite fit in this ansatz.

More generally, if normalized attraction is $A(q)+q^2 C(q)$ with $A(q)$ positive semidefinite and $\|C(q)\|_{\rm op}\le M$ on the two-beam basis, the unit difference has GR eigenvalue −4. Entry error is at least $\max(0,2-q^2M/2)$. Boundedness with unknown M alone cannot certify a finite wavelength. This rival uses five fitted vertex coefficients, a contact strength, high spatial derivatives and externally prescribed Fourier sources. Its contact responses disappear for disjoint compact supports. The high derivatives have no demonstrated stable completion with dynamical matter. No naturalness claim is made.

## Rival 3 · Positive energy with source-dependent constraints

Take the same three attractive p scalars and three independent electric fields of energy $\int |E|^2/2$ subject to $\nabla\cdot E=n/\sqrt2$. At nonzero q the minimum field energy is $|n|^2/(4q^2)$ by longitudinal projection. This **positive energy** produces the entire negative part of the attraction. It matches all tested entries at every wavelength. The constraint depends on the source, so the common-domain linear Hamiltonian argument fails. After elimination the direct source term is singular. A negative static eigenvalue need not signify a propagating negative-energy excitation.

This last construction prescribes charges for static profiles in a selected transverse plane. Conservation of arbitrary time-varying pressure charge is not implied by stress conservation. Rotating the wave vector relative to the fixed apparatus or changing the source in time tests the extension. The rival establishes a static degeneracy only. A universal causal dynamics, two radiative tensor polarizations and backreaction remain open. The same records remain compatible with a fundamental metric.

**Disposition.** The sharp obstruction holds for identical sources and readouts in the actual positive pole. Finite resolution needs independently bounded contacts or separated-support tests. Source-dependent constraints and unmatched carriers invalidate broader uniqueness claims. The evaluator compares static kernels analytically and uses no measurement data.
