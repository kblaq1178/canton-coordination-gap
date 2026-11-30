"""Generate publication graphics from exact_summary.csv; requires matplotlib."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
P=Path(__file__).parent; out=P/'figures'; out.mkdir(exist_ok=True)
rows=list(csv.DictReader((P/'exact_summary.csv').open()))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#172b3a','text.color':'#172b3a','xtick.color':'#172b3a','ytick.color':'#172b3a','figure.facecolor':'white','axes.facecolor':'white'})
colors=['#557185','#b46b32','#176b66']; methods=['gross','bilateral','multilateral']; names=['Gross','Bilateral','Multilateral']
def get(d,c,s): return next(r for r in rows if (r['design'],int(r['cash_per_party']),int(r['unavailable_party']))==(d,c,s))
def save(fig,name):
    fig.savefig(out/name,dpi=180,bbox_inches='tight',facecolor='white'); plt.close(fig)
def axstyle(ax):
    ax.set_ylim(0,105); ax.yaxis.set_major_formatter(PercentFormatter(100)); ax.grid(axis='y',alpha=.2); ax.set_axisbelow(True)
fig,axes=plt.subplots(1,2,figsize=(12,5),sharey=True)
for ax,d,t in zip(axes,['cycle','random'],['Cycle-enriched obligations','Random obligations']):
    for m,n,c in zip(methods,names,colors): ax.plot([0,5,15,30],[float(get(d,x,0)[m+'_pct_original']) for x in [0,5,15,30]],marker='o',lw=2.5,label=n,color=c)
    axstyle(ax);ax.set_title(t,loc='left',fontweight='bold');ax.set_xlabel('Starting cash per institution (units)');ax.set_xticks([0,5,15,30])
axes[0].set_ylabel('Original obligation value discharged');fig.legend(*axes[0].get_legend_handles_labels(),loc='upper center',bbox_to_anchor=(.5,.91),ncol=3,frameon=False)
fig.suptitle('01 / The coordination advantage shrinks as liquidity rises',x=.07,ha='left',fontweight='bold',fontsize=18);fig.subplots_adjust(top=.76,bottom=.19,wspace=.15);fig.text(.07,.035,'Synthetic model • 100 graphs per design • all institutions available • exact scheduling',fontsize=10);save(fig,'01_liquidity.png')
fig,ax=plt.subplots(figsize=(10,5.3)); x=np.arange(3); w=.34
for i,(d,label,c) in enumerate([('cycle','Cycle-enriched','#176b66'),('random','Random obligations','#9bb3bf')]):
    vals=[float(get(d,5,0)[m+'_pct_original']) for m in methods];bars=ax.bar(x+(i-.5)*w,vals,w,label=label,color=c);ax.bar_label(bars,labels=[f'{v:.1f}%' for v in vals],padding=3,fontsize=11)
axstyle(ax);ax.set_ylim(0,80);ax.set_xticks(x,names);ax.set_ylabel('Original obligation value discharged');ax.legend(frameon=False,loc='upper left');fig.suptitle('02 / The shape of obligations changes the result',x=.10,ha='left',fontweight='bold',fontsize=18);fig.subplots_adjust(top=.85,bottom=.15);fig.text(.10,.025,'Synthetic model • 5 starting cash units per institution • all institutions available',fontsize=10);save(fig,'02_topology.png')
fig,ax=plt.subplots(figsize=(10,5.5)); categories=['Eligible / original','Discharged / original','Discharged / eligible']; x=np.arange(3)
for i,(s,label,c) in enumerate([(0,'All available','#176b66'),(1,'One unavailable','#9bb3bf')]):
    r=get('cycle',5,s);vals=[float(r[k]) for k in ['eligible_value_pct_original','multilateral_pct_original','multilateral_pct_eligible']];bars=ax.bar(x+(i-.5)*w,vals,w,label=label,color=c);ax.bar_label(bars,labels=[f'{v:.1f}%' for v in vals],padding=3,fontsize=11)
axstyle(ax);ax.set_ylim(0,115);ax.set_xticks(x,categories);ax.set_ylabel('Mean per-network percentage');ax.legend(frameon=False,loc='upper right');fig.suptitle('03 / Missing participation changes eligibility and execution',x=.10,ha='left',fontweight='bold',fontsize=17);fig.subplots_adjust(top=.85,bottom=.15);fig.text(.10,.025,'Cycle-enriched synthetic networks • 5 starting cash units • multilateral upper bound',fontsize=10);save(fig,'03_availability.png')
