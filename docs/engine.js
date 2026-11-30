/* Exact finite-state solver for indivisible cash obligations. Synthetic model. */
(function (root) {
  'use strict';
  function solve(edges, balances) {
    if (!Array.isArray(edges) || edges.length > 12 || !Array.isArray(balances) || !balances.length || balances.some(x=>!Number.isSafeInteger(x)||x<0)) throw Error('Invalid scenario');
    const n=balances.length, size=1<<edges.length, val=new Float64Array(size), feasible=new Uint8Array(size), delta=Array.from({length:size},()=>new Float64Array(n)), groups=new Map();
    feasible[0]=1;
    edges.forEach(([a,b,v],i)=>{if(!Number.isInteger(a)||!Number.isInteger(b)||a<0||b<0||a>=n||b>=n||a===b||!Number.isSafeInteger(v)||v<=0||v>1000000000)throw Error('Invalid obligation'); const k=[Math.min(a,b),Math.max(a,b)].join(':');groups.set(k,(groups.get(k)||0)|(1<<i));});
    let multi=0;
    for(let m=1;m<size;m++){const bit=m&-m,i=31-Math.clz32(bit),p=m^bit,[a,b,v]=edges[i];delta[m].set(delta[p]);delta[m][a]-=v;delta[m][b]+=v;val[m]=val[p]+v;feasible[m]=Number(delta[m].every((x,j)=>x+balances[j]>=0));if(feasible[m]&&val[m]>val[multi])multi=m;}
    const gross=edges.map((_,i)=>1<<i), bilateral=[];
    for(const g of groups.values())for(let s=g;s;s=(s-1)&g)bilateral.push(s);
    function reach(batches){const seen=new Uint8Array(size), prev=new Int32Array(size), step=new Int32Array(size);seen[0]=1;let best=0;for(let m=0;m<size;m++){if(!seen[m])continue;if(val[m]>val[best])best=m;for(const b of batches){if(m&b)continue;const next=m|b;if(feasible[next]&&!seen[next]){seen[next]=1;prev[next]=m;step[next]=b;}}}let path=[];for(let m=best;m;m=prev[m])path.unshift(step[m]);return {mask:best,path};}
    function detail(mask,path){return {value:val[mask],mask,path,balances:Array.from(delta[mask],(x,j)=>x+balances[j])};}
    const g=reach(gross),b=reach(bilateral);
    return {gross:detail(g.mask,g.path),bilateral:detail(b.mask,b.path),multilateral:detail(multi,multi?[multi]:[])};
  }
  if(typeof module!=='undefined'&&module.exports)module.exports={solve};else root.SettlementEngine={solve};
})(typeof globalThis!=='undefined'?globalThis:this);
