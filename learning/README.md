# Learning path for quantum detection of an unknown spectral line

C. Weedbrook et al., [Gaussian Quantum Information](https://arxiv.org/pdf/1110.3234), version 1, Sections II.B and II.D on thermal states, displacements and Gaussian measurements.

Eleven steps relate the optical experiment to a binary decision. The next nineteen compare the quantum and Gaussian experiments through their common geometry.

Each step builds on the preceding one unless it names a different starting point. The linked page gives the scientific argument behind each goal.

## Background

**M01 · What is one time bin?** Identify its oscillator and vacuum noise. [Source](../references/README.md#educational-source)

**M02 · What does b measure?** Distinguish a thermal occupation from its number variance. [Source](../references/README.md#educational-source)

**M03 · How is signal energy defined?** Relate a displacement to mean photon count. [Source](../references/README.md#educational-source)

**M04 · What fixes a template?** Normalize a sampled waveform as one optical mode. [Source](../references/README.md#educational-source)

**M05 · Which quantity is unknown?** Separate frequency from the known optical quadrature. [Source](../references/README.md#educational-source)

**M06 · What is a passive transformation?** Rotate the mode basis without changing total energy. [Source](../references/README.md#educational-source)

**M07 · Why is the background unchanged?** Use equal temperatures on every mode. [Source](../references/README.md#educational-source)

**M08 · What does homodyne measure?** Connect one real quadrature to a Gaussian sample. [Source](../references/README.md#educational-source)

**M09 · Which receiver is unrestricted?** Distinguish joint effects from Gaussian operations. [Source](../references/README.md#educational-source)

**M10 · How is advantage scored?** Subtract the false alarm from signal acceptance. [Source](../references/README.md#educational-source)

**M11 · What is the search goal?** Separate presence detection from estimating the frequency. [Source](../references/README.md#educational-source)

## The argument

**M12 · Why sample an interior band?** Bound the normalization uniformly. [Derivation](../science/model.md)

**M13 · How fine should the mesh be?** Convert a frequency error to overlap loss. [Derivation](../science/model.md)

**M14 · What makes the converse easier?** Select linearly many orthogonal templates. [Derivation](../science/model.md)

**M15 · Which windows are compared?** Translate energy shifts into a scale proportional to the square root of log n. [Derivation](../science/model.md)

**M16 · Why can mode tests conflict?** Examine two different number projections in the same shell. [Derivation](../science/joint.md)

**M17 · How does the span resolve this?** Compare its dimension with the sum of ranks. [Derivation](../science/joint.md)

**M18 · Why does a rank bound control the false alarm?** Recognize the scalar null in each shell. [Derivation](../science/joint.md)

**M19 · What sets the signal spread?** Add thermal displacement fluctuations to conditional counting noise. [Derivation](../science/joint.md)

**M20 · Why use a second cutoff?** Place the orthogonal-grid truncation below the noise extreme. [Derivation](../science/joint.md)

**M21 · How do off-diagonal terms matter?** Identify the coherences retained by a phase-aware measurement. [Derivation](../science/joint.md)

**M22 · What cancels across positions?** Center one inserted operator before taking its weighted square. [Derivation](../science/joint.md)

**M23 · What survives averaging?** Extract the high-count probability from the resulting mixture. [Derivation](../science/joint.md)

**M24 · What can homodyne do directly?** Project the measured vector onto every mesh template. [Derivation](../science/gaussian.md)

**M25 · Why allow a full phase-space sample?** Simulate adaptive Gaussian records by conditioning. [Derivation](../science/gaussian.md)

**M26 · Which coordinates carry information?** Remove the unchanged quadratures in the grid experiment. [Derivation](../science/gaussian.md)

**M27 · What does truncation buy?** Separate a nearly constant likelihood from rare large samples. [Derivation](../science/gaussian.md)

**M28 · How does the Gaussian limit follow?** Compare the missing mean with the homodyne tail. [Derivation](../science/gaussian.md)

**M29 · Why do the centers differ?** Apply strict convexity to the thermal logarithm. [Derivation](../science/model.md)

**M30 · What is the operational consequence?** Identify what Gaussian resources lose and what joint control assumes. [Derivation](../science/model.md)

## From the source to the result

The review often uses quadratures with vacuum variance one. Dividing those coordinates by the square root of two gives the variance one half used here. Under a real displacement only the measured quadrature changes its mean. The joint receiver instead looks at the number of photons in a candidate optical mode. A single template needs one number test. The new difficulty is testing an entire family of incompatible candidates with the same photons.

[Overview](../README.md) · [Scientific account](../science/README.md) · [Finite calculation](../verification/README.md)
