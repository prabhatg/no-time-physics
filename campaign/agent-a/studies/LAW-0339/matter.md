# A normalized record at every event

[Design](plan.md) · [Transfer plan](transfer-plan.md) · [Exact evaluator](records.py) · [All extension cases](records.dat) · [Log](records.log)

## A causal circuit with no singular history

At each event i a fresh oscillator has wavefunction $\pi^{-1/4}\exp(-q_i^2/2)$, with $[q_i,p_j]=i\delta_{ij}$. Take the retarded matrix R of [LAW-0338](../LAW-0338/order.md), the interval weights in [the fluctuation audit](remote.md) and $D=-(R-\mu I)/(1/2+\mu)=I-C$. For the primary rule $\epsilon=1/2$, $\mu=1/16$. Preserve earlier position registers coherently. Translate the new one by $h_i=\sum_{j\prec i}C_{ij}x_j$ and apply the phase $\exp(i x_i(x_i-h_i)/2)$. A common past register can control several gates. Two incomparable events act on distinct targets and have commuting controls. All linear extensions agree by adjacent incomparable exchanges.

This is causal in the partial order. It assumes access to interior counts and persistent records on every past interval, including long ones. It uses a phase scale, a position standard, input vacuum, active work reservoir and coherent wiring. It does not implement the past interactions by near-neighbor couplings alone. The real quadratic phase retains the symmetric interval action up to the chosen sign and scale. The modulus comes from independent innovation noise. With $G=D^{-1}$ the output is

$$
\psi_D(x)=\pi^{-n/4}\exp[-\|Dx\|^2/2+i x^TDx/2],\qquad X=Gq .
$$

Changing variables by D has unit Jacobian for every order, even when $D+D^T$ is singular. Equivalently the conditional densities integrate to one in reverse event order. The incoming field probe at the target before its phase is $\Phi_i=X_i+p_i$ with incoming momentum. Its symmetric covariance and commutator are $(GG^T+I)/2$ and $i(G-G^T)$. This follows by expanding in the input quadratures. A small impulse $e^{-ij\Phi_k}$ displaces later X by $jG_{ik}$. Spacelike entries vanish. Future gates cannot change earlier port statistics. The jointly readable final x values sample X only. Measuring Φ and reusing an intact register are distinct experimental protocols.

## What produces a geometry outcome?

With orthogonal geometry labels and controlled unitaries the probability to read any input label is unchanged when matter is ignored. This follows by taking the diagonal of the partial trace. For equal incident branches P,Q let $z=\langle P|Q\rangle$. After erasing the path labels in a balanced mixer, S independent real fields give

$$
p_\pm=\tfrac12[1\pm\operatorname{Re}(e^{i\theta} z^S)].
$$

The apparatus routes the minus output to activate a link between two downstream events. The plus output leaves the pair incomparable. Both events lie to the future of the detector in both settings, with no intermediate event between them. A subsequent unit pulse at the earlier port therefore has ensemble gain $(8/9)p_-$ in the primary rule. This changes a future causal relation by an explicit control convention. Reversing the wire reverses the prediction. The apparatus cannot modify an already recorded past. The launch protocol, mixer, path identification and choice that a bit drives a relation remain primitive. No autonomous gravitational dynamics has been derived.

For reproducibility put $A=(P^TP+Q^TQ)/2$ and $B=(P+P^T-Q-Q^T)/4$ where P,Q now denote the respective D matrices. Integration gives $z^{-2}=\det(A+iB)$. Choose a continuous root from B=0 using all generalized eigenvalues, avoiding phase wrapping of the determinant. The evaluator interpolates the rational polynomial det(A+tB) at t=i and compares to floating generalized eigenvalues. For the larger singular witnesses it uses a doubled rational block determinant for the modulus. [Independent pivots](audit.md) agree on the four main cases.

|Pair, first-rank wiring|One-field z|Dark, one field|Dark, two fields|
|---|---:|---:|---:|
|025413 / 134052|.454457 + .026560i|.272772|.397087|
|410352 / 315024|.363821 − .041676i|.318089|.434685|
|50476213 / 46072513|.335563 − .059733i|.332218|.445483|
|56104732 / 52607413|.367672 + .002301i|.316164|.432411|

At zero fields θ=0 the dark output is impossible. At one field the 21-event singular witness against isolated registers has visibility .10326 and dark probability .45204. At 80 connected events visibility is .000277. On the last pair postselecting both vacuum outputs would instead use success probabilities .18926 and .16728 for one field. Every failure must be counted. A different alignment can change the visibility, and an unmeasured relative phase can exchange the two outputs. A single fringe is reproducible by a classical random phase.

