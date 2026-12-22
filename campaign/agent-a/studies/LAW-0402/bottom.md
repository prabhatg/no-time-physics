# A second obstruction on the older positive branch

**Within the displayed one-loop transfer, $y_b(173)>.031$ everywhere over the crossover prior** at the printed 2017 gravity point and central non-Abelian anchors. The bottom calibration in 0401 was about .0156. This is an additional consistency test on already known data, with no new evidence credit. It does not test the authors' own gauge-Gaussian, zero-bottom trajectory.

Use descending log scale s, $h=1/(16\pi^2)$ and lowercase t,b for the running *squares*, uppercase T,B for their joint UV limits. Put $G=9g_2^2/4+8g_3^2$, $X=g_Y^2$, $F=f_y/h$ above K, zero F below K. Then

$$
\frac{d\ln t}{2h\,ds}=G+F+17X/12-(9t+3b)/2,\qquad
\frac{d\ln b}{2h\,ds}=G+F+5X/12-(9b+3t)/2 .
$$

1. Above K, X is constant. The wedge $b\ge B,\ tB\le bT$ is forward invariant. At b=B the second slope is nonnegative since t≤T. On the sloping face the difference of the log slopes is $X-3(t-b)=X(1-b/B)\le0$. Start at the limiting pair at any finite high cutoff as in the transfer, then pass to the limit wherever it exists. The closed inequalities survive. Thus $b(K)\ge B>.079$.
2. At 173 GeV take $g_2\le.648$, $g_3\le1.17$ as satisfied by the central inputs. Both decrease toward the UV, so $G\le12$ throughout. Hypercharge never exceeds its UV value in this model. With $X<1.28,F<.6$, t cannot cross 4 upwards. The negative self-quadratics also prevent finite positive blow-up.
3. Below K, whenever $b\le.079$, its divided log slope exceeds −6.36. Either b stays above .079, or integrate after its last downward crossing. Since $2h(6.36)\ln(K/173)<4$ for the entire prior, $b(173)>.079e^{-4}>.079/81>.031^2$ using e<3. Positivity of the couplings is preserved by multiplicative beta functions.

[Z3](bottom.py) checks boundary signs, coefficient boxes, the drift bound and the conservative exponent and square arithmetic. The continuous invariance and integration argument above uses the usual locally Lipschitz flow comparison. It is not a machine-checked differential-equation proof. The [numerical check](bottom.log) also reports an adaptive DOP853 illustration with the inherited 0401 solver. At $10^{18},10^{19},10^{20}$ GeV the respective running bottom Yukawas at 173 GeV are .64431, .65061 and .65654. This wide discrepancy is why the simple uniform bound suffices. Changing branch, matter equations, gravity vertex or crossover prescription is a different hypothesis.
