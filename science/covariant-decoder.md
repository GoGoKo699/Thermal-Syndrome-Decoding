# Covariant Gibbs-preserving optimum

## Arbitrary orthogonal syndrome copies

Let the logical dimension be $`d`$ and let a noise channel deliver a mixture of orthogonal isometric copies $`V_j\rho V_j^\dagger`$ with probabilities $`p_j`$. The equal-amplitude Choi score tests return to a specified copy $`V_0`$. Suppose $`|j,\ell\rangle=V_j|\ell\rangle`$ are physical energy eigenstates in a common logical basis. Write $`\delta_{j\ell}=E_{j\ell}-E_{0\ell}`$ and group logical labels by the shifts $`G_{j,\delta}=\{\ell:\delta_{j\ell}=\delta\}`$. The optimum over covariant Gibbs-preserving channels on the physical system equals

```math
\begin{aligned}
\max_{x}\quad&
\sum_j \frac{p_j}{d^2}
\sum_{\delta}
\left(\sum_{\ell\in G_{j,\delta}}\sqrt{x_{j\ell}}\right)^2,\\
\text{subject to}\quad&
0\le x_{j\ell}\le1,
\qquad \sum_j e^{-\beta\delta_{j\ell}}x_{j\ell}\le1
\quad\text{for every }\ell.
\end{aligned}
```

The squared sums expand into linear terms and geometric means, so the objective is concave on the polytope.

**Converse.** A covariant channel has a Kraus representation in which every Kraus operator has one energy shift. This follows by decomposing its Choi operator into eigenspaces of the generator $`H\otimes I-I\otimes H^\top`$, with which the Choi operator commutes, then diagonalizing each block. For an arbitrary channel in this class, define

```math
x_{j\ell}=\sum_\alpha
|\langle0,\ell|K_\alpha|j,\ell\rangle|^2.
```

These are transition probabilities and lie in $`[0,1]`$. The output Gibbs weight on $`|0,\ell\rangle`$ bounds the contribution from the input states $`|j,\ell\rangle`$, yielding the displayed Gibbs constraint. In the Choi overlap for one noise branch, diagonal amplitudes with distinct shifts cannot occupy the same Kraus mode. For one group $`G_{j,\delta}`$, take the vector of correcting Kraus amplitudes for each label over the Kraus index. Its norm is $`\sqrt{x_{j\ell}}`$. The triangle inequality bounds the squared norm of the sum of these vectors by the grouped squared sum in the objective.

**Achievability.** For a feasible $`x`$, take the trace-nonincreasing map $`\mathcal K`$ with Kraus operators

```math
K_{j,\delta}=
\sum_{\ell\in G_{j,\delta}}
\sqrt{x_{j\ell}}\,|0,\ell\rangle\langle j,\ell|.
```

The Kraus effects sum to a diagonal operator at most the identity. Each Kraus operator is in one frequency mode, so the map is covariant. The Gibbs constraints say $`\mathcal K(\Gamma)\le\Gamma`$. Define $`D=I-\mathcal K^\dagger(I)`$ and $`S=\Gamma-\mathcal K(\Gamma)`$. Both commute with $`H`$ and are positive, with $`\operatorname{Tr}S=\operatorname{Tr}(D\Gamma)`$. If this trace is positive, add the channel component $`X\mapsto \operatorname{Tr}(DX)S/\operatorname{Tr}S`$. Otherwise $`D=0`$ by full rank of $`\Gamma`$, and no component is needed. This gives a trace-preserving, Gibbs-preserving covariant channel. The displayed Kraus operators contribute the variational objective to the Choi score. The added component contributes a nonnegative amount, so at a maximizing $`x`$ the converse gives equality.

## Binary syndrome with opposite shifts

Use the notation of the [model](model.md) and write $`u=x_{1a}`$ and $`v=x_{1b}`$. The Gibbs constraints give $`x_{0a}\le1-ru`$ and $`x_{0b}\le1-qv`$. The code branch has one common shift. The syndrome branch has two different shifts, so its only Choi contributions are the two populations. At fixed $`u,v`$ it is optimal to saturate the code constraints, giving

```math
\frac14
\left\{
p\big(\sqrt{1-ru}+\sqrt{1-qv}\big)^2+(1-p)(u+v)
\right\},
\qquad 0\le u\le1,\quad 0\le v\le 1/q.
```

In the region $`p\ge1/(1+q)`$, the coefficient of the linear $`v`$ term is nonpositive, and the cross term decreases with $`v`$. Thus $`v=0`$ is optimal. Put $`A=1-p-pr`$. The covariant Gibbs-preserving optimum is then

```math
F_{\mathrm{cov}}^*=
\max_{0\le u\le1}
\frac{2p+A u+2p\sqrt{1-ru}}4.
```

Differentiation gives a maximizing $`u=0`$ if $`A\le pr`$ and otherwise

```math
u_{\mathrm{cov}}=
\min\left\{1,\frac{1-(pr/A)^2}{r}\right\}.
```

For the flagship, $`A=1/3`$, $`pr=1/6`$, and the maximum is at $`u=1`$. The attaining channel keeps the code amplitudes with factors $`\sqrt{2/3}`$ on $`a`$ and $`1`$ on $`b`$ in one Kraus operator, sends $`|1,a\rangle`$ to $`|0,a\rangle`$ in another, and completes Gibbs preservation by the residual map above. Its score is $`1/3+\sqrt{2/3}/4`$.

Ding, Ding and Hu use the same frequency-resolved complete-positivity structure in the fixed-state transition problem of their Sec. IV.A, Eqs. (10)–(11). The quantity optimized here is the Choi score of a recovery channel on an unknown logical input. [Ding, Ding and Hu, Phys. Rev. A 103, 052214 (2021)](https://doi.org/10.1103/PhysRevA.103.052214)
