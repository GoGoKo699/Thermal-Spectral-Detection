# Quantum detection of an unknown spectral line

**How much signal energy reveals one weak standing wave in thermal noise when its frequency can fall anywhere in a continuous band?** The answer changes if the receiver must use Gaussian operations.

For n sampled modes, write b for the fixed positive thermal occupation of each mode. The table gives the transition energy in received signal photons. The optimal detection advantage rises from zero to one in a window proportional to the square root of the natural logarithm of n.

| Receiver | Center of the transition |
|---|---|
| Arbitrary joint measurement | $`\ln n/\ln(1+1/b)`$ |
| Adaptive Gaussian operations and measurements | $`(b+1/2)\ln n`$ |

At b equal to 0.1 the respective coefficients are about 0.417 and 0.600. The quantum test combines incompatible mode thresholds without dividing the pulse. It assumes unrestricted joint control. The Gaussian test uses ordinary homodyne data. The input quadrature and frequency band are known.

## Where to start

1. [The continuous search and the two detection curves](science/model.md)
2. [Combining incompatible photon tests](science/joint.md)
3. [Why homodyne attains the Gaussian limit](science/gaussian.md)

[Scientific account](science/README.md) · [30 milestones and source bridge](learning/README.md) · [Related work and bibliography](references/README.md)

Run `python3 verification/check.py` at the repository root. The [verification guide](verification/README.md) describes the finite calculation and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
