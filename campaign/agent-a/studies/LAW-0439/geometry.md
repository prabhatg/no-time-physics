# Four terminals distinguish two ways that distance might emerge

This is an exploratory extension from a single binary to a shared network. It led to a second, testable model. All terminals have identical masses so one common length conversion cancels. Assume passive reciprocal positive links, six readings on the same connected network, and no change of the unobserved graph between readings. Pair-specific graphs or gains evade the result at the cost of a common ruler.

## 1. Why adding more hidden nodes cannot fix the square

Label cyclic sides $s=d_{03},t=d_{01},u=d_{23},v=d_{12}$ and diagonals $a=d_{02}, b=d_{13}$. Ground node 3. The inverse grounded Laplacian K restricted to nodes 0,1,2 satisfies

$$
K_{ij}=(d_{i3}+d_{j3}-d_{ij})/2 .
$$

For resistance distance this follows by applying a unit source and sink. Grounding node 1 as well leaves nonnegative mutual response $K_{02}-K_{01}K_{12}/K_{11}\ge0$ by the resistor maximum principle. Hidden vertices are already included. Equivalently, Schur elimination adds nonnegative conductances. Multiplying the conditional response by $4b$ gives the observable inequality

$$
b(s+t+u+v-2a-b)\ \ge\ (s-t)(u-v).
$$

For four unit sides this implies $2a+b\le4$. Exchanging roles gives $a+2b\le4$. Therefore the **mean diagonal is at most 4/3**. An ordinary four-cycle attains the bound. A Euclidean square requires both diagonals to be $\sqrt2$, about 5.72% larger than 4/3 when measured relative to Euclidean length as a deficit. Its unique reduced opposite conductance is −0.146447 in unit-side normalization. A passive graph cannot realize it. Even four sides within 1% of one and both diagonals above 1.37 are impossible. [Lean algebra](Work.lean) · [Exact interval check](solver.py) · [Independent matrix reconstruction](graph.py).

This is a consequence of classical resistance geometry. It rules out a particular physical identification. It does not rule out emergent space. Even raising resistance to a universal power p to repair an equal-diagonal square requires $p\ge \ln(\sqrt2)/\ln(4/3)\simeq1.205$. Keeping $U\propto-1/N$ would then change the radial force exponent to $1+1/p$.

## 2. A constructive alternative from visits

Let the primitive structure be an unweighted transient undirected graph with a common adjacency rule. Start a walker at i. Count expected visits to j over all jump counts, including zero, divided by the degree at j. This is the Green function $G_{ij}$ of the combinatorial Laplacian with escape at infinity. It uses no specified elapsed seconds or geometric edge length. Define an effective separation

$$
N_{ij}=1/(4\pi G_{ij}),\qquad i\ne j.
$$

Here the subscripted G denotes a propagator. In the energy law of calibrated model A this gives $U=-4\pi\mu c^2G_{ij}$. The factor is the three-dimensional continuum normalization. No negative conductances are needed. Large distance follows from a low chance of a return to the target. This is a proposed separation reading. It need not satisfy triangle inequalities on arbitrary graphs. Self-distance is set to zero separately. A finite closed graph would require killing, a boundary or a different zero-mode rule.

For a check, take the infinite simple cubic network. Its dimension and neighbors are supplied. Expanding the Fourier kernel of the inverse Laplacian gives

$$
G_{(i,j,0)}=\int_0^\infty e^{-6u} I_i(2u) I_j(2u) I_0(2u)\,du .
$$

Here u is an integration variable. At small wave number the Laplacian symbol approaches $k^2$, giving $G\sim1/(4\pi n)$ at large graph-coordinate separation n. Thus the visit rule approaches ordinary distance and inverse-square attraction in this example. The same Green function in **resistance** would enter as $2(G_{00}-G_{ij})$, which saturates. The distinction is physical if universal rulers really read one of these laws.

|Side in links|Diagonal / side from visits|Relative error against √2|
|---:|---:|---:|
|4|1.44453|2.14%|
|8|1.42069|0.458%|
|16|1.41578|0.111%|
|32|1.41460|0.0275%|
|64|1.41431|0.00687%|

[Quadrature and output](graph.log). The numerical check supplies a lattice with known axes and does not derive its dimension or rotational symmetry. On spaces with walk dimension 2 and volume growth $n^d$, simple diffusive scaling suggests $G\propto n^{2-d}$ for $d>2$. The observed inverse force-square exponent would then select d=3 within this class. Anomalous diffusion and other couplings remove that inference.

## 3. The stronger hypothesis V

Use the visit ruler on a network with three-dimensional volume growth and a **volume** of updates per sweep. Postulate $N^3$ opportunities per ballistic sweep of N units with the same collective reset. Set $L=GM/c^2$ as in A. Then $h_V=(L/c)/N^2$ and $h_V/h_A=1/N$. The loss ratio is now sensitive to binary compactness. This choice followed the failed area model. It receives no independent confirmation from the same pulsars. [Prospective signature](timing.md).

One can encode the kinetic rule as a graph wave equation with the same Laplacian as the static propagator, but a random walker itself would reach radius N on an order $N^2$ count. Substituting that count for the ballistic sweep restores the failed area scaling. Neither the fast sweep nor full-flux reset follows from visit counts alone. The test therefore separates time and distance assumptions. A volume clock can be used with the wrong ruler, or a visit ruler with the wrong clock.

Another obstacle is universality across masses. A single graph reading cannot equal $r/L$ for arbitrarily different pair masses at the same physical location. With $L\propto M$, adding a heavy central terminal can violate even the resistance triangle inequality for two light outer terminals. A viable common geometry would require a universal length unit for the graph and a separate, derived mass dependence of its coupling and update rate. V is an isolated-pair hypothesis pending that derivation.
