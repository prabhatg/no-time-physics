# What charge conservation actually buys

## Emitting neutral waves

**Analytical, with Lean scalar proofs.** For the nearest-neighbor comparison set $z_i(k)=\exp(ik_i)-1$. The difference of two such vectors is a unitary diagonal matrix times $z(q)$. The reverse triangle inequality applied to $(m,z(k))$ gives
$$|E_m(k)-E_m(k-q)|\le\|z(q)\|\le |q|.$$
The first inequality is strict for m positive and nonzero lattice wave energy, because equal nonzero mass components exclude nontrivial proportionality. This strengthens the sampling in [B #619](https://github.com/prabhatg/no-time-physics/pull/619). A bound on group speed alone would prove only the continuum comparison. [Lean](Stable.lean) checks both triangle implications given the corresponding scalar Cauchy bounds.

For the new [pencil](model.md), normalize a kernel vector to Euclidean norm one. Let $B_v=\langle E-q\mu\rangle$ and j the expectation of spatial covariant momentum projected on a unit direction. At the first positive root $B_v>0$ by strict positivity at zero and concavity. Then
$$j^2+\langle M_b^2\rangle\le \sum_i\langle P_i^2\rangle+\langle M_b^2\rangle=B_v^2+\operatorname{Var}(\mu).$$
The bare bound makes $|j|<B_v$. Increase momentum by t times the chosen direction and frequency by t, with t positive. The expectation of the pencil becomes $2t(j-B_v)<0$ exactly. Consequently the next first root is strictly below this trial frequency. This finite comparison avoids differentiability at crossings. Lean's rayLandau proves the implication from the expectation bound and first-root positivity. It implies strict subluminal group speed on smooth branches and excludes changing one lowest charged particle into one same-charge particle plus any set of nonzero unit-speed waves. A degenerate or higher daughter can only cost more than the lowest. This result does not exclude producing **additional pairs**.

The rest gaps give a simple first check. A central trial bounds the lowest positive-charge energy above by $1/3+\sqrt{1+p^2}$, p the momentum magnitude. A positive-positive-negative triple costs at least 10/3. Thus the frozen safety forecast $p^2<8$ holds. The following calculation extends that interval.

## First openings in three dimensions

Assume additive energies in the free final spectrum, fixed total X and Y charges with the homogeneous response included, infinite volume, and the leading dispersion before self-energy shifts. Count all daughter directions, all momentum shares and extra unit-speed quanta. Use the minimum over parent directions. Numbers in the table are rounded from outward intervals of width below $3\times10^{-26}$ in [angular.log](angular.log).

| Process | Original A | Repaired B |
|---|---:|---:|
| Photon into a positive and a negative charge | 5.50649180664 | 5.54768252268 |
| Positive charge into two positive and one negative | 11.64889183731 | 11.65942206129 |

These are **kinematic onsets**. The charged result refers to the lowest positive-charge branch and the photon result to final states containing a charged pair. They give no lower bound against bound states in a different interacting spectrum. An axial witness opens first within the certificates. A general off-axis source can have a different threshold.

**Derivation of the global bound.** For a unit direction n put $w_i=n_i^2,\ \theta=1-\sum w_i^2\in[0,2/3]$. Use the homogeneous function
$$H(k)=|k|(u+a\theta),$$
with a=0 for photon splitting, a=0.0057 for the three-particle proof. For tangent vectors v at the unit sphere its Hessian form is
$$(u+a+3a\sum n_i^4)|v|^2-12a\sum n_i^2v_i^2.$$
It is positive for the certified $u>12a$ and the radial Hessian is zero. The even extension through the origin is convex. Thus H is subadditive, and $u+a<1$ gives $H(k)\le|k|$. The angular term is needed here because an axial upper estimate for the parent alone would leave an off-axis loophole.

Find charge-dependent intercepts $c_+,c_-$ with positive sum. The [exact certificate](angular.py) proves $E_q(k)>H(k)+c_q$. For a negative trial this is immediate. Otherwise insert the trial into the pencil, set $t=G_0p^2,\ f=xbz-t(x+z),\ y=t/(bz)$ with x,b,z as in [the model](model.md). Verify $b,z,bz-t>0$. The Schur complement is
$$x-\frac{t}{b}\sum_i\frac{w_i}{1-y w_i}\ \ge\ \frac{bf+t^2\theta}{b(bz-t)}.$$
This follows from bounding the convex function $1/(1-yw)$ by its endpoint chord. The numerator is positive. For each test polynomial in $Y=3\theta/2$, every coefficient in its Bernstein basis on [0,1] is positive throughout the required p range. Exact rational real-root counts and the sign at the left endpoint prove this with 114 univariate checks across four cases. The code gives all rational inputs. No assumption of convex particle dispersion is used.

Every additional pair increases the lower bound by $c_++c_->0$. For a photon of momentum P compare $|P|$ with $H(P)+c_++c_-$. For a positive parent below 2.8 use the simple rest gap. Above that, compress the pencil to the central field, B along n and D along the normalized vector of $n_i^2$. At $E=H(P)+2c_++c_-$ its determinant $f+t x\theta$ is strictly negative up to the stated lower endpoint, proving the true parent energy is lower. For each upper endpoint use axial daughter momenta and explicit rational trial energies. Negative determinants put the daughters below their trials. At their summed trial energy the parent is still positive definite or the photon has more energy. Opposite transverse additions continuously increase eventual energy without changing total momentum, so equality is attainable.

An independent [lower precision calculation](threshold.py) searches for the tangencies and certifies them with separate rational witnesses. Equal photon momentum sharing in B would give 5.58152017. The optimizing split instead approaches 3.00929726 and 2.53838526. Equal sharing similarly overestimates the triple onset. These distinctions are physical at tree level even though a common change of charged energy origin remains invisible.

**Why this happens.** Along a ray, the first root at high p is $p+\lambda_{\min}(q\mu+T_n/2)+O(1/p)$. The parity matrix with signs +,−,+ commutes with μ and reverses T. Thus the two constant corrections sum to minus the spectral diameter of $\mu+T_n/2$. On axis that diameter is $\sqrt{(1/3-\mu_B)^2+g^2+h^2}$. Both the photon and positive-particle equal-share energy excesses tend to this positive number. A common wavefront imposes no constraint forcing that diameter to vanish. The conclusion concerns a finite pencil with the indicated parity, asymptotic linear principal part, and continuing validity of its dispersion. Extra symmetries can still forbid the matrix element.

## A real conversion vertex

**Analytical and [Arb](waves.py).** A central quartic has nonzero direct projected amplitude near the collinear triple witness, because the active axial block is irreducible with nonzero central overlaps. Interference from further couplings has not been excluded. A photon on the exact collinear boundary can have zero transverse amplitude. Instead use P=(6,0,0) and physical outgoing momenta p=(3,r,0), p′=(3,−r,0). With unnormalized eigenvectors v at p and w for the negative-frequency solution at −p′, minimal coupling gives
$$J_i=v^\dagger[(p_i-p'_i)I+T_i]w,\qquad
J^0=v^\dagger[(E_+-E_-)I-2\mu]w.$$
Subtracting the pencils gives $6J^0-P\cdot J=0$. The scalar vertex difference is checked in Lean. In B, $r=0.342317485054$ and $J_y=0.292936519706$ before external normalizations. The reduced transverse amplitude $J_y/(2\sqrt{B_v B_w})=0.02226452466$, with the norms computed on the same unnormalized columns using positive energies for each charge. See [all intervals](waves.log).

To certify nonzero phase space, use $|p_x-3|\le0.00006$ and azimuth within 0.00018 radians of +y. In this patch the energy residual brackets zero in $r_0\pm0.0019$ by the global velocity bound. Its radial derivative is positive by interval evaluation and at most two. The one-polarization tree rule for distinguishable charges is
$$\Gamma_\gamma=\frac{e^2}{8\pi^2 |P|}\int d^3p\,\frac{|J_y|^2}{4B_vB_w}\,\delta(|P|-E_+-E_-).$$
Using only this patch and the lower radial Jacobian gives **$\Gamma_\gamma/e^2>6\times10^{-15}$** at this benchmark in both models. This is a conservative lower bound on a leading coefficient. It is neither an integrated estimate for all angles nor a claim of nonperturbative stability elsewhere.

The reference modes are gapless. A positive gap to a different charged species does not separate the charged branch from arbitrarily soft radiation. In particular with dynamical Maxwell fields a strict isolated charged pole needs infrared analysis. The claims here concern emission kinematics and leading vertices. No spin-1/2 electron or all-orders spectral atom has been derived.
