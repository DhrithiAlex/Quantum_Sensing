# Zero-noise extrapolation for quantum sensing

## Folding and extrapolation
For a unitary circuit U, fold the logical circuit as `U(U†U)^k`, using positive odd scale λ=2k+1 (1, 3, 5). Ideal evolution is unchanged, so any difference under the stipulated gate-local channel comes from additional noisy gate applications. The scale counts gate occurrences, not necessarily every physical noise process. Virtual phase gates may be modeled noiselessly, and hardware drift, gate dependence and non-Markovian effects are not characterized by this construction.

Fit `p_λ=a+bλ` by unweighted least squares across scales 1, 3 and 5, and estimate the zero-scale intercept a. The explicit estimate is

`p_extrap = (13/12)p_1 + (1/3)p_3 − (5/12)p_5`.

The weights sum to one and their scale-weighted sum vanishes. This cancels a first-order term, not arbitrary higher-order terms. At three phase settings (θ−ε, θ, θ+ε), extrapolate the probabilities then form the finite-difference CFI estimate. Negative or greater-than-one estimated probabilities, or a zero midpoint denominator, are invalid for this estimator; report failures rather than silently treating extrapolated probabilities as physical measurements. Older examples clip probabilities, which introduces additional bias.

## Interpretation
Compare the raw observed-count FI, the visibility-model reference and the ZNE reference with an ideal analytical benchmark. The two correction approaches make different assumptions and neither increases the information carried by the original noisy measurement record. Their agreement is evidence only about the simulated reference estimators; it does not certify hardware performance. Report the full shot allocation (all noise scales plus reference settings), extrapolation bias and repeated-sample uncertainty.
