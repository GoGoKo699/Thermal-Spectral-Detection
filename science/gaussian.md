# Why homodyne attains the Gaussian limit

[Overview](../README.md) · [Science guide](README.md) · [Finite test](../verification/README.md)

Use quadratures $`X=(a+a^\dagger)/\sqrt2`$ and $`P=(a-a^\dagger)/(i\sqrt2)`$. Thermal variance is $`v=b+1/2`$. Measure all X quadratures, normalize by $`\sqrt v`$, and compare the maximum fine-mesh template projection with $`\sqrt{2L+6\ln L}`$. Under the null the union bound over $`O(nL)`$ standard normals tends to zero. At $`E=vL+x\sqrt L`$ the mean projection onto the nearest template is uniformly


```math
\sqrt{2E/v}(1-O(L^{-2}))
=\sqrt{2L}+x/(v\sqrt2)+o(1).
```


The variance is one. This proves the lower bound of the [Gaussian curve](model.md).

## A classical experiment that dominates adaptive receivers

Allow independent Gaussian ancillas, arbitrary Gaussian unitaries, homodyne or heterodyne detections and classical operations conditioned on previous outcomes. Wigner functions in this experiment are genuine probability densities. Gaussian unitaries act by affine symplectic maps. Discarding is marginalization and measuring an output quadrature and retaining the other modes is ordinary conditioning on that quadrature after marginalizing its conjugate. Heterodyne follows by mixing with vacuum and measuring two quadratures on separate modes. Iterating these rules simulates the full record from a sample of the initial joint phase space with independent classical randomness. General Gaussian measurements with such dilations are included. Access to every coordinate of this sample can only help.

On the orthogonal grid only the real signal quadrature shifts, so the classical experiment reduces to M independent standard normals, one of which has mean $`a=\sqrt{2E/v}`$ under the alternative. Under the uniform mixture, the likelihood ratio is the average of $`\exp(aX_i-a^2/2)`$ over those coordinates.

Set $`t=\sqrt{2\ln M}`$. Truncate each summand to $`X_i\le t`$. Its missing mean under the null equals $`\Phi(a-t)`$ by Gaussian tilting. The variance of the truncated average is bounded above by


```math
M^{-1}e^{a^2}\Phi(t-2a)
=O\left(\frac{e^{-(a-t)^2}}{2a-t}\right)=o(1),
```


using the Gaussian tail inequality and $`a=t+O(1)`$. Consequently the retained likelihood is constant up to vanishing mean absolute deviation. The omitted nonnegative part can contribute at most its mass to detection advantage. Taking the limit proves the matching upper bound.

The comparison concerns Gaussian receiver resources, not a bound against photon counting or non-Gaussian ancillas. The joint span measurement need not have an efficient optical implementation.

[Sources and comparisons](../references/README.md)
