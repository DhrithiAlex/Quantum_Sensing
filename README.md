# Quantum sensing and noise robustness

![Numerical result from the default laboratory configuration](assets/cover.png)

## Interactive numerical laboratory

**Fisher information and visibility** — a local computational application with parameter controls, calculated metrics, numerical plots and JSON export. Results are derived from the documented model and are not experimental observations.

### Browser-only demonstration

[Open the standalone HTML source](demo/standalone.html) and use GitHub’s download control, then open the downloaded file in Chrome, Edge or Firefox. No Python installation or internet access is required once downloaded. The browser laboratory shows the observable information, ideal and finite-step references, one seeded four-setting synthetic count record, and JSON export. The JavaScript model uses a different deterministic random stream than NumPy, so individual synthetic counts need not match the Python laboratory; the analytical outputs agree. The Python laboratory below additionally provides repeated-sample statistics. ChatGPT's HTML preview may not run scripts.

### Python laboratory

~~~bash
python -m pip install numpy
python lab.py
~~~

Open http://127.0.0.1:8000. Run the independent reference tests with `python -m unittest discover -s tests -p test_lab.py -v`. Read [the derivation, benchmarks and model limitations](docs/MATHEMATICS.md). The server binds to loopback only.

## Original project and validation record

Three Qiskit simulation exercises motivated by the author's master's thesis. They are analogous models, not a proof of equivalence or evidence of hardware performance.

For p=(1+V cos(Nθ))/2, the observed binary Fisher information at mid-fringe is V²N²; the ideal reference is N². Dividing by V² estimates an ideal reference **under the stipulated visibility model**, not Fisher information available in noisy measurements. For N=1 and V=0.2, observed F=0.04 while ideal F=1. A calibration run estimating V itself consumes extra shots; central differencing at epsilon yields [V sin(N epsilon)/epsilon]² at mid-fringe, and noisy numerator squaring adds finite-shot bias. ZNE extrapolates several noisy probabilities and is also reference inference, not physical information recovery. Clipping and model mismatch can bias its result. Compare actual shot/qubit budgets, uncertainties and unmitigated measurements before asserting sensing advantage.

Run the independent synthetic benchmark `python fisher_reference.py` (NumPy) and `python -m unittest discover -s tests -v` (NumPy and Node.js for the browser parity test). The standalone numerical test is `node tests/test_browser_model.cjs`. It reports empirical repeated-estimate quantiles, not parameter confidence intervals. The original Qiskit circuit exercises remain available with deterministic simulator seeds and preserved gate sequences; their full backend runs were not executed here. Historical claims of percentage of information recovered as a physical measurement advantage are superseded.

The browser implementation was checked locally against the independent Python model at 150 input combinations and 36,150 phase points, with deterministic-seed and invalid-input tests. Chromium integration checks are configured in CI. These checks cover the stipulated binary-fringe model, not the full gate-level Qiskit noise pipelines.
