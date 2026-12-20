# Independent insertion test on a de Sitter slab

[Forecast](insert-plan.md) · [Evaluator](insert.py) · [Diagnostics](insert.log)

The lead supplied the action, the three required contributions, k and the slab boundaries. I used direct physical cones without access to the lead scores. The script ran in Python before the shared executor disconnected. The files were reconstructed from its transcript. GitHub Actions and an independent local rerun reproduced the displayed log. This is a numerical test of the ensemble mean.

## Calculation

Use H units, patch conformal time η, volume element $|\eta|^{-4}d\eta\,d^3r$, and insertion at $z=(-1,0)$. Put $P=30$ and let the future end after F e-folds. A past endpoint is $y=(-a,\mathbf r)$ with $a=e^u$, $0\le u\le P$, and a future endpoint is $x=(-b,\mathbf s)$ with $b=e^{-v}$, $0\le v\le F$. A spatial cutoff is unnecessary for a local variation on a finite slab. Write $B=4\pi/3$, $c=(Hk)^{-4}=\mu^4/36$, $\mu=m/H$. At fixed u,v the radii are $r=(a-1)R$, $s=(1-b)S$ with independent fractions R,S of density $3R^2,3S^2$ on [0,1] and the angle cosine h uniform on [−1,1]. The remaining time measures are
$$
 dV_-=B(1-e^{-u})^3\,du,\qquad dV_+=B(e^v-1)^3\,dv .
$$
Use the [diamond volume law](../LAW-0345/patch.md) with
$$
 Z=\frac{(a-b)^2-r^2-s^2+2rsh}{4ab},\qquad
 t_{yx}=cB[\log(1+Z)-Z/(1+Z)] .
$$
For a single endpoint Z simplifies to $\sinh^2(u/2)(1-R^2)$ or its v,S counterpart. The function $W(t)=e^{-t}(1-9t+8t^2-4t^3/3)$ has derivative $e^{-t}(-10+25t-12t^2+4t^3/3)$.

Vary the physical volume at fixed conformal causal support in the action given by volume minus c times the weighted ordered pairs. The derivative density is
$$
 D=1-A-U-I,\quad A=c\int_- W(t_{yz}),\quad U=c\int_+ W(t_{zx}),\quad
 I=c^2\int_-\int_+ W'(t_{yx}).
$$
All indicated radial and angular averages are included. Either endpoint can equal z. All intervals spanning z also change volume. A conformal perturbation $\delta g=2\sigma g$ multiplies D by four in the variation against $\sigma\,dV$. This is a trace variation at fixed boundaries.

|F|D at μ=.1|D at μ=.3|−I/U at μ=.1|−I/U at μ=.3|
|---:|---:|---:|---:|---:|
|0|.999673|.976457|undefined|undefined|
|3|.974724|−.533652|.003275|.25329|
|5|−11.2577|−732.466|.003276|.25424|
|10|−4.12745e7|−2.34012e9|.003277|.26144|
|30|−4.70355e33|−2.05034e35|.003282|.30120|

All gates passed. The evaluator takes $R=1-j^3$ and similarly S, $h=2j^2-1$ for independent uniform Gauss variables j with Jacobians included. It expands the numerator of Z into nonnegative pieces and factors out $e^{3F}$ for U and I. The log reports scaled U and I and unscaled D. The maximum relative shift between 16 and 28 Gauss nodes per variable was $9.62\times10^{-5}$. The 28-node volume normalization errors stayed below $1.6\times10^{-13}$. The independent scrambled-net calculation uses uniform volumes within balls and importance density proportional to $e^{3v}$. At F=30 it gives $e^{-3F}I$ for μ=.3 of $-7.24145665\times10^{-5}$ with standard error $7.12\times10^{-12}$ across twelve scrambles versus $-7.24145522\times10^{-5}$ by quadrature. Rows use the same seeds.

## Extension after scoring · eventual sign reversal

Fix P and put $\alpha=cB$. Here $0<\alpha<1$ and $c\int_-dV<.027$. Define
$$
 L_z=(1-S^2)/4,\quad L_y=(a^2-r^2-S^2+2rSh)/(4a).
$$
At fixed u,R,S,h away from a zero-measure boundary as $v\to\infty$, $t_{yx}=\alpha(v+\log L_y-1+o(1))$ and similarly with $L_z$ for $t_{zx}$. Interval inclusion gives $L_y\ge L_z$.

Set $w=F-v$. Divide U and I by $F^3e^{(3-\alpha)F}$. For large F the polynomial factors divided by $F^3$ are bounded uniformly since $t_{yx}\le\alpha(P+F)$. The exponential part after extracting the leading scale is bounded by a constant times $e^{-(3-\alpha)w}(1-S^2)^{-\alpha}$, using $t_{yx}\ge t_{zx}$ and $1+Z_{zx}\ge e^v(1-S^2)/4$. Extend integrands by zero at $w>F$ and apply dominated convergence. The opposite cubic coefficients of W and W′ give
$$
 \lim_{F\to\infty}\frac{D}{F^3e^{(3-\alpha)F}}
 =\frac{4cB\alpha^3e^\alpha}{3(3-\alpha)}
 \left[\mathbb E L_z^{-\alpha}-c\int_-\mathbb E L_y^{-\alpha}\,dV_-\right]>0 .
$$
The second term in brackets is bounded by $c\int_-dV$ times the first. Thus the sign changes again beyond F=30. This concerns a fixed finite past, without boundary counterterms or a new measure. Future dependence of a variational derivative alone does not establish experimental signalling.
