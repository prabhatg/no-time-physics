# What a spectrum can predict about changes of length

[Initial protocol](plan.md) · [Predictions](response.py) · [Independent displaced evaluator](displaced.py) · [Predicted values](pred.dat) · [Errors](displaced.log) · [Finite proofs](Scale.lean)

## The energy budget

Take an open, fixed-site, fixed-charge chain. The [Hamiltonian components](chains.py) are inherited from LAW-0330. T is hopping, V electric energy after Gauss elimination and M staggered occupancy. The U(1) chain uses half filling with the alternating background of the parent. For SU(2) keep the null space of total color Casimir, check invariance of T,V,M and keep this space fixed during strain. In the joint system use their tensor sum, with no direct color to electric conversion. Length L is the physical span divided by its reference value. Site spacing is $\sqrt2 L/n$ in chain units. Use radians and $\hbar=k_B=1$. The input is

$$H(L)=T/L+LV+mM,\qquad E(L)=U(S,L)+\Lambda L+D/L+B.$$

U minimizes mean matter energy at fixed entropy S on the positive-temperature branch. This follows by nonnegativity of relative entropy against the Gibbs state of the same S. Λ is a constant vacuum density in this one-dimensional cell, unrelated numerically to cosmological Λ. D can represent a compact spectator with gradient energy and spatial winding, $D=2\pi^2 f^2 w^2$ at unit reference span. It is a separate support, absent from the open chain. Treating D as adjustable spends a continuous modulus. A fixed modulus and integer winding need not realize the required D. B is an unobserved conserved rest contribution. No kinetic normalization for the geometry follows from these terms.

At L=1 let $A=V-T$, $a=\langle A\rangle$. Equilibrium calibration fixes two mean quantities, $E=E'=0$. Since $U'=a$, this requires $2D=a-U-B$ and $2\Lambda=-a-U-B$. In the first test B=0. The zero of total energy is a hypothesis. It is not measured by spectroscopy.

## Restoring curvature and a global obstruction

With β the inverse temperature, define the real static susceptibility by the Kubo inner product of centered observables, $\chi(X,Y)=\beta\int_0^1{\rm tr}(\rho^s\delta X\rho^{1-s}\delta Y)ds$. Spectrally the coefficient for an ordered pair i,j is $(p_i-p_j)/(E_j-E_i)$, with limit $\beta p_i$ at equal energies. Use the full degenerate block. Set $v={\rm Var}(H)$, $d={\rm Cov}(H,A)$. Constant entropy gives $\beta'=-\beta d/v$ if v>0. Hence

$$K_S=E''(1)=-m\langle M\rangle-B-\left[\chi(A,A)-\beta d^2/v\right].$$

