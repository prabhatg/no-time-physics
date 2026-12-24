# Can both static and driven load calibration be matched?

This strengthens the [independent counterexample](auxiliary.md). Replace the single d field by two ordinary scalar strains. Keep θ and b exactly as before. Add, for each j,

$$
2T_j=I\lambda_j\dot d_j^2,\quad
2U_j=\rho s^2(d_j-e)^2+Is^2t_j |\nabla d_j|^2,\quad
\lambda_j=t_j+r_j.
$$

Choose $t=(600,12000)$ and $r=(-997000/2003,250)$, either in this order or exchanged between the two fields. Every inertia is positive. In the previous speed units the new front speeds squared are $t_j/\lambda_j<6$. The u front has squared speed $4s^2$ and the b and θ front bounds are unchanged. This is a hypothetical medium with large ordinary dispersion. It has no calibrated identification with water.

For a prescribed e the ordinary internal amplitudes and the normalized driver load are

$$
 D_j=d_j/e=[1+\varepsilon(t_j(1-Y)-r_jY)]^{-1},\qquad
 f=1-Y+(1-B)+\sum_j(1-D_j).
$$

Only t enters the static load. Only r enters the load at the calibration speed Y=1. The two pairings therefore give identical endpoints at every q where defined and the same total hidden inertia. The clamped phase response is identical at every frequency and the static spin interaction is unchanged. The full force-response spectra differ. In particular $\partial_t\partial_r D=-2\varepsilon^2Y(1-Y)D^3<0$ on $0<Y<1$ with positive denominator, making the direct pairing's f strictly greater there. All denominators stay positive on [0,1] at the designated ε=.001. Both residuals decrease strictly because every inertia is positive.

[Exact rational bisection](crossed.py) gives these predictions at fixed q. The product ratio divides the observable product by the conjectured minimum.

|Reading|Direct|Crossed|
|---|---:|---:|
|Static normalized load|2.2991383|2.2991383|
|Load at $Y=1$|−.001|−.001|
|Load at $Y=1/2$|1.7094472|1.5115147|
|Slow squared speed divided by $s^2$|.99995616|.99986901|
|Product ratio|.7015133|2.0960917|

The different free-pulse predictions straddle the proposed bound even with identical static calibration and driver force at the designated drive. A further forced spatial-mode measurement at frequency $sq/\sqrt{2}$ distinguishes these two passive media. This is an exploratory discriminator within this pair. No finite measurement schedule eliminates all possible hidden-mode models.
