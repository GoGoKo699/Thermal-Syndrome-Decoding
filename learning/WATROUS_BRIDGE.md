# From Watrous to a thermal decoder

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The author hosts the [2018 manuscript and individual chapters](https://cs.uwaterloo.ca/~watrous/TQI/). Section numbers refer to that edition.

| Sections | Read for | Where the idea enters the project |
| --- | --- | --- |
| §§1.1.2–1.1.3, [Chapter 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Tensor products, partial trace, singular-value decomposition and trace norm | Trace out the bath. Compare rectangular transition blocks within a total-energy shell. |
| §§2.1.2–2.1.3, [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Quantum states, reductions, purifications and maximally entangled states | Use the logical qubit's untouched reference to test recovery of matrix elements. |
| §§2.2.1–2.2.2, [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Complete positivity, trace preservation, and the Choi, Kraus and Stinespring representations | Interchange the descriptions used in the Gibbs-preserving converse, the explicit decoder and the bath implementation. |
| §§2.3.1 and 3.2.1–3.2.2, [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) and [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Binary measurements and fidelity with a pure state | Read entanglement fidelity as the acceptance probability of a projector on the ideal encoded reference–system state. |

## Follow one logical matrix unit

Let $`L`$ be the logical qubit, $`R`$ its reference, and $`S`$ the four-level physical system. Watrous writes the Choi operator as $`J(\Phi)=\sum_{a,b}\Phi(|a\rangle\langle b|)\otimes |a\rangle\langle b|`$ with the output register first. Dividing by the logical dimension two gives the state obtained by applying $`\Phi`$ to one half of a normalized maximally entangled pair. The order of the reference and output registers can be interchanged consistently.

For the decoding task, $`\Phi`$ comprises noise followed by the decoder. The target projector is on the ideal encoded pair. Watrous's fidelity convention takes the square root when one argument is pure. Its square is the overlap used here, so the project score is a probability. This is what makes the two diagonal matrix units and the two off-diagonal matrix units contribute to a single scalar.

Write $`c=\langle 0|\mathcal R(|0\rangle\langle3|)|3\rangle`$ for the retained code coherence. Positivity of the Choi operator bounds $`|c|^2`$ by $`P(0|0)P(3|3)`$ through a two-by-two principal submatrix. The same inequality follows from Cauchy–Schwarz applied to diagonal Kraus entries. [System and score](../science/model.md) · [Covariant decoder](../science/covariant-decoder.md)

## Add the thermodynamic restriction

With physical Hamiltonian $`H_S`$, the Gibbs state is proportional to $`e^{-\beta H_S}`$. Its preservation gives linear constraints on the transition probabilities. Time-translation covariance carries each Bohr-frequency subspace into itself. In this system, the noisy error copy has gap $`\epsilon`$ while the target copy has gap $`3\epsilon`$. Its off-diagonal logical matrix unit therefore cannot contribute to the target coherence. These two constraints give the first decoder optimization. [System and score](../science/model.md) · [Covariant decoder](../science/covariant-decoder.md)

The thermal decoder implements the channel by adjoining a finite bath in its Gibbs state, applying a unitary that commutes with the total Hamiltonian, and discarding the bath. This extra constraint restricts the joint unitary's matrix elements within every total-energy shell. In particular, the operator that accepts an error branch and the operator that preserves the code branch share a row of the same unitary. Their singular values turn that row constraint into a sharper bound on $`c`$. Bath states at the top of energy chains have no higher partner for absorbing the syndrome energy, which limits the fidelity at fixed bath dimension. [Thermal decoder](../science/thermal-decoder.md)

The textbook sections supply the channel, fidelity and matrix tools. The project proofs supply the Bohr-frequency selection rule, Gibbs constraints and exact optimization over bath spectra. Follow those steps in the [milestone map](MILESTONES.md) or test the translation on the [two-level bath example](WORKED_EXAMPLE.md).
