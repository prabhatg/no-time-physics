# An induced SU(3) flux model and its species test

[Forecast and exploratory extensions](charge-plan.md) · [Independent checks](charge.py) · [Output](charge.log)

**One charged species fails refinement. Two permit a finite fundamental tension and predict a second tension.** This is an explicit two-dimensional alternative to [independent center defects](../LAW-0344/gauge.md). It costs a Euclidean ensemble of local auxiliaries, a supplied square grid and a tuned mass. No link to the cosmological length or four-dimensional nuclear dynamics follows.

## From work to two different responses

On a square take a complex triplet per corner, unit hopping and potential matrix defined by
$$
z^* K z = m^2 \sum_j |z_j|^2 + \sum_j |z_{j+1}-U_j z_j|^2.
$$
The links transport between site frames, with determinant one. Full polarized exponential-drive work measures $R_s=(s^2+K)^{-1}$, including relative phases via transported drives. In the flat calibration $(R_{.7}^{-1})_{11}-.7^2-2=.09$ in squared frequency units. Equal drive normalization, clocks and accessible color phases are inputs. Gauge-transform three links to identity. Write $U=U_3U_2U_1U_0$ for the remaining holonomy. For each eigenphase $t$, twisted translations have fourth power $e^{it}$ up to orientation. The four squared frequencies are
$$
\lambda_j=m^2+2-2\cos[(2\pi j+t)/4].
$$
Multiplying the four factors gives
$$
\det(s^2+K)=\det[2\cosh(4\alpha_s)I-U-U^*],\qquad
\cosh\alpha_s=1+(m^2+s^2)/2.
$$
Differentiating the log determinant in $s^2$ returns $\mathrm{Tr}\,R_s$. The noncommuting test in the log passes both reductions with relative errors below $10^{-10}$.

For the quantum ground state with $\hbar=1$, complex coordinates count twice, $E_0=\sum\sqrt{\lambda_j}$ over colors and modes. For an independent classical complex Gaussian integral per face, $w\propto1/\det K$. Thus
$$
-\partial_t E_0=-\int_0^\infty\mathrm{Tr}(R_s\partial_tK)\,ds/\pi,\qquad
\partial_t\log w=-\mathrm{Tr}(R_0\partial_tK).
$$
At eigenphases $(.4,-.4,0)$ the current and statistical score are −.100080 and −.882147. Both pass direct finite differences. Gauge invariance gives the vertex Ward identity by differentiating under independent site rotations. The applied field and drive have external sources. The Gaussian integral adds a hypothesis beyond causal work. Summing independent charge copies multiplies both responses, so a calibrated total current provides a species test.

## Can this support a static force?

On a simply connected open two-dimensional lattice, integrate shared links with Haar measure and attach F independent copies per face. Put $\alpha=\alpha_0$ and $q=e^{-4\alpha}$. A face has weight proportional to
$$
w_F=|\det(I-qU)|^{-2F}.
$$
A tree gauge fixes all vertical links and the bottom row. Successive horizontal links along each column can then be replaced by plaquette variables with unit Haar Jacobian. Each average of an irreducible representation is a scalar by conjugation symmetry. Integrating a rectangle strip by strip therefore gives the normalized Wilson expectation $p_R^{N_xN_t}$ with $p_R=\langle\chi_R\rangle/\dim R$. Interpreting one grid axis as Euclidean time yields a static potential $V_R(L)=-L\log p_R/a^2$ for physical spacing a. The lattice and its temporal interpretation are supplied. This is a pure link model after local auxiliary integration, with no propagating quark screening between cells.

Write $f=\det(I-qU)^{-F}$ and use Haar inner products. In SU(3) labels $(b,c)$ the coefficients of $f$ are
$$
d_{bc}^{(1)}=q^b\delta_{c0},\qquad d_{bc}^{(2)}=(b+1)q^{b+2c}.
$$
Indeed a single geometric expansion generates symmetric powers of the triplet. For two factors the product of symmetric powers of ranks i and j contains each two-row diagram $(i+j-c,c)$ once for $0\le c\le\min(i,j)$, by adding a horizontal strip. At fixed $(b,c)$ this allows $i=c,\ldots,c+b$. Multiplication by the fundamental sends each label to $(b+1,c),(b-1,c+1),(b,c-1)$, omitting negatives. These rules also follow directly by expanding the alternant $\det[x_i^{b+c+2},x_i^{c+1},1]/\det[x_i^2,x_i,1]$ with $\prod x_i=1$.

Orthogonality gives $3p_3=\langle f,\chi_3 f\rangle/\|f\|^2$. For one copy only the first shift overlaps. For two, the three contributions are $2q/(1+q^2),2q^3/(1+q^2),q^2$ by geometric summation. Thus
$$
p_3^{(1)}=q/3,\qquad p_3^{(2)}=(2q+q^2)/3.
$$
One copy has tension at least $\log(3)/a^2$ at every positive mass. At calibration $p_3=.10084635$, so a two by three rectangle gives $1.0518674\times10^{-6}$. Two copies give $.23220265$ for one face. Both pass direct Haar quadrature using the squared Vandermonde on 96 and 192 points per angle to $10^{-8}$.

**Exploratory rescue.** Set $\alpha=3\sigma a^2/16$ to obtain finite fundamental tension $\sigma$ as $a\to0$. At $a=1/16,\sigma=1$ the result is .999756. The required dimensionless mass vanishes quadratically and the charged gap closes. This adds a free scale. Even then the adjoint is predictive. Since $\chi_8=|\chi_3|^2-1$, use $1+8p_8=\|\chi_3 f\|^2/\|f\|^2$. One copy gives $1+q^2$. For two, the shifted coefficient divided by $d_{bc}$ is $2/q+q^2$ for $c>0$, or $b/[(b+1)q]+q^2$ for $c=0$. Thus
$$
1+8p_8=q^4(2/q+q^2)^2+(1-q^4)(1+4q^3/(1+q^2)+q^4).
$$
The linear deficits of $p_8,p_3$ in $1-q$ are $5/2,4/3$, giving the limiting tension ratio **15/8**. At spacing 1/64 the log ratio is 1.875011. This predicts unscreened adjoint flux in this ensemble, an explicit limitation.

**Rival.** Independently center-randomize each face with probability 1/2 using a uniform SU(3) center phase in the tree gauge. All adjoint records survive exactly while $p_3$ halves. The single-copy lattice tension rises from 2.29416 to 2.98730. A fundamental loop distinguishes this rival. A center-only law instead has $p_8=1$, missing both measured-model adjoint responses. Here flux has noncentral structure, but no derivation of the four-dimensional magnetic response or finite nuclear binding follows. A test on long adjoint strings that finds screening excludes the unscreened extrapolation. All numbers are model expectations, with no inference of experimental precision.
