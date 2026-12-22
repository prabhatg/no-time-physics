# Independent challenge · LAW-0407

**Verdict.** For the embeddings in [0406](../LAW-0406/global.md), elementary scalar breaking with an unbroken Spin(10) center eliminates even the conventional branch if the gauge coupling must be one-loop asymptotically free. This is a kinematic no-go. No choice of renormalizable scalar potential can repair the index deficit.

## Why disconnected groups do not help

Use $T(10)=1$. Three Weyl 16s give $6b_0=22(8)-4(3)(2)-T_{\rm real}=152-T_{\rm real}$. A complex scalar counts twice. The table indices in [Slansky, Table 41](https://tmschaef.github.io/home-page/teaching/py810/slansky.pdf#page=26) need normalization to the vector.

If the discrete operation is z times any unbroken gauge transformation, each vev is fixed by z itself. Requiring its action on a complete 16 even just modulo the connected unbroken gauge group gives the same conclusion by faithfulness. A disconnected stabilizer can contain z. It cannot reduce continuous rank without at least one vev component of nonzero weight. For a compact gauge group with positive scalar kinetic terms the squared gauge mass in any direction is a sum of norms, so cancellations among different vevs cannot do it.

Choose D₅ roots $e_i\pm e_j$, weak root $e_4-e_5$ and vector circle weights $2r,2r,2r,3d,3d$ and their negatives. Each surviving weight is $u=(a,a,a,b,b)$ with $ra+db=0$. Center neutrality puts it in the root lattice, so a and b are integral and $3a+2b$ is even. Primitivity and odd d,r make both even. Hence a rank-breaking component has all five absolute coordinates at least two.

Already the real representation contains every sign of its absolute coordinates by Weyl symmetry and conjugation. From the positive choice lower once along $e_1+e_2$ by the root-string property. The new weight has two odd and three even nonzero coordinates, squared norm at least 14 and at least 320 signed permutations. Since the sum of squared weight lengths with multiplicity is $10T_{\rm real}$, this orbit alone costs at least 448.

## Sharp bound before the electroweak sector

For the containing irrep reflect the last coordinate by the diagram symmetry if needed, giving a sorted nonnegative highest weight λ. By the [weight convex hull](https://math.mit.edu/~dav/757repweights.pdf#page=2), its sum s is at least 10. With Weyl vector ρ=(4,3,2,1,0), Cauchy and the ordered-sequences inequality give
$$
C_2=(|\lambda|^2+2\rho\cdot\lambda)/2\ge s^2/10+2s\ge30 .
$$
Scale down along this ray to s=10. The [Weyl dimension product](https://www.math.columbia.edu/~woit/LieGroups-2012/weylcharacter.pdf#page=7) decreases and is log-concave in the ordered simplex, as every factor is positive affine. The vertices have k entries equal to 10/k followed by zeros. Their products are 68068, 282744, 562112505880640/3486784401, 42513471/1024 and 2772. The first four alone apply to a self-conjugate irrep. Otherwise the real representation requires both conjugates. Thus the real dimension is at least 5544 and the index at least $5544\cdot30/45=3696$. Equality requires absolute highest coordinates (2,2,2,2,2) and d=|r|=1. For any other rank-breaking diagram half-integrality gives $C_2\ge30.5$, already costing more than 3704.

For d=r=1 the 2772 has only one neutral nonabelian singlet, on its extremal ray. [Independent rational computation](weights407.py) uses Freudenthal recursion and the subgroup Weyl denominator, checking dimension and index separately. The zero weight occurs 16 times but contributes no singlet. The ray's vector retains SU(5) since all differences of the aligned coordinates have zero highest pairing. A second nontrivial neutral multiplet costs at least eight. Indeed a root-lattice weight with two to four nonzero entries has at least 40 signed permutations, with squared length at least two. Five entries give at least 32 signs of length squared at least five, and a single nonzero even entry can be lowered to two entries.

That bound is attained for the stabilizer problem. A real 45 with rotations (A,A,A,B,B), both nonzero and distinct in magnitude, has connected centralizer the lift of U(3)×U(2). The 2772 singlet then transforms by $4\chi$ where $\chi=(1,1,1,-1,-1)/2$ is a primitive character of that lift. Its kernel for χ is connected and is the conventional G₆ by the Lie algebra and the embedding. Since χ(z) is primitive fourth order, the full common stabilizer is $G_6\times\mathbb Z_4$. Minimal total scalar index here is **3704**, excluding any light Higgs. This constructs vevs, without a dynamical claim of vacuum stability.

## A changed-premise control

Give a complex 126 an **external** sign, keeping the 16s, 45 and real 10 even. Its aligned singlet has weight $2\chi$, so z flips it. The diagonal z times the external sign preserves the vev and acts as before on the original fermions and 10. This forbids the usual 126 Majorana Yukawa. A gauged order-two remnant survives. The index is only $70+8+1=79$. This requires an additional symmetry acting on the breaking sector and does not retain z as a gauge transformation. It illustrates exactly where the hypothesis matters. See [the 45+126 potential literature](https://arxiv.org/abs/2109.06784) for the distinct dynamical vacuum problem.
