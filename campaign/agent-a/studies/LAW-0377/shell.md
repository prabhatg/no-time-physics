# Changing the source size to predict a displacement

[Protocol](protocol.md) · [Source action](source.md) · [Nine-state calculation](shell.py) · [Intervals](shell.log) · [Post-review attacks](rivals.log) · [Formal algebra](Work.lean)

## A shape measurement and a distance measurement

Take the static weak-field limit of the common [matter energy](source.md). Assume thin spherical shells of equal mass at radii h, 2h, 3h on each arm, disjoint even for the nearest setting. Use a fixed center frame, unscreened linear couplings independent of setting, and no joint support interaction. Include stored work, clamps and all reservoirs in the fixed energy requirement. A radial change of the total mass or charge outside the modeled distribution invalidates this comparison. Self energies depending on only one setting cancel.

Define $L=R/h$, $u=\mu h$, $J(u)=\sinh(u)/u$ with $J(0)=1$. For an external point at distance R from a shell of radius r the angular average is
$\int_{R-r}^{R+r}e^{-\mu s}ds/(2Rr)=e^{-\mu R}J(\mu r)/R$.
Averaging a second time gives $J(iu)J(ju)$ for the two shells. This is the modified Helmholtz mean-value identity. A harmonic exterior has the ordinary mean-value property and is independent of either radius. Multiplying the attraction-positive interaction by $R/(GM_1M_2)$ leaves a matrix of these products weighted by $\alpha e^{-Lu}$. Take row and column contrasts $A=(-1,1,0)$ and $B=(1,-4,3)/4$. Both annihilate constants. The hyperbolic addition formulas give $BJ=\cosh(u)AJ$.

Thus the AA, AB and BB contrasts are precisely
$$
(X,Y,Z)=\int(1,c,c^2)\,dw,\quad c=\cosh u,\quad
dw=e^{-Lu}[J(2u)-J(u)]^2\,d\alpha(u).
$$
Assume finite integrals over the whole tested range. A common nonnegative spectrum implies $Y>X>0$ if there is visible massive weight, and $XZ-Y^2=X^2\mathrm{Var}_w(c)$ with normalized variance. Equality detects a single visible inverse range. An arbitrary massless component is invisible. Positivity of a quantum spectral measure alone need not imply a positive cross weight for two dissimilar materials. Signed weights invalidate both variance tests.

Write $t=e^{-u}$ and $X_\pm=X(L\pm1)$. Since $t+1/t=2c$,

$$
X_+=2Y-X_-,\qquad X_+X_-\ge X^2,\qquad
X_+\ge Y-\sqrt{Y^2-X^2}.
$$

Only the first identity survives arbitrary signed mixtures. Its absolute error is bounded by $2|\delta Y|+|\delta X_-|$ before the target error. With positive weights equality in the last two statements requires constant t almost everywhere by Cauchy–Schwarz. The one-pole prediction uses X,Y alone. At mean $Y/X$ near one the square-root formula is poorly conditioned. The [code](shell.py) bounds the target margin directly by evaluating the most favorable allowed input values.

## From energy to force

For inward-positive force use the same contrasts on force multiplied by $R^2/(GM_1M_2)$, denoting them P,Q,S. The integrand acquires $1+Lu$ by differentiation with the shell radii fixed. For one pole $P=X[1+L\,\mathrm{arcosh}(Y/X)]$. More generally Jensen bounds give $1-L\log(X_+/X)\le P/X\le1+L\,\mathrm{arcosh}(Y/X)$. Even without energy readout the following recurrence holds for mixtures including signed ones,

$$
P(L+2)+P(L-2)+2P(L)-4[Q(L+1)+Q(L-1)]+4S(L)=0 .
$$

