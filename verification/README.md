# Verify the decoder constructions

Run from the repository root with Python 3.10 or newer. The verifier uses only the standard library.

```sh
python3 verification/run_all.py
```

The program assembles the sparse Kraus operators for the covariant Gibbs-preserving decoder and checks trace preservation, the Gibbs fixed point and the Bohr modes on every matrix unit. It also assembles the ladder decoders as joint unitaries, checks their column Gram matrices and total-energy selection rule, and traces out each Gibbs bath. It computes entanglement fidelity by applying the resulting channels to the four logical matrix units, so the off-diagonal terms are included directly.

The flagship calculation checks the covariant Gibbs-preserving value, the thermal supremum and the first eight finite-ladder fidelities. A separate exact rational enumeration tests the unmatched bath-state bound on 11,439 shell spectra with gaps and degeneracies. The seven-level calculation checks all four matrix units for the noise realization and applies both decoders at the same temperature. Parameter checks compare the predicted optimizer and finite bath construction with a grid of competing transfer strengths.

The scripts verify the finite constructions and sampled consequences. The [scientific account](../science/README.md) proves the converse and the ambient bath-dimension bound for arbitrary bath spectra.
