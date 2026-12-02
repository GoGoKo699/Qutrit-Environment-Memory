# Receiver filtering for tetrahedral product markers

The same [inverse filter used for the qutrit Bell branches](exact-recovery.md#exact-filtering-for-one-effect) applies to a single four-level dephasing use in [Tetrahedral-Environment-Erasure](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure). The bath holders choose a measurement and send its full outcome to the system receiver. The receiver accepts only when its own filter succeeds.

## From the bath outcome to the receiver flag

The dilation sends $`|j\rangle`$ to $`|j\rangle|\psi_j\rangle|\overline{\psi_j}\rangle`$, where the Bloch vectors $`r_j`$ of the four qubit markers are the sign triples of positive product divided by $`\sqrt3`$. The product marker overlaps are $`1/3`$ for distinct labels. Write $`P_a=(I+a\cdot\sigma)/2`$ for a qubit projector. For a rank-one product bath outcome $`wP_a\otimes\overline{P_b}`$, the system branch $`D`$ is diagonal and

```math
D^\dagger D=\frac{w}{4}\operatorname{diag}_j\bigl[(1+a\cdot r_j)(1+b\cdot r_j)\bigr].
```

Put $`\lambda=\lambda_{\min}(D^\dagger D)`$. If $`\lambda>0`$, write $`D=U|D|`$ and apply the phase correction $`U^\dagger`$ followed by the accepted contraction $`\sqrt{\lambda}\,|D|^{-1}`$. When all moduli are equal and positive, the phase correction alone suffices. When $`\lambda=0`$, the receiver always flags failure.

The failure Kraus operator $`\sqrt{I-F^\dagger F}`$ completes the instrument with acceptance operator $`F=\sqrt{\lambda}\,D^{-1}`$ for $`\lambda>0`$. On success $`FD=\sqrt{\lambda}I`$, so the accepted map is $`\lambda\,\mathrm{id}`$ and also restores every correlation with a reference.

The rank-one Choi argument bounds the contribution of this bath outcome by $`\lambda`$ for any receiver instrument. Summing this weight over the complete measurement gives the unconditional exact yield. A failed filter contributes zero even when its bath outcome has positive probability.

## Comparing complete bath measurements

For a common Pauli axis $`e_i`$, both holders measure the corresponding projective basis, with conjugation on the second bath. Two outcomes are antiparallel with score $`2/3`$ and two are parallel with score $`(1-1/\sqrt3)^2`$, where the score is $`4\lambda/w`$. Each outcome has weight $`w=1`$. Summing all four yields $`1-1/\sqrt3`$.

The five-ninths separable witness uses six antiparallel Pauli pairs with effect coefficient $`w=1/3`$ and four aligned marker pairs with $`w=1/2`$. Each family has half of the total trace and zero local Bloch means. Their normalized mixed Pauli moments are $`-I_3/3`$ and $`I_3/3`$, so the identity is the sum of all ten effects. Their scores are $`2/3`$ and $`4/9`$, giving $`5/9`$.

| Bath measurement on the released single-use channel | Exact receiver-flagged yield |
| --- | ---: |
| Common-axis local Pauli measurement | $`1-1/\sqrt3\approx0.42264973`$ |
| One-way local optimum | $`(25-\sqrt{33})/36\approx0.53487326`$ |
| Two inter-bath messages | 0.57257461 achieved, with a certified ceiling in the shared result |
| Complete separable benchmark | $`5/9\approx0.55555556`$ |
| Separable optimum | $`1/3+4\sqrt3/27\approx0.58993345`$ |

The two-message count covers the exchanges between bath holders. The receiver also obtains the final bath record to select the filter. The protocol constructions, continuous upper bounds and verification are available in the [shared result](https://github.com/GoGoKo699/Tetrahedral-Environment-Erasure/blob/main/science/receiver-filter.md).
