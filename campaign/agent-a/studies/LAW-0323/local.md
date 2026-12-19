# What can count as a local selection of geometry?

[Report](README.md) · [Design](plan.md) · [Reviewer challenges](challenge.md) · [Size-dependent challenge](additional.md) · [Exact calculations](exact.log)

## The common kernel

For a permutation p set Cᵢⱼ=1 when i<j and pᵢ<pⱼ, zero otherwise. C includes every strict relation. Rows emit and columns receive. With t=m²/(2ρ) use the [causal-set scalar](https://arxiv.org/abs/1701.07212)

$$K=\tfrac12 C(I+tC)^{-1}=\tfrac12\sum_{k=0}^{n-1}(-t)^k C^{k+1},\qquad
\Delta=K-K^T,\quad d=\det(I+\Delta).$$

Each power counts directed chains between its endpoints by matrix multiplication. Strict increase forces Cⁿ=0. [Chain.lean](Chain.lean) proves the finite series, expansion given the right inverse, endpoint covariance under relabeling and the skew determinant and logarithm identities. The first power already contains the whole order. The expansion identifies the sufficient data, without a compression claim. For real skew Δ, eigenvalues pair as ±iλ so d>0 and log d = ½ log det(I+ΔᵀΔ).

The [Z3 witness](smt/chainMatrix.smt2) fixes two connected orders 253041 and 254013. They match the complete chain totals (6,6,1), interval histogram and multiset of joint past and future sizes. The chosen comparable pairs (0,4) and (0,5) have one and zero intermediates, respectively. Transmission at t=1/12 is 11/24 and 1/2. These tagged endpoints need extra address information. Even without tags, the determinants differ. With equal priors the probability of the second order is 6689/13319 for d and 6869/13715 for the local alternative below. [Exact arithmetic](exact.py) independently checks 36 determinants against 160-bit Arb balls and tests antichain refinements. The local six-point log ratio changes from .00335 to .00398 through a nonmonotone sequence as multiplicity grows to eight. There is no continuum separation theorem here. The initial pair search ended before B's review. The matrix argument closes that search.

## A valid stopped process

Insert a maximal event with a uniformly chosen new relative rank among m choices at size m. This prescribes a distinguished extension, with exactly one insertion history per permutation. Appending the retarded column k leaves the previous K unchanged. Block elimination for I+Δ with new off-diagonal blocks k and −kᵀ gives

$$d'/d=1+k^T(I+\Delta)^{-1}k=1+\|x\|^2,\qquad (I+\Delta)x=k.$$

The second equality uses skew cancellation. At each proposal continue with probability d/d′, otherwise stop forever. Multiplication gives P(p and survival through n)=1/(n! d(p)). This statement includes failures and needs no fixed final size. [Field.lean](Field.lean) checks the quadratic and telescoping steps. The block elimination and insertion measure are analytical arguments. A sibling can change the conditional factor from 4/5 to 5/6 even though it lies outside the new past. Retrying until success renormalizes every prefix. At n=7 the resulting total variation from the conditional global law is .06240. Repeating the retry comparison with the local determinant gives .05070. The two survival-conditioned laws themselves differ by .03704. See [enumeration](grow.log).

## Why a stronger interpretation fails

Require a common probability space of binary flags for a proposed order. For every downset D the marginal probability that all its events succeed must be c_|D| / d(D), with the same positive size factors on all orders. Adding outside proposals cannot change that marginal. Correlated hidden variables are allowed. A terminal filter on a single completed order is exempt.

Take antichains X<Y of sizes r,s. Add i mutually incomparable A probes above X alone and j B probes above X and Y. All A are unrelated to all B. Null rankings X,Y,B,A and X,A,Y,B with reverse internal rankings realize this in two dimensions. Constant vectors on each group span the nontrivial block, since within-group differences are annihilated by Δ. The four-block determinant in [exact.py](exact.py) gives

$$d_{ij}=1+rs/4+ir/4+j[s+r(1-ts)^2]/4+ijrs/16.$$

For r=2, s=6, t=1/12 and c=1 condition on success throughout X and Y. Required probabilities are d₀₀/d₁₀, d₀₀/d₀₁ and d₀₀/d₁₁. Inclusion–exclusion gives a negative entry. Z3 rejects the joint law. At t=0 the entry is −1/261. Uniform thinning by 1/2 repairs this particular example.

![Conditional probabilities of both failures](screen.svg)

**No positive size-only factor works on every finite order at t=1/12.** For n=r+12, r≥100 put s=12 and write a=cₙ₊₁/cₙ and b=cₙ₊₂/cₙ₊₁. Antichains have d=1 so 0<a,b≤1. Put q probes of each kind in a single order. Given prefix success, let U be the sum of both successful counts divided by q. With pᵢⱼ=d₀₀/dᵢⱼ, each one-probe success has probability a times its p and each distinct pair has probability ab times its p. Thus

$$E U=a(p_{10}+p_{01})\ge1.91a,\quad
E U^2\le 2a/q+ab(p_{20}+2p_{11}+p_{02})\le2a/q+3.36ab.$$

Nonnegative variance and q>20/a imply b≥1.05a. Increasing r by one repeats the bound indefinitely, contradicting the cap. [Flags.lean](Flags.lean) proves the finite variance inequality, rational bounds, jump and sequence contradiction from the moment condition. Deriving the moment condition from the flags and quotient determinant is the analytical part. For m=0 [separate tests](exact.log) show negative variance at three thinning values. The all-sequences proof above uses the specified nonzero t. A size cap, order-dependent counterterm or a context-dependent detection scheme changes the problem.

## A constructive alternative

At each proposed event v supply independent circular complex Gaussian noise ξ of mean square one and an independent uniform mark. Set

$$\phi_v=\tfrac12\sum_{u\prec v}(\xi_u-2t\phi_u).$$

Keep v exactly when every predecessor was kept and its mark is below exp(−|φᵥ|²). An induction on the past makes the output an order ideal and independent of the evaluation order. All strict ancestors enter, so the rule is causal and can have long memory. On a downset, φ=Kᵀξ. Conditioning on the noises multiplies the mark probabilities on the all-success branch. Diagonalizing the resulting complex Gaussian integral gives

$$P(\text{all of }D)=1/b(D),\qquad b=\det(I+KK^\dagger).$$

At height two K has one rectangular block and Schur elimination yields b=d. On a three-chain b=d+1/16. On the ten-event fork the new conditional probabilities are 8/9, 32/81, 32/91. Their joint law predicts 499/7371 for both failures. Among 200,000 histories, 49,832 prefixes succeeded and 3,346 of those had both probes fail. The four all-success checks passed within five binomial standard errors. [Code](grow.py) and [counts](grow.log) include partial outcomes.

The replacement is a model of thinning with an external candidate order, a specified noise law and a detector. It has no conserved energy account for those inputs. A pre-sampled network carrying the same noise reproduces every flag. The useful discriminator is the conditional fork table against a proposed weight. Identifying the substrate requires another experiment.
