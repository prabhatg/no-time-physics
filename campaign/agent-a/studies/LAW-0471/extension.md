# A finite test of whether two experiments can coexist

## First try two independent copies

Let one lab act jointly on its two slots. If references are accessible, clamp $Z_1=0$ and $Z_2=1$. Then $b_1=X_1$ and $a_2=1-Y_2$. Routing $X_1=a_2$ and $Y_2=b_1$ leaves zero consistent histories. Flipping one wire gives two. Normalizing separately for each wiring would change the linear law and the operational meaning of randomizing an intervention.

For private references r and t there is a direct test using only local bits. Choose raw $z_1=r_C,z_2=t_C,x_1=a_2\oplus r_A\oplus s,y_2=b_1\oplus t_B$ and set unused inputs to zero. The effective first link copies $a_2\oplus s$ into $b_1$ when the parity of r is zero, else $b_1=0$. The second copies $b_1$ into $a_2$ when the parity of t is one, else $a_2=0$. Both activate with probability 1/4. With independent mixtures of strengths v,w, the sum of probabilities after wiring is $1+(-1)^s vw/4$. It must be 1 for **both** polarities. Hence even arbitrarily weak independent positive copies fail. [Exact replay](junction.log).

For comparison, with accessible references and **correlated** copies calibrated at all settings, let $e=b_1\oplus X_1$, $f=a_2\oplus(1-Y_2)$ for uniform independent open $X_1,Y_2$. Make the two feedback connections in the first paragraph with the same optional flip on both. Adding the two required unit normalization sums counts exactly the rows with $e\ne f$. Dividing by the four input pairs gives $P(e\ne f)=1/2$. The average errors are $(1-v)/2,(1-w)/2$. Subtract twice the joint error to obtain $v+w\le1$. Achieve equality by drawing which slot runs the ideal process and feeding pure shared noise to the other. A noise-only slot supplies a random input independent of its output, which reduces any joint operation to a randomized valid one-slot operation. This argument alone does not bound correlated copies with private references.

## Private references and correlated experiments

We now allow arbitrary correlations subject to explicit calibration. One use has settings x, references r, logical bits $U=x\oplus Kr$ and a four-valued flag pattern a. The second has $y,t,V,b$. Assume the two reference triples are supplied uniformly and independently for fixed raw inputs. Slots are labeled. A site can use both its local references and both its local flags to choose its two outgoing bits. A candidate must normalize under **every** such local operation, including feedback and maps that ignore flags. There is no assumption of independence between the two flag patterns.

It suffices to study kernels

$$
P(r,t,a,b\mid x,y)=W_{ab}(U,V)/64.
$$

Indeed add an arbitrary constant vector h to r and $Kh$ to x modulo two, and do the analogous operation independently in the other slot. Each fixed transformation is a collection of local relabelings. It preserves normalization, the target law, and the calibration sets below. Average over all transformations. This cannot increase the worst absolute calibration error. The orbits are indexed by U,V. Only no-flag and single-flag outputs survive since the fixed-input marginals have zero probability elsewhere. Thus the reduction is exact for the stated tests. It does not cover arbitrary reference-dependent side channels or a different number of flag states.

### What counts as a repeat?

At every U and for each of the four patterns a, let $M_a(U,V)=\sum_b W_{ab}(U,V)$. Impose each test also in reverse.

1. **Fixed raw inputs.** At fixed y, t makes V uniform on the four words of parity equal to the parity of y. Require each such average of M to equal $Q_v(a\mid U)$. This is the weakest test. It permits a dependence on hidden settings of the other slot.
2. **Local reference controls.** Also choose $y_i=t_i\oplus d_i$. Then V is equally d or its complement. Require every such average to match within $\delta$ in absolute probability for each pattern. Exact matching plus the first test covers every local Boolean control of t alone. To see this, expand M in parity characters of V. Fixed y eliminates the weight-three variation. Complement pairs eliminate the weight-two variation. The remaining weight-one characters average to zero for every control because each sign contains the other two independent references. More generally, when one or two sites copy or flip t and the rest use constants, the only possible nonconstant surviving mode has weight two if two sites use t. Its average error is bounded by the same $\delta$ by averaging complement pairs. Zero or three sites reduce to the tests above. No flag-dependent calibration is presumed.
3. **Full conditional calibration.** Require $M_a(U,V)=Q_v(a\mid U)$ separately at each V. The references are still private in the allowed feedback tests.

