# Why a factor of 32, and what can remove it?

[Forecast](mellin-plan.md) · [Exact polynomial expansion](mellin.py) · [Symbolic output](mellin.log) · [Independent quadrature](improve.log)

## Derivation

For a finite list of pair counts with weights $v_n$, let $W(z)=e^{-z}\sum v_nz^n/n!$ and
$M(p)=\int_0^\infty z^{p-1}W(z)dz=\Gamma(p)Q(p)$, where $Q(p)=\sum v_n(p)_n/n!$ and $(p)_n$ is a rising factorial. Take successive weights for 0,1,2,… intervening events. For the original four weights
$Q=-4(p-1/2)(p-1)(p-3/2)/3$.

Taylor-expand the two shape responses in $q^{2m}$, m=1,2, at fixed slab. [Shear](shear.md) has an ordinary radial kernel. [Trace](trace.md) also has $zW'$ and $z^2W''$, which turn into $-pM$ and $p(p+1)M$ on the Mellin contour. Removing a common π gives polynomials $G_m(w,p)=\sum_j g_j(p)w^j$ in squared radial fraction w. For shear these are

$$G_1=(55w^2-12w+1)/180,\quad
G_2=-(4459w^3+1265w^2-795w+15)/1512000.$$

For trace see the last two lines of [the exact calculation](mellin.log). The symbolic evaluator integrates the prolate ellipsoid and the angular polynomials before taking the high-density limit. Each Taylor coefficient is the vertical inverse Mellin integral, divided by $2πi$, of

$$
-\frac{4π}{\sqrt6}\,
\frac{\rho^{3/2-p}c^{-p}M(p)}{(4+2m-4p)(5+2m-4p)}
\sum_j \frac{g_j(p)}2\,{\rm B}(j+1/2,1-2p),\qquad c=π/24.
$$

Start at $0<\Re p<1/2$. The denominators are the integral over pair time including the factor 1−T. For the polynomial times exponential weights, gamma decay beats the polynomial factors, so moving right gives minus the crossed residues. The first three zeros of Q remove simple radial poles. At 3/2 the m=1 time pole remains. At 7/4 the m=1 time pole is canceled by reciprocal gamma zeros for $j\le2$. At 2 the m=2 time and radial poles coincide. The radial residue there on $w^j$ is $(j-1/2)(j-3/2)(j-5/2)/24$.

Denote the unnormalized coefficients by $A(q)-A(0)=a_1q^2+a_2q^4+\cdots$. For the original weights,

|Profile|$a_1$ through order $1/\sqrt\rho$|Coefficient of $\log\rho/\sqrt\rho$ in $a_2$|
|---|---|---|
|Shear|$-1/2+6\sqrt6/(5π\sqrt\rho)$|$\sqrt6/(50π)$|
|Conformal|$3/2+24\sqrt6/(5π\sqrt\rho)$|$-48\sqrt6/(25π)$|

The log coefficients **after dividing by their respective Einstein coefficients** are $-\sqrt6/(25π)$ and $-32\sqrt6/(25π)$. For general admissible Q both logs are multiplied by the same $M(2)/(-1)$. If this moment is nonzero a common multiplier fails even at the level of the Taylor coefficients. This is a statement about two static paths in a finite window. It is not a ratio of two particle residues. Keeping only the logarithm is not an approximation justified at q=8. Terms without a log at the same inverse density and all higher powers of q matter there.

Validation included one important correction. The initial symbolic expansion of the geodesic relaxation retained two extra powers of the inclination. It gave the right residue ratio but [wrong finite polynomials](power-failure.log). [Full-angle comparison](expansion-failure.log) missed by .001. Dividing the relaxation series by the squared line phase restores the correct powers, reducing the error at qT=.15 to $5.34\,10^{-10}$. [Direct and contour evaluations](improve.py) agree at 4096 to better than $10^{-6}$. Integration at requested $10^{-11}$ absolute tolerance raised a roundoff warning. No such precision is claimed. The finite-difference estimate of the normalized log ratio from $2^{60}$ and $2^{80}$ is 31.99872, using numerical contour displacement and small circles for the residues. This tests the residue calculation on the same polynomials, without simulating huge orders. The auxiliary absolute slope tolerance .0001 after one cancellation failed for trace (.000214). A finite difference still contains further powers even with the logarithm removed.

## Changing the layer rule

[First cancellation](improve-plan.md) · [Second zero](layers-plan.md) · [Exact minimum and scores](layers.log) · [Held wavelengths](reserve-plan.md) · [Resolution](reserve.log)

