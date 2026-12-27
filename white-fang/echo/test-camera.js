// Synthetic frames only. A failed replacement must preserve the visible pixels.
const fs=require('node:fs'),assert=require('node:assert/strict')
const cams={},objects=new Map(),labels={},panes={}
const say=(key,val)=>labels[key]=val
function canvas(){
 return {dataset:{},getContext(){return this},
 drawImage(img){this.color=img.color},
 getImageData(){if(this.color==='broken')throw Error('decode');return {data:new Uint8Array(320*144*4)}},
 fillRect(){}}
}
const document={createElement:canvas},$=key=>panes[key]??=canvas()
const camera=new Function('document','$','say','cams','objects',
 fs.readFileSync(__dirname+'/camera.js','utf8')+';return camera')(document,$,say,cams,objects)
function frame(k,asset,status='OK'){
 const id='CLOARKS '+k+' plane'
 objects.set(id,{asset,mesh:{material:{map:{image:{width:16,height:9,color:asset}}}}})
 camera({objects:[{id,asset,kind:'image'}],captured_unix:Date.now()/1000,['camera_'+k]:status},k)
}
frame('A','red');frame('B','blue')
frame('A','black','HTTP 503')
assert.equal($('scA').color,'red')
assert.match(labels.syA,/Held/)
assert.equal($('scB').dataset.frame,'fresh')
assert.throws(()=>frame('A','broken'))
assert.equal($('scA').color,'red')
frame('A','green')
assert.equal($('scA').color,'green')
assert.equal($('scA').dataset.frame,'fresh')
cams.A.t-=6000
frame('A','green')
assert.equal($('scA').dataset.frame,'held')
console.log('PASS: independent frames, 503, failed read, recovery and age')
