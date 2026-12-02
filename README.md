# Qutrit Environment Memory

**How much coherent memory does an environment monitor need to reverse a noisy channel?** For two uses of the antisymmetric qutrit Werner–Holevo channel, a Bell measurement on the environments and a receiver-side filter restore the full nine-dimensional input with optimal probability **$`3/4`$**, including an input entangled with a reference.

The helper holds the first environment qutrit until the second arrives and sends one of nine outcomes. The receiver can implement the filter with a Bell basis change and one local herald ancilla. The converse allows arbitrary environment measurements and receiver instruments.

| Memory between the two arrivals | Largest logical dimension with positive exact success | Best full-space exact success |
| --- | ---: | ---: |
| Classical only | 4 | 0 |
| One qubit | 6 | 0 |
| One qutrit | 9 | $`3/4`$ |

The full-space memory threshold holds beyond two uses. One qubit never suffices. One qutrit suffices for every even block by applying the Bell protocol to consecutive pairs. Every odd block is obstructed even with a joint measurement of all environments. [Memory proof](science/sequential-memory.md)

For any fixed memory dimension an exponentially decaying bound limits the optimal exact full-space probability. A sequential Weyl measurement realizes every feasible pure effect orbit, reducing the full optimization to one vector with bounded Schmidt rank. At four uses a connected one-qutrit protocol matches independent pairs at $`9/16`$, and no pure stabilizer seed exceeds it. [Longer blocks](science/longer-blocks.md)

Keeping all Bell outcomes and dropping the filter gives a separate coding result. The repeated pair monitor supports $`\tfrac12\log_2 3+\tfrac23`$ qubits per channel use. Every separable environment measurement is limited to one qubit per use. [Communication rate](science/capacity.md)

## Read the science

- [Scientific account](science/README.md) leads through the exact recovery task, optimality proof and longer-block results.
- [Tetrahedral-Environment-Erasure](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure) applies the same receiver flag to a single four-level dephasing use. The [filter application](science/tetrahedral-filter.md) compares what local, interactive and separable bath measurements can recover on that channel.
- [Related work](references/RELATED_WORK.md) credits earlier environment-assisted correction, inverse filtering and skew-space geometry.

## Learn and reproduce

- [Learning route](learning/README.md) connects 30 milestones to John Watrous's *The Theory of Quantum Information* and the project proofs.
- [Verification](verification/README.md) describes the finite checks. Run `python3 verification/run_all.py` from the repository root.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
