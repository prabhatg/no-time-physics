# LAW-0077 · Local repair replication, registered after the failed long-range prediction

Three modular tests contradicted the forecast of a long-range readout. Here is an explicit local inverse, to be tested separately. On new open arrays (5,3), (6,4), (7,5), each with h=0,1,2 and δ=1/64, retain all primary lags, tolerances and positive signal floors. Check operator identities over the rationals by the derivation and modulo 1000003 on each case. Require bracket and left/right inverse residuals below 1e−10, maximum column-coordinate separation in the Y correction at most 3 and forbidden trace fraction <1e−20 as a numerical check of analytic zero. No fit. Freeze new predictions and benchmark hashes separately. Reuse primary gates, preparation and evaluator. No claim of blind discovery on the first three cases.

Write H=A_XY in outer-to-inner groups matter, even, odd. A group i couples Y_i to X by H_i. Put h₀=δ/2. Start with X=0 and prescribe X_final=δ H r. For each paired group i solve for its second minus first midpoint d_i and first midpoint a_i, outermost first. Set V=δ H r, W=0 and Xpre=0 initially. For each such group set

~~~
d_i = −(h₀/2) (I−h₀² H_iᵀH_i/4)⁻¹ H_iᵀ(V−W)
a_i = r_i−d_i/2
y_i = a_i+(h₀/2) H_iᵀ(Xpre+(h₀/2)H_i a_i)
W ← W+h₀ H_i d_i
Xpre ← Xpre+h₀ H_i a_i
~~~

At the center take y_i=r_i+(δ/2) H_iᵀ(Xpre+(δ/2)H_i r_i). The map r↦y gives L_Yᵀ. Only diagonal inversions and local incidences are allowed. For the inverse accumulate the actual gate midpoint averages of a Y launch with X=0. Use its transpose to prepare z=L⁻¹ e_j, w mean zero, so the identical measured impulse is launched. Record the change in full preparation energy. Forecast the original F-readout covariance and kernel conjugated by L and the displaced response L T L⁻¹ e_j. Exact vacuum support means one-sided sampled correlations in the stipulated sector only.
