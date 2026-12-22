# Can the whole interaction protect the determinant?

## Freeze and matching

Use the six positive Yukawa values U,D in ascending order and four charged mixing inputs of [0414](../LAW-0414/study.md) at $M_I=513974356.2636227$ GeV, with its positive triangular phase convention, called V here. [Source Table 2](https://arxiv.org/abs/2510.01312), [numbers](data.py), [log-scale interpolation, phase lift and SVD recovery](transfer.py). This scale and the pairing are assumptions. The old one-doublet running simply supplies a common starting point. We probe a hypothetical small interval with two active scalar doublets. A reference frame supplies the anomalous phase and zero bare angle. All three alternatives have $A=U$, $B=VDV_R^\dagger$. The vacuum masses initially are $A+xB,B+xA$ in common units. No mixing or mass is predicted at x=0.

|Right current|Construction|Squared ub|Squared td|Kinetic parity test Δ|
|---|---|---:|---:|---:|
|Reciprocal|$V^\dagger P^\dagger$, P diagonal special unitary|.000086590|.000016159|−7.352 × 10⁻¹³|
|Positive ratio|unitary factor W in $U^{-1}VD=XW$|.415223|.906224|+2.527 × 10⁻⁵|
|Hermitian parity|V|.000016159|.000086590|0|

The positive square root $X=(U^{-1}VD^2V^\dagger U^{-1})^{1/2}$ gives $B=AX$. It uses no new fit coordinate. Positivity of X fixes the polar factor. This alignment postulate permits a radically different right current. The [kinetic test](math415.md) compares second moments of the two summed Grams. For an isometric exchange even a unitary remix of the pair cannot change them. All four reciprocal branches have the same failure. An invertible change to Hermitian matrices can instead change the kinetic terms and the anomalous phase. A nonunitary representation of parity with transformed kinetic metrics describes different canonical inputs. These arguments concern exchange within the given pair. They do not exclude a larger field content.

## Exhaustion of the phase choices

Set $X=A^{-1}B$, $a={\rm tr} X$, $b={\rm tr}X^{-1}$ and $r=\det X>0$. The two normalized determinants are $f=1+ax+rbx^2+rx^3$ and $g=1+bx+ax^2/r+x^3/r$. The lock requires the individual real polynomial, a stronger premise than testing a single product at one x. For reciprocal phases $z=(s,t,1/(st))$, define rows
$$F_{p,n;j}=\sum_i V_{ij}V_{ji}(D_j/U_i)^p(D_j^2-U_i^2)^n.$$
Contract with z for $(p,n)=(1,0),(-1,0),(1,1),(-1,1)$. The outputs are $a,\bar b,{\rm tr}(XK),\overline{{\rm tr}(X^{-1}K)}$ with $K=B^\dagger B-A^\dagger A$. This follows by cyclicity and unitarity. A bar on a scalar denotes complex conjugation.

On the two unit circles the imaginary part equation for each of the first two rows becomes a quadratic in t after clearing st. Its coefficients are
$F_2 s-\bar F_3 s^2,\ F_1 s^2-\bar F_1,\ F_3-\bar F_2 s$.
For quadratics (p,q,r₀) and (P,Q,R), eliminate t by
$$(pR-r_0P)^2-(pQ-qP)(qR-r_0Q)=0.$$
After dividing out s this is a sextic. [Arb at 256 bits](cert.py) encloses the diagonal lift by bisection and uses unitary cofactors to avoid fragile eigenvectors. It isolates all six simple roots, excludes zero leading, constant and linear-elimination denominators, and recovers $t=-(pR-r_0P)/(pQ-qP)$. Two s moduli are about .71543 and 1.39775. For each remaining root the conjugate reciprocal is another root, disjoint from every other enclosure. It must be itself. Uniqueness of t then guarantees unit modulus for t too. This uses isolation and symmetry, beyond a numerical modulus tolerance. [Certificate](cert.log).

|h=arg s|k=arg t|Spectrum of X|Slope of W at 0|
|---:|---:|---|---:|
|−.00113045|−.03943532|one positive and a conjugate pair|−.599490|
|1.874010|1.352951|two negative and one positive|+.063324|
|2.464578|.712058|two negative and one positive|+.239151|
|3.141120|−3.104904|one positive and a conjugate pair|−.556720|

Spectra are numerical. The four nonzero slopes are enclosed at the nominal decimal inputs. For a separate necessary test of simultaneous four-moment cancellation, write the imaginary equations as a real 4 by 6 matrix on cosines then sines. Solve four coordinates in terms of two, p and q. Each unit circle now gives a linear equation for $(p^2,pq,q^2)$. The unique lifted solution has first times last minus middle squared about −44738.52, excluding zero even without imposing the product of phases. This test alone would leave exceptional palindromic cancellations open. The nonzero slopes exclude them for the locked branches. No interval claim over the whole charged error box.

## What the loop calculation establishes

[Physical derivation](phys415.md) starts with the swapped doublets in [Ferreira, Lavoura and Silva](https://arxiv.org/abs/1001.2561), Eqs. 3–4. Define $D=16π^2d/d\ln\mu$ in this section and $W=D\arg\det(M_uM_d)$. The inverse scalar wavefunction rotation is applied to the vacuum coefficients. Holding a coordinate fixed instead gives a spurious branch-one constant .076435 at x=0. Including crossed vertices, the exact first derivative for real pencils is

$$W=4x[(u-rxv)/f-(v-xu/r)/g],\qquad (u,v)=\Im\,{\rm tr}[(X,X^{-1})K].$$

[Lean](Work.lean) checks the numerator. [Z3](arrow.py) excludes extra real cases with r positive. Besides $u=v=0$ only $u=v$ and either $(r=1,a=b)$ or $(a=-r,b=-1/r)$ can cancel every direction. The reciprocal phase solutions therefore fail. Parity preserves both Hermitian matrices under the restricted quark evolution. The positive ratio cancels W but loses Hermiticity for noncommuting left Grams.

### How the leakage returns

The following sensitivity calculation goes beyond the scored first derivative. Set $t=\ln(\mu/M_I)/(16π^2)$, $c=6\,{\rm tr}(AB^\dagger)$. At x=0 the physical derivative vanishes for every A,B. But the co-running up and down admixtures start at $-ct,-c^*t$. After removing scalar mixing, $DA=L A+A R$, $DB=-L B-B R$, $L=AA^\dagger-BB^\dagger,\ R=-K$. The phase-rate terms linear in the two admixtures have coefficients $4\,{\rm tr}(XK)$ and $-4\,{\rm tr}(X^{-1}K)$ before taking the imaginary part. Thus the aligned phase starts with

$$-2t^2\Im[c\,{\rm tr}(XK)-c^*\,{\rm tr}(X^{-1}K)].$$

For positive X, c stays real under the full paired Yukawa flow. Put $C=\Im\det[A^\dagger A,X]$. The [cycle proof](math415.md) and [symbolic recurrence](math415.py) give the third derivatives of the imaginary traces as $s=-8(1+e_2(X))C$ and $q=8(1+e_2(X^{-1}))C$. Weak CP forces C nonzero here. The cubic phase coefficient is

$$\frac16[(xs+x^2rq)/f+(xq+x^2s/r)/g].$$

If it vanishes identically, the linear term forces $s=-q$, hence $a=r^2 b$. The quadratic term then requires $1/r-r-a+b=0$. Positivity gives $r=1,a=b$, where the cancellation indeed holds. This exception matters for a general theorem. The nominal ratio has r=.00281027. At x=0 the logarithmic phase derivative of the bare determinant product is $c\Im(a+b)$. Integration gives $c(s+q)t^4/24$, while moving x contributes $-c(s+q)t^4/6$. The net leading aligned term is $-c(s+q)t^4/8$. [Independent exact toy](phys415.log) checks coefficient 21120. At one log down the polar aligned quartic term is −4.31 × 10⁻¹⁹, larger than the cubic at $x=10^{-6}$.

|Branch|Frozen first term at 10⁻⁶|Aligned second term|Iterated at 0|Iterated at 10⁻⁶|
|---|---:|---:|---:|---:|
|1|+3.796 × 10⁻⁹|−1.794 × 10⁻⁶|−1.742 × 10⁻⁶|−1.738 × 10⁻⁶|
|2|−4.010 × 10⁻¹⁰|+4.995 × 10⁻⁶|+4.850 × 10⁻⁶|+4.850 × 10⁻⁶|
|3|−1.515 × 10⁻⁹|+2.329 × 10⁻⁶|+2.262 × 10⁻⁶|+2.261 × 10⁻⁶|
|4|+3.525 × 10⁻⁹|+2.694 × 10⁻⁶|+2.616 × 10⁻⁶|+2.619 × 10⁻⁶|
|Polar|0|0|−4.132 × 10⁻¹⁹|−4.302 × 10⁻¹⁹|
|Parity|0|0|0|0|

[Flow](flow.py) uses 75 decimal digits and evaluates order 10 and 14 Taylor polynomials for the fields. The phase differences are below 10⁻¹⁸ absolute. The analytic aligned quadratic coefficient is independently compared against the log determinant expansion. These are iterated one-loop results. They neither calculate the full physical two-loop coefficient nor show that an interval of precisely one log exists. Scalar potential and quark tadpole distinctions are in [the audit](phys415.md). Finite matching, gauge splitting, leptons and the bare-angle law remain open. The strong claim that survives is failure of protection within the specified vector field.
