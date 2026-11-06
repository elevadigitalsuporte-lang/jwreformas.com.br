const { test } = require('node:test');
const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');

function setup(stored) {
 const handlers = {}; const scripts = []; const timers = []; let reloads = 0; const navigation = [];
 function el(dataset={}) { return { dataset, hidden:true, attrs:{}, classList:{remove(){},toggle(){},contains(){return false;}},setAttribute(k,v){this.attrs[k]=v;},getAttribute(k){return this.attrs[k];},focus(){},addEventListener(k,fn){this[k]=fn;}}; }
 const menu=el(), nav=el(), accept=el({consent:'accept'}), reject=el({consent:'reject'}), settings=el(), banner=el();
 banner.querySelector=()=>reject;
 const context={window:{dataLayer:[]},location:{pathname:'/pintura-predial/',assign:u=>navigation.push(u),reload:()=>reloads++},Date,JSON,setTimeout:fn=>timers.push(fn),localStorage:{getItem:()=>stored?JSON.stringify({accepted:stored==='accept',time:Date.now()}):null,setItem(){}},document:{querySelector:s=>({'.menu-toggle':menu,'#navigation':nav,'#consent':banner}[s]||null),querySelectorAll:s=>s==='[data-consent]'?[accept,reject]:s==='[data-privacy-settings]'?[settings]:[],addEventListener:(k,fn)=>handlers[k]=fn,createElement:()=>({}),head:{appendChild:x=>scripts.push(x)}}};
 vm.runInNewContext(fs.readFileSync(process.env.JW_SITE_SCRIPT || 'assets/site.js','utf8'),context);
 const click=()=>{let prevented=false; const link=el({service:'pintura-predial',location:'hero'}); link.href='https://wa.me/5551985383120?text=private';handlers.click({button:0,target:{closest:()=>link},preventDefault(){prevented=true;}});return prevented;};
 return {context,scripts,accept,reject,settings,banner,click,timers,navigation,get reloads(){return reloads;}};
}
test('default and refusal load no GTM; WhatsApp stays usable without tracking',()=>{
 const s=setup(); assert.equal(s.scripts.length,0); assert.equal(s.banner.hidden,false); s.reject.click(); assert.equal(s.click(),false); assert.equal(s.context.window.dataLayer.filter(e=>e.event==='whatsapp_click').length,0);
});
test('acceptance loads one container, sanitized event, callback and timeout navigate once',()=>{
 const s=setup();s.accept.click();s.accept.click();assert.equal(s.scripts.length,1);assert.match(s.scripts[0].src,/GTM-MM2R96B3/);assert.equal(s.click(),true);
 const event=s.context.window.dataLayer.find(e=>e.event==='whatsapp_click');assert.equal(event.service,'pintura-predial');assert.equal(event.cta_location,'hero');assert.equal(event.page_path,'/pintura-predial/');assert.doesNotMatch(JSON.stringify(event),/private|555198|text=/);event.eventCallback();s.timers.forEach(f=>f());assert.equal(s.navigation.length,1);
});
test('stored refusal persists and withdrawal unloads tags and stops events',()=>{
 const refused=setup('reject');assert.equal(refused.scripts.length,0);assert.equal(refused.banner.hidden,true);
 const s=setup('accept');assert.equal(s.scripts.length,1);s.reject.click();assert.equal(s.reloads,1);s.click();assert.equal(s.context.window.dataLayer.filter(e=>e.event==='whatsapp_click').length,0);
});
