"""Synthetic cash-obligation settlement experiment, not a Canton benchmark.
Python 3 standard library only. Run: python study.py
"""
import csv, itertools, random, statistics
from pathlib import Path
from collections import defaultdict
N=6
SEEDS=100

def fixture(seed):
    r=random.Random(seed)
    edges=[]
    # Two random overlapping 3-party cycles with identical amounts within each.
    for _ in range(2):
        cycle=r.sample(range(N),3); amount=r.randint(5,20)
        edges.extend((cycle[i],cycle[(i+1)%3],amount) for i in range(3))
    # Six additional arbitrary directed obligations; parallel edges allowed.
    for _ in range(6):
        a,b=r.sample(range(N),2); edges.append((a,b,r.randint(5,20)))
    r.shuffle(edges)
    return edges,r.randrange(N)

def apply(bal, edges, mask):
    out=list(bal); value=0
    for i,(a,b,v) in enumerate(edges):
        if mask>>i&1:
            out[a]-=v;out[b]+=v;value+=v
    return out,value

def local(bal,edges,k):
    """Repeated first feasible gross transfer, or highest-value feasible bilateral batch."""
    remaining=(1<<len(edges))-1; done=0; bal=list(bal)
    while remaining:
        groups=defaultdict(list)
        for i,(a,b,v) in enumerate(edges):
            if remaining>>i&1: groups[(i,) if k==1 else tuple(sorted((a,b)))].append(i)
        best=0; score=0
        for ix in groups.values():
            for bits in range(1,1<<len(ix)):
                mask=sum(1<<i for j,i in enumerate(ix) if bits>>j&1)
                out,v=apply(bal,edges,mask)
                if min(out)>=0 and (v>score or (v==score and mask<best)):
                    best,score=mask,v
            if k==1 and best: break
        if not best: break
        bal,_=apply(bal,edges,best);remaining^=best;done|=best
    return done

def optimum(bal,edges):
    """Exact maximum value of eligible whole obligations in one netted batch."""
    best=score=0
    for mask in range(1,1<<len(edges)):
        out,v=apply(bal,edges,mask)
        if min(out)>=0 and (v>score or (v==score and mask<best)):
            best,score=mask,v
    return best

def check(bal,edges,mask):
    out,v=apply(bal,edges,mask)
    assert min(out)>=0 and sum(out)==sum(bal)
    return v

def run():
    rows=[]
    for seed in range(SEEDS):
        all_edges, unavailable=fixture(seed)
        total=sum(v for _,_,v in all_edges)
        for cash in (0,5,15,30):
            bal=[cash]*N
            for shock in (False,True):
                # Conservative policy: all obligations touching an unavailable party are ineligible.
                edges=[e for e in all_edges if not shock or unavailable not in e[:2]]
                eligible=sum(v for _,_,v in edges)
                gross=check(bal,edges,local(bal,edges,1))
                bilateral=check(bal,edges,local(bal,edges,2))
                multi=check(bal,edges,optimum(bal,edges))
                assert multi>=max(gross,bilateral) and multi<=eligible<=total
                rows.append(dict(seed=seed,cash_per_party=cash,unavailable_party=int(shock),original_value=total,eligible_value=eligible,gross=gross,bilateral=bilateral,multilateral=multi))
    return rows

def selftest():
    e=[(0,1,10),(1,2,10),(2,0,10)]; b=[0]*3
    assert check(b,e,local(b,e,1))==0
    assert check(b,e,local(b,e,2))==0
    assert check(b,e,optimum(b,e))==30
    e=[(0,1,10),(1,0,10)]; b=[0]*2
    assert check(b,e,local(b,e,2))==20
    assert check(b,e,optimum(b,e))==20
    e=[(0,1,10),(1,2,10)]; b=[10,0,0]
    assert check(b,e,local(b,e,1))==20
    assert check(b,e,optimum(b,e))==20
    e=[(0,1,10)];b=[0,0]
    assert optimum(b,e)==0

if __name__=='__main__':
    selftest();rows=run()
    base=Path(__file__).parent
    with (base/'results.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    summary=[]
    for cash,shock in itertools.product((0,5,15,30),(0,1)):
        subset=[r for r in rows if r['cash_per_party']==cash and r['unavailable_party']==shock]
        s={'cash_per_party':cash,'unavailable_party':shock}
        for name in ('eligible_value','gross','bilateral','multilateral'):
            s[name+'_pct_original']=round(100*statistics.mean(r[name]/r['original_value'] for r in subset),2)
        summary.append(s);print(s)
    with (base/'summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=summary[0]);w.writeheader();w.writerows(summary)
    print(f'{len(rows)} scenario-runs; self-tests and invariants passed.')
