# G117 · A mirror can hide half a unit of separation

Two station echoes recover both an initial mirror separation and a proper turnaround wait when the mirror follows the same calibrated law at both colors. If the turnaround wait depends on color, two different separations give identical station readings.

| Apparatus | True initial x | A echo | B echo | Local mirror waits A / B |
|---|---:|---:|---:|---|
| Reference | 10 | 26.980900 | 27.073339 | 1 / 1 |
| Prompt mirror fitted to A | 10.529132 | 26.980900 | 26.980900 | 0 / 0 |
| Shorter, color-dependent mirror | 9.5 | 26.980900 | 27.073339 | 1.944944 / 1.884634 |

Each row comprises two separately prepared first hits, one with each line of G116. The starting mirror speed and mass are the same on every reset. Subtracting the two local mirror stamps cancels its arbitrary epoch of 73. The comparison requires the ability to trust and transmit the local turnaround marks. In both trials the emitter is initially at rest at the station and its photon travels at c. The archived protocol's phrase “same zero station frequency” refers to the common rest launch preparation. The incident carrier frequencies actually differ, at 0.662316726 and 1.284446693 rad/tick for the wide pair with ħ=1.

With known rapidity factor K and mass m, the station stamp is (1+K²)x+h(e)w and h(e)=√(K²+2eK/m). Distinct h values fix the common pair x,w from two exact returns. The independent scorer intersected lab-frame worldlines and used a numerical two-column response matrix to recover x and w. On the wide reference run rounding each stamp to a 1/16 tick yielded x=10.178828 and w=0.676122. Reducing the energy gap to 2% gave identical rounded returns, hiding the one-tick wait. The worst-case rounding amplification was 32.714758 ticks versus 0.676122 with the wide pair, a factor of 48.39. This is a bounded quantization calculation with two noiseless synthetic lines.

The generator supplies flat Lorentzian geometry, a simultaneity convention, initial mirror mass and motion, c, ħ, the turnaround law and the station clock. The experiment measures identifiability of the conventionally defined initial distance. Material timing and clock precision limit the inference. local_stamps.csv records both clocks and both launch conditions; inversion.csv records the recovered distances, waits and rounding bounds.
