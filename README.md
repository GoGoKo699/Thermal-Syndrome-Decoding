# Thermal Syndrome Decoding

**How well can a Gibbs bath repair an encoded qubit without sacrificing its coherence with a reference?** In a four-level system, the logical qubit occupies the lowest and highest levels. An error moves it into the two middle levels. The new energy gap changes which coherence an energy-conserving decoder can recover.

At inverse temperature times level spacing $`\beta\epsilon=\log 3`$, the optimal Choi entanglement fidelities are:

| Decoder | Optimal fidelity |
| --- | ---: |
| Covariant Gibbs-preserving channel | $`1/3+\sqrt{2/3}/4 \approx 0.53746`$ |
| Energy-conserving decoder with a Gibbs bath of dimension $`D`$ | $`1/2+(1-w_D)/48`$ |
| Supremum over finite Gibbs baths | $`25/48 \approx 0.52083`$ |

```math
w_D=\frac{3^{-(D-1)}}{\sum_{n=0}^{D-1}3^{-n}}.
```

The finite-bath bound holds for arbitrary spectra and degeneracies. A nondegenerate ladder of $`D`$ equally spaced bath levels attains it. Rotate each resonant pair consisting of the first error level and one bath level, and the lowest code level and the next bath level. The optimal rotation has squared sine $`3/4`$. Trace out the bath. The top bath level has no partner, which fixes the fidelity deficit $`w_D/48`$.

The scores use a maximally entangled test of the logical input, with the reference untouched and leakage counted as failure. The supplied noise in the main benchmark is reversible with unrestricted control. A second four-level example generates the noise with a seven-level Gibbs bath at the decoder temperature and retains an exact gap of $`1/600`$.

## Read the science

| Question | Start here |
| --- | --- |
| What does the decoder receive and what does fidelity measure? | [Model and score](science/model.md) |
| What can a covariant Gibbs-preserving decoder do? | [Channel optimum](science/covariant-decoder.md) |
| Which constraint on an energy-preserving unitary fixes the finite-bath optimum? | [Thermal bound and decoder](science/thermal-decoder.md) |
| Does the separation survive if the bath also creates the error? | [Same-temperature noise](science/thermal-noise.md) |
| What is inherited from earlier work? | [Related work](references/RELATED_WORK.md) |

## Learn the project

The route uses John Watrous's *The Theory of Quantum Information* (2018). The [bridge](learning/WATROUS_BRIDGE.md) connects the book's channel and fidelity tools to energy covariance and thermal operations. Follow the [30 milestones](learning/MILESTONES.md) or compute the optimal finite-bath score in the [worked example](learning/WORKED_EXAMPLE.md). The [reading guide](llms.txt) maps specific questions to the proofs and checks.

## Reproduce the checks

```sh
python3 verification/run_all.py
```

See the [verification guide](verification/README.md) for the cases covered and the expected output. The analytical bounds establish optimality.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