Applying $2(2+z\partial_z)$ multiplies Q by $4-2p$. Thus $Q'(3/2)$ stays −2/3. A single application removes the logarithmic pole, two remove the full pole at p=2. The first three pair lists are

* 1, −9, 16, −8
* 4, −56, 164, −176, 64
* 16, −344, 1536, −2744, 2176, −640

The isolated element weight must be set separately. In the constant-field flat prescription, the pair volume integral scales as $1/\rho$. Its coefficient relative to the original is $Q'(1)/(1/3)$ from the log moment at 1. Equivalently moving the density derivative through this bulk term multiplies it by 2 per application. The first plan incorrectly chose the value of W at zero, 4 for the five-layer case. That would leave an extensive volume term. The corrected element weights are 1,2,4. Neither volume-preserving shear nor homogeneous-subtracted conformal scores used this coefficient. A freely added cosmological volume term remains possible.

Define the cost as $\int_0^\infty \mathbb E[v_{N_z}^2]dz=\sum_n v_n^2$ for $N_z$ Poisson with mean z. This is a single-pair second moment under a specified uniform integral, not a prediction of the full variance. At 65536 the six-layer rule passes both accuracy gates at .04928 maximum deviation and .04583 maximum split. Its cost is 15,152,000 versus 402. [Z3](gates.py) checks uniqueness at six and impossibility at five under these six linear constraints.

Use all three original zeros, fixed Newton derivative, and a double zero at two. With more layers solve the exact minimum norm problem $v=A^T(AA^T)^{-1}b$ where rows evaluate Q and Q′ at the prescribed arguments. [Lean](Layer.lean) proves the finite orthogonal cost decomposition given feasibility and stationarity. [Rational solver](layers.py) verifies those equations exactly. The [extended rule](reserve.py) additionally imposes $Q(5/2)=0$ to suppress the next radial pole. Its coefficient vectors are regenerated exactly and hashed. The tuned quantities are moments alone. No wavelengths enter the construction.

|Rule|Integrated cost|Worst error at 65536|Worst error at 262144|
|---|---:|---:|---:|
|Six, double zero|15,152,000|4.93%|1.65%|
|48, double|200.45|15.48%|5.47%|
|48, extra zero|6082.11|3.73%|1.15%|
|96, double|22.25|23.23%|8.37%|
|96, extra zero|505.02|5.82%|1.84%|
|192, double|3.11|35.07%|12.87%|
|192, extra zero|57.12|9.08%|2.96%|

The 192-weight extra-zero rule passes at **262144 only**, with worst split .02720. None passes the full cost and accuracy gates at 65536. The [data](reserve.dat) cover q=1 through 8, including held q=3,5,6,7. The first 320→512 quadrature change at 262144 was .02979 and failed. At 512→680 the change was .0000134 across all models, .00000104 for the selected rule. At 65536 the change was below .000004. These are empirical stability checks. The smoother rule has a longer range in interval count and a finite-slab cost in nonlocality. There is no claim of a unique preferred number of layers.

## Full orders versus the derivative of an ensemble

[Correlated test](hosts-plan.md) · [All histograms](hosts.dat) · [Paired scores](hosts.log). On the eight N=12,288 stratified 4D diamond orders used for mass and flux, count every causal pair by intervening count using bitset intersections. Check the zero bin against the parent links and all bins against a direct calculation for subsamples. Evaluate $4(aN-\sum_n v_nH_n)/\sqrt{6\rho}$ with H the histogram and a the isolated element weight. At this different density and with diamond corners the action means cannot be read as bulk slab responses.

The original sample SD is 228.24. Six layers raise it to 34328.99. The 192-weight alternative gives 106.10. The paired SD ratio .465 has a descriptive 95% bootstrap interval [.236,.612] from 10,000 resamples. The mean shift +86.0 ±129.4 includes zero. These eight hosts are reused. No survey of independent geometries is implied.

For any fixed finite embedding with no null pair, $\min |t^2-r^2|/(t^2+r^2)>0$. The sampled minimum was $5.59\,10^{-9}$ in double precision. Static spatial distances lie between $e^{-|\epsilon|}r$ and $e^{|\epsilon|}r$. Thus for strain smaller than the inverse hyperbolic tangent of that minimum all causal relations remain fixed. The pathwise layer Hessian is then **exactly zero**. The nonzero derivative of the ensemble mean comes from the motion of the causal boundary across realizations. Obtaining a live gravitational exchange requires a law that changes the order and a physical source for those changes.
