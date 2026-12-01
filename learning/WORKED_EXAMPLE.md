# A two-level bath decodes one syndrome transition

The physical system has levels $`0,\epsilon,2\epsilon,3\epsilon`$, labeled $`0,1,2,3`$. The logical qubit $`(a,b)`$ is encoded as $`(0,3)`$ with probability $`1/2`$ and as $`(1,2)`$ with probability $`1/2`$. The untouched reference keeps the correlation with the logical amplitudes. The goal is to regain overlap with the ideally encoded reference–system pair.

## One energy-preserving rotation

Set $`\beta\epsilon=\log 3`$. A nondegenerate bath with energies $`0`$ and $`\epsilon`$ has Gibbs weights $`3/4`$ and $`1/4`$. Write $`|i,n\rangle`$ for system level $`i`$ with bath level $`n`$. Apply the following rotation to the two states of total energy $`\epsilon`$, leaving every other system–bath basis state unchanged.

```math
\begin{aligned}
|1,0\rangle &\longmapsto \tfrac12|1,0\rangle+\tfrac{\sqrt3}{2}|0,1\rangle,\\
|0,1\rangle &\longmapsto -\tfrac{\sqrt3}{2}|1,0\rangle+\tfrac12|0,1\rangle .
\end{aligned}
```

When the bath starts in its ground state, this permits repair $`1\to0`$ with probability $`3/4`$. The top bath state has no higher partner and cannot absorb the energy of that repair. The same rotation sometimes sends $`0\to1`$, because that is the inverse population transition within this total-energy shell.

| Quantity | Calculation | Value |
| --- | --- | --- |
| $`u=P(0\mid 1)`$ | Ground-bath weight times repair probability | $`(3/4)(3/4)=9/16`$ |
| $`x=P(0\mid 0)`$ | Ground-bath weight plus top-bath weight times survival probability | $`3/4+(1/4)(1/4)=13/16`$ |
| $`y=P(3\mid 3)`$ | Level $`3`$ is unchanged | $`1`$ |
| $`v=P(3\mid 2)`$ | Level $`2`$ is unchanged | $`0`$ |
| $`c=\langle0\rvert \mathcal R(\lvert0\rangle\langle3\rvert)\lvert3\rangle`$ | Average of the level-$`0`$ survival **amplitude**, since level $`3`$ survives with amplitude one | $`3/4+(1/4)(1/2)=7/8`$ |

The error-copy coherence $`|1\rangle\langle2|`$ oscillates at a different Bohr frequency from the target coherence $`|0\rangle\langle3|`$. It contributes zero to the score for this time-translation covariant decoder. Substituting the five entries gives

```math
F_{\mathrm e}
=\frac{x+y+2\operatorname{Re}c+u+v}{8}
=\frac{33}{64}.
```

The identity decoder reaches $`1/2`$. The extra $`1/64`$ comes from repairing part of the error population even though the inverse transition and the loss of code coherence both reduce the score.

## From two bath levels to the exact dimension law

For a bath of dimension $`D`$, use the ladder $`0,\epsilon,\ldots,(D-1)\epsilon`$. Rotate each adjacent pair $`|1,n-1\rangle,|0,n\rangle`$ with the same angle. The only bath level left without a higher repair partner is the top level. Its Gibbs weight is

```math
w_D=\frac{3^{-(D-1)}}{\sum_{n=0}^{D-1}3^{-n}},
\qquad
F_D=\frac12+\frac{1-w_D}{48}.
```

The [thermal converse](../science/thermal-decoder.md) shows that this is the optimum over all baths of dimension $`D`$, allowing energy degeneracies and arbitrary bath spectra. At $`D=2`$ the deficit from the thermal supremum $`25/48`$ is $`1/192`$. For larger $`D`$ the deficit is exactly $`w_D/48`$ and decays geometrically. The [covariant Gibbs-preserving optimum](../science/covariant-decoder.md) is $`1/3+\sqrt{2/3}/4`$, which still exceeds the thermal supremum.

[Return to the learning route](README.md) · [Read the exact model](../science/model.md)
