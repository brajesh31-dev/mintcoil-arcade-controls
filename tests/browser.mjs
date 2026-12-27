import assert from 'node:assert/strict';
import {chromium} from 'playwright';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import {resolve,extname,sep} from 'node:path';
import {ITEMS,TARGET} from '../catalog.js';
const root=resolve('.'),types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.webp':'image/webp','.md':'text/plain'};
const server=createServer(async(req,res)=>{try{let p=resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname));if(p===root)p=resolve(root,'index.html');if(!p.startsWith(root+sep))throw Error('path');let b=await readFile(p);res.writeHead(200,{'content-type':types[extname(p)]||'application/octet-stream'});res.end(b)}catch{res.writeHead(404);res.end()}});
await new Promise(r=>server.listen(0,'127.0.0.1',r));const url='http://127.0.0.1:'+server.address().port;let browser;
const cases={
'mintcoil-shell-switch':async(c,p)=>{let b=c.getByRole('switch',{name:'Shell hatch'});await b.press('Space');assert.equal(await c.evaluate(e=>e.value),true);await p.waitForFunction(()=>{let v=document.querySelector('mintcoil-shell-switch').visualState;return v.position===1&&v.hinge===1&&v.toy===1});assert.equal(await p.locator('form').evaluate(f=>new FormData(f).get('value')),'true');await b.press('Space');await p.waitForFunction(()=>{let v=document.querySelector('mintcoil-shell-switch').visualState;return v.position===0&&v.hinge===0&&v.toy===0});assert.equal(await c.evaluate(e=>e.value),false);await b.press('Space');await b.press('Space');await p.waitForFunction(()=>{let v=document.querySelector('mintcoil-shell-switch').visualState;return v.position===0&&v.hinge===0&&v.toy===0});assert.equal(await c.evaluate(e=>e.value),false);let box=await b.boundingBox();let y=box.y+box.height*.65;await p.mouse.move(box.x+box.width*.19,y);await p.mouse.down();await p.mouse.move(box.x+box.width*.82,y,{steps:8});await p.mouse.up();assert.equal(await c.evaluate(e=>e.value),true);await p.waitForFunction(()=>document.querySelector('mintcoil-shell-switch').visualState.toy===1);await p.mouse.move(box.x+box.width*.8,y);await p.mouse.down();await p.mouse.move(box.x+box.width*.18,y,{steps:8});await p.mouse.up();assert.equal(await c.evaluate(e=>e.value),false);await p.waitForFunction(()=>{let v=document.querySelector('mintcoil-shell-switch').visualState;return v.position===0&&v.hinge===0&&v.toy===0})}

};
try{
 browser=await chromium.launch({headless:true});
 const widths=process.env.MINTCOIL_WIDTH?[+process.env.MINTCOIL_WIDTH]:[930,390,320],motions=process.env.MINTCOIL_MOTION?[process.env.MINTCOIL_MOTION]:['no-preference','reduce'];
 for(const width of widths)for(const motion of motions){
 let context=await browser.newContext({viewport:{width,height:850},reducedMotion:motion});let page=await context.newPage();let errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto(url);await page.waitForFunction(()=>document.querySelector('#grid').getAttribute('aria-busy')==='false');assert.equal(await page.locator('#count').textContent(),ITEMS.length+' / '+TARGET);assert.ok(await page.locator('#grid article').count());
 await page.getByRole('searchbox',{name:'SEARCH CONTROLS'}).fill('Shell Hatch Switch');await page.waitForFunction(()=>document.querySelector('#status').textContent==='1 matching controls');assert.equal(await page.locator('#grid article').count(),1);await page.getByRole('searchbox',{name:'SEARCH CONTROLS'}).fill('no-such-character');await page.waitForFunction(()=>document.querySelector('#status').textContent==='0 matching controls');assert.equal(await page.locator('#grid article').count(),0);await page.getByRole('searchbox',{name:'SEARCH CONTROLS'}).fill('');await page.waitForFunction(()=>document.querySelector('#status').textContent===document.querySelector('#count').textContent.split(' / ')[0]+' matching controls');
 assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'gallery overflow');assert.deepEqual(errors,[]);
 for(const item of ITEMS){assert.ok(cases[item.slug],'missing test '+item.slug);await page.goto(url+'/demo.html?control='+item.slug);const c=page.locator(item.tag);await c.waitFor({state:'visible'});await page.waitForFunction(tag=>{const e=document.querySelector(tag);return e?.shadowRoot&&[...e.shadowRoot.querySelectorAll('img')].every(i=>i.complete&&i.naturalWidth>0)},item.tag);await cases[item.slug](c,page);assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'demo overflow '+item.slug);assert.equal(await page.locator('#source').getAttribute('href'),'./controls/'+item.slug+'.js');assert.deepEqual(errors,[],'page error in '+item.slug);}
 console.log(width+'px / '+motion+': '+ITEMS.length+' standalone routes, state + reversal verified');await context.close();
 }
}finally{await browser?.close();server.close()}
