const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const make = (props={}) => ({hidden:false,attrs:{},...props,setAttribute(k,v){this.attrs[k]=v},removeAttribute(k){delete this.attrs[k]},addEventListener(k,v){this[k]=v}});
const filters=make({hidden:true});
const projects=['product automation','automation','automation','automation','systems','systems'].map(category=>make({dataset:{category}}));
const buttons=['all','product','automation','systems'].map(filter=>make({dataset:{filter}}));
const names=['Overview','Projects','Releases','Playbook','Lab','Résumé','Connect'];
const ids=['overview','projects','releases','playbook','lab','resume','connect'];
const links=ids.map((id,i)=>make({hash:'#'+id,lastChild:{textContent:names[i]},getAttribute(){return this.hash}}));
let pos=0;
const sections=ids.map((id,i)=>({id,getBoundingClientRect(){return {top:i*1000-pos}}}));
const status=make(),current=make();
const win=make({innerWidth:1440,innerHeight:900,scrollY:0,requestAnimationFrame(cb){cb()}});
const doc={documentElement:{scrollHeight:7000},querySelector(s){return s==='.filters'?filters:sections.find(s2=>'#'+s2.id===s)},querySelectorAll(s){return s==='.project-card'?projects:s==='[data-filter]'?buttons:s==='.nav-link'?links:[]},getElementById(s){return s==='filter-status'?status:current}};
vm.runInNewContext(fs.readFileSync(require('node:path').join(__dirname,'../assets/app.js'),'utf8'),{document:doc,window:win});
assert.equal(filters.hidden,false);
assert.equal(current.textContent,'Overview');
for (const [i,count] of [[1,1],[2,4],[3,2],[0,6]]) {
 filters.click({target:{closest(){return buttons[i]}}});
 assert.equal(projects.filter(c=>!c.hidden).length,count);
 assert.equal(buttons.filter(b=>b.attrs['aria-pressed']==='true').length,1);
}
links[2].click(); assert.equal(current.textContent,'Releases');
pos=4500;win.scrollY=4500;win.scroll();assert.equal(current.textContent,'Lab');
console.log('PASS filter state, counts, accessible pressed states, navigation labels and scroll selection (mock DOM)');
