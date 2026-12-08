# Can a clock signal identify geometric consistency on a deformed lattice?

**G08 · 7 December 2026.** On a flat mesh whose coordinate scale and shear both vary, a scalar wave reproduced the predicted receiver delay to 0.0104%. The local tensor rule on the same mesh violated both gauge identities. A separate control gave the converse: omitting the shear from the derivatives preserved the algebraic identities, while using uncorrected logical distances for matter missed the physical delay by 24.53%. These diagnostics test distinct claims about geometry.

## Model and independent predictions

G07 used uniform staggered differences. G08 holds physical space Euclidean, maps a periodic logical square into that space, and keeps the other spatial direction and time undeformed. Two logical receivers at (π,π/2) and (3π/2,3π/2) are assigned physical positions by the map. For a right-moving plane wave cos(X−ct), the delay between rising zero crossings is their physical X separation divided by c. These are phase readings for an extended wave with prescribed initial conditions; they do not measure a wavefront or the Euclidean distance between two point detectors.

The matter solver uses two linear triangles per mapped cell. Positive triangle areas set lumped masses and the physical gradients of linear shape functions set spring stiffnesses. A local second-order update propagates the wave from its initial displacement and velocity. No receiver data enter the geometry or stiffness calculation. The force-scale intervention multiplies all spring stiffnesses by 0.64 at fixed masses and positions, predicting c=0.8. In the label control a common random permutation changes the storage order of states, matrix and detectors together.

The tensor audit keeps all ten components in a supplied globally parallel Cartesian frame. Static fields varying over two spatial directions test a restriction of the four-dimensional operator. On the mesh X=X(u,v), Y=v, the continuum Cartesian derivatives are D_X=∂u/X_u and D_Y=∂v−X_v∂u/X_u. We approximate these by staggered local differences, interpolate across different component locations by nearest arithmetic averages, and symmetrize the mixed second derivative. We compare the divergence of E(h) and E applied to a pure gauge deformation. Archived norms divide by the unweighted sampled component norm of E(h) or of the gauge deformation. Their magnitudes depend on the chosen length unit and test fields; the exact-zero requirement is the identifying criterion. No curved connection, dynamical matter source or parallel transport law has been derived. Fixing a Cartesian frame at every vertex supplies transport by hand.

## Frozen primary comparison

| Physical layout / spring rule | Predicted phase delay | Measured at N=96 | Fractional error |
|---|---:|---:|---:|
| Regular | 1.570796 | 1.571070 | 0.0175% |
| Separable stretch X=u+0.25 sin u | 1.320796 | 1.321073 | 0.0210% |
| Shear X=u+0.25 sin v | 1.070796 | 1.071148 | 0.0329% |
| Same shear, spring stiffness ×0.64 | 1.338495 | 1.338937 | 0.0330% |
| Shear locations, uncorrected logical spring network | 1.070796 physical target | 1.333469 | 24.5306% |

Relabeling the sheared mesh changed neither receiver trace at any of three resolutions (maximum sampled difference zero). Changing the mapped vertices changes the sampling and finite-element weights; the continuum wave still lives in flat space. Changing stiffness alone changes the physical propagation response. The last row fails its frozen physical target even though its initial state and receivers retain the mapped coordinates.

All primary exact-identity tests passed the 10⁻¹⁰ threshold. At N=96 the simple shear gave divergence 1.38×10⁻¹⁴ and pure-gauge response 9.46×10⁻¹⁴. Removing its off-diagonal derivative correction *also* passed. This is understandable: the omitted rule just differentiates in commuting logical directions. Under the correct simple shear, the coefficient X_v depends only on v and the u difference commutes with it. An identity test alone cannot determine which separations the detector reads.

## Exploratory mixed deformation

After the primary shear passed, we froze a second deformation X=u+0.25 sin u sin v. Here both X_u and X_v vary with both coordinates. The map is still invertible and flat, and the scalar delay is fixed to π/2+0.25. All meshes and thresholds were retained.

| N | Derivative commutator norm | Tensor divergence residual | Pure-gauge response | Scalar delay error |
|---:|---:|---:|---:|---:|
|24|0.017406|0.018413|0.058160|0.17120%|
|48|0.004524|0.005012|0.015967|0.04179%|
|96|0.001142|0.001280|0.004086|0.01038%|

The normalized commutator acts on sin(2X+v). The continuum derivatives commute exactly. At finite spacing, division by a varying Jacobian and interpolation between tensor locations obstruct that cancellation. All three tensor tests improve by roughly a factor of four per refinement from N=48 to 96 but fail the exact-identity tolerance by many orders of magnitude. This rules out interpreting these particular finite-mesh residuals as physical curvature. A coordinate prescription that converges can still violate an exact local constraint at every tested resolution. The study does not prove that all local discretizations share this defect.

## Reproducibility and physical scope

protocol.md, freeze.sha256, predictions.csv and committed.sha256 document the primary freeze. followup.md and followup.sha256 identify the supplementary comparison separately. geometry.py fixes geometry, predictions and source-free scales. tensors.py tests identities; waves.py assembles the finite elements, evolves matter and extracts first rising crossings by linear interpolation; mixed.py executes the supplemental cases. The archive contains 18 time traces, the three score tables, software versions and replay hashes. Only label permutations use randomness, with seed 81824. Periodic cells spanning a seam use unwrapped physical coordinates for area and gradient calculation. Replaying both primary solvers after adding the supplemental map reproduced the primary score files byte for byte. General mapped-wave numerical context: https://www.diva-portal.org/smash/get/diva2%3A656078/FULLTEXT01.pdf .

    sha256sum -c manifest.sha256
    python geometry.py
    OPENBLAS_NUM_THREADS=1 python tensors.py
    python waves.py
    OPENBLAS_NUM_THREADS=1 python mixed.py
    sha256sum -c replay.sha256

Exact replay digests apply to the archived stack. Compare numerical outputs by tolerance across platforms. Physical cell lengths, the time step, transport frame, and coupling to the measuring field are inputs. No mass generates the geometry, and propagation of a gravitational wave was not simulated.

**Next G09.** Test whether deriving a linear response from local edge lengths and angle deficits, instead of interpolating Cartesian derivatives, restores exact cancellation under interior vertex displacements of a flat simplicial mesh. Freeze irregular flat configurations, boundary data and a genuine independent edge-length perturbation. Distinguish geometric compatibility from propagating spin-two modes; any lower-dimensional demonstration must remain explicitly labeled. Emergence of an interval scale and nonlinear 3+1 Einstein equations remain open.
