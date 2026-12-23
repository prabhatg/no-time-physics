# Can rotations create a common set of area standards?

## H16 microscopic proposal

Send a three-component internal reference across an oriented link with rotation $U_{ab}$. Reversal inverts the rotation. Changing bases at vertices acts by $U_{ab}\mapsto g_a U_{ab}g_b^{-1}$. Compare loop returns at the *same* vertex. In general $UVU^{-1}V^{-1}$ differs from identity. An unbased trace loses the axis. A spinor probe additionally needs a choice of lift. A scalar enclosed energy cannot encode the order of rotations about different axes.

Assume a smooth oriented four-dimensional patch, local $SU(2)$ transport and elementary loops shrinking with chart step $h$. Normalize $J_i=-i\sigma_i/2$, so $[J_i,J_j]=\epsilon_{ijk}J_k$. The leading logarithm of a face return is $h^2 F_{\mu\nu}+O(h^3)$ in a regular chart, $F^i=dA^i+\epsilon_{ijk}A^j\wedge A^k/2$. Collect the six oriented face readings. A candidate discrete cost uses their three complementary oriented face pairs, summed symmetrically in the internal indices, with all transports based at one corner. The continuum input is

$$
X^{ij}\nu=F^i\wedge F^j .
$$

Here $\nu$ is an arbitrary positive coordinate volume. No length is assigned to $h$. Selecting a four-dimensional patch, the face pairing, the branch of the logarithm and the continuum limit are inputs. A noncommutator derivative contribution can also give curvature. Noncommutativity alone does not select this functional.

**Local exchange postulate.** In a definite patch take $X>0$. Allow internal resources to rotate among three channels, represented by $P=P^T>0$, $\mathrm{tr}P=1$. Each channel pays squared load divided by share. This is motivated by dividing a conserved amplitude $a$ among $n$ equivalent carriers with quadratic cost. Minimizing $\sum a_j^2$ subject to $\sum a_j=a$ gives $a^2/n$. Identifying the squared loads with curvature wedge eigenvalues is a further hypothesis. The wedge pairing is generally indefinite, and a conserved carrier count realizing it is unknown.

Take the sum of minimized local costs as a stationary action for the link variables. This last dynamical postulate goes beyond minimizing a cell with fixed inputs. No independent Palatini action, tetrad or simplicity constraint is used in this step.

## Elimination and a restricted converse

Let $R=\sqrt X$ be the positive root, $s=\mathrm{tr}R$. The matrix identity

$$
\mathrm{tr}(P^{-1}X)-s^2
=\|P^{-1/2}R-sP^{1/2}\|_F^2
$$

uses only trace cyclicity and the unit budget. It gives a unique minimizer even without assuming a common eigenbasis. Then

$$
P=R/s,\qquad \mathcal L(X)=s^2,\qquad
B^i=(P^{-1})^{ij}F^j,\qquad
B^i\wedge B^j=s^2\delta^{ij}\nu .
$$

The last equality follows from $P^{-1}XP^{-1}=s^2 I$. The same $B$ is the response because $\delta(\mathcal L\nu)=2B^i\wedge\delta F^i$. The arbitrary volume cancels by homogeneity. In contrast to [0452](../LAW-0452/area.md), equal and orthogonal areas follow from extremizing the shares. Their existence is conditional on the input domain and postulate.

**Converse.** Consider the class $\mathrm{tr}[X f(P)]$ with smooth positive, strictly decreasing, strictly convex scalar $f$ on $(0,1)$ diverging at zero. Demand that the *variational* response give equal diagonal wedge products at every positive input. At any prescribed diagonal interior allocation $p_i$ summing to one choose $x_i=-1/f'(p_i)>0$. The allocation is stationary and uniquely minimizing on the diagonal by strict convexity. Off-diagonal mixing cannot beat it, since the diagonal of $f(P)$ majorizes the corresponding elementwise cost in the sense $[f(P)]_{ii}\ge f(P_{ii})$ by scalar Jensen on spectral weights. Thus stationarity gives equal $x_i f'(p_i)$ while simplicity requires equal $x_i f(p_i)^2$. Therefore $-f'/f^2$ is constant on any triple. Any two shares can be compared through a sufficiently small common third share in two triples. Integrating gives $1/f(p)=ap+b$. Divergence at zero forces $b=0$.

