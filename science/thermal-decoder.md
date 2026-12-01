# Optimal thermal recovery

Use the [binary syndrome model](model.md), with $`r=e^{-\beta h_+}`$, $`q=e^{\beta h_-}`$, and $`p\ge1/(1+q)`$. Let $`x_{j\ell}`$ be the probability that the recovery sends $`|j,\ell\rangle`$ to $`|0,\ell\rangle`$, and write $`u=x_{1a}`$, $`v=x_{1b}`$. Define the retained code coherence

```math
c=\langle0,a|\mathcal R(|0,a\rangle\langle0,b|)|0,b\rangle.
```

Covariance eliminates the contribution of the syndrome coherence because its Bohr frequency differs from the target code frequency. The Choi fidelity is

```math
F_e=\frac{p(x_{0a}+x_{0b}+2\operatorname{Re}c)+(1-p)(u+v)}4.
```

## Converse for an arbitrary finite Gibbs bath

Let $`\mathcal B_E`$ be the bath space of energy $`E`$, with dimension $`D_E`$ and partition function $`Z=\sum_E D_E e^{-\beta E}`$. A missing shell has dimension zero. Let $`A_E`$ and $`B_E`$ be the bath blocks of the joint unitary for the system transitions $`0,a\to0,a`$ and $`0,b\to0,b`$, respectively. Both are endomorphisms of $`\mathcal B_E`$. Let $`C_E:\mathcal B_{E-h_+}\to\mathcal B_E`$ be the block for the transition $`1,a\to0,a`$. These blocks have the stated energy labels because the unitary commutes with the total Hamiltonian. In the output row $`|0,a\rangle\otimes\mathcal B_E`$, unitarity gives

```math
A_E A_E^\dagger+C_E C_E^\dagger\le I_{\mathcal B_E}.
```

The bath trace gives $`c=Z^{-1}\sum_E e^{-\beta E}\operatorname{Tr}(A_E B_E^\dagger)`$. Since $`\|B_E\|_\infty\le1`$, trace-norm duality and operator monotonicity of the square root give

```math
|c|\le\frac1Z\sum_E e^{-\beta E}\operatorname{Tr}\sqrt{I_{\mathcal B_E}-C_E C_E^\dagger}.
```

The nonzero spectra of $`C_E C_E^\dagger`$ and $`C_E^\dagger C_E`$ agree. Accounting for their zero eigenvalues gives the exact identity

```math
\operatorname{Tr}\sqrt{I_{\mathcal B_E}-C_E C_E^\dagger}
=D_E-D_{E-h_+}
 +\operatorname{Tr}\sqrt{I_{\mathcal B_{E-h_+}}-C_E^\dagger C_E}.
```

The sums can include all bath energies and their translates by $`h_+`$. Reindexing the source energies in the weighted sum therefore gives $`1-r`$ from the dimension difference. The transfer probability and the coherence obey

```math
u=\frac1Z\sum_E e^{-\beta(E-h_+)}\operatorname{Tr}(C_E^\dagger C_E),
\qquad
|c|\le 1-r+r\sqrt{1-u}.
```

The second inequality is Jensen's inequality for $`x\mapsto\sqrt{1-x}`$ over the source-shell eigenvalues of $`C_E^\dagger C_E`$, counted with the Gibbs weight of each input basis state.

There is a stronger bound when the bath dimension is specified. At least $`\max(0,D_E-D_{E+h_+})`$ input modes in shell $`E`$ have zero transfer eigenvalue. Reserve exactly that many zero modes and let their total Gibbs weight be

```math
w=\frac1Z\sum_E e^{-\beta E}\max(0,D_E-D_{E+h_+}).
```

All transfer probability lies in the remaining mass $`1-w`$. Jensen's inequality on that mass gives

```math
u\le 1-w,
\qquad
|c|\le1-r+r\left[w+(1-w)\sqrt{1-\frac{u}{1-w}}\right].
```

For $`w=1`$, there is no transfer and the bound is $`|c|\le1`$.

To bound $`w`$ by bath dimension, list each sequence of energies that differ by integer multiples of $`h_+`$. At each multiplicity layer $`k`$, join consecutive shells along this sequence whenever both have dimension at least $`k`$. This partitions all bath basis states into chains of adjacent shells. A chain ends exactly at a counted zero-mode slot. For a chain of length $`m`$, the ratio of its top Gibbs weight to its total Gibbs weight is

