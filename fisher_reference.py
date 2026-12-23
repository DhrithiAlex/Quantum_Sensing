'''Analytic and seeded count benchmark for a stipulated binary fringe.'''
import numpy as np
def probability(theta,n=1,V=1.):
    if n<1 or not 0<=V<=1:raise ValueError("n>=1 and visibility in [0,1]")
    return (1+V*np.cos(n*theta))/2
def observed_fisher(theta,n=1,V=1.):
    p=probability(theta,n,V);d=-V*n*np.sin(n*theta)/2
    if p*(1-p)==0:
        if V==1:return float(n*n) # continuous limit at deterministic fringe extrema
        return 0.
    return float(d*d/(p*(1-p)))
def midfringe_difference(n,V,epsilon):
    if epsilon<=0:raise ValueError("positive step")
    return (V*np.sin(n*epsilon)/epsilon)**2
def inferred_ideal(raw,visibility):
    '''Only a model-corrected reference estimate; not available observed information.'''
    if visibility<=.05:return float("nan")
    return raw/(visibility**2)
def count_benchmark(n,V,epsilon=.05,shots=20000,reps=2000,seed=42):
    rng=np.random.default_rng(seed);theta=np.pi/(2*n)
    p=probability(theta,n,V)
    a=rng.binomial(shots,probability(theta+epsilon,n,V),reps)/shots
    b=rng.binomial(shots,probability(theta-epsilon,n,V),reps)/shots
    mid=rng.binomial(shots,p,reps)/shots
    vis=2*rng.binomial(shots,probability(0,n,V),reps)/shots-1
    F=np.divide(((a-b)/(2*epsilon))**2,mid*(1-mid),out=np.full(reps,np.nan),where=(mid>0)&(mid<1))
    inferred=np.divide(F,vis*vis,out=np.full(reps,np.nan),where=vis>.05)
    def summary(v):
        good=v[np.isfinite(v)]
        return {"valid":len(good),"mean":None if not len(good) else float(good.mean()),
                "q025_q975":None if not len(good) else np.quantile(good,[.025,.975]).tolist()}
    return {"n":n,"V":V,"shots_per_setting":shots,"settings":4,"replicates":reps,"seed":seed,
            "true_observed_information":observed_fisher(theta,n,V),"ideal_reference":n*n,
            "finite_step_target":midfringe_difference(n,V,epsilon),"raw_count_estimate":summary(F),
            "inferred_ideal_count_estimate":summary(inferred)}
if __name__=="__main__":
    import json
    print(json.dumps([count_benchmark(1,.2),count_benchmark(6,.5),count_benchmark(6,1)],indent=2))
