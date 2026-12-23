# Reproducible gate-model experiments

The shared `sensing` package replaces duplicated orchestration in the original three exploratory scripts for new experiments; those scripts remain historical examples. Install `requirements.txt` and run:

```bash
python -m sensing --shots 20000 --repeats 4 --max-n 6 --seed 42 --out results/run_42
```

Quick check: `python -m sensing --shots 1000 --repeats 2 --max-n 2 --seed 42 --out results/smoke`. Parameter flags: `--p-depol-1q`, `--p-depol-2q`, `--p-dephase`, `--include-rz-noise` (off by default). Defaults 0.001, 0.01 and 0.01 are illustrative channel strengths, not measured hardware errors. The model applies combined depolarizing and phase-damping channels after H (and optionally RZ) and two-qubit depolarization after CX; idle, readout, leakage, correlated and coherent errors are not modeled. Aer depolarization is the mixing parameter λ in `(1−λ)ρ + λ I/d`, not a directly interchangeable average gate infidelity. See [Aer noise models](https://qiskit.github.io/qiskit-aer/apidocs/aer_noise.html) and [IBM RZ documentation](https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.circuit.library.RZGate).

Parameterize circuits, compile once per probe/qubit number/fold scale within each fixed backend/noise configuration, and bind the actual phase afterwards. The transpiler preserves gate counts at optimization level zero and the code rejects changed counts. Each count query uses a distinct deterministically generated simulator seed. The seed, input parameters, dependency versions, raw counts and failed estimates are saved. Exact replay is conditional on the same backend/dependency versions.

For every repeat and probe configuration, query three ideal settings, nine noisy settings (three angles × three scales), and one noisy visibility setting. The scale-1 record is reused for raw and calibrated estimates. `simulated_shots` is the actual sampled count budget; scaling the single-qubit Ramsey FI by N is an independent-copy reference, not N physical simulated circuit executions per query. ZNE is a linear intercept fit; its probabilities are not clipped. The guard `V_hat > 0.05` is heuristic. The raw and inferred estimators are nonlinear and biased at finite shots, and calibration and ZNE use shared counts. SEM = sample standard deviation / √(valid repeat count), reported only for at least two valid repeats. Invalid counts are reported. This SEM describes the mean of valid synthetic estimator realizations, not a confidence interval for the physical phase, bias, or systematic uncertainty. The results do not prove a sensing advantage or recovered physical Fisher information.

## Tests

`python -m unittest discover -s tests -v` includes backend-independent estimator checks and optional Qiskit Aer integration tests; Node.js is needed for the browser parity test. The dedicated gate-model CI job installs Aer and runs the latter tests. Do not interpret a skipped optional backend test as a pass.
