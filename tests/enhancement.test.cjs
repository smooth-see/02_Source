const {test}=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const source=fs.readFileSync(require('node:path').join(__dirname,'../site/assets/app.js'),'utf8');
function element(dataset={}) {
 const attrs={}; const events={};const classes=new Set();
 return {dataset,hidden:false,hash:'',textContent:'',attrs,events,focused:false,
 setAttribute(k,v){attrs[k]=v},getAttribute(k){return attrs[k]??null},
 addEventListener(k,f){events[k]=f},focus(){this.focused=true},
 classList:{add(k){classes.add(k)},remove(k){classes.delete(k)},contains(k){return classes.has(k)},toggle(k,v){if(v)classes.add(k);else classes.delete(k)}},
 querySelectorAll(){return []}};
}
function setup({partial=false}={}) {
 const menu=element(),nav=element(),root=element(),filters=element(),status=element({suffix:'projects shown'});
 const languageLinks=[element({language:'en'}),element({language:'kk'}),element({language:'ru'}),element({language:'ka'})];
 const navLinks=[element(),element()];nav.querySelectorAll=()=>navLinks;
 const buttons=['all','software','ai'].map(filter=>element({filter})); filters.querySelectorAll=()=>buttons;
 const cards=['software','software','ai','ai'].map(category=>element({category}));
 const events={}; const doc={documentElement:root,addEventListener(k,f){events[k]=f},
 querySelector(s){return partial?null:({'.menu-toggle':menu,'#mobile-nav':nav,'.filters':filters,'#filter-status':status}[s]||null)},
 querySelectorAll(s){return s==='[data-language]'?languageLinks:s==='.project'?cards:[]}};
 const win={location:{hash:'#projects'}};
 Object.defineProperty(win,'localStorage',{get(){throw Error('storage denied')}});
 vm.runInNewContext(source,{document:doc,window:win});
 return {menu,nav,root,filters,status,languageLinks,navLinks,buttons,cards,events,win};
}
test('T-08a Software filter shows exactly software cards',()=>{let x=setup();x.buttons[1].events.click();assert.deepEqual(x.cards.map(c=>c.hidden),[false,false,true,true]);assert.equal(x.buttons[1].attrs['aria-pressed'],'true');assert.equal(x.status.textContent,'2 projects shown')});
test('T-08b AI filter shows exactly AI cards',()=>{let x=setup();x.buttons[2].events.click();assert.deepEqual(x.cards.map(c=>c.hidden),[true,true,false,false])});
test('T-08c All filter restores four and resets pressed state',()=>{let x=setup();x.buttons[1].events.click();x.buttons[0].events.click();assert.ok(x.cards.every(c=>!c.hidden));assert.equal(x.status.textContent,'4 projects shown');assert.equal(x.buttons[1].attrs['aria-pressed'],'false')});
test('T-09a Menu toggles ARIA and visual class together',()=>{let x=setup();x.menu.events.click();assert.equal(x.menu.attrs['aria-expanded'],'true');assert.equal(x.nav.classList.contains('open'),true);x.menu.events.click();assert.equal(x.menu.attrs['aria-expanded'],'false')});
test('T-09b Escape closes menu and restores focus',()=>{let x=setup();x.menu.events.click();x.events.keydown({key:'Escape'});assert.equal(x.menu.attrs['aria-expanded'],'false');assert.equal(x.menu.focused,true)});
test('T-09c Navigation link closes the open mobile menu',()=>{let x=setup();x.menu.events.click();x.navLinks[0].events.click();assert.equal(x.nav.classList.contains('open'),false)});
test('T-06a Each language link keeps safe section context',()=>{let x=setup();for(let l of x.languageLinks){l.events.click();assert.equal(l.hash,'#projects')}});
test('T-06b Invalid hash is not copied',()=>{let x=setup();x.win.location.hash='#<script>';x.languageLinks[0].events.click();assert.equal(x.languageLinks[0].hash,'')});
test('T-15a Denied browser storage does not affect operation',()=>{assert.doesNotThrow(()=>{let x=setup();x.languageLinks[1].events.click();x.buttons[1].events.click()})});
test('T-15b Missing optional controls do not crash enhancement',()=>assert.doesNotThrow(()=>setup({partial:true})));
test('T-15c Enhanced root is applied only when menu controls exist',()=>{assert.equal(setup().root.classList.contains('enhanced'),true);assert.equal(setup({partial:true}).root.classList.contains('enhanced'),false)});

test('T-06c Language link clears stale context after current hash is removed',()=>{let x=setup();x.languageLinks[0].events.click();x.win.location.hash='';x.languageLinks[0].events.click();assert.equal(x.languageLinks[0].hash,'')});
