# The channel and the recovery task

The antisymmetric qutrit Werner–Holevo channel sends a qutrit to the receiver and leaves a qutrit at the helper. Fix the computational basis on both. The channel on the receiver's system is

```math
\Phi(X)=\frac{\operatorname{Tr}(X)I-X^T}{2}.
```

Write $`L_0=|1\rangle\langle2|-|2\rangle\langle1|`$ and define $`L_1,L_2`$ by cyclic permutation. Its Kraus operators are $`L_i/\sqrt{2}`$. The fixed isometry sends $`|x\rangle`$ to $`\sum_i L_i|x\rangle\otimes|i\rangle/\sqrt{2}`$. These three operators are Hilbert–Schmidt orthonormal. The environment and receiver marginals each realize $`\Phi`$ in the chosen bases.

## What a successful run delivers

Send the full $`D=3^n`$ dimensional input through $`n`$ independent uses. The helper receives all $`n`$ environment outputs, possibly one at a time. It sends a classical message to the receiver. The receiver can store all data outputs and use a joint instrument conditioned on that message. The helper and receiver start without shared entanglement and exchange no quantum systems. An external reference never takes part in the protocol. There is no additional transmission path for the input.

The sum of the accepted receiver branches must equal $`p\,\mathrm{id}_D`$ as a completely positive map. Thus acceptance has probability $`p`$ on every input, and an accepted input is restored including its correlations with the reference. Rejected runs count in $`p`$. The receiver may produce its own acceptance flag after reading the helper's message. An alphabet of size $`m`$ includes every message, including any grouped outcome that always fails.

In the sequential model, the helper cannot revisit an environment qutrit after the corresponding operation. It can retain an unlimited classical record and a quantum register of dimension at most $`q`$ between arrivals. All quantum systems that persist across a cut count toward $`q`$. Fresh local ancillas and arbitrary instruments within an arrival are allowed. A classical-only helper has $`q=1`$. The sender and receiver need not obey the helper's memory restriction.

## From a measurement to a receiver branch

For a rank-one helper effect $`|a\rangle\langle a|`$, absorb the weight into $`a`$. The receiver's conditional operation has a single Kraus operator

```math
K(a)=2^{-n/2}\sum_{i_1,\ldots,i_n}\overline{a_{i_1\cdots i_n}}\,L_{i_1}\otimes\cdots\otimes L_{i_n}.
```

Higher-rank effects give a sum of such Kraus terms by a positive decomposition. Orthogonality makes the coefficient-to-operator map injective and gives $`\|K(a)\|_F=\|a\|_2`$. Refining a measured record cannot lower its best possible recovery probability, because the receiver can ignore the added label. Refinement therefore gives an upper bound even when the actual label alphabet is smaller. The [alphabet proof](exact-recovery.md#how-many-helper-messages-are-needed) treats the actual coarse effects separately.

For a finite POVM the rank-one terms satisfy $`\sum_z |a_z\rangle\langle a_z|=I_D`$. The same upper bounds hold for arbitrary normal outcomes. In finite dimension the trace of the POVM defines a finite dominating measure. Its positive operator density can be split into rank-one terms using its square root, and the same completeness and positive Choi-support arguments apply under integration.
