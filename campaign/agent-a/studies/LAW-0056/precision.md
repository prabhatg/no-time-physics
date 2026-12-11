# Why longer tracks fail to improve relative precision

This is an analytical follow-up after scoring. It concerns the ordinary clocks with unlimited fuel, independent choices, and even L. It uses the same rules as the [finite study](README.md). It gives no additional experiment count.

**Both means equal L² exactly. The root mean square difference divided by that common mean tends to 2/√3, about 115.47%.** At L=8 the variance sum is 6,528 turns². The finite, delivered value is 6,371.67 turns². Conditioning on delivery removes some of the broad tail.

## Local calculation

Before a move let x be the site index, h the incoming direction and u the chosen outgoing direction. Write T for the private move count to absorption at ±m. Every sum below runs over pre-move states up to first exit. The geometric escape bound in the study ensures finite moments and permits summing conditional identities.

In a fair walk, the conditional increases of x² and x⁴ have means 1 and 6x²+1 respectively. Summing and using the fixed terminal powers gives

$$E T=m^2,\qquad E\sum x^2=(m^4-m^2)/6.$$

The change in xh is xu+1−xh, with mean 1−xh. Terminal xh=m and initial xh=0. Therefore

$$E\sum xh=m^2-m.$$

For each device take its reward r on a move and subtract the change in a function V of its site. Choose V so that this residual has conditional mean zero. Two different residuals have zero expected product by conditioning on everything before the later move, including whether the walk has stopped. Their sum equals the final reading minus the fixed terminal change in V. Thus the variance of the reading is the expected sum of the local residual variances.

* For A take m=L and V=x². The residual is (r−1)−2xu with conditional variance 4+4x² because the motor is independent. Hence Var(A)=(2L⁴+10L²)/3.
* For B take m=L/2 and V=4x². The reward is 4−4hu. The residual is −(8x+4h)u with conditional variance 64x²+64xh+16. Hence Var(B)=(32m⁴+208m²)/3−64m. The heading term matters even though each outgoing direction is fair.

The clocks are independent, so their variances add. The exact relative mean square difference is

$$\frac{E[(A-B)^2]}{L^4}=\frac43+\frac{62}{3L^2}-\frac{32}{L^3}.$$

The [check](precision.py) independently solves the first and second moments for every transient position and heading using exact fractions. It includes the correlation between the second clock's reward and the next state. [Results](precision.txt) agree at eight sizes. The asymptotic conclusion follows from the equation above. A mean square alone cannot determine the probability of agreement. The finite experiment measured that probability separately.

## A criterion for the next device

If the calibrated means grow like a common scale I and local residuals have zero conditional mean, the sum of the two expected accumulated residual variances must be small compared with I² for relative root mean square agreement. This criterion assumes fixed terminal changes and independent devices. A bounded terminal discrepancy can be included as an additional error. For these walks each device has a residual term that grows with its site index. Even suppressing A's private motor noise leaves a contribution of order L⁴ from transport. The next test should change the transport physics itself and check the individual records at an encounter.