## A transfer theorem and its failed predecessor

For two options h,k at a single maximal event let $d=h-k$, $b=h+k$. The old register distribution is common and centered Gaussian. Let $V=\mathrm{Var}(d)$, $B=\mathrm{Var}(b)$ and $T=\mathrm{Cov}(d,b)$. First integrate the target coordinate y. Its midpoint is b/2. The product of wavefunctions contains $\exp[-(y-b/2)^2-d^2/4+i yd/2]$. The normalized y integral gives $\exp[-5d^2/16+i db/4]$. Integrating this two-variable Gaussian gives

$$
z^{-2}=1+5V/8-iT/2+(VB-T^2)/16 .
$$

The original forecast using V alone fails. A [two-root counterexample](audit.md) has equal V=32/81 but visibility .89000 versus .87672. The revised identity passes **2,955** unordered insertion pairs including equal settings, over every old rank permutation through five events. Of these, 872 have one designated isolated extension, including both isolated. The full comparison uses a different determinant calculation on the extended orders. The [solver](gates.py) independently selects witnesses at n=2,3,4 from exact tables.

For k=0 the correction simplifies. The new momentum after the phase is $p_i+q_i+h/2$, position is $q_i+h$. Relative to the isolated gate the mean new oscillator energy changes by $W=5V/8$ in unit oscillator energy. If l is the control row, $V=\|lG\|^2/2$. Thus **the old impulse responses fix the new-site work and the complex fringe** by $z^{-2}=1+W-4iW/5$. Earlier momenta recoil. W is only the new-site contribution. [The separate work and Bell calculation](physical.md) includes the earlier register and a quantum drive.

## Counted records, reset and an attempted ruler

For r independent roots the full control has variance $v=r(8/9)^2/2$. Conditional on their positions the m fresh probes are independent, with dark probability $p(U)=(1-e^{-5U/16}\cos(U/4))/2$ and $U/v$ chi-squared with S degrees of freedom. Averaging the binomial law gives all count probabilities. [Code](feedback.py) expands powers into complex Laplace transforms and checks the result by radial integration and one-mode wavefunction quadrature. [Data](feedback.dat) include all 0 through 8 counts, including zero detections, with shared and independently reset controls. There are no losses or revocations in the ideal protocol. Detector failure, silence and failed preparation would require separate records in a laboratory.

At S=1, r=1,2 the dark probabilities are .05637 and .10112, with independent standard errors .00231 and .00301 at 10,000 preparations. For r=8 the covariance of two readings is .03582 and the eight-count distribution differs from the independent reset law by .34425 in total variation. This covariance is Var(p(U)) and is strictly positive at nonzero coupling. A classical latent control reproduces it. The monotonic prediction fails. At S=8 the mean dark probability rises to .501447 at eight roots then falls to .500002 at 64. The imaginary part of the overlap allows the real part of its power to change sign. At r=16,64 the S=8 value still exceeds the S=4 value. Regardless of resolution one root and two roots at coupling reduced by √2 give identical count laws. The instrument measures a variance in supplied units, leaving length undetermined.

## Non-Abelian work and interference

At the common maximum of a three-arm order, compare full coupling with isolation. Use the [registered transporters](transfer-plan.md). The mean of the three path matrices in a spanning interval is an assumed covariant sum. A zero spanning term is the alternative. For a complex mode let the eigenvalues of the one-real-component translation covariance be $v_j$. Each complex direction contributes two real coordinates. Thus the total excess target work is $5\sum v_j/4$ and $z=\prod_j(1+(5/8-i/2)v_j)^{-1}$. Unitary frame changes act by real orthogonal conjugation. The Hamiltonian gates are invariant under the simultaneous complex phase rotation, preserving total matter charge in this fixed background. Independent reheating may exchange charge. No local Gauss-law dynamics for the links was assumed.

[The block evaluator](gauge.py) compares full determinants to the transfer and changes every local frame. An initial elementwise multiplication dropped off-diagonal color transport and failed the equal-work check. Matrix transport corrected it before the final scores. At L=1 setting 000, with the mean spanning term, both SU(3) triples give work 23.75039. Their visibilities are .006252 and .005340. The largest gap at L=0 is .004417. Equal pair spectral traces fix the work, but do not fix the covariance eigenvalues. [Full results](gauge.dat) include both Abelian controls. These are imposed color backgrounds. The SU(2) test uses the [SJ amplitude](johnston.md). No confinement scale or nuclear spectrum is predicted.
