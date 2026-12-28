// Exact integer threshold replay. No closed-form recurrence used to generate b.
"use strict";
const limit=177146, b=[0,1];
for(let n=2;n<=limit;n++){
  let rem=b[n-1],x=n-1;
  const seen=new Map();
  while(rem){
    if(seen.has(x)){
      const period=seen.get(x)-rem;
      if(period) rem%=period;
      if(!rem) break;
    }
    seen.set(x,rem);
    x=n-b[x]; rem--;
  }
  b[n]=x;
}
const literal=[0,1];
for(let n=2;n<=2048;n++){
  let x=n-1;
  for(let j=0;j<literal[n-1];j++)x=n-literal[x];
  literal[n]=x;
  if(x!==b[n]) throw Error("literal mismatch "+n);
}
const count=[0];let s=1;
for(let n=1;n<=limit;n++){
  while(n>=9*s)s*=3;
  const expected=n%2===1&&4*s<n&&n<6*s;
  if((2*b[n]<n)!==expected)throw Error("threshold mismatch "+n);
  count[n]=count[n-1]+(expected?1:0);
}
let scales=0;
for(let a=1;6*a<=limit+1;a*=3){
  for(const [N,v] of [[3*a,(a-1)/2],[4*a,(a-1)/2],[6*a,(3*a-1)/2]])
    if(count[N-1]!==v)throw Error("cutoff mismatch "+N);
  scales++;
}
console.log(JSON.stringify({actual_values:limit,literal_values:2048,cutoff_scales:scales,below_half:count[limit]}));
