import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { JSDOM } from 'jsdom'
import { setTimeout as sleep } from 'node:timers/promises'

const html = readFileSync('dist/index.html','utf8')
const dom = new JSDOM(html,{ url:'http://127.0.0.1:5173/#/', pretendToBeVisual:true })
const w=dom.window
const root=w.document.getElementById('root')
const problems=[]
w.addEventListener('error', event=>problems.push(event.message))
w.scrollTo=()=>{}
w.Element.prototype.animate=()=>({cancel(){},finish(){},finished:Promise.resolve()})
w.Element.prototype.scrollIntoView=()=>{}
w.matchMedia=query=>({matches:query.includes('reduced-motion'),addEventListener(){},removeEventListener(){}})
w.IntersectionObserver=class {observe(){} unobserve(){} disconnect(){}}
w.ResizeObserver=w.IntersectionObserver
w.HTMLDialogElement.prototype.showModal=function(){this.open=true}
w.HTMLDialogElement.prototype.close=function(){this.open=false}
for(const key of ['window','document','location','history','navigator','Node','Element','HTMLElement','HTMLInputElement','HTMLSelectElement','HTMLTextAreaElement','FormData','Event','CustomEvent','MutationObserver','IntersectionObserver','ResizeObserver','localStorage','sessionStorage','SVGElement','HTMLButtonElement','HTMLImageElement','HTMLFormElement']){
  Object.defineProperty(globalThis,key,{value:w[key],configurable:true})
}
for(const key of ['requestAnimationFrame','cancelAnimationFrame','getComputedStyle','matchMedia']) globalThis[key]=w[key].bind(w)
import {openAccounts} from '../backend/accounts-local/service.mjs'
import {createServer} from 'node:http'
import {mkdtempSync,unlinkSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
const dir=mkdtempSync(join(tmpdir(),'rm-test-'))
const app=openAccounts(dir)
const file=join(dir,'fixture.txt')
await app.bootstrap(file)
const passwords=readFileSync(file,'utf8').match(/Password: .+/g).map(x=>x.slice(10))
unlinkSync(file)
const server=createServer((req,res)=>{req.headers.host=w.location.host;return app.handle(req,res)})
await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve))
const send=globalThis.fetch
function browser(){
 let cookie='',csrf=''
 async function request(url,init={}){
 const r=await send('http://127.0.0.1:'+server.address().port+url,{...init,headers:{Origin:w.location.origin,Cookie:cookie,...init.headers}})
 if(r.headers.has('set-cookie'))cookie=r.headers.get('set-cookie').split(';')[0]
 return r
 }
 async function api(path,body){
 const r=await request('/api/v1/'+path,body?{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':csrf},body:JSON.stringify(body)}:{})
 assert.ok(r.ok,path+' '+r.status)
 if(r.status===204)return
 const v=await r.json()
 if(v.csrf_token)csrf=v.csrf_token
 return v
 }
 return {request,api}
}
const applicant=browser(),admin=browser(),member=browser()
const q=s=>document.querySelector(s)
async function until(fn){
 for(let i=0;i<280;i++){if(fn())return;await sleep(50)}
 throw Error(w.location.hash+' '+root.textContent.slice(-250)+' '+problems.join(' '))
}
try{
 globalThis.fetch=applicant.request
 location.hash='/'
 await import('./dist'+q('script[type=module]').getAttribute('src'))
 await until(()=>q('a[href="#/login"]')||q('a[href="#/sign-in"]'))
 q('a[href="#/login"],a[href="#/sign-in"]').click()
 await until(()=>q('[name=username]')&&q('[name=password]'))
 q('a[href="#/request-access"]').click()
 await until(()=>q('[name=firstName]'))
 const profile={firstName:'Test',lastName:'Account',username:'testone',email:'one@example.test',country:'Egypt',purpose:'Organize meeting notes and planning documents.'}
 for(const [k,v] of Object.entries(profile))q('[name='+k+']').value=v
 const bg=q('[name=background]')
 bg.selectedIndex=1
 bg.dispatchEvent(new Event('change',{bubbles:true}))
 q('[name=acknowledged]').click()
 await sleep(80)
 q('[name=username]').value=profile.email
 q('form').requestSubmit()
 await until(()=>q('#username-err'))
 q('[name=username]').value=profile.username
 q('form').requestSubmit()
 await until(()=>q('[name=newPassword]'))
 assert.equal(location.hash,'#/set-password')
 q('.sp-home').click()
 await until(()=>q('[name=username]'))
 assert.equal(q('[name=username]').value,profile.username)
 assert.ok(q('[name=acknowledged]').checked)
 q('form').requestSubmit()
 await until(()=>q('[name=newPassword]'))
 const password='test-only-example-9876'
 function typePassword(name,value){
 const input=q('[name='+name+']')
 Object.getOwnPropertyDescriptor(w.HTMLInputElement.prototype,'value').set.call(input,value)
 input.dispatchEvent(new Event('input',{bubbles:true}))
 }
 typePassword('newPassword',password)
 typePassword('confirmPassword','wrong')
 await sleep(50)
 q('.sp-card form').requestSubmit()
 await until(()=>root.textContent.includes('do not match'))
 typePassword('confirmPassword',password)
 await sleep(50)
 q('.sp-card form').requestSubmit()
 await until(()=>q('#rs-title')?.textContent==='Request submitted')
 q('.rs-signin').click()
 await until(()=>q('#pa-title')?.textContent==='Pending approval')
 assert.equal(document.querySelectorAll('.pa-steps li').length,3)
 q('.pa-refresh').click()
 await until(()=>root.textContent.includes('Status checked'))
 console.log('Registration and pending UI passed')
 await admin.api('auth/login',{username:'rm-admin',password:passwords[0]})
 const [row]=await admin.api('admin/requests')
 assert.equal(row.username,profile.username)
 globalThis.fetch=admin.request
 location.hash='/admin/requests'
 await until(()=>q('button[value=approved]'))
 q('button[value=approved]').click()
 await until(()=>root.textContent.includes('No pending applications'))
 assert.equal((await applicant.api('auth/me')).user.status,'approved')
 console.log('Admin review UI passed')
 globalThis.fetch=applicant.request
 location.hash='/request-access/approved'
 await until(()=>q('.ap-cta'))
 q('.ap-cta').click()
 for(let i=1;i<=5;i++){
   await until(()=>q('.controls .primary')&&location.hash==='#/onboarding/'+i&&document.querySelectorAll('.steps a[data-done=true]').length===i-1)
   q('.controls .primary').click()
 }
 await until(()=>root.textContent.includes('Dashboard'))
 const ws=await applicant.api('workspace')
 assert.equal(ws.store.folders.length,0)
 assert.equal(ws.owner,(await applicant.api('auth/me')).user.id)
 await until(()=>q('.lab-launch a'))
 q('.lab-launch a').click()
 await until(()=>q('.ailab'))
 assert.ok(q('.ail-run').disabled)
 ;[...document.querySelectorAll('.ail-tabs button')].at(-1).click()
 await until(()=>q('.ail-empty a'))
 q('.ail-empty a').click()
 await until(()=>q('.lab-nav'))
 assert.equal(document.querySelectorAll('.lab-nav a').length,5)
 q('.lab-nav a[href="#/ai-lab/models"]').click()
 await until(()=>q('.office-tests'))
 assert.ok(q('.office-tests a[href="#/assistant"]'))
 q('.lab-nav a[href="#/ai-lab/data"]').click()
 await until(()=>q('.lab-docs'))
 assert.equal(document.querySelectorAll('.lab-docs .list-link').length,12)
 const category=q('.lab-docs select:last-of-type') 
 const picker=document.querySelectorAll('.lab-docs select')[1]
 assert.ok(category)
 picker.value='Editorial'
 picker.dispatchEvent(new Event('change',{bubbles:true}))
 await until(()=>document.querySelectorAll('.lab-docs .list-link').length===4)
 for(const [path,label] of [['models','Office classification test'],['new','Research predictions unavailable'],['history','No saved classifications.']]){
   q('.lab-nav a[href="#/ai-lab/'+path+'"]').click()
   await until(()=>root.textContent.includes(label))
 }
 console.log('Home, tour, dashboard, five lab tabs, filters and empty state passed')
 location.hash='/research-cases/new'
 await until(()=>q('[name=title]'))
 q('[name=title]').value='Fresh account case'
 q('[name=body]').value='Planning office notes'
 q('[name=title]').form.requestSubmit()
 await until(()=>location.hash.includes('/overview?case=')&&root.textContent.includes('Fresh account case'))
 assert.equal((await applicant.api('workspace')).store.folders.length,1)
 console.log('Case creation and storage passed')
 const stale=await applicant.request('/api/v1/workspace',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':(await applicant.api('auth/me')).csrf_token},body:JSON.stringify(ws)})
 assert.equal(stale.status,409)
 console.log('Stale workspace write rejected without retry')
 await applicant.api('auth/logout',{})
 location.hash='/account-profile'
 await until(()=>location.hash.startsWith('#/login?reason=expired'))
 assert.ok(!q('.user-chip'))
 console.log('Expired workspace session cleared')
 location.hash='/login'
 await until(()=>q('[name=password]'))
 for(const [name,value] of Object.entries({username:profile.username,password})){
   const input=q('[name='+name+']')
   Object.getOwnPropertyDescriptor(w.HTMLInputElement.prototype,'value').set.call(input,value)
   input.dispatchEvent(new Event('input',{bubbles:true}))
 }
 await sleep(100)
 q('[name=password]').form.requestSubmit()
 await until(()=>q('.lab-launch')&&root.textContent.includes('Fresh account case'))
 await applicant.api('auth/me')
 console.log('Sign-in form and reopening saved case passed')
 assert.equal((await applicant.api('workspace')).version,ws.version+1)
 await applicant.api('auth/password',{current:password,next:password+'new'})
 await applicant.api('auth/login',{username:profile.username,password:password+'new'})
 const second=browser()
 const {user}=await second.api('auth/register',{...profile,username:'second',email:'two@example.test',background:'Other',acknowledged:true,password})
 await admin.api('admin/requests',{id:user.id,status:'rejected',comment:'Incomplete'})
 assert.equal((await second.api('auth/me')).user.status,'rejected')
 await member.api('auth/login',{username:'rm-researcher',password:passwords[1]})
 const folders=(await member.api('workspace')).store.folders.length
 assert.ok(folders>0)
 globalThis.fetch=member.request
 location.hash='/assistant'
 await until(()=>q('.classifier textarea')&&q('.user-chip')?.textContent.includes('rm-researcher'))
 const clickText=text=>[...document.querySelectorAll('.classifier button')].find(b=>b.textContent===text).click()
 clickText('Run classification')
 await until(()=>q('.class-result strong')?.textContent==='Training')
 clickText('اجتماع')
 await sleep(50)
 clickText('Run classification')
 await until(()=>q('.class-result strong')?.textContent==='Operations')
 clickText('Save as case note')
 await until(()=>location.hash.includes('/notes?')&&root.textContent.includes('Document classification'))
 assert.ok((await member.api('workspace')).store.folders.some(f=>f.notes.some(n=>n.text.includes('محضر الاجتماع'))))
 console.log('Classification and saved note passed')
 location.hash='/ai-lab/history'
 await until(()=>q('.rw main .list-link'))
 q('.rw main .list-link').click()
 await until(()=>location.hash.includes('/notes/detail')&&root.textContent.includes('Office Naive Bayes'))
 console.log('Saved classification history passed')
 location.hash='/account-profile'
 await until(()=>q('[name=current]'))
 const {titles}=await import('./src/features/workspace/model.ts')
 let count=0
 for(const path of Object.keys(titles).filter(p=>p!=='/admin/requests')){
   location.hash=path
   await until(()=>q('.hero-band .crumb')?.textContent.includes(titles[path])||problems.length)
   assert.deepEqual(problems,[])
   count++
 }
 console.log(count,'workspace routes rendered including empty and unavailable states')
 assert.deepEqual(problems,[])
 console.log('Persistence, password, rejection and profile passed. Folders:',folders)
}finally{w.close();server.close();app.close()}