# Model and fidelity

Let $`L=\operatorname{span}\{|a\rangle,|b\rangle\}`$ be an unknown logical qubit. The physical system has orthogonal code and syndrome copies, with isometries $`V_j|\ell\rangle=|j,\ell\rangle`$, $`j\in\{0,1\}`$. The target code is the copy $`j=0`$. The physical Hamiltonian is diagonal in this basis, with energies $`E_{j\ell}`$. Fix an inverse temperature $`\beta>0`$ and use the same Hamiltonian and temperature before and after recovery.

The main model applies the known noise channel from the logical input to the physical system

```math
\mathcal N(\rho)=p V_0\rho V_0^\dagger+(1-p)V_1\rho V_1^\dagger.
```

The two alternatives have orthogonal outputs and probabilities independent of the input. An unrestricted decoder can distinguish the two sectors and restore the input isometrically. No syndrome record or separate environment is supplied to the restricted decoder. It receives only the physical system and may exploit the syndrome structure. Write

```math
E_{1a}-E_{0a}=h_+>0,
\qquad E_{1b}-E_{0b}=-h_-<0,
\qquad r=e^{-\beta h_+},
\qquad q=e^{\beta h_-}.
```

The two logical basis states in the shifted copy require different changes in energy to return to the target. In particular the energy difference within the syndrome copy differs from that within the code. The flagship channel is supplied noise. Its coherent syndrome branch changes the logical Bohr gap, and the thermal restriction applies to the recovery. The [same-temperature variant](thermal-noise.md) makes the noise thermal as well.

## Allowed decoders

A recovery $`\mathcal R`$ is a channel on the physical system. A **covariant Gibbs-preserving** decoder preserves $`\Gamma=e^{-\beta H}`$ and commutes with the free evolution,

```math
\mathcal R(\Gamma)=\Gamma,
\qquad
\mathcal R(e^{-itH}Xe^{itH})=e^{-itH}\mathcal R(X)e^{itH}.
```

Here time is measured with $`\hbar=1`$. The Gibbs operator may be left unnormalized because the input and output systems coincide.

A **thermal operation** has the form

```math
\mathcal R(X)=\operatorname{Tr}_B\!
\left[U(X\otimes\gamma_B)U^\dagger\right],
\qquad
\gamma_B=\frac{e^{-\beta H_B}}{\operatorname{Tr}e^{-\beta H_B}},
\qquad
[U,H\otimes I+I\otimes H_B]=0.
```

The model supplies an arbitrary finite-dimensional Gibbs bath. It allows no work battery, clock, pure auxiliary state or external access to the reference. A recovery obtained by a sequence of interactions with fresh Gibbs baths fits this form by collecting all bath systems into $`B`$. Every such operation is covariant and preserves $`\Gamma`$. The thermal optimum below is a supremum over finite baths, so an explicit convergent sequence suffices to attain its value.

## Recovery score

Let $`|\Phi_L\rangle=(|a\rangle_R|a\rangle_L+|b\rangle_R|b\rangle_L)/\sqrt 2`$ with untouched reference $`R`$, and set $`|\Phi_j\rangle=(I_R\otimes V_j)|\Phi_L\rangle`$. We maximize the entanglement fidelity at the maximally mixed logical input,

```math
F_e(\mathcal R)=
\langle\Phi_0|
(\mathrm{id}_R\otimes\mathcal R\mathcal N)
(|\Phi_L\rangle\langle\Phi_L|)
|\Phi_0\rangle.
```

The overlap counts any output outside the target code as lost. There is no conditional normalization. If $`\{K_\alpha\}`$ are recovery Kraus operators, then

```math
F_e(\mathcal R)=
\frac14\sum_{j=0}^1 p_j\sum_\alpha
\left|\sum_{\ell\in\{a,b\}}
\langle0,\ell|K_\alpha|j,\ell\rangle\right|^2,
\qquad (p_0,p_1)=(p,1-p).
```

This score measures coherence transfer as well as the two population transfers. It differs from the infimum of entanglement fidelity over logical inputs. In the parameter region $`p\ge 1/(1+q)`$ used for the sharp comparison, both decoder classes have worst-case optimum $`p`$. To see the upper bound, use the input $`|b\rangle`$ and define $`x_j=\langle 0,b|\mathcal R(|j,b\rangle\langle j,b|)|0,b\rangle`$. Gibbs preservation gives $`x_0+qx_1\le1`$, so $`p x_0+(1-p)x_1\le p`$. Identity recovery scores $`p`$ on every logical input, including inputs entangled with a reference, since the unchanged syndrome sector is orthogonal to the target.

## Flagship parameters

Take $`p=1/2`$, $`(E_{0a},E_{0b})=(0,3\epsilon)`$, $`(E_{1a},E_{1b})=(\epsilon,2\epsilon)`$, and $`\beta\epsilon=\log 3`$. Then $`r=1/3`$ and $`q=3`$.

| Decoding rule | Optimal Choi entanglement fidelity |
| --- | --- |
| Identity | $`1/2`$ |
| Energy-conserving thermal recovery | $`25/48`$ |
| Covariant Gibbs-preserving recovery | $`1/3+\sqrt{2/3}/4`$ |

See the [covariant optimization](covariant-decoder.md) and the [thermal implementation and converse](thermal-decoder.md).
