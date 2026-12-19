# Particle, current and detector checks

[Pre-score plan](probe-plan.md) · [Massive quadrature](massive.py) · [Finite probes](probes.py)

## Massive vacuum

This diagnostic uses a deterministic 1+1 null-coordinate grid. It does not reuse the random massless orders. On a square of half-extent L and M=Ln midpoint bins per axis, use lower triangular K with ones below and halves on its diagonal. The massless kernel is $G=K\otimes K/2$. A null bin has volume $2/n^2$. The [massive retarded expansion](https://arxiv.org/abs/1701.07212) gives $G_m=(I+2m^2G/n^2)^{-1}G$. For $A=I+2m^2G/n^2$, the commutator is $A^{-1}(G^T-G)A^{-T}$. Its massless middle factor lives on the constant plus separate zero-mean functions of each null coordinate. Solve for those columns alone by block substitution, then diagonalize in their orthonormal span. A dense independent identity check covers M=12.

Compare the positive part of the Hermitian commutator to the massive infinite-space vacuum at separated points. With $s=\Delta u\Delta v$, argument $m\sqrt{|s|}$, the spacelike kernel is $K_0/(2\pi)$ and the timelike kernel is $[-Y_0-i\,\mathrm{sgn}(\Delta t)J_0]/4$. Null ties are excluded. Norms divide by the reference norm. For the full scalar response after inner projection take displacement $\sin(mt)/m$ and compare to the **massless geometric vector** acting on it. The discrepancy measures departure from that template. A massive modular flow need not be that local vector.

|mR|Cut vacuum error L=2|L=4|L=8|Response error L=8|
|---:|---:|---:|---:|---:|
|.5|.1778|.0605|.0418|.4383|
|1|.0746|.0581|.0610|.5120|
|2|.0852|.0871|.0873|.5193|

At n=20 the forecast fails at mR=2. The n=12 check also fails there. Between zero and three nearly pure frequencies reach the occupation floor, so modular errors are regulator sensitive. [Rows](massive.dat) give n,L,mR, uncut and cut errors, inner rank, floor count, gain and error. No particle mass has been derived. See [massless comparison](ir.md) for fitted infrared constants on independent orders.

## A switched physical detector

For derivative coupling on a central Minkowski inertial trajectory the vacuum spectral weight is proportional to k for positive k. A switching function $\cos^4(\pi t/2T)$ supported on [−T,T] gives a leading response proportional to $\int_0^\infty k|\widehat\chi(E+k)|^2 dk$. Divide by the response at −E. This cancels the overall weak coupling in the ideal two-arm prepared detector. [Direct calculations](probes.log) at T=1 and E=1 give .34914 versus the infinite thermal ratio .04321 at inverse temperature π. At E=2 the ratios are .11762 versus .001867. At T=.5, E=1 the finite ratio becomes .59219. The frequency cutoff was doubled. This is not an excitation measurement in the sampled SJ state. Proper time, switching work, gap and trajectory are supplied. No inference of thermality from a finite inertial switch is warranted.

For the retained Gaussian modes the KMS factor is algebraically $b/(1+b)=e^{-f}$ before any clipping, since $f=\log(1+1/b)$. This does not fix a physical pulse or a detector clock. The [LAW-0333 singlet discriminator](https://github.com/prabhatg/no-time-physics/blob/93ad8d1a9e72c332021f764eccb1ad5330c8634f/campaign/agent-a/studies/LAW-0333/clock.md) remains an ideal preparation test. A simulator could in principle sample a diagonal product distribution or its correlated tilt, load occupation states with color degeneracy and implement the invariant three-orbital readout. No demonstrated device preparing both states, including the full correlations and singlet measurement, is established here. Require matched marginals, independent higher moments and counts including failed preparations. The earlier coupled-cell work stays on hold.

## Gauge and strong sectors

Use [the earlier open-chain constructions](chains.py) from LAW-0332, fixed staggered masses, fixed total occupation and singlet projection for SU(2). At every link compute entropy of the electric flux probabilities for U(1) and expected log representation dimension for SU(2). For six sites the first three values from the left edge are .52763, .37780, .48993 nats and .26896, .14468, .24738 nats respectively. The other two mirror the first two. The 5% transfer fails. Even the same-parity first and third cuts differ. The pattern is not a monotone continuum trend. The U(1) current is minus the Heisenberg derivative of charge to the left. Its discrete continuity equation passes at every site. Removing electric energy changes the connected current matrix by relative Frobenius norm .00991 at four sites and .00731 at six. This is an internal finite-chain comparator, not a continuum electromagnetic or nuclear fit.
