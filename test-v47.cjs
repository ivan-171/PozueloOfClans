const assert=require('node:assert/strict'),fs=require('fs');
let t=fs.readFileSync(__dirname+'/template.html','utf8'),a=t.indexOf('function makeSaveGate('),b=t.indexOf('function saveBlocked(',a);
const make=new Function(t.slice(a,b)+';return makeSaveGate')();
let checked=0;
for(let n=0;n<1000;n++){
 let now=n*100000,raw=JSON.stringify({schema:1,cups:60+n,active:{time:2}}),key='test',map=new Map([[key,raw]]),store={getItem:k=>map.get(k)??null,setItem:(k,v)=>map.set(k,v),removeItem:k=>map.delete(k)};
 let errA=[],errB=[];let A=make(store,key,'a',()=>now,x=>errA.push(x));assert.equal(A.initial,raw);assert(A.check());let B=make(store,key,'b',()=>now,x=>errB.push(x));assert(!B.check());assert.deepEqual(errB,['owner']);assert(!B.write('oops'));assert.equal(store.getItem(key),raw);
 now+=6000;assert(A.check());const next=JSON.stringify({schema:1,cups:61+n,active:{time:3}});assert(A.write(next));assert.equal(store.getItem(key),next);A.release();
 let C=make(store,key,'c',()=>now,()=>{});assert(C.check());assert.equal(C.initial,next);assert(C.write('after'));assert(!A.check());assert.deepEqual(errA,['changed']);assert(!A.write(raw));assert.equal(store.getItem(key),'after');
 C.release();let errD=[],D=make(store,key,'d',()=>now,x=>errD.push(x));assert(D.check());store.setItem(key,'legacy');D.changed({key});assert(D.blocked());assert.deepEqual(errD,['changed']);assert(!D.write('after'));assert.equal(store.getItem(key),'legacy');D.release();
 let E=make(store,key,'e',()=>now,()=>{});assert(E.check());now+=16000;let F=make(store,key,'f',()=>now,()=>{});assert(F.check());assert(!E.check());E.release();assert(F.check());assert(F.write('final'));assert.equal(store.getItem(key),'final');checked++;
}
let fail=make({getItem(){throw Error()}},'x','a',()=>0,()=>{});assert(!fail.check());assert(!fail.write('bad'));
console.log('PASS',checked,'dual-tab conflict, stale save, legacy write, lease expiry and release traces');
