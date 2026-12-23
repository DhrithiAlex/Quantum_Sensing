"""Run all three sensing experiments and save a reproducibility record."""
import argparse
from dataclasses import asdict
import json
from pathlib import Path
import sys
import importlib.metadata as md
from .experiment import sweep


def parse(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--shots',type=int,default=20000);p.add_argument('--repeats',type=int,default=4)
    p.add_argument('--max-n',type=int,default=6);p.add_argument('--seed',type=int,default=42)
    p.add_argument('--out',type=Path,default=Path('results/run'))
    p.add_argument('--p-depol-1q',type=float,default=.001);p.add_argument('--p-depol-2q',type=float,default=.01)
    p.add_argument('--p-dephase',type=float,default=.01);p.add_argument('--include-rz-noise',action='store_true')
    a=p.parse_args(argv)
    if not (a.shots>=100 and a.repeats>=2 and 1<=a.max_n<=8 and 0<=a.seed<=2**32-1):p.error('require shots>=100, repeats>=2, max-n 1..8 and uint32 seed')
    if not all(0<=v<=1 for v in (a.p_depol_1q,a.p_depol_2q,a.p_dephase)):p.error('noise must lie in [0,1]')
    return a


def main(argv=None):
    a=parse(argv)
    from .aer_backend import AerSampler, NoiseConfig
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    config=NoiseConfig(a.p_depol_1q,a.p_depol_2q,a.p_dephase,a.include_rz_noise)
    ideal=AerSampler(NoiseConfig(0,0,0),a.seed);noisy=AerSampler(config,a.seed)
    result=sweep(ideal,noisy,shots=a.shots,repeats=a.repeats,max_n=a.max_n,seed=a.seed)
    result.update(config={**asdict(config),'shots':a.shots,'repeats':a.repeats,'max_n':a.max_n,'seed':a.seed,'seed_transpiler':a.seed},
                  versions={'python':sys.version.split()[0],**{m:md.version(m) for m in ['qiskit','qiskit-aer','numpy','matplotlib']}},
                  scope='Synthetic gate-local model. Inferred references are not physically recovered information.')
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'run.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    fig,axes=plt.subplots(1,2,figsize=(11,4.7),layout='constrained')
    for ax,probe in zip(axes,('ramsey','ghz')):
        rows=[r for r in result['summary'] if r['probe']==probe]; ns=[r['n'] for r in rows]
        ax.plot(ns,[r['ideal_qfi'] for r in rows],'k--',label='Ideal QFI reference')
        for key,label,color in [('ideal_sample','Ideal count estimate','#4575b4'),('raw_observed','Raw noisy estimate','#d95f02'),('calibration_reference','Calibration reference','#16865d'),('zne_reference','ZNE reference','#7661b0')]:
            vals=[r[key]['mean'] if r[key]['mean'] is not None else np.nan for r in rows]
            sems=[r[key]['sem'] if r[key]['sem'] is not None else np.nan for r in rows]
            ax.plot(ns,vals,'o-',label=label,color=color)
            valid=[i for i,v in enumerate(sems) if np.isfinite(v)]
            if valid:ax.errorbar([ns[i] for i in valid],[vals[i] for i in valid],yerr=[sems[i] for i in valid],fmt='none',capsize=3,color=color)
        ax.set(title=probe.upper(),xlabel='Number of qubits N',ylabel='Fisher information estimate');ax.grid(alpha=.22);ax.legend(fontsize=8)
    fig.suptitle('Synthetic phase sensing · mean ± SEM across valid repeats');fig.savefig(a.out/'fisher_information.png',dpi=180);plt.close(fig)
    print(f'Saved {a.out / "run.json"} and {a.out / "fisher_information.png"}; {result["simulated_shots"]:,} synthetic shots.')

if __name__=='__main__':main()
