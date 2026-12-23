# Quantum sensing and noise robustness

![Numerical result from the default laboratory configuration](assets/cover.png)

## Interactive numerical laboratory

**Fisher information and visibility** — a local computational application with parameter controls, calculated metrics, numerical plots and JSON export. Results are derived from the documented model and are not experimental observations.

### Browser-only demonstration

[Open the standalone HTML source](demo/standalone.html) and use GitHub’s download control, then open the downloaded file in Chrome, Edge or Firefox. No Python installation or internet access is required once downloaded. The browser laboratory shows the observable information, ideal and finite-step references, one seeded four-setting synthetic count record, and JSON export. The JavaScript model uses a different deterministic random stream than NumPy, so individual synthetic counts need not match the Python laboratory; the analytical outputs agree. The Python laboratory below additionally provides repeated-sample statistics. Static file previews may not execute JavaScript.

### Python laboratory

~~~bash
python -m pip install numpy
python lab.py
~~~

Open http://127.0.0.1:8000. Run the independent reference tests with `python -m unittest discover -s tests -p test_lab.py -v`. Read [the derivation, benchmarks and model limitations](docs/MATHEMATICS.md). The server binds to loopback only.

## Gate-model experiments (Qiskit Aer)

```bash
python -m pip install -r requirements.txt
python -m sensing --shots 1000 --repeats 2 --max-n 2 --seed 42 --out results/smoke
```

The shared package runs Ramsey/GHZ information, reference calibration and folded-circuit ZNE experiments, with separate 1Q/2Q depolarization, phase damping and optional RZ gate noise, cached parameterized circuits, recorded simulator seeds, and repeated-count means/SEM. It saves the complete run record and figure to the selected output directory. The illustrative noise parameters are not device calibrations. See [gate-model protocol, CLI flags and limitations](docs/GATE_MODEL.md).

## Repository layout

| Directory | Contents |
|---|---|
| [sensing/](sensing/) | Shared gate-model package and CLI |
| [demo/](demo/) | Standalone binary-fringe simulator |
| [docs/](docs/) | Mathematical derivation and experiment protocol |
| [tests/](tests/) | Independent numerical and gate-model checks |
| [assets/](assets/) | cover figure and reproducible default browser-lab result |
| [results/](results/) | Generated-run output instructions |
| [01](01_Fisher_information_limits/) · [02](02_LO_Agnostic_Calibration/) · [03](03_Zero_Noise_Extrapolation/) | Original exploratory examples and scientific theory notes |

## Original project and validation record

Three Qiskit simulation exercises motivated by the author's master's thesis. They are analogous models, not a proof of equivalence or evidence of hardware performance.

For p=(1+V cos(Nθ))/2, the observed binary Fisher information at mid-fringe is V²N²; the ideal reference is N². Dividing by V² estimates an ideal reference **under the stipulated visibility model**, not Fisher information available in noisy measurements. For N=1 and V=0.2, observed F=0.04 while ideal F=1. A calibration run estimating V itself consumes extra shots; central differencing at epsilon yields [V sin(N epsilon)/epsilon]² at mid-fringe, and noisy numerator squaring adds finite-shot bias. ZNE extrapolates several noisy probabilities and is also reference inference, not physical information recovery. Clipping and model mismatch can bias its result. Compare actual shot/qubit budgets, uncertainties and unmitigated measurements before asserting sensing advantage.

Run the independent synthetic benchmark `python fisher_reference.py` (NumPy) and `python -m unittest discover -s tests -v` (NumPy and Node.js for the browser parity test). The standalone numerical test is `node tests/test_browser_model.cjs`. It reports empirical repeated-estimate quantiles, not parameter confidence intervals. The original Qiskit circuit exercises remain available as exploratory examples; use the shared gate-model package for new results. Full historical backend runs have not been independently reproduced. Historical claims of percentage of information recovered as a physical measurement advantage are superseded.

The browser implementation was checked locally against the independent Python model at 150 input combinations and 36,150 phase points, with deterministic-seed and invalid-input tests. The previous standalone Chromium integration check passed. The new gate-model path has independent NumPy estimator/bookkeeping tests; the optional Aer integration tests must run in a dependency-enabled environment before any gate-model claims are accepted. These checks cover the stipulated binary-fringe model, not the full gate-level Qiskit noise pipelines.
