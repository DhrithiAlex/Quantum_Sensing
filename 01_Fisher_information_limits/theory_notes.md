# Fisher information limits for phase estimation

## Scope
This project uses Ramsey and GHZ interferometry as a discrete-variable illustration of measurement precision, inspired by the author's continuous-variable homodyne thesis. The analogy is conceptual; it is not an equivalence theorem between homodyne calibration and gate-model sensing.

## Information and ideal limits
For the pure phase family `|ψ(θ)⟩ = exp(-iθG)|ψ(0)⟩`, the quantum Fisher information is `F_Q = 4 Var(G)`. For one qubit with `G = Z/2`, an equatorial probe gives `F_Q = 1`. Independent copies add, giving `F_Q = N`. For the GHZ state `( |0…0⟩ + |1…1⟩ )/√2` and `G = Σ Z_j/2`, the generator eigenvalues are `±N/2`, hence `F_Q = N²`. These are ideal, per N-qubit probe resources. A locally unbiased estimator from M independent preparations has variance at least `1/(M F_C)`, under the usual regularity assumptions. The QFI bounds the classical FI obtained from any measurement.

The stipulated binary fringe is `p(θ) = [1+V cos(nθ)]/2`, where n=1 for one Ramsey qubit or n=N for a GHZ probe. The Bernoulli FI is

`F_C(θ) = n² V² sin²(nθ) / [1-V² cos²(nθ)]`.

At mid-fringe θ=π/(2n), `F_C=n²V²`. For V=1 deterministic fringe extrema are interpreted by taking the continuous limit. The central difference with step ε gives `F_step=[V sin(nε)/ε]²` at the operating point. Squaring a shot-noisy finite difference and dividing by an estimated probability introduces finite-sample bias; an estimate above the ideal reference is not proof of quantum advantage. A zero denominator is an invalid sample estimate, not evidence for infinite precision.

## Circuit and resource interpretation
Prepare H plus a CNOT chain for GHZ, encode collective RZ rotations, undo the chain and finish with H and a binary readout. Independent Ramsey probes are represented by N times the one-qubit FI estimate, not by N entangled qubits. Matched comparisons of actual metrological performance need preparation resources, shots, calibration overhead and an estimator-level analysis. The gate-local noise and binary-fringe models are simulations, not device measurements.

Reference: S. L. Braunstein and C. M. Caves, [Phys. Rev. Lett. 72, 3439 (1994)](https://doi.org/10.1103/PhysRevLett.72.3439).
