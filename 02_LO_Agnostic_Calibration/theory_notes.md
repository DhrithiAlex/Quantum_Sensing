# Visibility calibration for entangled sensing probes

## Model and calibration
This exercise is conceptually motivated by the author's homodyne thesis: measure an apparatus reference before inferring an ideal signal statistic. The calibration formulas are specific to their respective observation models; the continuous-variable noise decomposition is not assumed to be identical to the qubit model.

Assume a stationary symmetric fringe `p(θ)=[1+V cos(nθ)]/2`, with a known phase origin and `0≤V≤1`. At θ=0, `V=2p(0)-1`. An independent reference count K among S shots gives `V_hat=2K/S-1` and `Var(V_hat)=4p(0)[1-p(0)]/S`. At the mid-fringe the ideal-model reference is `F_C/V²=n²` for V>0, where `F_C=n²V²` is the available measured FI. Dividing a noisy FI estimate by an estimated visibility can infer a reference; it does not restore lost measurement information. Away from the midpoint the probability denominator also changes with visibility, so simple division is not generally valid.

## Finite shots and limitations
Acquire independent counts at the known reference, the operating point and its two finite-difference offsets. Estimate the raw CFI from the three phase settings; the calibration consumes additional shots. Squared derivatives, noisy denominators and visibility division introduce bias, especially when visibility approaches zero. Suppressing estimates at low observed visibility is a numerical guard, not a statistical guarantee; report missing repeats rather than replacing them with a floor. Stationarity alone does not establish a symmetric single-visibility fringe: offsets, drift, phase shifts, or model mismatch can invalidate the inference. The simulation tests an assumed model and is not practical experimental confirmation.
