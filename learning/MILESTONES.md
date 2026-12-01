# Project understanding map

The 30 milestones comprise 12 background and 18 innovation milestones. The background joins the channel, measurement and receiver models with the linear algebra used in their analysis. The innovation milestones follow a two-use recovery from its explicit Bell branch through its optimization, then connect the same channel to the temporal memory bound and the distinction between recovery and coding. Use the [Watrous bridge](WATROUS_BRIDGE.md) alongside the map.

## Background and preliminaries

### M01 Qutrit state spaces

**Central question.** What can be transmitted through a three-level system?

**Understanding target.** Explain how three basis states specify a register that can also carry their coherent superpositions and mixed states.

**Dependencies and connection.** Start with the single system whose entire three-dimensional space the protocol must preserve.

**Sources.** [Watrous §2.1.2](https://jhwatrous.github.io/TQI.2.pdf) · [Model](../science/model.md)

### M02 Tensor factors and reference systems

**Central question.** How can a test ask whether a recovery preserves quantum information beyond the receiver's own register?

**Understanding target.** Describe two noise uses on different tensor factors and include an inaccessible reference that can be entangled across those factors.

**Dependencies and connection.** M01. A channel identity on the entire input must preserve correlations with the reference as well as the receiver's reduced state.

**Sources.** [Watrous §2.1.3](https://jhwatrous.github.io/TQI.2.pdf) · [Model](../science/model.md)

### M03 Channel versus dilation

**Central question.** Where does the helper's information come from?

**Understanding target.** Relate a noise isometry to its channel by tracing out the environment and explain what access changes once that environment is kept by a helper.

**Dependencies and connection.** M02. Identify the two output ports of each physical interaction and the restriction that the receiver hears only a classical message from the helper.

**Sources.** [Watrous §§2.2.1–2.2.2](https://jhwatrous.github.io/TQI.2.pdf) · [Model](../science/model.md)

### M04 Kraus operators from a basis readout

**Central question.** What does one environment basis label tell the receiver?

**Understanding target.** Derive a receiver branch operator by contracting the dilation with one environment bra and show how summing the branches recovers the original channel.

**Dependencies and connection.** M03. This calculation supplies the map from a measured environment to a conditional system error.

**Sources.** [Watrous §2.2.2](https://jhwatrous.github.io/TQI.2.pdf) · [Watrous bridge](WATROUS_BRIDGE.md)

### M05 Coherent combinations of Kraus operators

**Central question.** How can changing only the helper's measurement change what error the receiver sees?

**Understanding target.** Compute the Kraus operator for a rank-one environment effect from its conjugated amplitudes and explain how a higher-rank effect yields a sum of branch maps.

**Dependencies and connection.** M04. A coherent sum inside an operator can have a different rank from the terms, while a sum of completely positive maps keeps all of their Choi support.

**Sources.** [Watrous §§2.2.2 and 2.3.1](https://jhwatrous.github.io/TQI.2.pdf) · [Model](../science/model.md)

### M06 Instruments and conditional probabilities

**Central question.** How can the receiver try a filter and still recognize failure?

**Understanding target.** Interpret the trace of a subnormalized instrument branch as its probability and distinguish an environment outcome from the receiver's acceptance flag.

**Dependencies and connection.** M03–M05. The project adds the joint probability of helper message and receiver acceptance over all messages.

**Sources.** [Watrous §2.3.2](https://jhwatrous.github.io/TQI.2.pdf) · [Model](../science/model.md)

### M07 Choi support of an exact accepted map

**Central question.** What condition certifies exact recovery on every input and reference?

**Understanding target.** Read a positive scalar multiple of the identity Choi operator as an accepted map that leaves all quantum information intact with input-independent probability.

**Dependencies and connection.** M02, M05 and M06. The rank-one Choi support constrains each accepted Kraus product individually because the Choi contributions are positive.

**Sources.** [Watrous §2.2.2](https://jhwatrous.github.io/TQI.2.pdf) · [Exact recovery](../science/exact-recovery.md)

### M08 Singular values and contractions

**Central question.** What makes the smallest singular value operationally relevant?

**Understanding target.** Use the singular value decomposition to identify the input direction attenuated most and the largest expansion a contraction may implement.

**Dependencies and connection.** M06. These two quantities determine whether a receiver can undo a given error with nonzero probability.

**Sources.** [Watrous §1.1.3](https://jhwatrous.github.io/TQI.1.pdf) · [Exact recovery](../science/exact-recovery.md)

### M09 Skew matrices and odd dimensions

**Central question.** Why is every skew-symmetric matrix singular in odd dimension?

**Understanding target.** Use invariance of determinant under ordinary transpose to compare the determinants of a matrix and its negative in odd dimension.

**Dependencies and connection.** M01 and M08. This argument identifies a lost direction in each one-use branch without having to diagonalize the channel.

**Sources.** [Watrous §§1.1.2–1.1.3](https://jhwatrous.github.io/TQI.1.pdf) · [Sequential memory](../science/sequential-memory.md)

### M10 Schmidt rank of a helper effect

**Central question.** How much joint coherence can a rank-one effect have across two arrival periods?

**Understanding target.** Interpret the rank of a bipartite coefficient matrix as the minimum number of product vectors needed in the corresponding effect vector.

**Dependencies and connection.** M02, M05 and M08. The relevant bipartition separates the first environment arrival from the rest of the stream.

**Sources.** [Watrous §§1.1.3 and 2.1.3](https://jhwatrous.github.io/books-and-courses.html#the-theory-of-quantum-information) · [Sequential memory](../science/sequential-memory.md)

### M11 Coherent work across an arrival cut

**Central question.** Which part of the helper's device counts as memory?

**Understanding target.** Identify the joint quantum dimension of all carriers that survive from one arrival to the next and explain why a classical record can condition later operations while leaving this bound intact on each history.

**Dependencies and connection.** M03, M05, M06 and M10. This locates the resource that controls Schmidt rank in each refined effect.

**Sources.** [Model](../science/model.md) · [Sequential memory](../science/sequential-memory.md)

### M12 The full operational model

**Central question.** Which inputs, outputs and resources define the exact-recovery task?

**Understanding target.** Trace arbitrary system inputs and an untouched reference through independent noise uses, the helper's causal environment access and the receiver's message-dependent instrument. State what counts as success.

**Dependencies and connection.** M01–M11. Combine dimension, timing, probability and exactness before testing any protocol.

**Sources.** [Model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md)

## Narrative and innovation

### M13 The one-use qutrit error space

**Central question.** Why does every one-use environment measurement leave errors inside the same skew space?

**Understanding target.** Use the three antisymmetric generators to derive the channel and establish the rank obstruction for every one-use branch.

**Dependencies and connection.** M04, M05, M07 and M09. A measurement can choose a different combination of generators, yet it cannot make any one-use combination invertible.

**Sources.** [Model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M14 The tensor-product Kraus space

**Central question.** What extra operator can a joint two-environment measurement select?

**Understanding target.** Write a pure effect as a coefficient matrix and identify its conditional receiver operator in the tensor-product Kraus basis.

**Dependencies and connection.** M05, M10 and M13. Moving from product effects to entangled effects allows a sum of product errors in a single Kraus operator.

**Sources.** [Exact recovery](../science/exact-recovery.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M15 A Bell branch on two environment qutrits

**Central question.** How can singular one-use operators combine to give an invertible two-use error?

**Understanding target.** Use the swap and the maximally entangled projector to obtain the spectrum of one Bell-conditioned system operator.

**Dependencies and connection.** M08 and M14. The expression combines three tensor products coherently and exhibits three invariant subspaces on which the error is invertible.

**Sources.** [Worked Bell branch](WATROUS_BRIDGE.md#work-through-the-first-bell-outcome) · [Exact recovery](../science/exact-recovery.md)

### M16 The receiver's inverse filter

**Central question.** How much acceptance can a known invertible error support?

**Understanding target.** Construct the inverse scaled by the least singular value and explain why any higher scaling would violate trace nonincrease on the weakest singular direction.

**Dependencies and connection.** M06–M08 and M15. A contraction can be implemented as a heralded branch and the product with the error is a scaled identity.

**Sources.** [Exact recovery](../science/exact-recovery.md) · [Worked Bell branch](WATROUS_BRIDGE.md#work-through-the-first-bell-outcome)

### M17 Readout of all nine Bell effects

**Central question.** How does a single useful effect become a complete detector?

**Understanding target.** Relate the nine generalized Bell outcomes to the canonical effect, describe how inverse qutrit SUM and Fourier operations route the labels to basis measurements, and sum their accepted contributions.

**Dependencies and connection.** M14–M16. The complete environment measurement always sends a label and the receiver's filter accepts with total probability $`3/4`$.

**Sources.** [Exact recovery](../science/exact-recovery.md) · [Sequential memory](../science/sequential-memory.md)

### M18 Reducing an arbitrary two-use effect

**Central question.** Which information in a two-use effect determines the singular spectrum seen by the receiver?

**Understanding target.** Connect local unitary changes of the environment coefficient matrix with unitary congruences in the system's skew space. Explain why the coefficient matrix's singular values suffice.

**Dependencies and connection.** M08, M10, M13 and M14. This reduction puts arbitrary effects on the same footing as the Bell family for the upper bound.

**Sources.** [Exact recovery](../science/exact-recovery.md)

### M19 The two-use effect bound

**Central question.** Why can no pure effect outperform a Bell effect with the same weight?

**Understanding target.** Locate the repeated singular values in the diagonal-coefficient normal form and use the smallest to bound the branch acceptance by its effect weight divided by twelve.

**Dependencies and connection.** M16 and M18. The balanced Bell coefficients attain this bound and show why the comparison uses weight as well as spectrum.

**Sources.** [Exact recovery](../science/exact-recovery.md)

### M20 Summing the optimal two-use yield

**Central question.** Why does optimizing over general helper POVMs give the same result as the Bell detector?

**Understanding target.** Refine a POVM into rank-one components, apply the Choi support constraint and sum the weight bound using the trace of the identity effect on two environment qutrits.

**Dependencies and connection.** M07, M17 and M19. The upper bound holds for all joint environment measurements and matches the explicit $`3/4`$ success.

**Sources.** [Exact recovery](../science/exact-recovery.md)

### M21 Exact recovery with a small message alphabet

**Central question.** What changes if the helper may send only $`m`$ different messages?

**Understanding target.** Explain why each successful message consumes one rank-one effect and why fewer than nine messages require a residual failure effect. Derive the optimum $`(m-1)/12`$ for $`1\le m\lt 9`$ and $`3/4`$ once all nine Bell messages fit.

**Dependencies and connection.** M07, M17, M19 and M20. This identifies the operational cost of coarse-graining even when the helper can measure both environments jointly.

**Sources.** [Exact recovery](../science/exact-recovery.md)

### M22 Memory dimension controls Schmidt rank

**Central question.** What restricts an adaptive sequential helper when its original environment measurements can be arbitrarily complicated?

**Understanding target.** Refine the classical record into individual instrument paths and express a pure effect's coefficient matrix through the quantum memory crossing the first cut.

**Dependencies and connection.** M05, M10 and M11. The effect's rank scales with the carried dimension on each path, which allows a lower bound even with free classical records.

**Sources.** [Sequential memory](../science/sequential-memory.md)

### M23 Why one carried qubit cannot give exact recovery

**Central question.** Why do two coherent terms across the first cut still leave a lost system direction?

**Understanding target.** Identify the common one-plus-two decomposition for a two-dimensional skew subspace and bound the rank of the resulting off-diagonal block operator.

**Dependencies and connection.** M13, M18 and M22. The two-use rank ceiling is six, and the same first-cut argument applies with an arbitrary tail. For smaller chosen input codes, compare the attainable two-use dimensions four, six and nine at carried dimensions one, two and three.

**Sources.** [Sequential memory](../science/sequential-memory.md)

### M24 Streaming with one qutrit

**Central question.** How can the optimal two-use detector be realized in temporal order?

**Understanding target.** Follow the first environment into the memory, the second arrival into the joint Bell readout, and the memory reset after sending the message. Identify the joint operation needed at the receiver.

**Dependencies and connection.** M17 and M22–M23. One carried qutrit attains the memory threshold with an explicit measurement on each consecutive pair.

**Sources.** [Sequential memory](../science/sequential-memory.md)

### M25 Even-block yield from consecutive pairs

**Central question.** What exact guarantee remains when many uses pass through the same streaming helper?

**Understanding target.** Tensor the two-use accepted maps to obtain success $`(3/4)^{n/2}`$ for even $`n`$, including when the input is entangled across pairs.

**Dependencies and connection.** M02, M07, M20 and M24. The construction gives positive success and constant carried memory. Applying the one-pair converse conditionally on each earlier transcript proves optimality among helpers that reset their coherent memory after each pair.

**Sources.** [Sequential memory](../science/sequential-memory.md)

### M26 Odd-block obstruction

**Central question.** Why can a joint measurement spanning the whole block still fail for odd length?

**Understanding target.** Track the sign under transpose for a tensor product of skew matrices and combine this sign with the odd-dimensional system determinant.

**Dependencies and connection.** M07, M09, M13 and M14. The resulting singularity holds even without a streaming memory cap.

**Sources.** [Sequential memory](../science/sequential-memory.md)

### M27 Keeping the flagged channel for coding

**Central question.** What happens if the receiver retains every message and omits the exact inverse filter?

**Understanding target.** Form the channel with a receiver-visible classical flag and express its coherent information through conditional branches of a purified input.

**Dependencies and connection.** M02, M06 and M17. Each flag is available to the universal coding problem even when its branch does not implement the identity.

**Sources.** [Capacity account](../science/capacity.md) · [Watrous §§8.2.1–8.2.2](https://jhwatrous.github.io/TQI.8.pdf)

### M28 Comparing capacities with smaller memory

**Central question.** Can exact recovery be impossible while flagged transmission still benefits from keeping a qubit?

**Understanding target.** Interpret the rank-two-effect construction that attains $`5/4`$ qubits per use with one qubit reset after each pair, the ceiling $`(\log_2 6)/2`$ under that reset constraint, and the exact coding rate $`(\log_2 3)/2+2/3`$ of the fixed Bell detector. Compare all three with the exact full-space obstruction.

**Dependencies and connection.** M23 and M27. Recovering an arbitrary unencoded block and transmitting encoded quantum information across many blocks quantify different abilities.

**Sources.** [Capacity account](../science/capacity.md) · [Sequential memory](../science/sequential-memory.md)

### M29 Evidence and resource boundaries

**Central question.** Which statements follow from the proofs, and which require a new model or a new argument?

**Understanding target.** Explain how a sequential Weyl measurement realizes a vector with bounded Schmidt rank and how a block support bound forces exact success to fall with length. Distinguish the exact four-use graph certificate from the bounds on arbitrary four-use detectors.

**Dependencies and connection.** M20–M28. The vector optimization identifies the whole sequential measurement class at a fixed coherent memory size. Its general implementation and the connected path detector have different classical transcript sizes.

**Sources.** [Model](../science/model.md) · [Longer blocks](../science/longer-blocks.md) · [Exact integer checks](../verification/README.md)

### M30 The complete operational story

**Central question.** What does keeping one environment qutrit buy, and which guarantee should the user of the channel choose?

**Understanding target.** Explain how coherent bath readout creates invertible branches, why the receiver can herald full-space recovery, where the two-use probability and message bounds come from, and how parity and timing set the memory threshold. Then contrast this task with coding through the full flagged channel.

**Dependencies and connection.** M13–M29. Join the measurement, correction, resource and coding statements under their respective assumptions. A qutrit makes exact recovery possible at every even length, while a fixed-size memory cannot maintain constant full-space success.

**Sources.** [Science guide](../science/README.md) · [Exact recovery](../science/exact-recovery.md) · [Sequential memory](../science/sequential-memory.md) · [Capacity account](../science/capacity.md)