The second test is about changing one trial while measuring another. The settings are randomized controls. There is no selection on an observed flag.

### Why the finite equations test every joint response

Write $\chi_m(U)=(-1)^{m\cdot U}$. Expand each local response on its two outgoing bits in the four parity characters. Its constant coefficient is fixed by stochastic normalization. The other three can be independently varied as arbitrary small signed functions of the local references and incoming flags near the uniform response. Thus all nonconstant multilinear coefficients of the total mass must vanish. This condition is also sufficient by expansion.

For a pair of frequency vectors m,n let $S=\mathrm{supp}(m)\cup\mathrm{supp}(n)$. Only active sites in S contribute arbitrary input functions. At an inactive site i the reference phase from the change of variables has coefficients $(K^T m)_i=\sum_j m_j$ and likewise for n, modulo two. If either parity is odd and any site is inactive, summing the unused reference kills the term. Otherwise the phase can be absorbed by the arbitrary active functions. We must set to zero

$$
\sum_{U,V,a,b}(-1)^{m\cdot U+n\cdot V}W_{ab}(U,V)g(a_S,b_S)
$$

for every nonzero frequency pair that survives and every function g. Products of local indicator functions span these g. Since each slot has at most one flag, a basis consists of the constant, the individual active flags and all cross-slot products of active flags. The constant equation follows from row normalization. With full conditional calibration the single-flag equations follow from the valid one-slot kernels. [private.py](private.py) constructs the remaining rows directly. Random wirings are additional checks only.

### Exact optimization and robust prediction

The vector p contains $64\times16$ nonnegative joint probabilities followed by v. For $Ap=b$ minimize $c^Tp=-v$. Certificates give p and a dual y with $A^Ty\le c$, $b^Ty=c^Tp$. Each line of a certificate is a positive denominator and integer numerators in script order. Floating optimization proposes a solution. Verification multiplies integers with no rounding tolerance.

|Calibration|Rows|Maximum v|Primal and dual|
|---|---:|---:|---|
|Fixed inputs|669|5/8|[weak.cert](weak.cert)|
|Local reference controls, zero drift|925|5/9|[local.cert](local.cert)|
|All logical settings|791|1/2|[strong.cert](strong.cert)|

At nonzero drift only the 256 local complement-pair rows can move, each by at most $4\delta$ in the scaled equations. The [additional dual](drift.cert) has $b^Ty=-5/9$ and $4\sum_{\rm movable}|y_i|=20/27$. Consequently $-v\ge-5/9-20\delta/27$. The same file provides a primal endpoint with $v=5/8$ and $\delta=3/32$. Interpolating with the zero-drift optimum proves tightness at every intermediate value. The weak upper bound caps the rest. [Integer checks](drift.py) and [output](drift.log).

For a laboratory claim about a single **site**, note that the drift here is in a three-site flag pattern of **one slot**. It need not be visible to one site alone. It is measured at fixed logical input averaged over the available references as in the relabeling above. The worst change cannot be less in a model before symmetrization. The frontier assumes exact fixed-input calibration and this noise family. It is not a robustness guarantee against arbitrary deviations from that family.

## What failed

The gate required a reusable physical junction. Even two weakly calibrated uses cannot retain the unit score. An external schedule restricting allowed responses or a contextual change in the law can avoid the contradiction. Either moves the problem to deriving the restriction physically. Repeated ordinary laboratory trials already have such a schedule. The no-go applies to freely joinable slots, not to sequential data collection.
