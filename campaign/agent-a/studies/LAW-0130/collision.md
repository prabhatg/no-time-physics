# A second prediction from reciprocal backreaction

An independent reviewer challenged the vacuum race with an exact nonlinear collision. We used that challenge to propose a [separately frozen experiment](collision-plan.md). It asks whether the **effect of the interaction itself** can power a prediction without a clock input.

## Exact scattering in the occupied channel

On the real, aligned scalar slice from the [background test](background.md) use

$$P_\kappa(X)=\frac{1-\sqrt{1-2\kappa X}}{\kappa},\qquad X=(\phi_t^2-\phi_x^2)/2.$$

Use the canonical limit at κ=0. Assume one ideal spatial mode with unit transverse area, no other excited fields, matched boundaries and a potential vanishing on this slice. This is a scalar Born–Infeld model. It is distinct from a full electromagnetic theory. The classical minimal-surface solution method is established, see [Manojlović, Perlick and Potting](https://arxiv.org/abs/2006.09053). We check the profiles used here explicitly.

Set $u=t+x$, $v=t-x$. With $f=F'(s)$ and $g=G'(r)$, take

$$u=s+\kappa\int_{-\infty}^{r} g^2\,dr',\qquad v=r+\kappa\int_{-\infty}^{s} f^2\,ds',\qquad \phi=F(s)+G(r).$$

The integral variables are dummy arguments of the respective profiles. Write $z=\kappa fg$. For $|z|<1$ the Jacobian is $1-z^2$. Here the product of the two uniform slope bounds including κ is strictly below one, so solving one coordinate by substitution is also a contraction. Differentiation gives $\phi_u=f/(1+z)$ and $\phi_v=g/(1+z)$, with $P_X=(1+z)/(1-z)$. The equation $\partial_u(P_X\phi_v)+\partial_v(P_X\phi_u)=0$ follows immediately by pulling the conserved one-form back to $-f\,ds+g\,dr$.

The canonical energy, momentum and pressure are $E=P_X\phi_t^2-P$, $M=-P_X\phi_t\phi_x$, $T=P_X\phi_x^2+P$. Their conserved forms pull back to

$$E\,dx-M\,dt=f^2 ds-g^2 dr,\qquad M\,dx-T\,dt=-f^2 ds-g^2 dr.$$

[Symbolic differentiation](collision.py) checks all three identities. They hold weakly across the triangular pulse kinks because their pullbacks are closed with piecewise bounded coefficients. The separated packets have positive energies $I_F=\int f^2 ds$ and $I_G=\int g^2 dr$ with opposite signed momenta. Their outgoing shapes and energies are unchanged. The leftgoing F and rightgoing G acquire delays

$$\boxed{\Delta_F=\kappa I_G,\qquad\Delta_G=\kappa I_F,\qquad I_F\Delta_F=I_G\Delta_G.}$$

The center-of-energy shifts of the opposite packets cancel. This explains how uniform motion of that center coexists with nonzero delays. Vacuum speed, isolated packets, conservation and the bracket cannot determine κ.

## Two uses of the solution

**Attack on the primary race.** Place a leftgoing pump F of energy 1 in the scalar guide with incoming support $4\le s\le9$. The rightgoing scalar signal G has energy 1/4 and width 2. For each triangular profile the derivative changes sign halfway through, with squared magnitudes 1/5 and 1/8. At κ=2 the Jacobian during overlap is .9. The signal exits two units later and the pump half a unit later than in the free model. The pump has its own absorber. At the reference release the pump occupies a prepared spatial interval, a real preparation and timing resource. Both rival guides have that pump at identical energy. The scalar first-front score falls to 3/4. This is an occupied-guide attack.

**A reciprocal prediction.** Fold a length-12 guide so its ends meet at one receiver. A single source feeds opposite directions, with one extra unit on one injection leg. The path after the fork provides the delay. A direction-selective matched coupler keeps the outgoing pulses from setting the return latch. The local assignment bit identifies which **exit** receives the higher energy. Its copy is committed before release. The two pulses must be in the same real scalar direction after gauge transport. This orientation is a preparation input. No transverse phase is read by the predictor.

For left and right injection delays $d_F,d_G$ with one equal to 1 and the other 0, the incoming supports begin at $s=12+d_F$ and $r=d_G$. The [exact corner checks](collision.csv) place the entire crossing inside the segment for either assignment and κ in 0, 1, 4/3, 2. The higher-energy pulse experiences the smaller delay. Its lead is

$$M=\tfrac34\kappa\pm1.$$

At κ=2 the margins are 1/2 and 5/2. All four front forecasts succeed, even with .4 total differential disturbance. At κ=0 and 1 only half succeed. At 4/3 the other half tie. A common delay preserves every strict order. The guarantee over both detours requires $\kappa>4/3$ in these normalized units, or $\kappa>4(1+e)/3$ with relative error bound e. Neither κ nor the detour bit is measured at the forecast contact. The rule depends on a supplied prior range for κ. This is a physical conditional prediction, not discovery of the coupling by an autonomous machine.

The source spends 5/4 per unit area. With unit speed the two momenta sum to ±3/4 along the unfolded guide, balanced by the launcher. Absorbers take back the outgoing momentum. A bent guide transfers additional local impulses to its supports. The effective one-dimensional calculation omits support dynamics. A finite free launcher of mass M would require at least the recoil energy $\sqrt{M^2+(3/4)^2}-M$ in the ideal relativistic straight-line accounting and could alter launch spacings. Mechanical and dissipative effects must be included before use as an experimental forecast.

## The meaning of a click can change the answer

The following refinements are exploratory and arose during a second independent review. The fluxes of the separated pulses are 1/5 and 1/8. A calorimetric latch that fires once the received energy reaches q responds later than the leading front by 5q and 8q respectively for $0<q\le1/4$. This requires a fixed absorbing threshold and identical coupling, without a supplied integration duration. The energy at threshold is part of the received pulse. The unabsorbed remainder then drains into the load. A receiver demanding a fraction η of each total instead subtracts $3\eta$ from the higher-energy lead. That alternative requires known packet energies or an end marker.

| Response rule at κ=2 | Small margin | Large margin | Higher-energy pulse wins |
|---|---:|---:|---:|
| Leading front | 1/2 | 5/2 | 4/4 |
| Common threshold q=1/8 | 7/8 | 23/8 | 4/4 |
| Half the packet | −1 | 1 | 2/4 |
| Full packet | −5/2 | −1/2 | 0/4 |

A fixed threshold can make κ=1 look like four successes even when its front forecast fails. Widening the stronger pulse to 8 at unchanged energy makes both fluxes 1/8. Equal thresholds now induce equal delays. All interior crossings still fit. [Threshold calculations](meter.csv) include common offsets, an adverse detector, error endpoints and both widths.

## Separating propagation from programmed delays

A fixed port offset cannot mimic four wins at κ=0 under port reversal. A contact controlled by the source assignment can. In a free guide insert a lossless delay of twice the *other* scheduled energy on each return. This matches the κ=2 arrivals and the energy-weighted reciprocity identity even for single pulses, if the absent pulse has scheduled energy zero.

**Discriminator.** Use equal fluxes, the stronger pulse detoured, and two consecutive zero-integral derivative pairs of width 4 for that pulse. After the forecast, shunt the second pair into a matched dump at the guide input. The first pair alone has energy 1/2. The weaker remains 1/4. Each pulse has enough energy for the same 1/8 trigger. Total captured plus dumped energy remains 5/4. The deletion shortens the interaction rectangle and leaves both leading fluxes unchanged.

The interaction predicts a change of lead from +1/2 to −1/2. The preprogrammed delay predicts +1/2 in both cases. These signs survive .4 error. This is an intervention that deliberately defeats the original forecast on a changed preparation. [Intervention table](intervention.csv)

A delay device that receives the actual energy choice in time can reproduce even the intervention. The table retains this tracking rival as an information model. It would need a causal path for the new control bit. A proposed apparatus should bound such paths and compare internal field samples at several positions before signals enter the exit electronics. Arbitrary hidden hardware remains unidentifiable from final order alone.
