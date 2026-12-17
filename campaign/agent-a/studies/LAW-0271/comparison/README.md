# The expansion comparison on a full time interval

**The kinetic obstruction follows on the entire interval if the survival and stress assumptions hold.** The critical physical question is whether a massive particle population obeys those assumptions after the chosen handoff. A short field response cannot establish them for the rest of the evolution.

[Design](design.md) · [Lean source](Continuous.lean) · [Axiom output](Continuous.log) · [Parent inputs and numerical bounds](../../LAW-0270/barrier.md)

## Change of variable

Start from the parent equations, with S=a⁴ρ/ρᵢ, x=a²−1 and H/Hᵢ=√S/a² in an expanding flat model. Use dimensionless proper time t=2Hᵢ Δt and h=√S. Then x′=h. Let U be the actual **squared** comoving radial survival fraction. W denotes the comparison profile, called U in the parent derivation. With constant particle mass, initial rest fraction J, nonnegative extra stress trace and loss ceiling γHᵢ per particle, the input inequalities become

    h(0)=1,  x(0)=0,  U(0)=1,  h>0
    x′=h,    4h² h′ ≥ J² U,    U′ ≥ −γ U.

Here 2S dS/dx=4h² dh/dt. The factor of two in the time definition cancels the factor from squaring the survivor count. These are local differential hypotheses on every point of [0,T]. They permit time-dependent loss, injection and momentum redistribution. The conversion of the physical equations to these hypotheses is analytical.

## Lean result

The proof defines a derivative by continuous extension of the divided difference at the evaluation point. It uses ordinary two-sided derivatives, so functions defined only on the physical segment must have extensions differentiable at both endpoints. It assumes no bound on the rate of change of the derivatives. The compact interval maximum principle in Release.increasing and Release.compare is derived by adding an arbitrarily small positive linear tilt. Derivative addition, multiplication and the integrating factor are checked directly.

The input scalar profile is positive, W(0)=1, W′=−γ W on the real line. The usual W(t)=exp(−γt) has these properties. Lean derives W(t)W(−t)=1 and U(t)W(−t)≥1, hence U≥W. It then proves h nondecreasing and, for every pair of ordered times in the interval,

    4γ h³ + 3J² W   is nondecreasing.

If h(T)≤2, then x(T)≤2T, so for x(T)≥X≥0 one has W(T)≤W(X/2). Otherwise S(T)≥4. Release.shift therefore gives

    ln S(T)/4 ≥ min{ln 4/4, ln[1+3J²(1−W(X/2))/(4γ)]/6}.

Release.releaseTime derives X=7055 from ρᵢ/ρ(T)=50,000,000. Release.mapped also feeds the common entropy factor Z≥b>0 and radiation constraint A(1−V)≤DZV into the result. For A>0, D≥0, V≥0 and a nonnegative prelude the total mapped shift is bounded below by the expression above plus ln[bA/(A+Db)]/4. L in the proof requires monotonicity on positive arguments and the square and cube identities only.

This is a conditional theorem. The profile and logarithm are characterized by the specified scalar laws. Identifying the conventional exponential and natural logarithm with these laws, estimating γ, determining the light-gas pressure, and assigning J to field modes are external to this Lean file. The [numerical inputs](../../LAW-0270/light.log) and their ideal-gas assumptions are unchanged. A common rescaling of time and inverse rates leaves the dimensionless comparison unchanged. No absolute clock or length has been derived.

Run bash replay.sh with the parent Lean and Mathlib 4.19.0 setup. The optional --skip-lean checks the stored axiom output only.
