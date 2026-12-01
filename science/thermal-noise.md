# Noise and recovery at the same temperature

The [exactly correctable flagship](model.md) takes the noisy channel as supplied. A perfectly correctable syndrome with a changed logical Bohr gap requires a noncovariant noise map. An example with both stages thermal is obtained by dephasing that syndrome branch. For a covariant decoder its coherence could never contribute to the score anyway, so the same optimization formulas apply.

## Seven-level realization of the noise

Keep physical energies $`(E_{0a},E_{0b})=(0,3\epsilon)`$ and $`(E_{1a},E_{1b})=(\epsilon,2\epsilon)`$. Use $`\beta\epsilon=\log(3/2)`$ and a nondegenerate Gibbs ladder with levels $`n\epsilon`$ for $`0\le n\le6`$. For each $`n=1,\ldots,5`$, rotate each pair

```math
\begin{aligned}
 |0,a\rangle|n\rangle_B &\longleftrightarrow |1,a\rangle|n-1\rangle_B,\\
 |0,b\rangle|n\rangle_B &\longleftrightarrow |1,b\rangle|n+1\rangle_B .
\end{aligned}
```

Use the same rotation angle for every pair, with transfer probability $`2059/2110`$ and equal positive survival amplitudes. Each pair has equal total energy and the pairs are mutually disjoint, so the product of these rotations is energy conserving. It acts as the identity on all other basis states. The interior Gibbs mass is

```math
\frac{\sum_{n=1}^{5}(2/3)^n}{\sum_{n=0}^{6}(2/3)^n}
=\frac{1266}{2059}.
```

The net probability of transfer from the code is therefore $`3/5`$. For every initial ladder state, the untransferred amplitudes share a bath state. The two transferred amplitudes have different final bath energies, so tracing the bath removes their mutual coherence and their coherence with the untransferred component. Hence the noise restricted to the code has the exact form

```math
\mathcal N_{\rm th}(\rho)=\frac25 V_0\rho V_0^\dagger+
\frac35 V_1\mathcal D(\rho)V_1^\dagger,
```

where $`\mathcal D`$ dephases in the logical $`a,b`$ basis. All decoder statements refer to a fresh Gibbs bath of the same temperature. The bath used to generate noise is inaccessible to the decoder.

## Separation with thermal noise

Now $`p=2/5`$, $`r=2/3`$ and $`q=3/2`$. The condition $`p\ge1/(1+q)`$ holds with equality. The syndrome branch contributes just its populations, exactly as in the supplied-noise calculation. Substituting into the optimized expressions gives

| Recovery class | Optimal Choi score |
| --- | --- |
| [Covariant Gibbs-preserving](covariant-decoder.md) | $`81/200`$, attained at $`u=27/50`$ |
| [Finite-bath thermal supremum](thermal-decoder.md) | $`121/300`$, approached with $`t=9/25`$ |

The gap is $`1/600`$. For a decoder bath of dimension at most $`D`$, the exact thermal score is $`p+(1-w_D)/300`$ with $`w_D`$ evaluated at $`r=2/3`$.

## Why perfectly correctable covariant noise has a different structure

For an exactly correctable channel on a logical subspace, the Knill–Laflamme syndrome representation can be written as $`\mathcal N(X)=V(X\otimes\tau)V^\dagger`$, where $`V`$ is an isometry and $`\tau`$ is positive definite on its syndrome support. Suppose the channel is also covariant from a logical Hamiltonian $`H_L`$ to the physical Hamiltonian $`H`$. Covariance of $`\mathcal N(I)`$ makes its support reducing for $`H`$. On that support let

```math
B=V^\dagger HV-H_L\otimes I.
```

Differentiating covariance then gives $`[B,X\otimes\tau]=0`$ for every logical $`X`$. Taking $`X=I`$ first shows that $`B`$ commutes with $`I\otimes\tau`$. Its inverse on the support therefore gives $`[B,X\otimes I]=0`$ for every $`X`$. The commutant of the logical matrix algebra consists of operators on the syndrome factor, so $`V^\dagger H V=H_L\otimes I+I\otimes H_S`$ for a syndrome Hamiltonian $`H_S`$. The spectrum of each energy-resolved syndrome copy has a common logical shift. This rules out the changed-gap mechanism in exactly correctable covariant noise and explains the role of syndrome dephasing in the thermal example. [Knill and Laflamme, Phys. Rev. A 55, 900 (1997)](https://doi.org/10.1103/PhysRevA.55.900)
