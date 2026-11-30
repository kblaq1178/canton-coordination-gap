"""Sensitivity test: same model, random obligations without planted cycles."""
import csv, random, statistics
from pathlib import Path
from study import N, SEEDS, check, local, optimum, selftest

def main():
    selftest(); rows=[]
    for seed in range(SEEDS):
        r=random.Random(seed); edges=[]
        for _ in range(12):
            a,b=r.sample(range(N),2); edges.append((a,b,r.randint(5,20)))
        r.shuffle(edges); unavailable=r.randrange(N); total=sum(e[2] for e in edges)
        for cash in (0,5,15,30):
            for shock in (0,1):
                b=[cash]*N; e=[x for x in edges if not shock or unavailable not in x[:2]]
                g=check(b,e,local(b,e,1)); p=check(b,e,local(b,e,2)); m=check(b,e,optimum(b,e)); eligible=sum(x[2] for x in e)
                assert m>=max(g,p) and m<=eligible<=total
                rows.append(dict(seed=seed,cash_per_party=cash,unavailable_party=shock,original_value=total,eligible_value=eligible,gross=g,bilateral=p,multilateral=m))
    base=Path(__file__).parent
    with (base/'sensitivity_results.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    summary=[]
    for cash in (0,5,15,30):
        for shock in (0,1):
            x=[r for r in rows if r['cash_per_party']==cash and r['unavailable_party']==shock]
            s=dict(cash_per_party=cash,unavailable_party=shock)
            for name in ('eligible_value','gross','bilateral','multilateral'):
                s[name+'_pct_original']=round(100*statistics.mean(r[name]/r['original_value'] for r in x),2)
            summary.append(s);print(s)
    with (base/'sensitivity_summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=summary[0]);w.writeheader();w.writerows(summary)
    print(f'{len(rows)} scenario-runs; invariants passed.')
if __name__=='__main__': main()
