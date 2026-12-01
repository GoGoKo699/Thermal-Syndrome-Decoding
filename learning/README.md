# Learn thermal syndrome decoding

A noisy qubit still carries its correlation with an external reference. In this project, a decoder has to recover that correlation while obeying a thermodynamic constraint. Four system levels make it possible to read off what recovery does to populations and to coherence and to see why those two jobs compete.

Start with the [two-level bath calculation](WORKED_EXAMPLE.md), then follow the [30 milestones](MILESTONES.md). The [Watrous bridge](WATROUS_BRIDGE.md) identifies the small set of textbook sections needed to read the proofs.

The 12 preliminary milestones build the reference-preserving decoder, its score and the two classes of allowed operations. The 18 science milestones follow the proof from the Gibbs constraints to the thermal-bath restriction, then return to what the result means for finite bath dimensions and physically generated noise.

For the formal model and complete proofs, start with the [system, noise and score](../science/model.md). The [covariant decoder](../science/covariant-decoder.md) and [thermal decoder](../science/thermal-decoder.md) establish the optima. The [same-temperature noise example](../science/thermal-noise.md) checks the separation in a second model where the noise itself is a thermal operation.
