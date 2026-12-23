import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/"src"))
import numpy as np
def number(label,default,lo,hi,step=None,integer=False):
    return dict(label=label,default=default,min=lo,max=hi,step=step,integer=integer)
def choice(label,default,choices):return dict(label=label,default=default,choices=choices)
def series(name,x,y):return dict(name=name,x=np.asarray(x,float).tolist(),y=np.asarray(y,float).tolist())
def result(metrics,xlabel,ylabel,curves,note):return dict(metrics=metrics,plot=dict(xlabel=xlabel,ylabel=ylabel,series=curves),note=note)

from fisher_reference import observed_fisher,count_benchmark,midfringe_difference
TITLE="Fisher information and visibility"
DESCRIPTION="Compare observable Fisher information, finite-difference bias and seeded count estimates for a binary fringe."
PARAMS={"n":number("Fringe harmonic",6,1,10,1,True),"V":number("Visibility",.5,.05,1,.05),"epsilon":number("Phase step (rad)",.05,.005,.12,.005),"shots":number("Shots per setting",20000,100,100000,100,True),"seed":number("Random seed",42,0,99999,1,True)}
def run(n,V,epsilon,shots,seed):
    r=count_benchmark(n,V,epsilon,shots,reps=1000,seed=seed);t=np.linspace(0,2*np.pi/n,241)
    y=[observed_fisher(v,n,V) for v in t]
    return result({"True mid-fringe FI":r["true_observed_information"],"Finite-step target":r["finite_step_target"],"Mean raw estimate":r["raw_count_estimate"]["mean"],"Ideal reference":n*n,"Count settings":4},"Phase (rad)","Fisher information",[series("Observed",t,y),series("Ideal reference",t,np.full(len(t),n*n))],"Seeded binomial simulation, 1,000 replicates; corrected model reference is not recovered usable information. Ideal fringe endpoints use continuous limits.")
def verify():
    for n in [1,3,7]:
        assert abs(observed_fisher(np.pi/(2*n),n,.4)-(n*.4)**2)<1e-12
        assert abs(midfringe_difference(n,.4,1e-6)-(n*.4)**2)<1e-8
    r=run(6,.5,.05,20000,42)["metrics"];assert abs(r["Mean raw estimate"]-r["Finite-step target"])<.2
