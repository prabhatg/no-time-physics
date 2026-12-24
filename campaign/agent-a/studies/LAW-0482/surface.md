# Failure of the universal sign rule and a finite repair

A planar device can implement the ordinary representation in [the three-mode calculation](model.md). That does not imply every phenomenon in two dimensions factors through that representation. Conversely, if all localized excitations everywhere were built only by taking ordinary exterior blocks, their full winding would be +1 even when their single exchange were −1. At filling 1/3 this predicts a statistical phase jump of **zero** in the screened, single-event interpretation. The data disagree. We keep that failure.

## Replace path independence with an ordered record

In [the secondary comparison](surface-gate.md), supply a gapped Abelian Hall layer at filling $p/q$ in lowest terms with q odd, a cyclic set of sectors modulo local particles and a generator a of charge $e/q$. There are no neutral sectors in this ansatz. A unit of electromagnetic flux creates sector $a^p$ by the pumped charge. Its mutual winding with a is $\exp(2\pi i/q)$ from unit flux and charge. These are ordinary symmetry fractionalization inputs, see [flux and charge, Eqs. 1.1–1.2](https://api.drum.lib.umd.edu/server/api/core/bitstreams/71d173d0-8a56-483a-a3ef-37ccd514ea6b/content#page=21). A flux unit here is $h/e$. Neither e nor h is derived.

Let M be the oriented phase for one a winding completely around another. Multiplicativity of Abelian transport and transparency of a local particle give

$$
 M^p=e^{2\pi i/q},\qquad M^q=1,\qquad
 M=e^{2\pi i m/q},\qquad pm=1\bmod q .
$$

There is a direct circuit interpretation. An ordered sector label j has q values. The operation S increments j cyclically, and D multiplies the state by $M^j$. The word $DSD^{-1}S^{-1}=M I$ leaves the label unchanged but retains a phase relative to a reference. This is the same **commutator construction** as the internal turn, with a different algebra and a different meaning. A primitive M needs at least q dimensions for finite invertible D,S because taking the determinant gives $M^d=1$ in dimension d. A construction at q saturates this bound. A purely two-state record cannot implement the stated Weyl relation at filling 2/5. The bound is on representations with an exact central commutator, not on all classical instruments capable of spoofing a few phase observations.

Under scalar Abelian exchange, the single-exchange phase r satisfies $r^2=M$. Exchanging two blocks of q constituents uses $q^2$ crossings. If the block is a local fermion with trivial extra sector, $r^{q^2}=-1$. For odd q this fixes $r=-M^{(q+1)/2}$. The same result follows by selecting the odd numerator h with $h=m\bmod q$ in $e^{i\pi h/q}$. This is conditional on fusion and an ordinary local fermion. Winding alone never fixes the root. Interpreting r as a topological spin uses the Abelian ribbon relation. It does not establish a measured mechanical rotation.

|Filling|m|Full winding / 2π, principal|Exchange / 2π|Status|
|---|---:|---:|---:|---|
|1/3|1|+1/3|1/6|Motivating failure of zero winding|
|2/5|3|−2/5|3/10|Secondary transfer fixed before numerical extraction|
|3/7|5|−2/7|5/14|Illustrative next setting without a score|

**Conventional control.** On the Jain sequence q=2p+1 take the p-dimensional Abelian matrix $K=I+2\mathbf1\mathbf1^T$ and charge vector $\mathbf1$. Its inverse $I-2\mathbf1\mathbf1^T/q$ gives filling p/q, elementary charge 1/q and winding in cycles $1-2/q$ for the first basis vector. These are identical to the table. The comparison of the two parameterizations has BF=1. See also the theory discussion in [Nakamura et al.](https://arxiv.org/abs/2304.12415). This is a short route to a known prediction. Its value is showing precisely what extra charge and path information the failed universal extension lost.

**Where this could fail.** Neutral sectors can give the same charge but different winding. Multiple simultaneous entries can mimic a different m. Edge electrostatics can shift an apparent slip. Gapless edges require care even when the bulk is gapped. See [a bulk-loop alternative and critique](https://arxiv.org/abs/2408.00919) and [2026 charging analysis in a different single-edge geometry](https://arxiv.org/abs/2601.23042). The latter is not a calibration of the device used here. [Graphene interference](https://arxiv.org/abs/2403.19628) also shows characteristic jumps near a third of a cycle, without giving an independent spin-rotation observation. Extra topology and the filling are inputs. No model-selection credit for obtaining a spatial dimension.
