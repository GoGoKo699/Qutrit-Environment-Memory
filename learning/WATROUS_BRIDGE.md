# From Watrous to qutrit environment memory

An input qutrit passes through a noisy interaction. The receiver gets the system output and a helper gets the environment output. A helper who measures each environment as it arrives can describe a noise branch to the receiver. The project asks what changes when the helper holds one environment qutrit until the next arrival, while the receiver still receives only a classical message.

The single educational anchor is **John Watrous, *The Theory of Quantum Information***, Cambridge University Press, 2018. The section numbers refer to the standard-layout author manuscript on the [author's book page](https://jhwatrous.github.io/books-and-courses.html#the-theory-of-quantum-information). Follow the [30-milestone map](MILESTONES.md) alongside this bridge and consult the [model](../science/model.md) for the precise register access and success condition.

## Targeted reading

| In this project | Watrous sections | Ideas to use |
|---|---|---|
| Register dimensions, tensor products and matrix rank | [§§1.1.2–1.1.3](https://jhwatrous.github.io/TQI.1.pdf) | Tensor products of operators, singular values, norm of a contraction, and singular value decomposition. |
| Input, receiver, environment and reference | [§§2.1.2–2.1.3](https://jhwatrous.github.io/TQI.2.pdf) | Density operators, reductions and purifications. |
| Noise interaction and accepted operation | [§§2.2.1–2.2.3](https://jhwatrous.github.io/TQI.2.pdf) | Complete positivity, the Choi operator, Kraus and Stinespring representations, and isometric channels. |
| Helper and receiver with separate outcomes | [§§2.3.1–2.3.2](https://jhwatrous.github.io/TQI.2.pdf) | POVM effects, classical outcome registers, and instruments that retain a quantum output. |
| Coding from an effective flagged channel | [§5.2.1](https://jhwatrous.github.io/TQI.5.pdf) and [§§8.2.1–8.2.2](https://jhwatrous.github.io/TQI.8.pdf) | von Neumann entropy, quantum capacity and the coding theorem. |

The project supplies the skew-matrix calculation, the Bell measurement and finite-message optimization, and the bound on memory carried across a temporal cut. The chapter on capacity supplies the general coding theorem used to interpret the flagged channel.

## Translate the notation

| Watrous | Here | Role |
|---|---|---|
| Input $`\mathcal X`$, output $`\mathcal Y`$, auxiliary space $`\mathcal Z`$ | Input, receiver, environment | The helper gains physical access to the auxiliary output of a specified noise dilation. |
| $`A^*`$ | $`A^\dagger`$ | Conjugate transpose. The ordinary transpose $`A^{\mathsf T}`$ in the skew-matrix proof has a different role. |
| $`\mathrm{vec}(I)`$ | $`\lvert\Omega_d\rangle=\sum_{j=0}^{d-1}\lvert jj\rangle`$ | The unnormalized maximally entangled vector, whose squared norm is $`d`$. The normalized vector is $`\lvert\Omega_d\rangle/\sqrt d`$. |
| Choi operator $`J(\Phi)`$ | A positive matrix representing the unnormalized input–reference test | The accepted identity branch has Choi operator $`p\lvert\Omega_d\rangle\langle\Omega_d\rvert`$. |
| Stinespring isometry and Kraus operators | $`V`$ and $`L_j/\sqrt2`$ | Measuring the environment in a basis selects a Kraus operator. A different measurement can select a linear combination. |
| POVM effect and instrument outcome | Helper message and receiver success flag | The helper labels a conditional receiver map. The receiver's flag certifies that its filter succeeded. |

Interpret $`p`$ as the probability of receiver acceptance, obtained after accounting for every helper outcome. The map equation $`p\,\mathrm{id}`$ makes this probability independent of the input and preserves entanglement with an inaccessible reference when the receiver accepts.

## Work through the first Bell outcome

Use the computational basis $`|0\rangle,|1\rangle,|2\rangle`$. The real skew matrices $`L_j`$ for $`j\in\{0,1,2\}`$ are

```math
L_j=|j+1\rangle\langle j+2|-|j+2\rangle\langle j+1|,
```

where the labels are reduced modulo three. Each $`L_j`$ rotates the plane spanned by the other two basis states and annihilates $`|j\rangle`$. The normalized operators $`L_j/\sqrt2`$ are Kraus operators of the qutrit Werner–Holevo channel. They implement the isometry $`V|\psi\rangle=\sum_j (L_j|\psi\rangle/\sqrt2)\otimes|j\rangle`$.

After two uses, project the two bath qutrits onto $`|\Omega_3\rangle/\sqrt3`$. The environment bra contracts the two environment indices, leaving the system-pair operator

```math
K_0=\frac{1}{2\sqrt3}\sum_{j=0}^2 L_j\otimes L_j
   =\frac{|\Omega_3\rangle\langle\Omega_3|-\mathsf{SWAP}}{2\sqrt3}.
```

For example, $`|00\rangle`$ goes to $`(|11\rangle+|22\rangle)/(2\sqrt3)`$, while $`|01\rangle`$ goes to $`-|10\rangle/(2\sqrt3)`$. On the normalized maximally entangled vector the numerator has eigenvalue $`2`$. On the five-dimensional orthogonal symmetric subspace it has eigenvalue $`-1`$. On the three-dimensional antisymmetric subspace it has eigenvalue $`1`$. The least singular value of $`K_0`$ is therefore $`1/\sqrt{12}`$.

The receiver can implement the contraction $`R_0=K_0^{-1}/\sqrt{12}`$ as one branch of an instrument. Its complementary branch can use $`\sqrt{I-R_0^\dagger R_0}`$, so the receiver can detect which branch occurred. The accepted product $`R_0K_0=I/\sqrt{12}`$ gives $`1/12`$ unconditional success from this Bell outcome on every input. For the input $`|00\rangle`$, the helper reports this outcome with probability $`1/6`$ and the receiver succeeds conditionally with probability $`1/2`$. Their product is $`1/12`$. The other eight Bell effects produce operators with the same singular spectrum by local basis changes. Each gets its own inverse filter, giving total success $`9/12=3/4`$.

## Continue from the worked branch

The [exact recovery proof](../science/exact-recovery.md) turns Watrous's positive Choi representation into a constraint on every accepted Kraus product. If the accepted Choi operator has only the identity vector in its support, each successful message must induce just one invertible error operator up to scalar multiples. The project's two-use singular-value inequality then bounds the contribution of that message. With fewer than nine allowed messages, an additional message must carry the leftover effect, and it can be assigned to failure.

The [memory proof](../science/sequential-memory.md) uses the Schmidt rank of a refined helper effect across the first environment arrival. Schmidt rank at most two across that cut gives a two-dimensional subspace of skew qutrit matrices. After a local basis change, both matrices in that subspace are off-diagonal across the same one-plus-two decomposition. The resulting receiver operator has deficient rank, so a full-space inverse filter cannot succeed. Holding one qutrit and measuring consecutive environment pairs attains the minimum memory dimension for positive success at even block lengths. Transpose parity handles odd block lengths, even for unrestricted joint bath measurement.

The [longer-block proof](../science/longer-blocks.md) turns the same Schmidt rank restriction into a constructive criterion. Factor the desired pure effect using its successive reduced states and complete each instrument with a local Weyl twirl. Then compare its branch spectrum to the maximally mixed state on successive data blocks. This explains why a fixed memory can give positive success at every even length while the probability still decreases exponentially.

The [capacity account](../science/capacity.md) keeps all helper outcomes and omits inverse filtering. Each outcome flag tells the receiver which branch acted. The coherent information of this flagged channel is a different figure of merit from the probability of exact whole-block recovery. The coding theorem explains how repeated independent pair measurements can be used with encoding and decoding across many blocks.

## Apply the filter to product markers

After [M16](MILESTONES.md#m16-the-receivers-inverse-filter), use [Watrous §§2.2.2 and 2.3.2](https://jhwatrous.github.io/TQI.2.pdf) to build the accepted map for one diagonal branch of [Tetrahedral-Environment-Erasure](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure). Contract each of the two marker kets with its local measurement bra. Find the smallest squared modulus of the four resulting diagonal entries, then choose a phase correction and the attenuation that this minimum permits. Write the accepted Choi operator on the input and reference and verify its rank and weight.

Repeat for equal-axis Pauli measurements, including all four pairs of bath outcomes. Sum the coefficients of the identity map after the receiver's filters and recover the yield 1 − 1/√3. Then compare the bath completeness checks for that local measurement and for the separable five-ninths witness in the [worked application](../science/tetrahedral-filter.md).
