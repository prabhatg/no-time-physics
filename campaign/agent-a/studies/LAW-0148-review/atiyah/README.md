# Can a late shape correction absorb the seventh source?

**LAW-0148 scope — ordinary series, this tangent, fixed 0111, classical.** The tangent is $a=a_{16}+3a_{21}+a_{24}$. We use the original repaired cochain jet and test motion **away** from 0111 separately. The Taylor parameter $t$ is a formal amplitude. The nine-dimensional shape domain and the 26 bundle directions are the invariant ones on the free quotient. This is a classical calculation at zero charged expectation values.

**No.** The specified seventh source lies outside both the central Atiyah image and the larger space of corrections obtained by varying every shape and bundle coefficient from degree four onward while keeping the first three cochains fixed. This particular exclusion uses the ordered cochain calculation alone. Earlier shape or bundle changes can alter the source. Testing membership at one fiber cannot decide those cases.

## Which map?

The connecting homomorphism for the Atiyah extension of a holomorphic bundle $E$ maps $H^1(TX)$ to $H^2(\operatorname{End} E)$. At the reference $E=TX$ it is **zero**. Every first-order shape change lifts to the relative tangent bundle of the corresponding first-order deformation. In the chosen coordinates the reference itself moves, so $A=0$ solves the bundle equation for every shape. This is a statement about the contraction of the Atiyah class, not vanishing of the class itself.

For the repaired jet write $A=\sum t^i A_i$ and $d_z=d+\sum z_j U_j$, where the variation includes both Koszul contraction and the gradient rows. The first potentially nonzero shape contribution is $t\,U_j a$. In the chosen Serre rows the only nonzero such column is the missing bilinear $b_{00}$, with $g=e_{15}-2e_{23}+2e_{25}$. This rank-one coefficient is **not** the rank of an Atiyah map at a nonzero fiber. The obstructed jet provides no such fiber. Neither rank one nor rank zero alone settles a compensated deformation.

## All late corrections at once

Fix $A_1,A_2,A_3$ as in the original calculation. Let the change of the bundle cochain be $V=O(t^4)$ and that of the geometry $z=O(t^4)$. Through degree seven the change in curvature is exactly
$$
dV+AV+VA+\sum_j z_j U_j A .
$$
Both omitted products start at degree eight. Thus a linear column calculation suffices, even for unrestricted complex coefficients of the indicated orders.

Let $d_4$ be the closed bundle addition at degree four and $J$ the positive cubic Jacobian from LAW-0148. At degree five the normal coefficient is forced to zero since $g\ne0$ and the projected quadratic bundle product vanishes. Write $w$ for the other eight fourth shape coefficients. At degree six one needs
$$
Jd_4=Cw+g m,
$$
where $m$ is the fifth normal coefficient. The columns of $C$ are the tangential order-five responses shifted down by one degree. They include the primitive for $U_j a$. All columns are in the image of $J$. In [columns.py](columns.py) take $d_4=L(Cw+gm)+K\lambda$ with $L$ the padded inverse and $K$ the 15 columns of its kernel basis for $J$. The [C++ recursion](response7.cpp) directly checks the chosen lifts by reapplying the differential at orders five and six, verifies closure at seven and requires the two ordered residue evaluations to agree. The unrestricted closed addition at degree five contributes $-Jd_5$ at degree seven. The degree-six closed addition has zero projected contribution by the quadratic identity. Degree-seven additions only change ordinary boundaries. Lower exact changes are regular gauge freedom.

| Variations | Rank | With $R_7$ appended |
|---|---:|---:|
| Seventh shape alone | 0 | 1 |
| Sixth shape alone | 1 | 2 |
| Fifth shape with particular compensation | 5 | 6 |
| Fourth tangential shape with particular compensation | 2 | 3 |
| All compatible bundle changes from four | 13 | 14 |
| Those bundle changes plus all shapes from six | 13 | 14 |
| Those bundle changes plus all shapes from five | 14 | 15 |
| Those bundle changes plus all shapes from four | 14 | 15 |

The rows using particular compensation depend on the choice of lift. The combined tests allow its full kernel freedom. The [image calculation](image.py) replaces each column over $\mathbb Q[\theta]/(\theta^3-2)$ by itself and its first two multiples by $\theta$, expands in the rational basis and divides rational rank by three. All 26 paired rows enter. Nonmembership persists over the complex numbers.

There is also a short witness. Every correction column $v$ above obeys $a^T v=0$, whereas the paired rows 16, 21 and 24 of the original source give
$$
a^T R_7=\left(-81/2+3(59/2)-210\right)\theta^2=-162\theta^2\ne 0.
$$
The [output](image.log) checks the same contraction for the transported jet and the separate rival input. The transported change in the full source is in the allowed image. The original nonzero class and $g$ are independent, while $JLg=g$ is an accepted positive control. Z3 checks the projected impossibility over both real and imaginary components and admits an unconstrained extra radial term. [Lean](Image.lean) checks the cleared residue arithmetic and the neutral-sum implication. Neither formal tool establishes the geometric model. No cyclic comparison is needed for this direct result. Generalizing to different lower coefficients would require another calculation or additional assumptions.

## Reproduction

Run **bash run.sh /path/to/LAW-0148 /path/to/LAW-0149** with the two published study directories. Append **certificate** to use the stored [response columns](response7.log). Only nonzero paired entries are printed. Divide each row by the column denominator and $12^7$. A K label denotes a degree-four kernel addition. Shape labels indicate the order at which geometry enters.

The original, transported and rival degree-seven logs are frozen inputs from [the parent study](https://github.com/prabhatg/no-time-physics/tree/afb2b05b1b65e001d9275a62b1d7a29e5af14cee/campaign/agent-a/studies/LAW-0148). The new computation uses the [published companion study](https://github.com/prabhatg/no-time-physics/tree/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149) kernel, exported basis, cubic and mixed tables and common solver. Its shape derivative follows the same convention as response.cpp. This internal adversarial check changes the recurrence and number of columns while sharing that foundation. Use GNU C++17 with signed overflow traps, Python 3.12, SymPy 1.14, z3-solver 4.15.4 and Lean 4.19.
