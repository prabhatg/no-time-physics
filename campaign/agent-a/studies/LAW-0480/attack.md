# Independent challenge to the open-channel rule

I received the proposed phase and hierarchy before inspecting numerical outcomes. I did not use the target measurements in this audit. [Independent checks](attack.py) · [Output](attack.log).

## What is being changed?

For n ≥ 2 and $c=r^{n-2}$, the proposed density operator map on the open subspace is
$$
\Phi_n(\rho)=c\rho+(1-c)\operatorname{diag}\rho.
$$
For $0\le r\le1$ it is completely positive and trace preserving. It commutes with a diagonal free Hamiltonian in the sense of energy conservation. If opening a shutter transmits a setting flag to a controller at the recombiner, ordinary quantum mechanics can implement exactly this map. The predicted higher-order contrast can be entirely due to a setting-dependent channel with Born detection. A universal vacuum mechanism is an extra physical postulate. The identity $e^2 Z_0/(2\hbar)=2\pi\alpha$ does not derive a phase interaction with neutral light.

A fixed setting-blind **linear** map cannot instead infer n from the support of the state. It would preserve every two-dimensional arm subspace because the model does nothing at n=2. The diagonal and pair superpositions span the Hermitian matrices, so it would be the identity. A rule keyed to exact nonzero amplitudes also jumps by a finite amount in the coherence of two bright paths when a third amplitude tends to zero. A vacuum port distinguished from a closed port must leave a physical record in the causal past. An inaccessible remote shutter choice cannot be an argument of a local channel.

## A sharp test of truly independent shutter factors

Fix N available inputs. Suppose opening each shutter j adds its own independent population-preserving channel, the same for every other shutter pattern. Write $H^{(j)}_{ik}$ for its multiplier on coherence ik. Each matrix is a positive semidefinite Gram matrix of unit environment vectors $v_i^{(j)}$, since a path-preserving isometry attaches one such vector to each path. Independent factors multiply entry by entry. Suppose adding j to any open pair i,k attenuates that pair by exactly r, so $|H^{(j)}_{ik}|=r$ for distinct i,k different from j. This condition requires resolved pair fringes inside the triple, stronger than aggregate contrast alone.

Define the absolute coherence factor when only i,k are open by
$$
 p_{ik}=|H^{(i)}_{ik}H^{(k)}_{ik}|.
$$
This is coherence relative to the prepared input, with beam imbalance and loss calibrated. It need not equal raw fringe visibility. If all $p_{ik}=1$, then every j-layer has $|H^{(j)}_{ji}|=1$ for every i. Equality in Cauchy–Schwarz makes all its vectors parallel and forces r=1. Thus perfect preservation of every isolated pair is incompatible with nontrivial independent per-shutter factors.

More sharply, put $m=N-1$. For each j, collect the vectors other than j as columns of V. Then
$$
 \sum_{i\ne j}|H^{(j)}_{ji}|^2=\|V^*v_j^{(j)}\|^2
 \le \lambda_{\max}(V^*V)\le 1+(m-1)r.
$$
The last bound follows from the absolute row sums. AM–GM over each layer and multiplication over j give
$$
 \left(\prod_{i<k} p_{ik}\right)^{1/\binom{N}{2}}
 \le p_* = \frac{1+(N-2)r}{N-1}.
$$
Equality is attainable. In every j-layer use $v_i^{(j)}=\sqrt r\,e_0+\sqrt{1-r}\,e_i$ for $i\ne j$ in an orthonormal basis, then choose $v_j^{(j)}$ as their normalized sum. Every endpoint overlap is $\sqrt{p_*}$. For any subset of n open arms every pair has factor $p_* r^{n-2}$. Normalizing by the observed pair contrasts removes $p_*$ exactly, giving the same entire inclusion–exclusion hierarchy. A controller implementing the proposed map plus a common pre-existing contrast loss $p_*$ and the factorized rival give identical mean intensities for all subsets, phases and input weights. The construction makes no claim about nonclassical high-order photon states.

For N=5 the proposed phase requires at least 0.15756% geometric-mean deficit in this restricted rival. Independent absolute coherence calibration above the bound would reject that family, while allowing a programmed count controller. Measure each pair's complex fringe in three-open configurations by phase tagging. Hold path population negligible in the spectator and vary the arrival time of the flag separately from the light. This tests whether an actual local control record is required.

## An additional, conditional discriminator

Independent, zero-mean Gaussian phase jitter of variance $-(n-2)\log r$ on each arm exactly reproduces the first harmonic. If all q photons in a packet share the same kick per arm, a q-photon path superposition probing the q-th phase harmonic distinguishes that particular Gaussian rival. The binary law gives $[\cos^2(q\theta)]^{n-2}$ versus $r^{q^2(n-2)}$ with Gaussian jitter. At n=3 and q=8 the visibilities before other losses are .87138 versus .87407. A conventional binary controller still reproduces both the first and higher harmonics of the binary hypothesis. This is a conditional noise-law diagnostic, with no evidence for a failure of Born probabilities or for spacetime emergence.
