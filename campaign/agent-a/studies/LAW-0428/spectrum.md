# What one cut tells us about the choice of locations

[Agent B review](https://github.com/prabhatg/no-time-physics/pull/908) · [Inherited network](../LAW-0427/deletion.md) · [Code](spectrum.py) · [Results](spectrum.log) · [Z3](solver428.py)

## A single physical coupling

Use the physical mode ordering $A,q_L,p_L,q_R,p_R,B$. Let $f=\sqrt{3/8}$. A couples to both left modes and B to both right modes with weight f. The two middle links have weight 1. The plus network pairs q with q and p with p. The minus network crosses them. In the bright and dark basis these are the transfer chain and a dimer with opposite signs. The spectrum in either case is $\pm1/2,\pm1,\pm3/2$. The sign flip is a change of basis until specific interventions and observations name the modes.

Delete the **same edge** $A q_L$ in each. Swapping the two right modes interchanges the networks and fixes the edge cut. Thus both before and after the intervention the two Hamiltonians are isospectral to one another. The permutation even works for any common reduction of that coupling. Before the cut each individual labelled vertex deletion spectrum also agrees, since one can swap the opposite side. From A, the intact amplitudes to the right q label agree for all times by equal excitation of the two branches. The right-hand readout is precisely the extra physical label the spectrum lacks.

Define hop distance by the first nonzero power of h between the modes. Here all hopping entries are nonnegative so this equals shortest-path length. For a second, classical comparison take resistance distance with conductance equal to the squared hopping in the stated units.

|Measurement|Before, both|After, plus|After, minus|
|---|---:|---:|---:|
|First power A to $q_R$|2|4|2|
|Resistance A to $q_R$|99/38|9|11/3|
|First power A to B|3|3|3|
|Resistance A to B|19/6|19/3|19/3|

The first surviving A to $q_R$ moment is $f^3$ at order four in plus and f at order two in minus. Short-time probabilities therefore begin as $f^6t^8/(4!)^2$ and $f^2t^4/4$. At t = 1 the exact unitary probabilities are .0000741762 and .0697260528. Both were .0610311971 before the cut. The short-time order does not set a strict light cone. The resistance calculation is a separate DC network analogy.

## Which split was used?

For the older joint removal of the two q modes, the A to B hop count goes from 3 to 3 in plus and from 3 to infinity in minus. In the bright/dark coordinates, removing the two bright interior modes instead disconnects A from B in both. Those are physically different projections. The spectra cannot select a named deletion. This example is a permutation ambiguity for **labelled** distances. The unlabelled graphs here are isomorphic. It does not refute generic reconstruction theorems for many-body tensor factors.

## Origin test closes here

With event labels fixed by actual controls a specific graph may give a definite response. A fixed-space apparatus can use the same switches and matter. With no such labels even knowing the two spectra leaves the measured change ambiguous. The equilibrium [fourth moment](matter.md) determines a total imbalance in one specified family, while failing to locate it. No candidate forces a fixed-metric counterpart to fit an additional parameter. The remaining tests concern conditional mechanics only.