This is uniqueness within the stated class and definition of area response. It is not an independent physical reason for requiring simplicity. For example adding $k\,\mathrm{tr}X$ to the reduced action shifts $B$ by $kF$, changing literal wedge readings without changing bulk equations because $D_A F=0$. A boundary prescription or an independent area instrument is required to distinguish those definitions. [Other rivals](bench.md) match small perturbations and change finite response.

## Geometry without an input metric

For positive compact data take $\Sigma=B/\Lambda$, $\Lambda>0$ a supplied normalization of dimension inverse area. The representative with $\Sigma^i\wedge\Sigma^j=2\delta^{ij}V$ has $V=s^2\nu/(2\Lambda^2)$. The Urbantke density, in our orientation and component convention, is

$$
V_{\rm coord}g_{\mu\nu}=
\frac1{12}\epsilon_{ijk}\tilde\epsilon^{abcd}
\Sigma^i_{\mu a}\Sigma^j_{bc}\Sigma^k_{d\nu}.
$$

Here $V_{\rm coord}$ multiplies the oriented coordinate four-volume. A definite three-plane in the space of real two-forms yields **Riemannian** signature. No physical clock follows from this alone. The [numerical reconstruction](geometry.py) used 64 random frames with $\Sigma^1=e^0\wedge e^1+e^2\wedge e^3$ and cyclic partners, independent positive eigenvalues normalized to sum one, and rotated frames. It recovered the shares, volume, metric and internal covariance to $10^{-9}$ and checked the reduced-action derivative independently. These are kinematic realizations at a point. They do not sample solutions of the global equations.

**Two different readings.** The matrix $X$ and even the volume do not determine either duration or length. Replacing $e^I$ by a volume-preserving stretch $\mathrm{diag}(2,1/2,1,1)e^I$ leaves the entire wedge matrix and $P$ unchanged in the test, but doubles the magnitude of an edge along 0 and halves the one along 1. Compare fixed ports, not a simultaneous coordinate transformation of all apparatus. Full oriented face records distinguish the frames. On a real Lorentzian continuation one can compute a timelike proper duration $\int\sqrt{-g(dx,dx)}/c$ and a spacelike ruler on a specified observer slice. A radar range uses a null return and a calibrated emitter. Duration still needs a clock, a time orientation and a conversion scale. Neither an irreversible arrow nor an absolute length is obtained from counts.

## Where Einstein gravity enters

Vary the connection at fixed boundary data. Integration by parts yields $D_A B=0$. Thus $D_A\Sigma=0$ and

$$
F=M\Sigma,\qquad M=\Lambda P,\quad M=M^T,\quad
M=\frac{\Lambda}{3}I+\Psi,\quad \mathrm{tr}\Psi=0 .
$$

For a nondegenerate orthonormal self-dual triple the compatible chiral connection is the self-dual Levi-Civita connection. In the two-form curvature decomposition the missing opposite-duality block is traceless Ricci. The trace of the same-duality block is scalar curvature divided by four. Thus these equations give $R_{\mu\nu}=\Lambda g_{\mu\nu}$ in vacuum, with $\Psi$ the self-dual Weyl part. The Bianchi identity gives $(D_A\Psi^{ij})\wedge\Sigma^j=0$. A vacuum tidal field can arrive from outside. No scalar count of enclosed matter fixes it.

The eliminated action is exactly [Krasnov's pure-connection GR functional](https://arxiv.org/abs/1103.4498) on the regular branch. The proposed explanation of its square root is the resource rule. This equivalence limits the novelty claim. [Signature, source and branch tests](gravity.md) determine where the explanation stops.
