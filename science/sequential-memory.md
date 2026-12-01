# Coherent memory between environment arrivals

[Model](model.md) · [Two-use optimum](exact-recovery.md) · [Communication rate](capacity.md)

One qutrit of retained helper memory is necessary and sufficient for positive full-space exact recovery at every even block length. At odd block lengths, a joint measurement of all environments still cannot give positive success.

## The first arrival limits the rank

Resolve a sequential helper instrument into its full classical transcript and local Kraus indices, including a basis measurement on any final quantum register that would be discarded. Each resolved contribution to an effect is a rank-one vector. Across the first environment versus the later environments this vector contracts through the carried register of dimension at most $`q`$. If a classical choice changes later operations, fix that choice in the transcript. Consequently each resolved effect has Schmidt rank at most $`q`$ across this cut. The actual receiver may lack the added labels. Granting them only enlarges its ability to recover.

When $`q\le2`$, use a first-site congruence to rotate the coefficient support into the span of $`L_0,L_1`$. They share one row and column. Group the corresponding basis states with their partners in a block of dimension $`2d`$ and the common basis state in a block of dimension $`d=3^{n-1}`$. Then the conditional Kraus matrix has the form

```math
K=\begin{pmatrix}0_{2d\times 2d}&A\\B&0_{d\times d}\end{pmatrix},
\qquad \operatorname{rank}K\le 2d.
```

Each off-diagonal block has rank at most $`d`$. The [identity Choi support](exact-recovery.md#exact-filtering-for-one-effect) rules out full-space success. The proof only uses the first cut, so it covers arbitrary coherent processing of subsequent arrivals and unlimited classical records. The same rank bound limits the normalized entanglement fidelity of any accepted branch on a maximally entangled input to $`2/3`$. In fact every pure leaf has Schmidt rank at most $`2d`$ across reference and receiver, and applying local trace-decreasing operations does not increase that rank. The bound on overlap with a $`3d`$-dimensional maximally entangled state follows from Cauchy–Schwarz on the Schmidt coefficients and linearity on mixtures.

## Parity and consecutive pairs

Every term in the Kraus basis transposes with sign $`(-1)^n`$. If $`n`$ is odd, every conditional matrix is skew-symmetric of odd order $`3^n`$ and is singular. This obstruction applies even to a fully joint helper with unrestricted memory.

For even $`n`$, use the [Bell protocol](exact-recovery.md#nine-bell-outcomes-attain-the-bound) on consecutive pairs. The helper's qutrit is reset after each measurement. The receiver accepts when each inverse filter has succeeded, giving $`(3/4)^{n/2}`$ on every input. The tensor product of the accepted maps is proportional to the identity on the full block, including entanglement between different pairs. This probability is optimal within the class that resets its entire coherent helper memory after each pair. To see this, refine each pair measurement. Conditional on any earlier transcript, the new pair contributes a Kraus factor. The squared minimum singular value of the full Kraus product is the product of the squared minima for the observed pair factors. Each conditional sum of these factors is at most $`3/4`$, so backward induction gives the claimed bound. Classical feedforward between pairs does not alter this argument.

## Two-use logical dimension

When the sender is allowed to choose one smaller code before transmission, the branch ranks give an exact dimension hierarchy for positive heralded recovery. In two uses the largest possible code dimensions are $`4,6,9`$ at helper memory dimensions $`1,2,3`$. A rank-one coefficient matrix gives a product of two rank-two skew matrices. With rank-two coefficients, the [two-use decomposition](exact-recovery.md#singular-values-in-the-two-use-skew-space) has at most four nonzero singular values in the two-dimensional pair sectors and two more in the remaining block. Full qutrit memory allows all nine.

For the smaller codes one outcome suffices. At memory dimension one, choose a product of two computational environment outcomes and encode into the right support of its rank-four Kraus matrix. Its four nonzero squared singular values are $`1/4`$. At memory dimension two, first project the first arrival onto a fixed two-dimensional subspace and retain it. A selected rank-two Bell ket on the retained system and the second arrival gives equal nonzero coefficients $`a=b=1/\sqrt{2}`$ and $`c=0`$. Encode into the rank-six right support and invert on that support. The smallest nonzero squared singular value is $`1/8`$. Each construction rejects all other outcomes and implements a constant scalar times the logical identity. The dimensions are upper bounds because for a code of dimension $`r`$ an accepted nonzero Kraus product must have rank $`r`$.
