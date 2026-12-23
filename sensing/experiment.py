"""Backend-independent estimators and repeat bookkeeping."""
import math
import numpy as np


def sem_summary(values):
    good = np.asarray([v for v in values if v is not None and math.isfinite(v)], dtype=float)
    return {"mean": float(good.mean()) if len(good) else None,
            "sem": float(good.std(ddof=1)/math.sqrt(len(good))) if len(good)>1 else None,
            "valid_repeats": len(good), "total_repeats": len(values)}


def cfi(probs, eps):
    minus,mid,plus=probs
    if not all(math.isfinite(p) and 0<=p<=1 for p in probs) or not 0<mid<1:
        return None
    return ((plus-minus)/(2*eps))**2/(mid*(1-mid))


def zne_intercept(values):
    """Linear least-squares intercept at lambda=0 for scales 1,3,5. No clipping."""
    return float(np.dot([13/12, 1/3, -5/12], values))


def sweep(ideal, noisy, *, shots, repeats, max_n, seed):
    if shots<100 or repeats<2 or not 1<=max_n<=8 or not 0<=seed<=2**32-1:
        raise ValueError('Require shots >= 100, repeats >= 2, max_n in 1..8, uint32 seed')
    rng=np.random.default_rng(seed); used=set(); records=[]; summary=[]
    def next_seed():
        while True:
            value=int(rng.integers(0,2**32,dtype=np.uint64))
            if value not in used: used.add(value); return value
    for n in range(1,max_n+1):
        for probe in ('ramsey','ghz'):
            harmonic=1 if probe=='ramsey' else n
            multiplier=n if probe=='ramsey' else 1
            t=math.pi/(2*harmonic); eps=min(.05,t/2)
            rows=[]
            for i in range(repeats):
                queries=[]
                def sample(backend,label,theta,scale=1):
                    sim_seed=next_seed()
                    count=int(backend.sample(probe,harmonic,theta,scale,shots,sim_seed))
                    if not 0<=count<=shots: raise ValueError('invalid backend count')
                    queries.append(dict(label=label,theta=theta,scale=scale,seed_simulator=sim_seed,zero_count=count,shots=shots))
                    return count/shots
                angles=[t-eps,t,t+eps]
                p_ideal=[sample(ideal,'ideal',a) for a in angles]
                p_noisy={scale:[sample(noisy,'noisy',a,scale) for a in angles] for scale in (1,3,5)}
                vis=2*sample(noisy,'calibration',0)-1
                raw=cfi(p_noisy[1],eps)
                ref=raw/vis**2 if raw is not None and vis>.05 else None
                p_zne=[zne_intercept([p_noisy[s][j] for s in (1,3,5)]) for j in range(3)]
                def scaled(v): return None if v is None else multiplier*v
                vals={'ideal_sample':scaled(cfi(p_ideal,eps)), 'raw_observed':scaled(raw),
                      'calibration_reference':scaled(ref), 'zne_reference':scaled(cfi(p_zne,eps)), 'visibility':vis}
                rec=dict(n=n,probe=probe,repeat=i,epsilon=eps,queries=queries,zne_probabilities=p_zne,**vals)
                records.append(rec);rows.append(rec)
            summary.append(dict(n=n,probe=probe,ideal_qfi=multiplier*harmonic**2,
                finite_step_ideal=multiplier*(math.sin(harmonic*eps)/eps)**2,
                **{k:sem_summary([r[k] for r in rows]) for k in vals}))
    return {'summary':summary,'replicates':records,'simulated_shots':sum(q['shots'] for r in records for q in r['queries'])}
