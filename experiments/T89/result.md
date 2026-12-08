# T89 · A finite reset exports the herald correlation to a bath cell

With a 0.118584 return fraction and βΔ = 2, writing the return bit and resetting the memory deposited 0.090313 gap-energy units per launch into one reservoir cell. Reset restored the memory to a thermal blank with excitation probability 0.119203. The cell retained 0.147981 nats of mutual information with the original herald.

The initially independent memory and bath bits have excitation q = 1/(1+exp(βΔ)). A controlled XOR on every herald writes a noisy record with excitation m = q+p(1−2q). The driven write consumes Δ(m−q). An energy-preserving SWAP with one fresh, identical-gap cell moves the correlation into that cell. The heat deposited equals the write work over this charge/reset cycle. For the held preparation βQ was 0.180626. The memory entropy decrease was 0.147981 nats. The remaining 0.032645 nats equals the relative entropy of the perturbed cell from its initial thermal state. Exhaustive enumeration verifies every term, including vanishing record information in the reset memory. At βΔ = 0 or return probability zero the heat vanished.

This finite-resource benchmark assigns both the reset fidelity and heat to a specified apparatus. A Gibbs preparation, memory gap and external write drive enter explicitly. Restoring the consumed bath cell or transporting it would require additional hardware. The finite-system Landauer equality provides an independent thermodynamic comparison. [Reeb and Wolf, 2014](https://doi.org/10.1088/1367-2630/16/10/103011)

### Exploratory transfer to the autonomous contact

After primary scoring, the T84 held return fraction 0.12622002 was passed through the same register with no thermal recalibration. The predicted heat was 0.096128 gap units per launch and the reservoir cell received 0.155601 nats of record information. The input is the unconditional T84 return flag. No state was assigned to either of the carried T84 clocks using this bit. The result is a downstream prediction conditional on connecting this separate apparatus. [Transfer reading](transfer_T84.csv) · [Source identifier and digest](bridge_input.json) · [Transfer code](transfer.py)

[Frozen protocol](protocol.md) · [Numerical readings](observations.csv) · [Figure](figure.svg) · [Replay](README.md)
