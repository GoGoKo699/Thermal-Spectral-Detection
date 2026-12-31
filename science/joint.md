# Combining incompatible photon tests

[Overview](../README.md) · [Science guide](README.md) · [Next](gaussian.md)

Use the [continuous search model](model.md) with $`E=L/\beta+x\sqrt L`$. For every fine mesh template form the projection onto at least $`K_+=\lceil(L+3\ln L)/\beta\rceil`$ photons in that normalized mode. Project once onto the closed span of all these ranges.

Each threshold preserves total number. In each finite total-number shell the null is a scalar matrix, so the probability of the span is bounded by the sum of the individual probabilities simply by dimension. Summing over shells bounds the false alarm by $`O(nL)e^{-\beta K_+}=o(1)`$. The projections need not commute with one another. No sequential destructive test or physical splitting of the signal is used.

Under the signal the span contains the nearest template's passing subspace. Its mode has added energy $`E'=E(1-O(L^{-2}))`$. For a displaced thermal mode the photon count N is Poisson conditional on mean $`|\sqrt{E'}+Z|^2`$, with Z circular complex Gaussian of mean squared modulus b. This follows by integrating coherent states against the Gaussian displacement density, which gives the geometric number law for the undisplaced state. Hence


```math
\frac{N-E'}{\sqrt{E'}}\ \Rightarrow\ {\cal N}(0,2b+1).
```


Indeed the random intensity fluctuation tends to twice the real part of Z, and conditional Poisson noise tends independently to a unit normal by its conditional characteristic function. The detection probability therefore reaches at least the claimed curve uniformly.

## Why phase-sensitive joint tests cannot improve the curve

On the orthogonal grid let ρ denote the displaced single-mode state. The alternative is an average over the M positions with all other factors τ. Use $`K_-=\lfloor(L-3\ln L)/\beta\rfloor`$ and the one-mode projection P onto counts at most this cutoff. Put $`Q=I-P`$. The high block $`Q\rho Q`$ has trace h tending to the same normal tail obtained above.

For a one-mode operator B with support on the **right** in P, write $`\mathcal A(B)`$ for the average over positions of B inserted among thermal factors, and $`T=\tau^{\otimes M}`$. With $`B_0=B-({\rm Tr}B)\tau`$,


```math
\|\mathcal A(B_0)\|_1^2
\le {\rm Tr}\big[\mathcal A(B_0)T^{-1}
\mathcal A(B_0)^\dagger\big]
\le \frac{{\rm Tr}(B\tau^{-1}B^\dagger)}M .
```


The first inequality is Hilbert–Schmidt Cauchy–Schwarz after inserting $`T^{-1/2}T^{1/2}`$. In the weighted square, cross-position terms vanish because $`{\rm Tr}B_0=0`$, and diagonal terms subtract $`|{\rm Tr}B|^2`$ from the one-mode square. The expressions are well-defined by finite right support and trace-class thermal factors, or by computing the Hilbert–Schmidt products before expanding.

Apply this to $`B=P\rho P`$ and separately to $`B=Q\rho P`$. Both have Hilbert–Schmidt norm at most one, so the bound is $`O(e^{\beta K_-}/M)=o(1)`$. The adjoint cross block has the same trace norm. Thus the averaged alternative differs by vanishing trace norm from


```math
(1-h)T+\mathcal A(Q\rho Q).
```


Unused modes factor out. No effect can gain more than $`h+o(1)`$ over T. The cross-block estimate is important for a known-phase signal, whose density matrix is not generally diagonal in photon number.

[Sources and comparisons](../references/README.md)
