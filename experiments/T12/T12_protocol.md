# T12 · Match probe A on a finite receiver and predict probe B

Frozen before T12 selection or scoring. T08's absorbing-port pair lost its A match on changing the detector. T12 selects two new pure routes using only A and the receiver acceptance, on T08's actual finite apparatus. The candidate clock predicts B from A through separate isolated calibrations. A pair that agrees on A and separates on B would also exclude any exact single-valued B(Q_A) on that pair, subject to verifying an actual crossing.

## Physical preparation and calibration

Use the T08 closed one-excitation Hamiltonian with launch position 0 in internal state S, reunion position 1, and a finite open chain of 32 blank sites attached to reunion. Carrier hopping is −J on every edge and the chain attachment, except for hopping −vJ between launch and the first upper-arm site. Each A site has +2J/3 exchange between S and A. Each B site has +J exchange between S and B. Positions are traced on the chain at the externally supplied gate t=16 ℏ/J. The receiver gate and chain length stay fixed. Different analyzers act on repeated preparations. The evaluator knows v, site count, gate, couplings and the apparatus geometry. The scalar interval reader receives Q_A only.

For each material independently, start from S at rest, switch on only that material's exchange and simulate durations u=0,1/4,1/2 (ℏ/J). Fit positive g_j from the signed isolated Q_j at u=1/4 by arcsin(Q_j)/(2u) on the rising branch. The other two durations are calibration checks. Define the single-interval forecast u_A=arcsin(1/5)/(2g_A), Q_B^pred=sin(2g_B u_A). Save this forecast before scoring either route. The separate rates and branch are externally calibrated. No held-out B reading contributes to either rate.

## A-only selection

Read m=Tr D, the chain acceptance at the gate, and Q_A=−2 Im D[A,S]/m, where D is the chain-traced **unnormalized** internal matrix. The selector directly computes m and that one coherence from the state. It never computes a B observable on search routes. Two different arm families must reach Q_A=1/5 at m>=0.05. Arm labels follow the order encountered from launch to reunion; a dot is one blank site. Use this deterministic bank:

1. First (A.B, AB.) then (A.B, .BA).
2. Then ordered Cartesian product of upper and lower words in this order: AB., A.B, .AB, BA., B.A, .BA, AB, BA. Restrict to pairs with at least one three-site arm. The two inherited T07/T08 families (AB, AB.) and (AB, .BA) and their swaps are excluded. Drop any family with the same unordered pair of arm strings as an earlier candidate. Thus the selected pair differs even under exchange of arms.

For each candidate, evaluate v=0.30,0.35,…,2.00 in increasing order. Search pairs of adjacent grid points in that order. Accept a crossing bracket when signed differences from 1/5 have opposite signs. If a grid point lands exactly on target, use its nearest grid neighbor on each side as a bracket only if their signs are opposite. Bisect to width below 2e−12. Require the midpoint to satisfy |Q_A−1/5|<=1e−9 and m>=0.05, else keep the rejected attempt and continue. Choose the first qualifying bracket per family and stop after two. Save every evaluated A/m row, including bisections, and freeze the two geometries, brackets, achieved A, m and B forecast in the route lock. If fewer than two qualify, the selection fails and there is no pair score. Never select by B, extend the bank, change gate, or retune after the lock.

## Score and controls

The score is computed by a second command after locking. Record mass, p_A, p_B, X_j=2 Re ρ[j,S], Q_j=−2 Im ρ[j,S], and every complex entry of D, with ρ=D/m. Positive discrimination requires both A residuals <=1e−9, m>=0.05 for both, |Q_B(R1)−Q_B(R2)|>0.02, and at least one |Q_B−Q_B^pred|>0.01. A silent result or split below threshold is a legitimate miss. These criteria apply to this gate and the numerical match. A broader exact-crossing claim requires additional error control.

Use dense real symmetric spectral propagation for the A-only selection and independently assembled sparse matrix exponential for both locked routes. Require each full vector and unnormalized matrix agree to 1e−9, norm-squared error <=1e−9, nonnegative D eigenvalues to within 1e−10, and normalized trace to within 1e−9. A blank route of R1's topology and hopping must deliver m>=0.01 and |Q_j|, |X_j| and p_j below 1e−9. A disconnected receiver must collect <1e−12. Isolated rest responses at positive durations must be positive. Use deterministic linear algebra with no random seed. Record physical dimensions, software versions, raw scores and hashes. Conclusions concern one signed ensemble scalar on this supplied graph, forward unitary law, phase convention, finite receiver and externally timed gate.
