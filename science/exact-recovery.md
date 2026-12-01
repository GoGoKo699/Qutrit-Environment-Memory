# Optimal exact recovery from two environments

[Model](model.md) · [Sequential memory](sequential-memory.md) · [Longer blocks](longer-blocks.md)

Two independent channel uses have optimal full-space exact success $`3/4`$. A joint Bell measurement reaches this probability with nine classical messages. The upper bound allows arbitrary environment POVMs and receiver instruments.

## Exact filtering for one effect

The Choi operator of the identity channel has rank one. If a positive sum of accepted Choi operators lies on that line, then each accepted Kraus product lies on it. For a conditional Kraus matrix $`K`$ and receiver success Kraus operators $`R_ell`$, this means $`R_\ell K=c_\ell I`$ for every $`\ell`$. A singular $`K`$ has no nonzero term. For invertible $`K`$, the contraction condition on the success instrument implies

```math
\sum_\ell |c_\ell|^2 I\ \le\ K^\dagger K.
```

The maximum is $`\sigma_{\min}(K)^2`$. A single success Kraus operator $`R=\sigma_{\min}(K)K^{-1}`$ attains it, and $`\sqrt{I-R^\dagger R}`$ completes the local instrument. This branchwise inverse-filter framework is established in [Wang, Zhao and Yu](../references/RELATED_WORK.md#exact-correction-using-the-environment).

## Singular values in the two-use skew space

Regard $`a`$ as a $`3\times3`$ coefficient matrix $`A`$. Write $`L(x)=\sum_i x_iL_i`$. Under a unitary congruence $`L(x)\mapsto U L(x) U^T`$, the coefficient transforms by $`x\mapsto (\det U)\overline U x`$. This follows from the alternating tensor in three dimensions. The map onto coefficient unitaries is surjective. For a desired $`W`$, take $`U=t\overline W`$ with $`|t|=1`$ and $`t^2=\det W`$. Therefore independent congruences on the two data factors implement the two coefficient rotations in a singular-value decomposition of $`A`$. Left and right multiplication on the data are unitary and preserve every singular value of $`K(A)`$.

Reduce to nonnegative diagonal coefficients $`a,b,c`$. Each off-diagonal pair $`\{|ij\rangle,|ji\rangle\}`$ is invariant, and the associated two singular values both equal half the coefficient for the omitted index. The remaining space $`\operatorname{span}\{|00\rangle,|11\rangle,|22\rangle\}`$ carries the symmetric block

```math
\frac12\begin{pmatrix}
0&c&b\\
c&0&a\\
b&a&0
\end{pmatrix}.
```

Consequently every rank-one effect obeys

```math
\sigma_{\min}(K(A))^2\le\frac14\min\{a^2,b^2,c^2\}\le\frac{\|A\|_F^2}{12}.
```

Summing over a refinement, completeness gives $`\sum_z\|A_z\|_F^2=9`$. The probability of exact full-space recovery is at most $`3/4`$.

## Nine Bell outcomes attain the bound

Let $`P`$ be the projector onto the normalized maximally entangled state on two data qutrits, and let $`S`$ swap them. The standard environment Bell ket has coefficient matrix $`I/\sqrt{3}`$. The identity $`\sum_i L_i\otimes L_i=3P-S`$ gives

```math
K_0=\frac{3P-S}{2\sqrt{3}},\qquad
R_0=(I-P/2)(2P-S),\qquad R_0K_0=\frac{I}{\sqrt{12}}.
```

The other eight Bell kets have normalized unitary coefficient matrices. The same congruence rule gives their known pre- and post-corrections and the same $`1/12`$ contribution. All nine outcomes have the displayed exact recovery probability after counting the receiver failures.

The helper can implement the Bell measurement with an inverse qutrit SUM, an inverse qutrit Fourier transform and computational readout. It stores the first environment qutrit until the second arrives. The receiver implements the unitary $`2P-S=-S(I-2P)`$ using a swap and a phase flip on the Bell-decoded $`|00\rangle`$ component. For the remaining contraction $`I-P/2`$, it Bell-decodes, couples that same component to a fresh herald ancilla with amplitude $`1/2`$ for the success value, and uncomputes the basis change. Other components leave the ancilla in the success value. It measures the ancilla and accepts on success. These are fixed, constant-size two-qutrit operations. No entanglement is supplied between the helper and the receiver.

## How many helper messages are needed?

Suppose one observed message has an environment effect of rank greater than one. Its conditional operation has independent Kraus matrices $`K_1,K_2`$ by injectivity. A receiver success operator with $`R K_1=cI`$ for nonzero $`c`$ is invertible. Then $`R K_2`$ cannot be a multiple of $`I`$. The same contradiction holds whichever Kraus term is chosen to contribute. Only rank-one effects can therefore carry any positive contribution to exact full-space success.

Each such effect has trace at most one, and contributes at most $`1/12`$. If $`m\lt9`$, at least one effect has rank greater than one because the effects sum to $`I_9`$. Keep $`m-1`$ Bell outcomes and group the rest into that message. For $`m\ge9`$ use the nine-outcome measurement. The optimum for an alphabet of at most $`m`$ messages is

```math
p_2(m)=\begin{cases}
(m-1)/12,&1\le m\lt9,\\
3/4,&m\ge9.
\end{cases}
```
