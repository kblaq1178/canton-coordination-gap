"""Exact finite-state gross/bilateral scheduling and multilateral upper bound.
No dependencies. Python 3.10+. Run: python exact.py
"""
import csv, random, statistics, itertools
from collections import defaultdict
from pathlib import Path
from study import fixture, local, optimum, apply, check, N, SEEDS


def random_fixture(seed):
    r=random.Random(seed); edges=[]
    for _ in range(12):
        a,b=r.sample(range(N),2); edges.append((a,b,r.randint(5,20)))
    r.shuffle(edges)
    return edges,r.randrange(N)


def state_space(edges, n):
    size=1<<len(edges)
    values=[0]*size; deltas=[(0,)*n]*size; required=[0]*size
    for mask in range(1,size):
        bit=mask&-mask; i=bit.bit_length()-1; previous=mask^bit
        a,b,v=edges[i]; delta=list(deltas[previous]); delta[a]-=v; delta[b]+=v
        values[mask]=values[previous]+v; deltas[mask]=tuple(delta); required[mask]=-min(0,min(delta))
    groups=defaultdict(int)
    for i,(a,b,v) in enumerate(edges): groups[tuple(sorted((a,b)))] |= 1<<i
    single=[1<<i for i in range(len(edges))]
    pair=[]
    for group in groups.values():
        sub=group
        while sub:
            pair.append(sub); sub=(sub-1)&group
    return values,required,single,pair


def reachable_max(values, feasible, batches):
    # Masks increase strictly. Balances depend only on settled subset, not path.
    reached=bytearray(len(values)); reached[0]=1; best=0
    for mask in range(len(values)):
        if not reached[mask]: continue
        if values[mask]>values[best]: best=mask
        for batch in batches:
            if mask&batch: continue
            nxt=mask|batch
            if feasible[nxt]: reached[nxt]=1
    return best


def exact(edges,n,cash,space=None):
    values,required,single,pair=space or state_space(edges,n)
    feasible=[r<=cash for r in required]
    gross=reachable_max(values,feasible,single)
    bilateral=reachable_max(values,feasible,pair)
    multi=max((m for m,f in enumerate(feasible) if f),key=values.__getitem__)
    return [values[m] for m in (gross,bilateral,multi)]


def selftest():
    assert exact([(0,1,10),(1,2,10),(2,0,10)],3,0)==[0,0,30]
    assert exact([(0,1,10),(1,0,10)],2,0)==[0,20,20]
    assert exact([(0,1,10),(1,2,10)],3,10)==[20,20,20]
    assert exact([(0,1,10)],2,0)==[0,0,0]
    # Greedy can pick a dead-end before a feasible payment chain.
    e=[(0,1,5),(0,2,5),(2,0,5),(0,3,5)]
    assert exact(e,4,5)==[15,15,15]  # 20 would require 10 cash at party 0 net
    # Cross-check exact methods against independent recursive exhaustive path search.
    def brute(e,n,cash,bilateral):
        from functools import lru_cache
        @lru_cache(None)
        def visit(mask):
            best=0; rem=((1<<len(e))-1)^mask; sub=rem
            while sub:
                ix=[i for i in range(len(e)) if sub>>i&1]
                legal=len(ix)==1 or (bilateral and len({tuple(sorted(e[i][:2])) for i in ix})==1)
                if legal and min(apply([cash]*n,e,mask|sub)[0])>=0:
                    best=max(best,sum(e[i][2] for i in ix)+visit(mask|sub))
                sub=(sub-1)&rem
            return best
        return visit(0)
    r=random.Random(717)
    for _ in range(30):
        e=[]
        for j in range(6):
            a,b=r.sample(range(4),2); e.append((a,b,r.randint(1,8)))
        cash=r.randint(0,8); g,p,m=exact(e,4,cash)
        assert g==brute(e,4,cash,False) and p==brute(e,4,cash,True)
        assert m==check([cash]*4,e,optimum([cash]*4,e))


def main():
    selftest(); rows=[]
    for design,fn in [('cycle',fixture),('random',random_fixture)]:
        for seed in range(SEEDS):
            original,unavailable=fn(seed); total=sum(x[2] for x in original)
            for shock in (0,1):
                e=[x for x in original if not shock or unavailable not in x[:2]]
                eligible=sum(x[2] for x in e); space=state_space(e,N)
                for cash in (0,5,15,30):
                    g,p,m=exact(e,N,cash,space)
                    assert 0<=g<=p<=m<=eligible<=total
                    assert g>=check([cash]*N,e,local([cash]*N,e,1))
                    assert p>=check([cash]*N,e,local([cash]*N,e,2))
                    rows.append(dict(design=design,seed=seed,cash_per_party=cash,unavailable_party=shock,original_value=total,eligible_value=eligible,gross=g,bilateral=p,multilateral=m))
    base=Path(__file__).parent
    def write(name,rs):
        with (base/name).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=rs[0]);w.writeheader();w.writerows(rs)
    write('exact_results.csv',rows); summary=[]
    for design,cash,shock in itertools.product(('cycle','random'),(0,5,15,30),(0,1)):
        rs=[r for r in rows if (r['design'],r['cash_per_party'],r['unavailable_party'])==(design,cash,shock)]
        s=dict(design=design,cash_per_party=cash,unavailable_party=shock)
        for k in ('eligible_value','gross','bilateral','multilateral'):
            s[k+'_pct_original']=round(100*statistics.mean(r[k]/r['original_value'] for r in rs),2)
        for k in ('gross','bilateral','multilateral'):
            s[k+'_pct_eligible']=round(100*statistics.mean(r[k]/r['eligible_value'] for r in rs if r['eligible_value']),2)
        summary.append(s)
    write('exact_summary.csv',summary)
    # Compare all upper-bound values with independently rerun prior data.
    for design,name in [('cycle','results.csv'),('random','sensitivity_results.csv')]:
        old={(int(r['seed']),int(r['cash_per_party']),int(r['unavailable_party'])):int(r['multilateral']) for r in csv.DictReader((base/name).open())}
        for r in rows:
            if r['design']==design: assert r['multilateral']==old[r['seed'],r['cash_per_party'],r['unavailable_party']]
    print(f'{len(rows)} scenarios; exact baseline checks, recursive cross-checks and original multilateral comparisons passed.')
if __name__=='__main__': main()
