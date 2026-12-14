# A classically stable vacuum with matched free spectra

This construction is an alternative 4D action. It borrows three mass scales from the failed torus and assumes the supergravity law in [the mechanism](mechanism.md). It neither embeds the torus nor solves the observed vacuum energy. All claims below use a local positive Kähler metric near the origin. For conventions see [no-scale vacua](https://doi.org/10.1007/JHEP11(2018)110) and [supergravity mass formulae](https://arxiv.org/abs/1609.08480).

## One field breaks supersymmetry

Take $u=U-1/2$, $Y=U+\bar U$ and six chiral fields $z=(T,X)$. Set

$$
K=-3\log Y-\kappa |u|^4+Y^{-a}\|z\|^2,\qquad
W=w+\sum_i \lambda_i X_i\sinh T_i .
$$

Here w explicitly breaks the original R symmetry. At $u=z=0$ the U auxiliary field has magnitude w in scaled units. Its Goldstino is absorbed into the massive gravitino. $|K_U|^2/K_{U\bar U}=3$ cancels the negative gravitational term for any w. With $\kappa=0$ both U directions are flat. For positive κ the two real squared masses become $h w^2$ with $h=4\kappa/3$. The full potential with $+\epsilon/Y^2$ in K instead gives $e^\epsilon w^2(-6\epsilon+4\epsilon^2)/(3+6\epsilon)$ at the target. The [numerical check](breaking.log) finds about $\mp 2\times10^{-5}$ for $\epsilon=\pm10^{-5}$ at w=1 and a nonzero slope. The stabilizing correction is chosen to leave the first three derivatives unchanged.

Writing $b=1-a$, expansion of the inverse metric including its mixed components gives each pair's real squared masses

$$
\lambda_i^2+b w^2\pm2 b w\lambda_i
$$

twice each. The two Weyl masses remain $\lambda_i$. In particular $a=1$ insulates the geometry spectrum from w even though the symmetry has broken. At $a=0$ a 1 TeV gravitino lifts keV scalars near the TeV scale. [Six full-metric tests](radiative.log) agree to $1.7\times10^{-7}$ absolute.

## What the vacuum counts

Count physical real polarizations with a minus sign for fermions, including four for the massive gravitino. For a common flat momentum regulator ask for cancellation of two independent mass moments. These track power and logarithmic sensitivities of a free determinant. They are neither regulator-independent requirements of gravity nor sufficient for a finite interacting vacuum. In units of gravitino mass, put $C=\sum_i\lambda_i^2/w^2$. Then

$$
\operatorname{Str}M^2=12 b+2h-4,\qquad
\operatorname{Str}M^4=8 b(1+2b) C+12 b^2+2h^2-4 .
$$

Retaining all light squared masses within 1% at the 1 TeV benchmark requires $0\le b\le1.426\times10^{-19}$ in the chosen nonnegative class. Imposing the first zero leaves the fourth moment approximately 4. Z3 excludes simultaneous zeros even up to .001. Without the mass requirement $b=.1012865073$, $h=1.3922809561$ cancels both but the lightest scalar becomes 318.26 GeV. The finite signed $M^4\log M^2$ sum is still 1.00114.

At b=0 let the remaining positive heavy scalar masses squared be $s_i$ in these units and assume no further massive fermions. Then $\sum s_i=\sum s_i^2=4$ implies

$$
\sum_{i=1}^n(s_i-1)^2=n-4 .
$$

At least four real heavy scalars are necessary. With four, every one must have unit mass. Thus in this class the missing ingredient can be exactly one additional chiral field. Lean checks the integer-scaled implication from the sum-of-squares identity. The identity itself is real algebra.

## One spectator and its price

Choose $\kappa=3/4$ and add $|A|^2$ to K, leaving W independent of A. The two real A scalars each have squared mass $w^2$. The A Weyl fermion remains massless. The complete quadratic inventory in the isolated model is

| Mass | Bosonic states | Fermionic states |
|---|---|---|
| 0 | 2 graviton | 2 spectator |
| Each $\lambda_i$ | 4 geometry and stabilizer | 4 chiral |
| w | 2 breaking field and 2 spectator | 4 gravitino |

Consequently every common mass-only kernel cancels in the signed sum, including the flat free zero-point energy for each momentum. This is a stronger condition than cancelling two traces. Curvature couples to spin, interactions distinguish the fields, and the cosmological constant counterterm is independent. We have no symmetry enforcing this spectral pairing.

[Full Hessians and precision tests](repair.log) use 16 real coordinates, including imaginary directions. Raw binary64 finite differences at w=1 leave a false fourth moment of about −.0000244 after subtracting large numbers. This misses the precision goal. Independent 80-digit Schur-complement differences compute the traces from the diagonal and squared Frobenius norm, resolving both below $1.1\times10^{-26}$ at three scales. A term $\mu w A^2/2$ gives a fermion mass $|\mu|w$ and scalar masses $|1\pm\mu|w$, shifting the fourth moment by $12\mu^2$. Even if a phase symmetry forbids this mass, $\ell |u|^2|A|^2$ respects that phase and shifts the second moment by $-2\ell$. A value .001 suffices to break equality.

## Coupling to visible fields

Consider the symmetric gauge phase in 4D, with no flux vector. Keep Yukawa interactions but set all visible vevs and supersymmetric masses to zero. Canonical additive K for chiral matter gives each real scalar mass w. A gauge kinetic function $f_i=f_{i0}(1+2u)$ gives the twelve gauginos that same mass from the U auxiliary field. The gauge bosons and visible chiral fermions are massless. This assumes independent gauge normalizations and a universal slope. It cannot describe the current electroweak vacuum.

For C visible chiral components this adds $2C$ massive bosonic states and 24 massive fermionic states. Within the class that leaves these particles intact, adds only chiral fields and demands equality for every mass kernel, at least $C-12$ new chiral fields are required. This count holds for any nonzero visible scalar masses. Equality in count also requires matching the individual masses and leaving all new scalars massless at quadratic order.

| Sector | C | Minimum added chiral fields | New real flat directions |
|---|---:|---:|---:|
| Three families with right neutrinos and one Higgs pair | 52 | 40 | 80 |
| Two Higgs pairs | 56 | 44 | 88 |
| Two pairs plus seven diagnostic singlets | 63 | 51 | 102 |

These additions are separate from A. The unbroken R diagnostic concerned a different phase and an earlier field list. We do not assume its anomaly tests still hold. In particular the seven singlets are optional here.

For an explicit realization introduce neutral fields $S_j$ distinct from the energy unit S. Write $r=\sum |S_j|^2$. Add to the previous K and W

$$
\Delta K=r/Y+|u|^2(c r-d r^2),\qquad
\Delta W=\frac{w}{2}\sum_j S_j^2.
$$

The fermions have mass w. Each real scalar has squared mass $(1-c)w^2$. Set $c=1$. [Changing c by .01](visible.log) creates either a gap or an instability. Raising the gauge kinetic slope 1% changes the second and fourth traces by −.4824 and −.97450. At finite temperature even a matched pair gives a positive pressure because bosons and fermions occupy different thermal states. One bosonic and one fermionic state at $T=m$ give $P/T^4=.16535$ after vacuum subtraction.

## A hidden instability and a local repair

The mass count leaves a nonlinear question. Originally $d=0$. Relaxing U along $S_1=i\sqrt r$, $u=r$ makes the leading quartic negative. To see all directions take $t=\sum S_j^2/r$, $|t|\le1$, and $u=rv$. To order $r^2$, the Schur complement for the U kinetic coefficient multiplied by $Y^2$ is

$$
3+2r+(4\operatorname{Re}v-3|v|^2-d)r^2.
$$

The corresponding projected U derivative multiplied by $Y/w$ is $-3-tr/2-\bar v t r^2$. Expanding its square over the complement, adding the spectator derivatives and subtracting $3|W/w|^2$ gives

$$
\frac{V}{S^4 w^2 r^2} =
d+\frac53\operatorname{Re}t+
3\left|v-\frac{2-t}{3}\right|^2+O(r).
$$

Thus $d=0$ has minimum coefficient $-5/3$. The allowed sixth-order K term with **d=2** lifts it to at least **1/3** without changing any Hessian. The bound covers arbitrary complex spectator directions for any finite number of these fields. The other massive fields have no linear source along this slice and a positive quadratic block. Locally the heavy U field can be eliminated smoothly, with $u=O(r)$, so this suffices for a local minimum of the specified scalar action. There is no global stability claim. Z3 verifies the completed square and bound over reals. [Independent metric inversion](quartic.log) on 972 cases gives errors below $1.7\times10^{-15}$ at the smaller amplitude. These exploratory calculations followed discovery of the quartic instability. The new coupling is permitted and chosen, with no microscopic derivation.

The strongest outstanding test is whether the cancellation survives in a curved interacting theory with the observed particle spectrum. A mass-only equality in flat space supplies no Ward identity for that test.
