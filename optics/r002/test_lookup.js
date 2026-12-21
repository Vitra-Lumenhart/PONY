const fs=require('fs'),vm=require('vm'),assert=require('assert');
const src=fs.readFileSync(process.argv[2]||'index.html','utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
const registry=new Map();const ctx={clearRect(){},beginPath(){},moveTo(){},lineTo(){},stroke(){},arc(){},fill(){},fillText(){}};
function make(tag){return {tag,children:[],value:'',width:960,height:540,textContent:'',append(...x){this.children.push(...x);for(let a of x){if(a.id)registry.set('#'+a.id,a)}},appendChild(x){this.append(x)},replaceChildren(){this.children=[]},getContext(){return ctx}}}
const doc={createElement:make,querySelector(id){if(!registry.has(id))registry.set(id,make(id));return registry.get(id)},getElementById(id){return doc.querySelector('#'+id)}};
vm.runInNewContext(src,{document:doc,Math,console});
if (!src.includes('S.frames')) {assert.equal(doc.querySelector('#rows').children.length,18);assert(doc.querySelector('#actual').textContent.startsWith('Sample 806 ')); console.log('Baseline viewer PASS: sample 806, 18 sites'); process.exit(0);}
const sel=doc.querySelector('#frame');assert.equal(sel.children.length,98);
for(let i=0;i<97;i++){sel.value=String(i);sel.onchange();assert.equal(doc.querySelector('#rows').children.length,20);assert(doc.querySelector('#actual').textContent.includes('/ 20'))}
console.log('DOM-stub test PASS: 97 selectable sequence frames, 20 emitter rows each');
const sample = doc.querySelector('#sample');
for (const n of [0, 806, 4095]) {
    sample.value = String(n);
    sample.onchange();
    assert(doc.querySelector('#actual').textContent.startsWith('Sample ' + n + ' '));
}
