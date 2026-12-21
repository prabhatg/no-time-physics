# What can an order select?

[Design](extension.md) · [Formal statements](Work.lean) · [Z3 models](gates.log) · [Rank calculations](records.log) · [Challenge ledger](audit.md)

## The difference between a free input and an invisible one

A principle **selects** a value if all admissible completions give it, before measuring it. A target is **identifiable** if any two completions with the same population law of all allowed records give the same target. A single actual sample still has noise. Ruling out selection requires two permitted completions with different values. Ruling out identification requires the stronger equality of their observational laws.

[Agent B #800](https://github.com/prabhatg/no-time-physics/pull/800) proposed combining eight obstructions. We retain the following hypotheses, with an important restriction on H3 and H7.

1. **H1.** Sprinkle points in a four-dimensional causal region by Poisson sampling of intensity ρ per proper four-volume. Homogeneity in each model allows a change of the common density between models. If density is known externally in fixed units that change is forbidden. See [373](../LAW-0373/geometry.md) and [378](../LAW-0378/order.md).
2. **H2.** Specify the same Lorentz symmetry or the same preferred frame and directional responses. A symmetry fixes a common cone only within its representation and dynamical assumptions. It need not forbid a preferred-frame dispersion correction. See [371](../LAW-0371/README.md) and [372](../LAW-0372/README.md).
3. **H3.** Matter responses are supplied or matched in a stated set of preparations. Allow independently adjustable mark efficiencies only where listed. A common reference action can have different derivatives away from the reference, as in [374](../LAW-0374/units.md). An unforced growth law can leave a driven susceptibility free as in [375](../LAW-0375/dynamics.md).
4. **H4.** A cut determines the dispersive part of a specified kernel. Local polynomials may remain. The representative stress, current and decaying oscillator counts of [376](../LAW-0376/sub.md) are 3, 1 and 0. The Einstein slope is invisible to a cut alone. A fully normalized static measurement can probe that slope.
5. **H5.** Impose one soft massless spin-two coupling to total conserved stress under the scattering assumptions of [Weinberg](https://doi.org/10.1103/PhysRev.135.B1049). Universal coupling leaves an overall strength free. Violating universality while keeping that theorem's entire hypothesis set is inconsistent. Additional finite-range fields, extra polarizations or failure of the assumed scattering limit are separate changes.
6. **H6.** A signed induced contribution and an integration constant enter the background as a sum. The [377 census](../LAW-0377/census.md) and [378 current](../LAW-0378/current.md) constrain the contributions. Identical total geometry can mask their split. A fixed calculated contribution in absolute units and measured total would fix the offset.
7. **H7.** Specify the joint channel for every permitted observation, intervention, stop rule, nuisance and prior. Require the model domain to contain the paired transformations below, and the entire law to factor through the retained data. This is a substantive restriction. Matching separate marginals does not suffice. One common bit used twice and two independent fair bits have identical one-bit laws and different equality frequencies.

**Counterexample to H1–H6 alone.** At a matched background let a red mark occur independently with probability $p=a/(1+a)$ for a positive dimensionless coupling a. A fixed calibrated reader determines a from the conditional red frequency in one-point intervals. All other sectors can be spectators. The coupling is supplied yet observable. If one completion uses odds a and another uses odds $a^2$, observed odds 4 give 4 and 2. On a union of branches the inverses must agree on overlapping records (Lean 'overlap'). A second preparation checking the transition law matters as much as increased precision.

## The common theorem

Write $P_x$ for the population law. Lean 'Ident', 'factor', 'quotient' prove for arbitrary output types with nonempty target that identification is equivalent to existence of a decoder on the range of laws, extended off that range. 'post' shows that no common postprocessing of an identical population recovers a missing target. 'common' retains identifiability after another reading is added. Neither needs a probability distribution on models.

On a vector space of parameters including nuisance gains suppose $P_x=K(Ax)$, where A stacks every channel and K is injective on the retained variables. For a linear target b,

$$
b \text{ identifiable}\quad\Longleftrightarrow\quad \ker A\subseteq\ker b.
$$

Lean 'kernel' proves both directions by taking differences. In finite dimensions b then defines a linear form on the image, hence lies in the row span by extending a basis. On constrained domains test only actual differences of admissible points in the kernel. On a relatively open patch one may take small multiples of directions in its affine hull. Injectivity is needed for the positive direction. A nontrivial kernel witness is enough for failure. This is global linear identification, not inference from a local derivative. Compare [Rothenberg 1971](https://doi.org/10.2307/1913267).

**One extra reading.** Suppose b is invisible and, on each old fiber, differences of the new reading q are exactly r times differences of b. Then adding q identifies b if and only if $r\ne0$ ('oneMore'). If a hidden store independently contributes to q this alignment can fail. On a vector space, for scalar q and b one can reverse the reasoning. On the old kernel, any identifying q must be nonzero somewhere. Subtract a multiple of such a direction from an arbitrary vector to put it in the kernel of q. It is now in the kernel of b. Thus b and q are proportional on the old kernel. This converse is analytical.

## Explicit joint family

Use real logs in fixed comparison units for all positive scales. L,T,M are log reference length, time and mass. Write C,H,G for log speed, action quantum and Newton constant, D for log four-density, and S,O for **signed** contributions to $\Lambda\exp(2L)$. The map 'read' retains

$$
(D+4L,\ C+T-L,\ H+T-M-2L,\ G+M+2T-3L,\ S+O,\ (a_i+d_i)_i,\ u+v,\ B+J).
$$

The last three represent log mark odds with unknown efficiencies, a log dark amplitude and tracer gain, and an additive static term and support. For example take independent Poisson counts of exponentiated log readings, logistic marks and location measurements with fixed centered noise for signed readings. These distributions identify the listed coordinates. Attach a common reference order by conditioning on geometry in reference units. More generally any joint kernel on these same summaries retains the negative statements. This explicit family does not encompass arbitrary interacting field theories.

* Shift L,T,M by l,t,m. Shift D by −4l, C by l−t, H by m+2l−t and G by 3l−m−2t. 'invariant' leaves the full map unchanged. 'noLength', 'noTime', 'noSpeed', 'noAction', 'noG', 'noLambda' give separate witnesses. This first freedom is a change of standards. It cannot change a dimensionless prediction. At zero Λ the scaling orbit stays zero. An externally prescribed dimensional scale can reduce the freedom.
* 'identifiedGravity' retains $G_{\rm N}m^2/(\hbar c)$ in physical notation when all three reference combinations are measured. 'identifiedVac' retains the scaled total Λ. Neither follows from a bare order. 'noOffset' exchanges signed contributions with the same sum. A free constant cannot hide a changed, observed expansion history by itself.
* 'matter', 'noCoupling' cover each of countably many positive couplings **seen solely in products with free gains**. A log efficiency ratio can be arbitrary with two efficiencies in (0,1] when only accepted odds are read. Known absolute efficiencies, joint charge records or a measured loss budget may break this. 'noDark' and 'noStatic' give the tracer and support witnesses. They concern these products, not all dark observables. In a stress kernel $a+bz+cz^2$ the real polynomial has no cut. A calibrated pole residue is extra information.
* A dark mass profile calibrated only through an acceleration measures a product. A calibrated common mass reference and independent lensing or inertial data can expose the ratio. Similarly a universal conversion gain drops out of charge or mass ratios when the response is linear and intercept-free ('contrast'). Binding energy and detector current must enter that calibration. As an example of strong amplification, fixed one-loop six-flavor running with coefficient 7 gives $\Lambda_6/M=\exp[-2\pi/(7\alpha)]$. A unit increase in inverse coupling multiplies this ratio by 0.40755. Thresholds, scheme, fixed reference and a separately measured coupling change are essential. No hadron mass was calculated.
* Free equal-time variance does not fix mixing. A symmetric two-state chain with flip probability p has the same fair stationary distribution for every $0<p<1$ and lag-one correlation $1-2p$. The [tag experiment](readers.md) survives even knowledge of a full untagged history. A hidden action transfer $q+z$ is unchanged by $q\mapsto q+k,z\mapsto z-k$. Translation covariance alone does not calibrate an accessible recoil register.

## What is established already?

Causal order, conformal reconstruction under causality hypotheses and volume information have a long history in [Hawking, King and McCarthy](https://doi.org/10.1063/1.522874), [Malament](https://doi.org/10.1063/1.523436), [Bombelli et al.](https://doi.org/10.1103/PhysRevLett.59.521) and [Surya's review](https://doi.org/10.1007/s41114-019-0023-1). [Dicke](https://doi.org/10.1103/PhysRev.125.2163) and [Moss, Narimani and Scott](https://arxiv.org/abs/1004.2066) discuss standards and dimensionless gravity. The value here is the explicit common observation map, its formal counterexamples, and the measurement design below. We make no priority claim for structural identifiability, dimensional analysis or soft-graviton universality.
