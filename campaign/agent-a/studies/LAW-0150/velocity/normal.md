# The transverse shape equation through degree four

This check assumes the same moving mixed-Hessian comparison as the scalar argument. Write $\eta=Y_1$ for the first velocity and $\chi$ for the **second** coefficient of $X_1$ after its first coefficient is forced to zero. In this calculation alone the symbol X1 in the output means $\chi$. Let $N=n-b_{01}b_{10}$ where $n$ is the fourth normal coefficient. The relevant shape powers are one for $Y_1,b_{22},b_{33}$, two for $X_0,X_1,Y_0,b_{01},b_{10}$. Later shape corrections do not enter this coefficient. The lower normal equations vanish on this solved family and the coefficient of $n$ is tested here.

Set the free second additions $h$ to zero temporarily. The [preparation](pure.py) sets
$$
b(\lambda)=\lambda LE + LC,\qquad a(\lambda)=\lambda a.
$$
Here $E$ is the velocity contribution at four, $C$ the response to the delayed weight-one tangents, both evaluated before radial scaling. This notation treats $C$ as an evaluated vector. The second coefficient is independent of $\chi$. Omit the free third addition initially. The lower bundle equations still hold through four. Its eventual contribution to the normal fourth coefficient is $g^Tc$, since a third change can first pair with the tangent in the leading quadratic normal test. The $\chi$ correction in $c$ is $LE_{X_1}\chi$.

For these fixed shape coefficients differentiate the bundle cochains in $\lambda$ and evaluate at one. A term of order $i$ with shape powers of total cost $d$ acquires a factor $i-d$. This follows from the scaling above and the ordered recursion. Let $U$ denote the normal variation. [normal4.cpp](normal4.cpp) takes the products $(\partial_\lambda A)(UA)$ and $(UA)(\partial_\lambda A)$ separately. To reduce in the twisted complex, at each degree subtract the lower coefficients of
$$
(d_z-d)T+AT-TA
$$
before solving with the undeformed differential $d$ for the next degree-two primitive in $T$. Through order three both products are exact after subtraction, verified by reapplying $d$. At four the program checks closure, tests exactness against the residue, and requires both orders to agree. This implements the mixed derivative under the comparison hypothesis. It uses no cyclic permutation of bare ordered products.

The nonzero [residues](normal.dat) give a numerator, the integration divisor $4-d$, then the shape indices. The scale is $12^5$ with the extra factor from $U$. The integral from $\lambda=0$ to $1$ is
$$
\frac{165888\chi-55296\eta^2}{2\cdot12^5}=\frac{\chi}{3}-\frac{\eta^2}{9}.
$$
At $\lambda=0$ the bundle starts with $t^2 LC$, so its only normal contribution at four is $q(LC)=0$, verified with the quadratic table. Adding the omitted $g^Tc=-\chi/3+\eta^2/9+64N/55$ cancels both velocity terms. The kernel part of the third addition drops out by $g^TK=0$.

Finally, on the family solved through five, $\partial_n P_8$ equals the normal fourth row. The response through the bundle starts at order three, and its product with the residual starts at nine. Thus the dependence on the free second coordinates is recovered by differentiating their projected sixth rows in $n$. [normal.py](normal.py) verifies that derivative is independent of those coordinates, giving
$$
[t^4]F_{b_{00}} =
\frac{64 N-31h_1+31h_2-32h_{11}+24h_{12}+37\eta T}{55}.
$$
A nonzero common trace normalization leaves this zero test unchanged. The cochain products, integration and mixed derivative test share the same resolution and splitting.