```math
w_m=\frac{r^{m-1}}{\sum_{n=0}^{m-1}r^n}.
```

This ratio decreases with $`m`$. Every chain has length at most the total bath dimension $`D`$. The sum defining $`w`$ is the weighted mean of the chain ratios, so $`w\ge w_D`$.

## Optimization and a matching finite-bath decoder

Thermal operations preserve the Gibbs operator, so $`x_{0a}\le1-ru`$ and $`x_{0b}\le1-qv`$. Inserting these and the coherence bound into the score makes the coefficient of $`v`$ equal to $`((1-p)-pq)/4`$, which is nonpositive. Put $`A=1-p-pr`$ and $`u=(1-w)t`$. The resulting bound is

```math
F_e\le
p+(1-w)\max_{0\le t\le1}
\frac{At+2pr(\sqrt{1-t}-1)}4.
```

Because $`t=0`$ gives zero in the maximization, using $`w\ge w_D`$ can only increase this upper bound. The physical decoder attains it at every bath dimension. Use a nondegenerate Gibbs ladder of $`D`$ levels with energies $`nh_+`$, $`n=0,\ldots,D-1`$. For each $`1\le n<D`$, rotate the two states

```math
|1,a\rangle|n-1\rangle_B
\quad\longleftrightarrow\quad
|0,a\rangle|n\rangle_B
```

with transfer probability $`t`$ and real positive survival amplitude $`\sqrt{1-t}`$. These states have equal total energy. The pairs are disjoint, and the unitary is the identity on all remaining basis states, in particular on both system states with logical label $`b`$. The top-shell Gibbs weight is $`w_D`$. Directly from the ladder,

```math
\begin{aligned}
u&=(1-w_D)t, & v&=0,\\
x_{0a}&=1-ru, & x_{0b}&=1,\\
c&=1-r(1-w_D)(1-\sqrt{1-t}).
\end{aligned}
```

Thus the exact optimum over baths of dimension at most $`D`$ is

```math
F_{\rm TO}^{(D)}=
p+(1-w_D)\max_{0\le t\le1}
\frac{At+2pr(\sqrt{1-t}-1)}4.
```

The unrestricted finite-bath supremum is

```math
F_{\rm TO}^*=\max_{0\le t\le1}
\frac{p(4-2r)+At+2pr\sqrt{1-t}}4.
```

Differentiation gives $`t=0`$ if $`A\le pr`$, and $`t=1-(pr/A)^2`$ otherwise. At the flagship parameters the maximizing angle has $`t=3/4`$, the finite-bath optimum is $`1/2+(1-w_D)/48`$, and the supremum is $`25/48`$. The exact flagship deficit and the minimum dimension for a positive tolerance $`\eta`$ are

```math
\frac{1}{24(3^D-1)},
\qquad
D_{\min}=\left\lceil\log_3\left(1+\frac1{24\eta}\right)\right\rceil.
```

The dimension result counts the entire Gibbs bath available to the decoder, including any added thermal auxiliaries. Scharlau and Müller use unmatched bath states and a truncated harmonic ladder for a two-level population-cooling task. The argument here uses the singular values on the matched part to optimize the population and coherence contributions together. [Scharlau and Müller, Quantum 2, 54 (2018)](https://doi.org/10.22331/q-2018-02-22-54)

## Comparison with the relaxation

For $`0<t\le1`$ and $`0<r<1`$, strict concavity gives

```math
\sqrt{1-rt}>1-r+r\sqrt{1-t}.
```

For $`A>pr`$, the physical supremum uses $`t>0`$. Evaluating the [covariant Gibbs-preserving objective](covariant-decoder.md) at this same value already gives a strictly greater score. When $`A\le pr`$, both optima equal the identity score $`p`$.

Ding, Ding and Hu analyze the distinction between thermal and covariant Gibbs-preserving dynamics for a given qutrit state transition. Their Sec. IV.B uses energy blocks and their singular values to bound state coherence at fixed or nearby output populations. Here the channel objective allows both population transfers to vary, and the chain bound identifies the exact finite bath size dependence for recovery. [Ding, Ding and Hu, Phys. Rev. A 103, 052214 (2021)](https://doi.org/10.1103/PhysRevA.103.052214)
