# A positive quantum walk has a price for a null spinor

**The passive walk preserves a constant and has positive canonical anticommutators. It fails every low-wave check.** A stronger obstruction holds for *any* linear causal cell with lossless constant transmission. On a finite strictly timelike layer graph it cannot also pass the exact affine test for even one null spinor. On a spin-independent contact the two opposite Weyl probes in 3+1 have a joint RMS affine defect of at least one in mean-step units. Controlled leakage opens a loophole.

[Plan](protocol.md) · [Additional challenges](extra.md) · [Walk](step.py) · [Scores](walk.log) · [Records](walk.csv) · [Moment tests](moment.py) · [Bounds](moment.log)

This is the adversarial causal-order control requested by [#413](https://github.com/prabhatg/no-time-physics/pull/413), using the [LAW-0188](../../LAW-0188/spin/README.md) sampling rule with its 72 fixed-count diamonds. An additional four 2,048-point intervals per dimension test extrapolation. This realization tests whether the positive transfer idea can be carried back to a Lorentzian order. It is a separate model from the Euclidean neutral-pair saddle.

## Passive fermion circuit

Repeatedly remove **all** minima. The removal depth is longest-chain height. Use every relation i→j between adjacent heights. Each is a cover. A point without a successor on the next height exits, even if it has more distant descendants. Such exits matter. Determining the full height graph and outgoing valences uses supplied geometry, including information about future incidence.

Put contact weight $q_i=1$ at each source. At subsequent layers split q uniformly over the outgoing degree $d_i$, so $f_{ij}=q_i/d_i$ and $q_j=\sum_i f_{ij}$. Each sender couples the primary fermionic port to $d_i-1$ vacuum ancillas by a unitary with first column $1/\sqrt{d_i}$ on each outgoing channel. Each edge carries the shared unit parallel transport $U_{ji}=\exp[i(1.3/2)(t_i x_j-x_i t_j)]$. The receiver combines its incoming channels with first row $\sqrt{f_{ij}/q_j}$ and keeps all orthogonal outputs as external ports. A Householder reflector completes each local basis. Duplicate the network on both spin components in 3+1. The transmitted primary block is

$$
 T_{ji}=U_{ji}\frac{f_{ij}}{\sqrt{q_iq_j}},\qquad
 A_{ji}=q_j^{-1/2}T_{ji}q_i^{1/2}.
$$

T acts in canonical normalization. A acts on the rescaled field with anticommutator contact $1/q_j$. At zero field its rows sum to one. This contact change repairs the constant-mode failure of a uniform normalized star. In canonical units the constant has components $\sqrt{q_i}$. Its norm is transmitted without loss on each layer **after removing exits from the inputs**. For arbitrary signals the norm on the primary block cannot grow. With K the retarded inverse of $I-T$ the CAR matrix $K+K^\dagger-I=K(I-TT^\dagger)K^\dagger$ is positive. Blocks on distinct layer pairs have disjoint domains and ranges within each of the input and output spaces. The full K vanishes outside causal support. These claims are also checked by direct matrices on the first N=128 histories. Charge covariance follows by endpoint multiplication.

One excitation with degenerate energy Ω per occupied port preserves charge and energy on the entire passive network. A dump probability p transfers expected energy Ωp to the dump ports. Any resetting cost depends on the state and bath. The ancillary vacua, capture of all exits, geometry, routing and applied phases are resources. A dynamical field, recoil and work of changing phases are absent. The walk does not derive its own electromagnetic response from a sea. The finite triangular determinant remains one.

## A restriction on any cell, including signed spin mixing

Let C be a contraction from one sending layer to one receiving layer. Assume strict timelike support. Fix a direction n and a spinor v with $(\boldsymbol\sigma\cdot n)v=v$. A massless Weyl derivative annihilates both v and $u v$ for $u=t-n\cdot x$. Encode v locally with any nonzero contact amplitudes. Call its normalized whole-layer input and output x and y. The exact constant and lossless conditions give $Cx=y$, $\|x\|=\|y\|=1$, hence $C^\dagger y=x$ by saturation. Put U and V for the diagonal arrays of input and output u values. The affine residual satisfies

$$
 \langle y,Vy-CUx\rangle = \langle y,Vy\rangle-\langle x,Ux\rangle .
$$

This difference is **strictly positive**. Let δ be the smallest u increment on the finite edge mask. Strict timelike support ensures δ>0. Outputs with $u\le s$ use only inputs with $u\le s-\delta$. Project to those outputs and use contractivity on the restricted input. Thus the output cumulative probability is bounded by the shifted input cumulative probability for every s. Integrating the tail inequality gives mean displacement at least δ. The proof uses no positivity of individual amplitudes, no global embedding to define the layer graph and no lower bound on the density step. The metric enters the affine benchmark.

In 3+1 with spin-independent contact, let τ and ξ be the mean changes of t and the first spatial coordinate for these probability distributions. The two axial signs give residual norms at least $\tau-\xi,\tau+\xi$. Their RMS is at least $\sqrt{\tau^2+\xi^2}\ge\tau$. This excludes simultaneous convergence to zero **in this mean-step norm** under the lossless premise, even if δ shrinks. It does not exclude bulk convergence with a boundary loss, a different physical norm or an encoding containing derivatives. In 1+1 only the right mover is required, so the joint bound does not apply.

### How much uniform loss would exact affine transmission need?

Keep the normalized distributions fixed but reduce the output contact weights by a factor α. Then require $Cx=\sqrt\alpha y$ and $CUx=\sqrt\alpha Vy$. Let v and w now denote input and output variances of u, and g its mean displacement. Test the contraction on both the constant and the input u centered about its own mean. The Gram difference must be positive semidefinite,

$$
 \begin{pmatrix}1-\alpha &-\alpha g\\-\alpha g&v-\alpha(w+g^2)\end{pmatrix}\succeq0,
 \qquad (1-\alpha)(v-\alpha w)\ge\alpha g^2 .
$$

For g positive the upper bound is $2v/(s+\sqrt{s^2-4vw})$ with $s=v+w+g^2$. This necessary bound relaxes the causal mask. Take the smaller of both axial caps in 3+1. At a receiver with a single predecessor even an arbitrarily small nonzero gain cannot reproduce both test fields exactly. Every tested history has such a receiver.

| Dimension and N | Single-input fraction | Mean cap | Lossless lower bound | Best axial velocity |
|---|---:|---:|---:|---:|
| 1+1, 512 | .602 | .496 | .992 | .126 |
| 1+1, 2048 | .599 | .607 | .789 | .136 |
| 3+1, 512 | .372 | .354 | 1.003 | .186 |
| 3+1, 2048 | .376 | .412 | 1.002 | .192 |

These are medians of [history summaries](bounds.csv). Each history weights layer caps and mean-step lower bounds by total sending contact before attenuation. They are one-step tests of fixed distributions, not a propagated retention probability. [Example rows](example.csv) show history zero at every size. For the last column an oracle picks the largest signed Δx/Δt among available inputs for each receiver independently. Average over receivers, also over both signs in 3+1. This last diagnostic applies to a chosen path, without interference or exclusivity.

### A countermodel with vanishing boundary loss

On an axial strip of m sites with spacing a=1/m, take time step $(1+1/m)a$. Route the two spin eigenstates one site in opposite directions and retain only the interior m−2 sites. Complete the step by retaining the four unused input modes at the boundary. All used steps are timelike. Constant transmission on the interior is exact. Normalized affine error is $1/(m+1)$ and coherent retention is $1-2/m$. At m=512 these give .001949 and .996094. The example escapes the lossless theorem with a leakage tending to zero. It is a single step with supplied axes, not an isotropic 3+1 construction. The law of the boundary matters even in a scaling argument.

## Scores and costs

Use zero-field A and the contact-weighted RMS over receivers. In [walk.csv](walk.csv) constant compares A on ones to one, star repeats in unit contact with $1/\sqrt{d_i d_j^{in}}$ and ordinary RMS. Relative displacement uses the contact mean of each layer step aggregated over the network. Under passive boosts of rapidity −.7, 0, .7, the relations and therefore heights coincide exactly. The velocities below are the oriented mean displacement over mean elapsed coordinate time. They transform as a timelike centroid. They do not establish a causal signal speed.

| N=512 median | Layers | Sources | Exits | Extra inputs | Dump ports | Constant star | Centroid speeds |
|---|---:|---:|---:|---:|---:|---:|---|
| 1+1 | 41 | 6 | 112 | 397 | 292.5 | .332 | .626, .034, −.582 |
| 3+1 | 8.5 | 91.5 | 251.5 | 910 | 755 | .516 | .607, .003, −.602 |

Counts are per spin. The new constant residual is below $1.1\times10^{-16}$. Rephasing errors stay below $3.5\times10^{-16}$. For a unit random complex source across all minima, the charged network dumps median fractions .322 and .336 respectively and its full history differs from the flat one by relative norms .0100 and .0359. Equal coherent preparation instead dumps .000121 and .002355. The circuit checks the probability of all dumps plus all terminal exits against one on each trial.

Let $h_j=t_j-(At)_j$. Normalize the RMS residual on $e^{ik(n\cdot x-t)}$ by $2k\,\mathrm{RMS}(h_j)$. Take RMS over signed spatial axes in 3+1. Opposite helicity has the same score for this spin-blind update. Use the two opposing directions in 1+1. These tests compare to the target Weyl action, with no fitted speed.

| N=512 median | Affine defect in local RMS step units | Right k=1 | Opposite k=1 | Right k=2 | Opposite k=2 |
|---|---:|---:|---:|---:|---:|
| 1+1 | 1.305 | .640 | .694 | .606 | .629 |
| 3+1 | 1.089 | .533 | .533 | .503 | .503 |

Zero of 72 earlier and zero of eight larger histories satisfy the 1% wave test. None triggers the high-momentum static alias warning. The full triangular difference has zero exact null modes. Dropping source equations leaves exactly one free spinor per source, by forward solution. These are boundary data. With no low branch and no translation group on the samples, neither count is a physical doubler count. No family number, chiral charge choice or Spin(10) algebra is obtained.

A second rival uses embedding coordinates to fit **all** affine slopes with a pseudoinverse on receivers having at least d+1 independent inputs. Write B for the resulting block row mapping inputs to the predicted current spinor, including the Weyl correction $-h_j(\partial_t+\sigma\cdot\nabla)$. Split unit input contact evenly as before. Give each usable output contact $1/(\|B\|_2^2\max_i d_i)$ over its predecessors. The receiving block multiplying the split arms then has norm at most one, so it admits a vacuum dilation. This single-step construction discards uncovered rows and changes contact. In 3+1 at N=512 only 74 receivers per history at the median qualify, with total assigned contact divided by sending count .000907. The relative k=1 x-wave error on these selected rows is .673. These values measure one sufficient prescription, not optimum retention. Keeping all receivers and calibrating only the slope cannot undo the single-input obstruction.

**Time.** Order height is intrinsic once orientation and the bounded region are given. A boost of the embedding preserves this partition. The tip choice, delay calibration and phase source are inputs. No physical duration or thermodynamic arrow follows from height alone. **Distance.** Coordinates, normalizations and directional probes enter evaluation. The affine rival explicitly uses them. A fundamental metric with the same records remains allowed.

Run `bash walk/replay.sh` from LAW-0190. [Lean](Cell.lean) checks the integer tail argument and cleared scalar identities. [Z3](guard.py) checks the scalar obstructions and controls. The operator, spin and dilation arguments above are analytical. [Additional challenge notes](extra.md) document a corrected summary bug and the exploratory analysis. The order generator and phase convention are shared with the earlier study.
