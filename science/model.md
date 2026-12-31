# The continuous search and the two detection curves

[Overview](../README.md) · [Science guide](README.md) · [Next](joint.md)

There are n bosonic time bins with annihilation operators $`a_j`$, indexed from zero. Under the null each is independently thermal with mean photon number $`b>0`$, so the single-mode state is


```math
\tau=(1-e^{-\beta})e^{-\beta a^\dagger a},
\qquad \beta=\ln(1+1/b).
```


Under the alternative displace the product state by the real vector $`\sqrt E\,u_\omega`$. Here $`u_\omega`$ is the Euclidean normalization of $`(\cos(j\omega))_{j=0}^{n-1}`$. Frequency lies in a fixed closed interval of positive length inside $`(0,\pi)`$. Energy E measures the total added mean number at the receiver. The signal quadrature and time origin are fixed. We test presence only.

For an effect F, define advantage as the infimum over frequencies of the probability of reporting presence under the signal minus that under the null. The equal-prior worst-frequency error is one half of one minus this advantage. Optimize over the stated receiver class.

Write $`L=\ln n`$, $`v=b+1/2`$ and let Φ denote the standard normal distribution function. For each fixed real x, the limiting optimal advantages are


```math
\begin{aligned}
E&=L/\beta+x\sqrt L
&\quad &\Phi\big(x\sqrt{\beta/(2b+1)}\big)
&&\text{joint},\\
E&=vL+x\sqrt L
&&\Phi\big(x/(v\sqrt2)\big)
&&\text{Gaussian}.
\end{aligned}
```


The centers differ strictly. Integrating the strictly convex reciprocal function from b to $`b+1`$ gives $`\beta>1/v`$. At the quantum center even a Gaussian receiver with adaptive choices has vanishing advantage. Indeed both optimum curves are nondecreasing in energy since attenuating all modes against independent thermal modes of the same b preserves the null and scales every displacement. This also extends the critical-window results to deviations growing faster than $`\sqrt L`$.

## Two geometric facts

The squared length of the unnormalized cosine vector is $`n/2+O(1)`$ uniformly by the geometric series. Its normalized derivative has norm $`O(n)`$. A mesh of spacing $`1/(nL)`$ therefore has $`O(nL)`$ entries and includes for each true frequency a template with squared overlap $`1-O(L^{-2})`$.

Conversely the band contains $`M=\Theta(n)`$ frequencies $`2\pi k/n`$ with mutually orthogonal real cosine vectors. Completing these to a passive orthogonal mode change leaves the null invariant. On this grid the signal is in just one of M orthogonal modes. Worst-case advantage is bounded by advantage averaged over this grid. The two bounds will use different sets of frequencies.

[Sources and comparisons](../references/README.md)
