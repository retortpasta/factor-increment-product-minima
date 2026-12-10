// Variable-depth search, exact BigInt. No imports from solve.py.
'use strict';
const data = require('./data.json');
const product = f => f.reduce((p,x)=>p*BigInt(x),1n);
function run(K,U) {
  let nodes = 0; const hits = [], prefix = [];
  function walk(m,budget,p,q) { // remaining ratio p/q > 1
    ++nodes;
    const d = p-q;
    if (q%d===0n) {
      const z=q/d;
      if (z>=m && z<=budget) hits.push(prefix.concat(Number(z)));
    }
    // Count all ways that require at least two further factors.
    for (let a=m; a*a<=budget; ++a) {
      let h=0n;
      for (let t=budget; t>=a; t/=a) ++h;
      if (q*(a+1n)**h < p*a**h) break;
      const pp=p*a, qq=q*(a+1n);
      if (pp<=qq) continue;
      prefix.push(Number(a)); walk(a,budget/a,pp,qq); prefix.pop();
    }
  }
  walk(2n,U,K,1n); return [hits,nodes];
}
if(require.main===module) {
 for(const [k,v] of Object.entries(data)) {
  // Witness factors and bounds fit below 2^53.
  if(!Number.isSafeInteger(v.bound)) throw Error('input exceeds safe integer');
  const [f,n]=run(BigInt(k),BigInt(v.bound));
  const keys=xs=>xs.map(x=>x.join(',')).sort().join(';');
  if(keys(f)!==keys(v.factorizations)) throw Error('wrong solution set: '+k);
  for(const x of f) if(product(x)!==BigInt(v.bound)||product(x.map(i=>i+1))!==BigInt(k)*product(x)) throw Error('bad witness');
  console.log(k+': '+f.length+' multiset(s); '+n+' nodes');
 }
}
module.exports={run};
