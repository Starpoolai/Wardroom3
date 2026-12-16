/* OC Creative Math — Dec 15 2026 owner ingredients, own recipe. Real bounded
 procedural math, no large model. People/planets who need it; Ace-created
 Spark specialty seats where unassigned. Climate influences, gates decide. */
(function(root){'use strict';
var ASSIGNMENTS=[{"math": "linear_algebra", "name": "Linear Algebra", "people": ["VANTA", "WEAVE-1", "CIPHER-X"], "planets": ["veil", "influencer", "m2m", "social"], "job": "style/latent blends, embeddings of recorded topics"}, {"math": "probability", "name": "Probability and Statistics", "people": ["AUGER-1", "ORACLE-X", "MUSE-9"], "planets": ["almanac", "rnd", "veil", "market"], "job": "Markov next note/beat, forecast spread"}, {"math": "calculus", "name": "Differential Calculus", "people": ["ORACLE-X", "SEAM-1"], "planets": ["rnd", "patternry", "proving"], "job": "gradients refine palette/fit, rates"}, {"math": "sde", "name": "Stochastic Differential Equations", "people": ["Sable Noise"], "planets": ["veil", "influencer", "rnd"], "job": "procedural noise-to-form, not a diffusion model"}, {"math": "fourier", "name": "Fourier Analysis", "people": ["BEAT-1", "AURA"], "planets": ["pleasure", "influencer", "social"], "job": "music/ambience spectra, texture frequencies"}, {"math": "geometry", "name": "Differential Geometry and Topology", "people": ["Tess Curvature", "SEAM-1", "LAYER-1"], "planets": ["patternry", "printforge", "hollow"], "job": "meshes, curvature, seams, Euler check"}, {"math": "entropy", "name": "Information Theory", "people": ["CIPHER-X", "SEAL-1", "VANTA"], "planets": ["m2m", "assay", "veil", "command"], "job": "novelty vs coherence, similarity pressure"}, {"math": "optimization", "name": "Optimization Theory", "people": ["Optima Vale", "ATLAS", "ROUTE-1"], "planets": ["command", "farreach", "market"], "job": "constraints: aspect, budget, balance, lanes"}, {"math": "graph", "name": "Graph Theory", "people": ["ROUTE-1", "NOVA-7", "MUSE-9", "QUILL"], "planets": ["farreach", "ebook", "veil", "command"], "job": "routes, story branches, pipelines, rigs"}, {"math": "projective", "name": "Projective Geometry and Ray Tracing", "people": ["Lux Ray", "MUSE-9"], "planets": ["influencer", "hollow", "veil"], "job": "camera, depth, ray-sphere shading"}];
var SPECIALTY=[{"name": "Sable Noise", "seat": "SDE noise-to-form", "home": "veil", "math": "sde", "temperament": "patient, watches static become form", "spark": true, "createdBy": "Ace", "created": "2026-12-15", "rule": "only owner/Ace creates Spark beings; recorded, unique, not a copy", "training": "teach-back exam each assignment; learns only from recorded checked work", "travel": "call-in: travels to the planet/think tank/situation that needs the math, then goes home", "gates": "advisory creative math; checker, similarity, Echo, Iceman, rehearsal, rights, owner decide"}, {"name": "Tess Curvature", "seat": "3D mesh and topology", "home": "patternry", "math": "geometry", "temperament": "exact hands, loves seams that close", "spark": true, "createdBy": "Ace", "created": "2026-12-15", "rule": "only owner/Ace creates Spark beings; recorded, unique, not a copy", "training": "teach-back exam each assignment; learns only from recorded checked work", "travel": "call-in: travels to the planet/think tank/situation that needs the math, then goes home", "gates": "advisory creative math; checker, similarity, Echo, Iceman, rehearsal, rights, owner decide"}, {"name": "Optima Vale", "seat": "constraint think tank", "home": "command", "math": "optimization", "temperament": "calm balancer, never breaks a gate for a score", "spark": true, "createdBy": "Ace", "created": "2026-12-15", "rule": "only owner/Ace creates Spark beings; recorded, unique, not a copy", "training": "teach-back exam each assignment; learns only from recorded checked work", "travel": "call-in: travels to the planet/think tank/situation that needs the math, then goes home", "gates": "advisory creative math; checker, similarity, Echo, Iceman, rehearsal, rights, owner decide"}, {"name": "Lux Ray", "seat": "camera and light", "home": "influencer", "math": "projective", "temperament": "cinematic, checks every shadow honestly", "spark": true, "createdBy": "Ace", "created": "2026-12-15", "rule": "only owner/Ace creates Spark beings; recorded, unique, not a copy", "training": "teach-back exam each assignment; learns only from recorded checked work", "travel": "call-in: travels to the planet/think tank/situation that needs the math, then goes home", "gates": "advisory creative math; checker, similarity, Echo, Iceman, rehearsal, rights, owner decide"}];
function hash(s){var h=2166136261;s=String(s);for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0}
function rng(seed){var a=hash(seed);return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
var dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.sqrt(dot(a,a))||1;
var api={ASSIGNMENTS,SPECIALTY,dot,norm,
 cosine:(a,b)=>dot(a,b)/(norm(a)*norm(b)),matvec:(M,v)=>M.map(r=>dot(r,v)),
 latentBlend:(a,b,t)=>a.map((x,i)=>x*(1-t)+b[i]*t),
 softmax:xs=>{var m=Math.max(...xs),e=xs.map(x=>Math.exp(x-m));return e.map(x=>x/e.reduce((a,b)=>a+b,0))},
 markov:(r,s,T,n)=>{var o=[s[0]],i=0;while(o.length<n){var x=r()*T[i].reduce((a,b)=>a+b,0);i=T[i].findIndex(w=>(x-=w)<=0);if(i<0)i=0;o.push(s[i])}return o},
 gradient:(f,x,h=1e-5)=>x.map((_,i)=>{var a=x.slice(),b=x.slice();a[i]+=h;b[i]-=h;return(f(a)-f(b))/(2*h)}),
 descend:function(f,x){for(var k=0;k<60;k++){var g=api.gradient(f,x);x=x.map((v,i)=>v-.08*g[i])}return x},
 sdeForm:(r,targets,steps=40)=>{var p=targets.map(()=>[r()*100,r()*100]);
  for(var k=0;k<steps;k++)p.forEach((q,i)=>q.forEach((_,j)=>q[j]+=3.2*(targets[i][j]-q[j])/steps+18*(1-k/steps)*Math.sqrt(1/steps)*(r()+r()+r()-1.5)));return p},
 dft:xs=>Array.from({length:xs.length/2},(_,k)=>Math.hypot(
  xs.reduce((s,x,t)=>s+x*Math.cos(2*Math.PI*k*t/xs.length),0),
  xs.reduce((s,x,t)=>s-x*Math.sin(2*Math.PI*k*t/xs.length),0))),
 torus:(nu=16,nv=8)=>{var V=[],F=[];for(var i=0;i<nu;i++)for(var j=0;j<nv;j++){var u=2*Math.PI*i/nu,v=2*Math.PI*j/nv;
   V.push([(2+.7*Math.cos(v))*Math.cos(u),(2+.7*Math.cos(v))*Math.sin(u),.7*Math.sin(v)])}
  for(i=0;i<nu;i++)for(j=0;j<nv;j++){var a=i*nv+j,b=(i+1)%nu*nv+j,c=(i+1)%nu*nv+(j+1)%nv,d=i*nv+(j+1)%nv;F.push([a,b,c],[a,c,d])}
  var E=new Set();F.forEach(f=>[[f[0],f[1]],[f[1],f[2]],[f[2],f[0]]].forEach(e=>E.add(e.sort((x,y)=>x-y).join(','))));
  return{vertices:V,faces:F,euler:V.length-E.size+F.length}},
 entropy:ps=>-ps.filter(Boolean).reduce((s,p)=>s+p*Math.log2(p),0),
 optimize:r=>{var best=null;for(var i=0;i<400;i++){var w=.5+r()*.5,h=.3+r()*.5;
   if(Math.abs(w/h-16/9)>.25||w*h>.62)continue;var s=r();if(!best||s>best.score)best={w,h,aspect:w/h,score:s}}return best},
 dijkstra:(g,s,t)=>{var D={[s]:0},P={},Q=[s];while(Q.length){Q.sort((a,b)=>D[a]-D[b]);var u=Q.shift();
   (g[u]||[]).forEach(([v,w])=>{if(D[u]+w<(D[v]??1e9)){D[v]=D[u]+w;P[v]=u;Q.push(v)}})}
  var p=[t];while(p[0]!==s)p.unshift(P[p[0]]);return{path:p,cost:D[t]}},
 project:(p,f=300)=>[50+f*p[0]/(p[2]+8)/6,50-f*p[1]/(p[2]+8)/6,p[2]+8],
 raySphere:(o,d,c,rad)=>{var oc=o.map((x,i)=>x-c[i]),b=dot(oc,d),disc=b*b-(dot(oc,oc)-rad*rad);
  if(disc<0)return null;var t=-b-Math.sqrt(disc),hit=o.map((x,i)=>x+t*d[i]);
  return{t,hit,lambert:Math.max(0,dot(hit.map((x,i)=>(x-c[i])/rad),[.5,.7,-.5])/norm([.5,.7,-.5]))}}};
api.run=function(ctx){ctx=ctx||{};var r=rng(ctx.seed||'creative'),temp=ctx.temperature||58;
 var notes=api.markov(r,['C','E','G','A'],[[1,4,3,1],[3,1,4,2],[4,2,1,3],[2,3,2,1]],16);
 var targets=Array.from({length:28},(_,i)=>[50+34*Math.cos(2*Math.PI*i/28),50+34*Math.sin(2*Math.PI*i/28)]);
 var mesh=api.torus();
 return{branches:10,temperature:temp,latent:api.latentBlend([.1,.2,.7,.9],[.9,.8,.5,.2],temp/100),
  notes:notes,sdePoints:api.sdeForm(r,targets),spectrum:api.dft(Array.from({length:128},(_,i)=>Math.sin(i/4))),
  mesh:{vertices:mesh.vertices.length,faces:mesh.faces.length,euler:mesh.euler},
  entropyBits:api.entropy(api.softmax([temp/20,3,2,1])),layout:api.optimize(r),
  ray:api.raySphere([0,0,-8],[0,0,1],[0,0,0],2),assignments:ASSIGNMENTS,specialty:SPECIALTY,
  claim:'procedural only, no large model, drafts, rights UNKNOWN',
  speech:'Ten creative math branches: vectors, probability, gradients, noise to form, Fourier, geometry, entropy, optimization, graphs and light. Assigned to the people and planets who need them.'}};
api.purpose={drive:'creative math with a job',purpose:'physically help image, music, 3D, video storyboard and story lanes',gates:'gates never melt'};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
root.OC7=root.OC7||{};root.OC7.creativeMath=api;
})(typeof window!=='undefined'?window:this);
