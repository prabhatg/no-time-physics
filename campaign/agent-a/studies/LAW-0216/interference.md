# A discriminator for local scale marks

[Forecast](interference-plan.md) · [Arb and Z3](controls.log) · [Code](controls.py)

**Conditional prediction for a passive analogue.** Equalize one-arm transmission laws. Use a four-event diamond with two paths and no direct edge, each hop acting on a mode with amplitude √h at the receiving vertex. The common dimensional link factor has been removed. At a beam splitter launch one excitation, recombine equally after a controlled phase φ, and monitor both outputs as well as all loss ports. Preparations are fresh. Propagation time, pulse shape, phase in radians, synchronized mode overlap and work to refresh the attenuators are external inputs. The experiment tests fluctuations of the proposed attenuation law. A link in a general order is not a normalized photon mode.

For a=ε/2 the uniform variable r⁴/a⁴ lies between 1 and 16. Hence m=E√h=2/5, s=Eh=ln(16)/15 and E h²=1/16. For independent arm factors A,B and independent receiver factor C, the observed port amplitude is C(A+e^(iφ)B)/2. The complementary port has a minus sign. Each missing amplitude can be sent to a separate vacuum mode using an orthogonal two-port rotation. This conserves total excitation probability including losses. With s=B_stress/10 the numerical equality to the stress normalization uses the chosen band ratio and carries no derivation of that ratio.

| Mean per attempted preparation | Independent arms | Identical arm marks, same independent receiver |
|---|---:|---:|
| Bright maximum | .03186991 | .03416555 |
| Dark minimum | .00229563 | 0 |
| Loss and spare ports | .96583445 | .96583445 |
| Visibility | .86561702 | 1 |

[Arb](controls.log) evaluates s(s±m²)/2. The minimum is 6.71915% of the two-port delivered mean. A common random phase flip with probability (1−m²/s)/2 against perfectly shared attenuation reproduces the mean interference fringe. Z3 verifies the mechanism on a two-point attenuation control. To break this rival measure the product of transmissions through both arms during the same held preparation using separate test inputs. Its expectation is s²=.03416555 versus 1/16=.0625. No resistance to arbitrary correlated detector substitution is assumed.

The [causal vacuum intensity floor](../LAW-0215/gauge/README.md) remains 3√5/2 under the old calibrated u=1/2 commutators and early readings. Random unequal link amplitudes change those assumptions. A direct term with Maxwell fraction .01 stays in the inverse action. The new interference floor is a different observable. Likewise, the [Wilson fourth moment](../LAW-0215/color/README.md) on a simple contour stays 2/81, 9/81 or 1 for independent Haar, clock-shift or center transport, conditional on stripping the scalar attenuation factors. A joint test needs calibrated nonzero scalar amplitudes.

## Counts and losses

The [earlier veto law](../LAW-0215/controls.md) assumes a trusted ledger of all attempts, at most 1% missing triples, no invented successes and independent underlying blocks. Under that cap the same midpoint decision has error per original run at most exp(−N gap²/2). If applied to ten settings, [a union bound](check.log) at 130000 attempts each gives .16299, insufficient for a 5% family guarantee. At 170000 each it is .04593. This is an extension of the synthetic triple test, with no guarantee for the much lossier diamond. A run violating the cap must issue no decision and remain in the ledger.

The marked Poisson model has ordinary-count Fano factor one with perfect visibility, including independence for disjoint windows. The mixed lattice has a fluctuating conditional intensity λ=h/r⁴. For volume v, conditional mean vλ and ordinary density p/(Zλ) imply Fano ≥ v(E_p λ−1/Z). The [bounds](controls.py) give ≥26.2857v for the first law (using λ≥r⁻²−1) and ≥209.6722v for the revision by beta integration. Volumes are in the chosen lattice units. This lower bound concerns random ordinary preparations. A long observation at fixed latent spacing can miss the mixing cost.
