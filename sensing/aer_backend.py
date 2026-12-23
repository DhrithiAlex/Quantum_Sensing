"""Explicit gate-local noise and per-backend parameterized transpilation cache."""
from dataclasses import dataclass
import math
from qiskit import QuantumCircuit, transpile
from qiskit.circuit import Parameter
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, phase_damping_error


@dataclass(frozen=True)
class NoiseConfig:
    p_depol_1q: float=.001
    p_depol_2q: float=.01
    p_dephase: float=.01
    include_rz_noise: bool=False
    def __post_init__(self):
        if not all(math.isfinite(x) and 0<=x<=1 for x in (self.p_depol_1q,self.p_depol_2q,self.p_dephase)):
            raise ValueError('Noise strengths must be in [0,1]')


def build_noise(config):
    model=NoiseModel()
    error=depolarizing_error(config.p_depol_1q,1).compose(phase_damping_error(config.p_dephase))
    if config.p_depol_1q or config.p_dephase:
        gates=['h','rz'] if config.include_rz_noise else ['h']
        model.add_all_qubit_quantum_error(error,gates)
    if config.p_depol_2q:
        model.add_all_qubit_quantum_error(depolarizing_error(config.p_depol_2q,2),['cx'])
    return model


def unitary(n,theta):
    qc=QuantumCircuit(n);qc.h(0)
    for i in range(n-1):qc.cx(i,i+1)
    for i in range(n):qc.rz(theta,i)
    for i in reversed(range(n-1)):qc.cx(i,i+1)
    qc.h(0);return qc


def circuit(n,theta,scale):
    if scale not in (1,3,5):raise ValueError('scale must be 1, 3 or 5')
    u=unitary(n,theta);qc=QuantumCircuit(n,1);qc.compose(u,inplace=True)
    for _ in range((scale-1)//2):
        qc.compose(u.inverse(),inplace=True);qc.compose(u,inplace=True)
    qc.measure(0,0);return qc


class AerSampler:
    def __init__(self,config,seed):
        self.config=config;self.seed=seed;self.cache={};self.theta=Parameter('theta')
        self.backend=AerSimulator(method='density_matrix',noise_model=build_noise(config),max_parallel_threads=1)
    def compiled(self,probe,n,scale):
        if probe not in ('ramsey','ghz') or (probe=='ramsey' and n!=1) or not 1<=n<=8:raise ValueError('invalid probe')
        key=(probe,n,scale)
        if key not in self.cache:
            qc=circuit(n,self.theta,scale)
            compiled=transpile(qc,basis_gates=['h','rz','cx'],optimization_level=0,seed_transpiler=self.seed)
            if dict(compiled.count_ops())!=dict(qc.count_ops()):raise RuntimeError('transpilation changed gate counts')
            self.cache[key]=compiled
        return self.cache[key]
    def sample(self,probe,n,theta,scale,shots,seed_simulator):
        # Bind only after transpilation so the theta=0 reference and folded noise are retained.
        qc=self.compiled(probe,n,scale).assign_parameters({self.theta:theta})
        result=self.backend.run(qc,shots=shots,seed_simulator=seed_simulator).result()
        if not result.success:raise RuntimeError(str(result.status))
        return result.get_counts().get('0',0)
