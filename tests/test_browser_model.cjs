'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'../demo/standalone.html'),'utf8');
const model=html.match(/<script id="model">([\s\S]*?)<\/script>/)[1];
const context=vm.createContext({});vm.runInContext(model,context);const M=context.SensingModel;
const close=(a,b,tol=1e-10)=>assert.ok(Math.abs(a-b)<=tol,`${a} versus ${b}`);
const grid=[];
for(let n=1;n<=10;n++)for(const V of [0,.2,.5,.95,1])for(const epsilon of [.005,.05,.12]){const r=M.run({n,V,epsilon,shots:100,seed:42});close(r.observed,M.fisher(Math.PI/(2*n),n,V));close(r.finite,((M.probability(r.midfringe+epsilon,n,V)-M.probability(r.midfringe-epsilon,n,V))/epsilon)**2);assert.ok(r.curve.every(a=>a.fisher>=0&&a.fisher<=r.ideal+1e-10));for(const row of r.counts){assert.ok(row.plus>=0&&row.plus<=100);assert.ok(Number.isInteger(row.plus));}grid.push({n,V,epsilon,observed:r.observed,finite:r.finite,curve:r.curve});}
const r=M.run(M.defaults);close(r.observed,9);close(r.ideal,36);assert.equal(r.totalShots,80000);assert.equal(JSON.stringify(r),JSON.stringify(M.run(M.defaults)));assert.notEqual(JSON.stringify(r.counts),JSON.stringify(M.run({...M.defaults,seed:43}).counts));assert.throws(()=>M.run({...M.defaults,V:1.1}));assert.throws(()=>M.run({...M.defaults,n:2.5}));assert.throws(()=>M.run({...M.defaults,epsilon:0}));assert.throws(()=>M.run({...M.defaults,shots:100001}));const dark=M.run({...M.defaults,V:0,shots:100000});close(dark.observed,0);assert.equal(dark.inferred,null);
if(process.argv.includes('--grid'))process.stdout.write(JSON.stringify(grid));else console.log('PASS 150 parameter combinations, curve bounds, deterministic sampling, zero visibility, and invalid input handling');