The bracket minimizes $\chi(A-zH,A-zH)$ over real z and is nonnegative. A fixed-temperature comparison uses free energy and keeps the whole susceptibility. Frozen level populations keep only transitions between unequal energies. Consequently $K_T\le K_S\le K_{\rm pop}$. This distinction matters for isolated experiments. A unitary ramp alone generally preserves populations instead of tracking a fixed-entropy Gibbs state. Compare the related response distinctions in [Chiba, Asano and Shimizu](https://arxiv.org/abs/1911.02456).

**The massless obstruction is global.** Set B=m=0. The reference Gibbs state remains an admissible trial density matrix for every L. Then

$$L E(L)\le\langle T\rangle+D+L^2(\langle V\rangle+\Lambda)=0.$$

Both coefficients vanish by equilibrium. Thus the reference is a global maximum or tied, including zero-curvature cases. The argument extends to a product cell at fixed total entropy. It requires a fixed Hilbert space, the two specified powers of L and the stated background prescription. [Scale.massless_global](Scale.lean) checks the step from the variational inequality to the sign.

## What can evade it?

Take one occupied mode of a two-site Hamiltonian with hopping t and mass m, no electric term. Write $e=\sqrt{t^2+m^2}$ and $p=\tanh(\beta e)$. At fixed entropy the polarization p is fixed. With B=0 the calibrated energy is

$$E(L)=\frac{p}{2eL}\left(\sqrt{t^2+m^2L^2}-e\right)^2,\qquad K_S=p m^4/e^3.$$

This is a strict minimum for nonzero mass and positive β, flat at zero mass. For independent two-state factors with one occupation per factor and common mass, the frozen result adds. The loss on re-equilibrating at fixed total entropy is at most $\beta{\rm Var}(A_{\rm diag}+H)$, using the trial projection coefficient −1. Independence makes that bound $\sum_i\beta m^4{\rm sech}^2(\beta e_i)/e_i^2$. Each difference is positive because $\tanh x-x\,{\rm sech}^2 x$ vanishes at zero and has derivative $2x\,{\rm sech}^2x\tanh x>0$. This argument does not assume independence for the constrained chains.

With the two-site U(1) electric term, write its nonscalar part as $g\sigma_z$, $g=\sqrt2/16$, $t=8g$. For $u=m/g$ the sign polynomial is $u(u+1)^3-64(3u+4)$. Its unique positive root lies between five and six. [Two-state controls](records.log) give K=−.05387 for m=.3 and +.47754 for m=1 at β=1.2. Mass alone does not guarantee a restoring response.

## An offset that defeats the simple prediction

Add B to a baseline with zero spectator rest energy. Both supports shift by −B/2. The residual is exactly $-B(L-1)^2/(2L)$. All matter gaps and Gibbs weights are unchanged. K shifts by −B. Taking B=2K reverses the sign in all 48 tests and keeps D positive. Negative B requires an allowed negative offset, such as an unconstrained energy counterterm. A positive added rest energy already suffices to destabilize a positive K. At a stationary zero, a regular length reparametrization preserves the sign of K by a squared Jacobian. Its numerical magnitude depends on the length coordinate.

A lapse imposes an additional restriction. For action $\int[I\dot L^2/(2N)-N E(L)]dt$, varying N sets $I(dL/d\tau)^2/2+E=0$. A strict zero minimum and positive I exclude small nonzero oscillations on that shell. Our dynamic experiment supplies mechanical preparation energy, time and inertia. The constraint applies at the mean level here. A negative gravitational kinetic term would change the stability argument. This study derives a static matter response and tests an open mechanical implementation. It does not solve Einstein constraints.

## An observable insensitive to all three backgrounds

In the specified physical length coordinate,

$$J=\left.\frac{d^3}{dL^3}\big[L E(L)\big]\right|_1=E'''(1)+3K_S.$$

The third derivative annihilates every unknown support term because multiplication by L gives a quadratic polynomial. The same cancellation works at finite separation for the antisymmetric four-point stencil with weights $(-1,2,-2,1)/(2h^3)$ at offsets $(-2h,-h,h,2h)$. Apply it to L times the **total reversible work from the center**. Subtraction of initial energy adds only a linear term. This is a pressure-work experiment, separate from gap readout.

Predict J entirely at the reference point. Define $F(L,b)=(S-\log {\rm tr}\exp(-bH(L)))/b$. At the entropy solution $F_b=0$ and $F=U$. The tangent derivative of $F_b$ vanishes there as well. Consequently replacing the exact b(L) by its tangent changes F only at fourth order. Insert $b=\beta(1-d(L-1)/v)$ in a four-block upper triangular exponential. Its first block row gives Taylor coefficients through degree three by matrix multiplication, including noncommuting insertions. Subtract the reference ground energy as a fixed scalar for conditioning. Form $6(F_2+F_3)$ for J. The [independent evaluator](displaced.py) instead diagonalizes each strained Hamiltonian, solves for b by scalar root finding and differences energies using h=.02 and .01 with Richardson correction. The methods share chain matrices, equilibrium inputs and the target entropy.

All 48 cases at n=4,6, m=0,.3,1,3 and β=.5,2 in the two separate and one combined sector pass. Maximum normalized errors are $2.36\,10^{-8}$ for K and $1.23\,10^{-7}$ for J against .0002. All 24 massless or m=.3 cases have negative K. The 24 heavier cases have positive K. Only 18 are positive isothermally. Replacing just the ordered three-insertion cumulant by its equal-time counterpart misses the tolerance in all 48 and changes the sign of J in 12.

For the [thermal switch](transfer.md) the four-work estimate at h=.02 is .0420082 against .0420117. With independent work noise of SD $10^{-8}$ per setting the SE is .00198, rising to .01581 at h=.01. A new support $0.1(L-1)^3/6$ passes calibration through K and shifts J by .1. It falls outside the prescribed background class. The held-out reading can distinguish it, while force and gap calibration at a single length cannot.
