# A local continuum can put its threshold exactly on a lattice band

**Analytical construction, scalar algebra in [Lean](Cone.lean).** A mathematical reviewer suggested the continuum minimum of $t^4/4-kt^3/3$ at t=k. Extend it to the entire first zone. For every label $t\in[-\pi,\pi]^3$ use a separate free complex field with constant vector shift $a(t)=t-\sin t$ and positive squared mass $m^2+\sum(1-\cos t_i)^2$, m>0. The squared frequencies are

$$E_t(k)^2=m^2+\sum_i[(k_i-t_i+\sin t_i)^2+(1-\cos t_i)^2].$$

Every component has a local wave equation and unit front. At fixed k the derivative in each label is $2(1-\cos t_i)(t_i-k_i)$. Thus t=k uniquely minimizes in the first zone, even at zero where the derivative is unusually flat. Equivalently the difference from $|k|^2$ is a supporting tangent of the concave sum of $2(1-\cos x)-x^2$. Hence

$$\inf_t E_t(k)^2=m^2+2\sum_i(1-\cos k_i).$$

Positive measures of such local propagators retain causal support for a well-defined smeared field. The label minimizing the energy changes with k. There is no isolated pole at the minimum for a finite smooth density without atoms. This evades both the frequency-only bound and the isolated-kernel hypothesis. There is no periodic continuation of a single eigenvalue on all of momentum space.

## Distinguishing a threshold by counting states

For a smooth positive detection weight at t=k, the squared-energy excess in a component with nonzero k begins as $(1-\cos k)(t-k)^2$. At k=0 it starts at $t^4/4$. Rescaling the independent variables shows the spectral mass in a window ε above the edge is proportional asymptotically to $\epsilon^\nu$, with $\nu=(3+n)/4$ for n nonzero components. For m>0 replacing squared energy by energy multiplies the leading coefficient by a finite constant. A fixed-momentum Euclidean correlator thus behaves like $C e^{-E_{\min}\tau}\tau^{-\nu}$ for a smooth central probe with nonzero weight. A stable pole leaves a constant after the exponential is removed. This is an imaginary-time measurement proposal, not a physical clock.

**Numerical check.** [Quadrature](edge.py) directly integrates the simpler squared-gap heat factor over each label. The log₂ ratio between T and 2T at $T=10^8$ gives 0.750004 at rest, 1.000002 on axis and 1.500000 on the body diagonal. The held-out face (0.7,0.7,0) gives **1.250001** against 5/4. These are effective slopes, with finite-T drift visible in [the log](edge.log). A finite tower replaces the continuous minimum by crossings. At spacing $2\pi/64$ the crossing near 0.7 is at 0.73839008 with squared-energy slope jump 0.05092255. At $2\pi/256$ it is at 0.69963286 with jump 0.01152827. Lean proves the slope mismatch conditional on distinct shifts. Finite towers have individual poles and the late-time and dense-label limits need not commute.

**Cost.** The constant shift can be removed separately by a phase for each noninteracting label on an infinite patch. One needs a specified source comparing the same canonical momenta between labels, phase references or conversion interactions. Coupling the shifts to exact gradients of X is itself removable by such rephasings in the uncoupled theory. A direct integral in a readout does not give a finite count of independent gravitational species. Treating each label as a fundamental field needs a regulator and control of thermodynamics and gravitational renormalization. No interacting lattice, gravitating vacuum or isolated particle has been obtained this way. The rival survives dispersion alone and fails a verified nonzero atom at this threshold.
