# All static masses can agree and the mixed decay still disappear

[Late review comment on #756](https://github.com/prabhatg/no-time-physics/pull/756#issuecomment-7891784506) · [Independent check of the algebra](rotation.py) · [Results](rotation.log)

Exploratory follow-up after scoring. The comment asks whether the mixed vertex is known before attempting a dispersion relation. The following local counterexample preserves **both mass eigenvalues at every constant background**, which is stronger than preserving two slopes. It is a counterexample to inferring couplings from masses alone. It does not preserve the full independently measured crossed-work data in the [exchange test](exchange.md).

## Two different actions versus two ways of writing one action

In the 0357 canonical charged basis start with $D=\mathrm{diag}(l,u)$ of squared masses and the original symmetric rank-one cubic G. Supply a real parent X of mass 2, common electric charge and canonical kinetic terms. Use the same quartic $.1(\psi^\dagger\psi)^2$ in both examples. Take
$$
 V_r=2X^2+\psi^\dagger O(rX)^t(D+XG)O(rX)\psi+.1(\psi^\dagger\psi)^2
$$
where O is a plane rotation with the first column $(\cos,\sin)^t$. Each local potential is bounded below. After minimizing $2X^2-|X|\|G\|\|\psi\|^2$, the remaining quartic coefficient is at least $.1-\|G\|^2/8>0$ for both κ points. The kinetic metric is the identity in each model. The common rotation commutes with the electric charge and preserves the current at constant X. This effective potential matches the zero-source mass and cubic input at r=0. Higher terms need not be those of the original potential.

At every fixed X all eigenvalues are unchanged by orthogonal conjugation. In fact the charged-sector theories at fixed X are related by a constant rotation when the probes are flavor blind. Differentiating at zero gives
$$
 G_r=G+r[D,J],\qquad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$
The diagonal is unchanged while $(G_r)_{LH}=G_{LH}+r(u-l)$. Choose $r=(t-1)G_{LH}/(u-l)$. For κ=.25 the complete tree-level family gives

|t|Mixed vertex in the chosen phase convention|Primary fraction|
|---:|---:|---:|
|0|0|0|
|.5|−.002938|.168311|
|1|−.005876|.447358|
|2|−.011752|.764038|
|−1|+.005876|.447358|

The analytical equality holds for every real constant X as an equality of eigenvalue sets, including where a zero-field expansion about the origin ceases to be a stable charged vacuum. [Numerical checks](rotation.log) compare 401 settings per case, both κ values and independent centered differences. The rates use only the derivative at zero. For t=2 the old .764038 rival is realized even without a derivative of X in the chosen Lagrangian. The static mass reader lacks an independent flavor frame. A signed interference measurement requires a phase reference. An overall calibrated strength requires a normalized source.

**Control.** Under a mere change of variables $\psi_{\rm old}=O(rX)\psi$ one must transform the kinetic term too. It becomes $|D_\mu\psi+rJ\psi\,\partial_\mu X|^2$ including the quadratic contact. Integrating the term linear in r by parts and applying the free external equations of motion gives a Lagrangian contribution $+rX\psi^\dagger[D,J]\psi$. It cancels the rotation-induced potential term in the on-shell amplitude. The numerical check restores $G_{LH}$ for all t. The actual rival omits this connection in its kinetic term, so it is a different field theory. A detector selecting a particular flavor direction also needs its own transformation. Comparing an external leg at different momenta is meaningful only after specifying the physical probe.

## Which amplitude does forward positivity see?

For $L^+H^-\to L^+H^-$ the neutral mixed X pole is in the s channel. At forward scattering the diagonal t-channel term at t=0 is constant. The crossed $L^+H^+\to L^+H^+$ has the mixed u-channel exchange with $u_{\rm Mand}=2(m_L^2+m_H^2)-s$ at zero momentum transfer. The stable gapped comparison in [the subtraction argument](subtractions.md) gives an affine exchange remainder in each channel. For a local expansion about $s_*$ the quantity probed is
$$
 \tfrac12\partial_s^2\widetilde{\mathcal M}
 =c_{ss}+c_{uu}-c_{su}
 +\tfrac12 \partial_s^2 {\mathcal M}_{\rm other,reg}
$$
when the quadratic terms are $c_{ss}s^2+c_{uu}u_{\rm Mand}^2+c_{su}s u_{\rm Mand}$, all other terms kept in the regular part. Constants, terms linear in either invariant and the induced affine tree remainder cancel. Poles must be counted exactly once. Any induced higher contacts belong in this same sum. In the real unstable-particle theory cuts and radiation make this benchmark insufficient. Neither the isolated coefficient d nor the .764038 example is ruled out.

Adding a real polynomial $d s$ alone has zero discontinuity. In the [loop extension](loop.md) changing the microscopic source also changes the cut because the new vertex enters the rescattering diagram. Both statements hold with their distinct hypotheses. The [noise decision](ledger.md) likewise requires a separately specified conserved stress, state and transfer even after a two-history measurement.
