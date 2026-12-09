# Why a small axis error is hard to see in the two clock quadratures

**Post-scoring analysis of B108.** Reversing the sign of every occupied-site tilt reverses the final Bloch component $x$ and preserves $y,z$ exactly. A small tilt can therefore leave a first-order signal in an unmeasured component while producing only a second-order change in either measured quadrature. The statement holds separately for each fixed event history. It uses the initial spin along $+z$, the supplied rotation axes in the $xz$ plane, and the same signed tilt parameter at all occupied sites. [Registered spin update](../../../experiments/T295/sector.py)

## Reflection of a complete history

Write the axis at contact $i$ as $u_i=(\cos(n_i\epsilon),0,\sin(n_i\epsilon))$, where $n_i$ is the incoming occupancy. Its right-handed rotation angle is $a_i=0.31+0.26s_i$ radians for swap flag $s_i$. Set $D=\operatorname{diag}(-1,1,1)$. For polar vectors $p,q$, reflection satisfies $D(p\times q)=-(Dp)\times(Dq)$. In Rodrigues' formula this gives $D R(u_i,a_i)D=R(-D u_i,a_i)$. The new axis $-D u_i$ is precisely the axis for tilt $-\epsilon$, including at empty sites. Interior reflections cancel in a product of arbitrary length. The initial vector is fixed by $D$, hence

$$
v_{\mathrm{out}}(-\epsilon)=D v_{\mathrm{out}}(\epsilon).
$$

The matrix elements are analytic for a finite history. Thus $x$ is odd, while $y,z$ are even. At zero tilt $x=0$ and $(y,z)=(-\sin\Phi,\cos\Phi)$, with $\Phi=\sum_i a_i$. The first allowed corrections to this pair are quadratic. Their coefficients depend on the history. Parity alone supplies no uniform 0.01 bound as the number of encounters grows.

## A hidden first-order observable

Let $\phi_i$ be the accumulated aligned phase just before contact $i$. Differentiating the x component of Rodrigues' update at zero tilt gives

$$
\left.\frac{d x_{\mathrm{out}}}{d\epsilon}\right|_0
=\sum_i n_i\,[\cos\phi_i-\cos(\phi_i+a_i)].
$$

An occupied contact samples a phase difference at its actual position in the pulse sequence. In the widest paid-counter witness, both paths have nine occupied contacts, 13 moves, two swaps, rod mark 5 and total phase 4.55 radians. Evaluating the sum on their archived occupancy and swap words gives the following **predicted** slopes. No x analyzer was scored in B108.

| Swap word | Incoming occupancies | Predicted x slope per radian at zero tilt |
|---|---|---:|
| `0000000010100` | `0110101101111` | 0.3281946240 |
| `0001010000000` | `0110111111100` | 1.1302125585 |

The measured channels in the simulation already split at finite tilt. At 0.45 radians these paths differ by 0.1654285212 in z. Across all funded paths G358 finds a largest two-quadrature empty-calibration residual of 0.000866489954 at 0.03 radians. These observations are consistent with the symmetry; its proof follows from the update for every tilt. A third, independently calibrated x analyzer on the same preparations would test the unmeasured odd response, including its sign reversal. [Registered y and z witnesses](witnesses.csv) · [Funded controls](joint.csv)

## When a scalar phase transfers

Rotations around a common axis commute, and their signed angles add. If every axis is x and the angle increments match the calibrated rotor increments, the rotor predicts both quadratures exactly on every path. With a common x axis but an occupancy-dependent angle gain, a scalar description still exists, yet it requires enough local information to reconstruct the actual angle sum. For a common, known tilted axis the sum also suffices after calibration of the readout about that axis. In B108 empty and occupied axes generally differ. Their rotations can then depend on sequence even when the counts, total rotor phase and rod mark agree. The two witness paths give an explicit failure for the paid-counter reader.