Apply the centered second difference with diagonal $-2c$ twice to an affine function of L times $t^L$. The first application leaves a constant times $t^L$, the second kills it. Tests require the same unscaled source across settings and the correct force normalization at each R. These formulas use flat three-space and known translations. As an analytic curvature control on a three-space of constant negative curvature $-k^2$, the decaying Green profile is proportional to $e^{-\nu R}/S_k(R)$, $S_k=\sinh(kR)/k$ and $\nu^2=\mu^2+k^2$. The radial Laplacian acting on $v/S_k$ gives $(v''-k^2v)/S_k$. The normalized spherical multiplier is $\sinh(\nu r)/[\nu S_k(r)]$. It stays one at μ=0 but $J_2/J_1=\cosh(\nu h)/\cosh(kh)$ for μ>0. Flat shape factors and the R scaling no longer apply. A failed recurrence need not identify curvature.

|Synthetic model, L=9|X|Single predicted X₊/X|Observed minus predicted, in units X|P minus prediction, in units X|
|---|---:|---:|---:|---:|
|Massless|0|undefined|zero unscaled|zero unscaled|
|u=.7, α=.01|1.40414 × 10⁻⁶|.496585|zero within tolerance|zero within tolerance|
|u=.4 and 1.1, equal bare weights|1.11218 × 10⁻⁶|.564132|+.056034|−.615848|
|Signed pair|9.30351 × 10⁻⁷|outside positive class|determinant −5.40147 × 10⁻¹⁵|recurrence holds|

At absolute errors .001 X on each input and target the positive pair's forward miss is still above .0524 X and the normalized determinant margin above .0389. Both also survive errors of .000001 X. All ideal recurrences meet the frozen unscaled $10^{-20}$ tolerance. A 5% error in one translation produces a .01708 X error even for a pure pole. A six-axis shell leaks .00013846 of the Newton energy, $5.90\times10^{12}$ times the nominal material signal. Precision and identifiability both fail for that apparatus.

## Two calibration-matched attacks from physical review

* **Symmetric charge drift.** Change u=.7 to v=.7002. Set each material slope ratio on both arms to $e^{9(v-u)/2}J(iu)/J(iv)$. All nine scalar energies coincide at L=9 and both reciprocity and rank pass. Yet $X_+$ changes by a factor .99980002 and P by 1.00024658. The slopes can vary while the zero-field masses stay fixed. The original one-arm drift test only catches an asymmetric case.
* **Conservative support.** Take $z=(J(iu),J(ju))$ and two mechanical modes x with energy $x^TKx/2-\lambda z^Tx+\lambda^2 z^Tz/2$. Set $K^{-1}$ to have unit diagonal and off-diagonal f. Stability requires $|f|<1$. Minimizing gives $-\lambda^2 f z_1z_2$. Let $f_0=.1(9/L)e^{-u(L-9)}$, fix λ to match the energy scale, and put $f=f_0[1+.01(L-9)^2]$. It is stable throughout 7 to 11, matches all nine energies **and their forces** at 9, and shifts the translated response by 1%. At equilibrium the determinant free energy is setting-independent. The frame takes reaction forces. With zero quadratic change the support copies all static settings. Remove or exchange the support independently and measure its modes. No static table alone identifies a field against this class.

[Reproduction](rivals.py) checks the charge matrices, minimized energy, stability at sampled settings and force ratios. In the continuous window $|f|\le .1(9/7)e^{1.4}(1.04)<.55$.

## The same particle must have the same mass

With h=.01 m, $M_i=.01$ kg, $q=.28898$ and $d=10^{-6}$ the coefficient is $2q^2d^2$. The u=.7 benchmark corresponds to $mc^2=1.38129\times10^{-5}$ eV and a mixed force $1.41065\times10^{-28}$ N. The nuclear-clock injection instead uses $10^{-20}$ eV. Holding this mass, charge and d fixed gives $u=5.06773\times10^{-16}$ and **$2.26924\times10^{-87}$ N**. The long-range force is almost exactly removed by these shape contrasts. The direct form-factor calculation uses 640 bits and avoids subtracting the Newton term. The mechanical example in [source.md](source.md) has another chosen range. These benchmarks do not constitute a shared detection. The energy divided by Planck's h in [shell.log](shell.log) is a frequency equivalent of a whole assembly energy. Reading it would require coherent branches or an actual transition and control of the work source.
