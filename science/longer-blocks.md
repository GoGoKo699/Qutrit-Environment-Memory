# Exact success with longer coherent monitoring

[Model](model.md) · [Two-use optimum](exact-recovery.md) · [Sequential memory](sequential-memory.md)

Bounded memory limits which pure environment effects can occur. For this channel, that rank restriction exactly characterizes the best sequential protocol. It also implies that any fixed helper memory gives exponentially small full-space success as the number of uses grows.

## One-state optimization

Let $`\mathcal S_{n,q}`$ consist of normalized environment vectors whose Schmidt rank across every prefix cut is at most $`q`$. Let $`D=3^n`$. The optimal exact full-space probability with a sequential helper of memory dimension $`q`$ and no classical alphabet cap is

```math
p_{n,q}=D\max_{a\in\mathcal S_{n,q}}\sigma_{\min}(K(a))^2.
```

The unrestricted optimum $`p_n`$ is given by the same formula over all normalized vectors. The maximum exists by compactness. For the converse, refine each measurement leaf. Its vector has Schmidt rank bounded by the carried register at every cut, as in the [first-arrival argument](sequential-memory.md#the-first-arrival-limits-the-rank). The sum of the squared leaf norms is $`D`$ by completeness. Each normalized leaf contributes at most its minimum squared singular value times its squared norm. This proves the converse for both models.

For achievability, fix one vector $`a`$ in $`\mathcal S_{n,q}`$. Define $`\rho_k`$ to be its reduced density operator on the first $`k`$ sites and let $`r_k=\operatorname{rank}\rho_k`$. Choose full-row-rank maps $`X_k`$ such that $`X_k^\dagger X_k=\rho_k`$, with $`X_0=1`$ and $`X_n=\langle a|`$. The support of $`\rho_k`$ lies in the support of $`\rho_{k-1}\otimes I`$. Hence there is a map $`B_k`$ from the previous register and current qutrit to the new register with

```math
X_k=B_k(X_{k-1}\otimes I),\qquad \operatorname{Tr}_{E_k}(B_k^\dagger B_k)=I_{r_{k-1}}.
```

Indeed the support inclusion gives the factorization. Inserting it into $`\operatorname{Tr}_{E_k}\rho_k=\rho_{k-1}`$ gives the second equality by the surjectivity of $`X_{k-1}`$.

Take the nine one-qutrit Weyl unitaries $`W_g=X^u Z^v`$ for $`u,v\in\{0,1,2\}`$. At step $`k`$, use the Kraus operators $`B_k(I\otimes W_g^\dagger)/\sqrt{3}`$ and report $`g`$. The Weyl average on the current qutrit is its trace times $`I/3`$, so the nine Kraus effects sum to identity on the current domain. The measurement retains a register of dimension $`r_k\le q`$ until the next arrival. Telescoping the factorization, the fine-grained leaf for $`(g_1,\ldots,g_n)`$ is the bra $`3^{-n/2}\langle a|\bigotimes_k W_{g_k}^\dagger`$. These leaves form a complete POVM. The independent skew-space congruences from the [two-use argument](exact-recovery.md#singular-values-in-the-two-use-skew-space) apply to all $`n`$ factors, so the leaf singular spectra are identical up to their common norm. The receiver filters according to the word of Weyl labels. There are at most $`9^n`$ transcripts in this general construction. An unrestricted helper can use the same construction with a sufficiently large register.

## Every fixed memory gives exponential decay

For a normalized environment vector $`a`$, the squared singular values of $`K(a)`$ form the eigenvalue distribution of

```math
K(a)K(a)^\dagger=\Phi^{\otimes n}(|\bar a\rangle\langle\bar a|).
```

For one slot this follows by multiplying the skew generators, using $`L_i L_j^\dagger=\delta_{ij}I-|j\rangle\langle i|`$. Tensoring proves the identity. The one-site channel is invertible as a linear map on operators. It acts as the identity on the scalar part and as negative transpose divided by two on the traceless part. Over $`L`$ sites its smallest Hilbert–Schmidt singular value is $`2^{-L}`$.

Fix a block length $`L`$ with $`d=3^L\gt q^2`$. Every consecutive $`L`$-site marginal of $`|\bar a\rangle`$ has support dimension at most $`q^2`$. The supports on its prefix and suffix have dimension at most $`q`$ each. Their product contains the outside support, and the pure state's block marginal has the same rank as that outside marginal. If one conditions on projective measurement outcomes on earlier output blocks, the current input-side marginal remains within its original support. To see this, pull the earlier output effects back through the local channels using their positive adjoints. Conditioning then amounts to a positive operator on the outside, which cannot enlarge the block's support. The current conditional output has the form $`\omega=\Phi^{\otimes L}(\sigma)`$ for a state $`\sigma`$ of rank at most $`q^2`$.

The rank bound and Hilbert–Schmidt contraction floor give

```math
\|\omega-I/d\|_F\ge 2^{-L}\sqrt{q^{-2}-d^{-1}}.
```

If the smallest eigenvalue of a traceless Hermitian matrix is $`-t`$, its squared Frobenius norm is at most $`d(d-1)t^2`$. The maximum under the sum and lower constraints puts all positive surplus in one eigenvalue. It follows that every such conditional $`\omega`$ satisfies $`d\lambda_{\min}(\omega)\le c_q(L)`$, where

```math
c_q(L)=1-2^{-L}\sqrt{\frac{d}{d-1}\left(q^{-2}-d^{-1}\right)}\lt1.
```

To pass from conditional blocks to the full minimum eigenvalue, choose a rank-one projector onto a minimum eigenvector of each conditional $`\omega`$, along the path in which every chosen projection occurs. A zero-probability step already gives a zero eigenvalue on the full block. Otherwise the probability of this path on $`K(a)K(a)^\dagger`$ is at most $`(c_q(L)/d)^{\lfloor n/L\rfloor}`$. On the maximally mixed state the same product of projections has probability $`d^{-\lfloor n/L\rfloor}`$. Comparing to $`\lambda_{\min}(K(a)K(a)^\dagger)I`$ proves

```math
p_{n,q}\le c_q(L)^{\lfloor n/L\rfloor}.
```

For $`q=3`$ choose $`L=3`$, giving $`c_3(3)=1-1/(8\sqrt{13})`$. Together with the [independent-pair lower bound](sequential-memory.md#parity-and-consecutive-pairs), this establishes exponential decay along even lengths with one qutrit. The optimal exponent remains undetermined. More generally, choosing $`L=\lceil\log_3(2q^2)\rceil`$ gives $`1-c_q(L)=\Omega(q^{-\kappa})`$ with $`\kappa=1+2\log_3 2`$. A probability bounded below independently of $`n`$ requires $`q=\Omega((n/\log n)^{1/\kappa})`$.

## A four-arrival test

Four uses are the first length where a qutrit monitor can carry coherence across the boundary between pairs. The only nontrivial Schmidt constraint at this length is rank three across the first two versus the last two environments.

There is a connected four-arrival protocol attaining the pair probability $`9/16`$. Use the qutrit graph basis on the path of four vertices. Each time a new environment arrives, undo the neighbor controlled phase with the previous environment, measure the previous one in the Fourier basis, and retain the new one. Measure the last in the Fourier basis. This realizes inverse graph preparation followed by four Fourier measurements. The ordering is valid because all controlled phases commute and a measured site participates in no future controlled phase. Thus the helper uses one retained qutrit and sends four trits. The receiver applies the inverse filter to the corresponding skew Kraus matrix.

For the spectrum, describe a weighted qutrit graph by its symmetric adjacency $`\Gamma`$ over $`\mathbb F_3`$, with zero diagonal. Its stabilizer elements $`S_x`$, $`x\in\mathbb F_3^4`$, have local Pauli exponents $`(x_i,(\Gamma x)_i)`$. Let $`w(x)`$ count non-identity sites. The graph projector is $`3^{-4}\sum_x S_x`$. The Werner–Holevo map sends an identity Pauli factor to itself and each nonidentity factor to negative transpose divided by two. The transposed stabilizers have a common eigenbasis indexed by the Fourier characters $`t\in\mathbb F_3^4`$. If $`\lambda_t`$ is a corresponding squared singular value, pairing $`x`$ and $`-x`$ gives the exact integer formula

```math
32\,(81\lambda_t)=\sum_{x\in\mathbb F_3^4}(-1)^{w(x)}2^{4-w(x)}
\begin{cases}2,&t\cdot x=0,\\-1,&t\cdot x\ne0.\end{cases}
```

For the four-vertex path, the scaled values $`81\lambda_t`$ are $`9/16,9/4,63/16`$ with multiplicities 64, 13 and 4. The rank at the middle cut is three. The spectral minimum gives the stated $`9/16`$ exact probability. The [integer verifier](../verification/README.md) evaluates all $`3^6=729`$ weighted labeled graphs. The only values of the scaled minimum are zero and $`9/16`$. Every pure four-qutrit stabilizer state is locally Clifford equivalent to one of these graphs. The singular spectrum is invariant under these local transformations, so the check proves that no pure stabilizer measurement seed beats independent pairing, even with a joint helper. The same applies to measurements whose refined effects all have stabilizer vectors. Non-stabilizer vectors remain outside that conclusion.

The general four-use optimization lies between $`9/16`$ and the upper bound of approximately $`0.7180`$ below. These bounds allow an improvement by a non-stabilizer vector. The fixed-memory decay bound already constrains the asymptotic behavior of any such improvement.

## An upper bound for joint measurements at any length

The optimal unrestricted success satisfies $`p_n\le3/4`$ for every $`n\ge1`$. Fix a normalized effect $`a`$ and write $`K(a)=\sum_i L_i\otimes X_i`$, with the $`X_i`$ acting on the remaining $`d=3^{n-1}`$ dimensions. Define $`B=\sum_i X_i^\dagger X_i`$, so $`2\operatorname{Tr}B=1`$. If $`K(a)`$ is singular, its contribution vanishes. Otherwise $`B`$ is invertible. Put $`Y_i=X_i B^{-1/2}`$ and form the positive Gram matrix $`G=[Y_i^\dagger Y_j]_{i,j}`$. Let $`M`$ be the first-slot transpose of $`G`$. Its first-slot trace is $`I_d`$. The Gram matrix has trace $`d`$ and rank at most $`d`$, so $`\operatorname{Tr} M^2=\operatorname{Tr}G^2\ge d`$.

Let $`t=\sigma_{\min}(K(a))^2`$. Multiplying the skew generators gives the Gram matrix of the right-whitened operator $`K(a)(I\otimes B^{-1/2})`$ as $`I-M`$. Therefore $`I-M\ge t(I\otimes B^{-1})`$. The symmetric transpose-depolarizing map $`A\mapsto\operatorname{Tr}(A)I+A^T`$ is completely positive because its Choi operator is twice the symmetric projection. On the first slot of $`G`$ it gives $`I+M\ge0`$. Taking the trace against this positive matrix gives

```math
4t\,\operatorname{Tr}B^{-1}\le 3d-\operatorname{Tr}M^2\le 2d.
```

The trace harmonic mean gives $`\operatorname{Tr}B^{-1}\ge 2d^2`$. Thus $`3dt\le3/4`$, as required by the [one-state optimization](#one-state-optimization).

For a bound below $`3/4`$ at four uses, keep $`3dt\le(3/4)d^2/\operatorname{Tr}[(2B)^{-1}]`$. The state $`\sigma=2B`$ is the marginal of the normalized Gram matrix $`K(a)^\dagger K(a)`$. Since $`K(a)^T=(-1)^nK(a)`$, its input Gram matrix is the conjugate of its output Gram matrix. Thus $`\sigma`$ is the three-site Werner–Holevo output of a state of rank at most three. At $`d=27`$ the squared Frobenius deviation $`v=\|\sigma-I/d\|_F^2`$ is at least $`v_0=2^{-6}(1/3-1/27)=1/216`$. For the eigenvalues $`\lambda_i`$ of $`\sigma`$,

```math
\frac{\operatorname{Tr}\sigma^{-1}}{d^2}
=1+\sum_i\frac{(\lambda_i-1/d)^2}{\lambda_i}
\ge1+\frac{v}{1/d+\sqrt{(d-1)v/d}}.
```

The last step uses $`\lambda_{\max}\le1/d+\sqrt{(d-1)v/d}`$, by Cauchy–Schwarz on the remaining deviations whose sum cancels the largest deviation. The fraction increases with $`v`$. Substitution of $`d=27`$ and $`v=v_0`$ gives $`p_4\le(3/4)/(1+v_0/(1/27+\sqrt{26v_0/27}))=0.7179791\ldots`$ for unrestricted and sequential helpers.
