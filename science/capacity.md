# Quantum transmission with all outcomes retained

The helper sends a classical environment-measurement record to the receiver. For coding, the receiver keeps every outcome and uses a trace-preserving decoder. Rates are in qubits per use of the antisymmetric qutrit Werner–Holevo channel. Encoders and decoders can act jointly across the entire block.

| Helper | Rate per original use |
| --- | --- |
| Any separable measurement across the environment outputs | Capacity $`1`$, attained by a repeated one-site basis measurement |
| Sequential helper that retains a qubit within each two-use block and resets it between blocks | Capacity between $`5/4`$ and $`\log_2(6)/2`$ |
| Fixed Bell measurement on each disjoint environment pair, retaining one qutrit until the second arrival | Capacity $`(\log_2 3)/2+2/3`$ |

The upper bound in the second row allows classical feedforward between pairs. The third row evaluates the specified Bell detector repeated independently. Optimizing over other qutrit-memory detectors or allowing a qubit to persist across arbitrarily long blocks is a separate question.

## Copied classical records

For a rank-one environment effect $`|a_x\rangle\langle a_x|`$, write $`K_x`$ for its conditional Kraus operator, with the effect weight included in $`a_x`$. A finite rank-one measurement induces the channel

```math
\mathcal F(\rho)=\sum_x K_x\rho K_x^\dagger\otimes |x\rangle\langle x|_C.
```

A Stinespring isometry sends $`|\psi\rangle`$ to $`\sum_xK_x|\psi\rangle\otimes|x\rangle_C|x\rangle_{C'}`$. The complementary channel reads only the classical distribution of $`x`$. The receiver can simulate it by discarding the data and retaining the flag, so $`\mathcal F`$ is degradable. For repeated independent uses of this entire flagged block, its quantum capacity per block is the maximum of its single-block coherent information. With $`p_x=\operatorname{Tr}(K_x\rho K_x^\dagger)`$, the copied flags cancel from the entropy difference, leaving

```math
I_c(\rho,\mathcal F)=\sum_{x:p_x>0}p_x S(K_x\rho K_x^\dagger/p_x).
```

This quantity is concave in the input. The general coding and additivity results are due to [Devetak and Shor](https://arxiv.org/abs/quant-ph/0311131). Concavity also follows from the conditional-entropy expression above.

## Separable monitoring has capacity one

Each separable effect can be refined into rank-one product effects. A single nonzero combination of three skew generators is a complex skew matrix of order three, so it has rank two. Each refined $`n`$-use Kraus operator is a product of such matrices and has rank at most $`2^n`$. Giving a decoder the refining labels can only help. For a continuous separable record, the same rank ceiling follows by first refining every effect in a finite partition. The fidelity bound passes to the full record by approximating the conditional decoder with simple functions in finite input and output dimension.

For a code transmitting dimension $`M`$, apply the encoded channel and decoder to half of a maximally entangled state of dimension $`M`$. Each pure term obtained by refining the channel, encoder and decoder Kraus operators has Schmidt rank at most $`2^n`$ across reference and decoded data. The squared overlap of any normalized state of Schmidt rank at most $`r`$ with that target is at most $`r/M`$, by Cauchy–Schwarz on its nonzero singular values. Convexity gives the coding bound $`F_{\mathrm e}\le\min\{1,2^n/M\}`$ even with unrestricted endpoint processing.

For attainment, measure each environment in the skew-generator basis. On the input $`I/3`$, all three conditional data states are uniform on two-dimensional subspaces. The copied-record formula gives one qubit per use, and the Schmidt-rank bound proves an exponential fidelity decay at every larger fixed rate.

## One carried qubit over each pair

Write all basis indices modulo three. On the first environment, record the omitted basis label $`i`$ using the effects $`P_i/2`$, where $`P_i=I-|i\rangle\langle i|`$. Store the two included states in one qubit, mapping $`|i+1\rangle\mapsto|0\rangle`$ and $`|i+2\rangle\mapsto|1\rangle`$. The three compression Kraus operators have squared effects summing to the identity. After the second environment arrives, measure the stored qubit and the new qutrit in the six-state orthonormal basis

```math
\frac{|0,j\rangle\pm|1,j+1\rangle}{\sqrt2},
\qquad j=0,1,2.
```

The helper sends the 18 possible triples $`(i,j,\pm)`$. Each pulled-back effect vector is $`(|i+1,j\rangle\pm|i+2,j+1\rangle)/2`$. Its coefficient matrix has singular values $`(1/2,1/2,0)`$. For the pair Kraus operator $`K_x`$, the two nonzero singular values of the coefficient matrix yield two repeated singular values $`1/4`$ each. The remaining three-dimensional block has singular spectrum $`(1/(2\sqrt2),1/(2\sqrt2),0)`$. On $`I/9`$ the conditional output spectrum is therefore $`(1/4,1/4,1/8,1/8,1/8,1/8,0,0,0)`$. Its entropy is $`5/2`$ bits per pair, so repeating the detector attains $`5/4`$ qubits per use. This is also the capacity for this specified detector. Independent cyclic shifts and coordinate sign flips permute the 18 effects, and their corresponding input conjugations average to $`I/9`$. Concavity of the coherent information then makes the maximally mixed input optimal.

To bound any pair-reset detector, refine each temporal instrument into leaves by fixing all discarded Kraus indices. A leaf vector has Schmidt rank at most two across the arrivals because the carried register is a qubit. Its coefficient matrix has at most two nonzero singular values. After local skew-space congruences the two-use Kraus operator is a sum of only two first-slot skew generators. Those two generators can be chosen to couple a common first-slot basis vector to the other two. Relative to the resulting split of the nine-dimensional data space into dimensions three and six, the branch operator has zero diagonal blocks and rank at most six. With $`b`$ reset pairs, a fixed history gives a tensor product of these branch operators, including when settings on later pairs depend on earlier outcomes. The preceding Schmidt-rank argument now gives $`F_{\mathrm e}\le\min\{1,6^b/M\}`$, proving the upper bound.

## The fixed Bell detector

The nine Bell effects each have coefficient singular values $`(1/\sqrt3,1/\sqrt3,1/\sqrt3)`$. On $`I/9`$, every conditional data state has spectrum $`(1/3,1/12,\ldots,1/12)`$, with eight eigenvalues equal to $`1/12`$. Thus the coherent information at this input is $`\log_2 3+4/3`$ bits per pair.

Independent local qutrit Weyl transformations permute the Bell projectors. The skew congruence action identifies such transformations on environment coefficients with input and output Weyl unitaries up to phases. The probabilities and entropies in the copied-record formula are consequently invariant as a function of the input under independent local Weyl conjugation. Averaging the input over this group gives $`I/9`$. Concavity then proves optimality of that input for this detector, hence the stated capacity per original use.

With unrestricted collective monitoring across arbitrarily long blocks, the environment-assisted capacity of this unital channel is $`\log_2 3`$. The finite helper-memory results compare explicit detector resources below that all-block limit. [Smolin, Verstraete and Winter, Theorem 8](https://arxiv.org/abs/quant-ph/0505038).
