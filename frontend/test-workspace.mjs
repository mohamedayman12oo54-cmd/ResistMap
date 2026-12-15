import assert from 'node:assert/strict'
import { readFileSync, existsSync } from 'node:fs'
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
let signedIn=false,logoutCount=0
const session={user:{id:'00000000-0000-4000-8000-000000000001',username:'demo-user',role:'researcher'},csrf_token:'test-only'}
globalThis.fetch=async(url,init={})=>{
  const path=new URL(url,w.location.href).pathname
  if(path==='/api/v1/capabilities')return Response.json({data_mode:'synthetic_only',genomic:'unavailable',surveillance:'out_of_scope',ml:'disabled',external_disclosure:'disabled',contract_version:'TEST-47'})
  if(path==='/api/v1/audit-events')return Response.json({items:[{id:'x',action:'Example event',created_at:'2026-01-01',outcome:'success'}],has_more:false})
  if(path==='/api/v1/auth/login') signedIn=true
  else if(path==='/api/v1/auth/logout'){
    assert.equal(init.headers['X-CSRF-Token'],session.csrf_token)
    signedIn=false
    logoutCount++
    return new Response(null,{status:204})
  } else if(path!=='/api/v1/auth/me') return new Response(null,{status:404})
  return Response.json(signedIn?session:{},{status:signedIn?200:401})
}
w.fetch=globalThis.fetch
const input=(el,value)=>{
  Object.getOwnPropertyDescriptor(Object.getPrototypeOf(el),'value').set.call(el,value)
  el.dispatchEvent(new w.Event(el.tagName==='SELECT'?'change':'input',{bubbles:true}))
}
async function wait(predicate,label){
  for(let i=0;i<400;i++){
    if(problems.length) throw Error(problems.join(','))
    if(predicate()) return
    await sleep(50)
  }
  throw Error('Timed out: '+label+' '+location.hash+' '+root.innerHTML.slice(0,160))
}
const go=async path=>{
  w.location.hash='#'+path
  const key={
    '/platform':'#research-workflow','/research':'#scientific-limitations',
    '/privacy-security':'#privacy-faq','/login':'[name=username]','/sign-in':'[name=username]',
    '/forgot-password':'#recovery-email','/request-access':'#firstName',
    '/account-help':'.rm-help','/nonexistent-test':'.login'
  }[path]
  await sleep(300)
  if(key) await wait(()=>root.querySelector(key),path)
  await wait(()=>root.children.length && !root.textContent.includes('Checking session'),path)
}
try{
  await import('./dist'+w.document.querySelector('script[type=module]').getAttribute('src'))
  await wait(()=>root.querySelector('main'),'home')
  const source=readFileSync('src/app/App.tsx','utf8')
  const {titles}=await import('./src/features/workspace/model.ts')
  const publicPaths=[...source.matchAll(/path="([^"]+)"/g)].flatMap(([,r])=>r==='*'?['/nonexistent-test']:r.includes(':stepIndex')?[1,2,3,4,5].map(i=>'/onboarding/'+i):[r])
  const routes=[...publicPaths.filter(r=>r!=='/demo/*'),...Object.keys(titles)]
  const links=new Set()
  const targets=new Set()
  let pages=0
  for(const route of routes){
    if(Object.hasOwn(titles,route)) signedIn=true
    await go(route)
    const expected=route==='/demo'?'/demo/dashboard':route==='/sign-in'?'/login':route==='/onboarding'?'/onboarding/1':route
    assert.equal(location.hash,'#'+expected)
    assert.equal(root.textContent.includes('Page not found'),route==='/nonexistent-test',route)
    assert.ok(!root.textContent.includes('Could not verify'),route)
    if(route==='/account-profile'){
      await wait(()=>root.textContent.includes('TEST-47'),'server capabilities')
      assert.ok(root.textContent.includes(session.user.username))
      assert.ok(root.textContent.includes(session.user.id))
    }
    if(route==='/nonexistent-test') continue
    for(const a of root.querySelectorAll('a[href^="#/"]')) links.add(a.hash.slice(1))
    for(const el of root.querySelectorAll('[id]')) targets.add(route+'#'+el.id)
    for(const img of root.querySelectorAll('img')){
      const path=new URL(img.src).pathname
      if(path.startsWith('/assets/')) assert.ok(existsSync('dist'+path),path)
    }
    if(signedIn && route!=='/account-profile'){
      await wait(()=>root.querySelector('.rw main h1')?.textContent.trim()===titles[route],route)
      assert.equal(root.querySelectorAll('main img').length,0)
      pages++
    }
  }
  console.log('Rendered',routes.length,'routes including aliases, tour and 404;',pages,'protected pages')
  const missing=[...links].filter(x=>x.includes('#')?!targets.has(x):!routes.includes(x.split('?')[0].replace(/^\/demo\//,'/')))
  console.log('Unresolved links:',missing)
  await go('/onboarding/1.5')
  assert.ok(root.querySelector('img'))
  await go('/dashboard')
  root.querySelector('[aria-label="Sign Out"]').click()
  await wait(()=>location.hash==='#/login' && logoutCount===1,'sign out')
  await go('/account-profile')
  await wait(()=>location.hash.startsWith('#/login'),'protected page')
  await wait(()=>root.querySelector('[name=username]'),'login')
  input(root.querySelector('[name=username]'),'demo-user')
  input(root.querySelector('[name=password]'),'sample-only')
  await sleep(80)
  root.querySelector('form').requestSubmit()
  await wait(()=>location.hash==='#/dashboard','login redirect')
  await go('/account-profile')
  await wait(()=>root.textContent.includes('demo-user'),'profile')
  root.querySelector('.user-chip').click()
  await wait(()=>root.querySelector('.pop button'),'account menu')
  root.querySelector('.pop button').click()
  await wait(()=>logoutCount===2 && location.hash==='#/login','profile logout')
  await wait(()=>root.querySelector('[name=username]'),'logged out')
  await go('/forgot-password')
  input(root.querySelector('input'),'test@example.org')
  root.querySelector('form').requestSubmit()
  await wait(()=>root.querySelector('dialog[open] textarea')?.value.includes('test@example.org'),'recovery draft')
  await go('/request-access')
  const form=root.querySelector('form')
  form.requestSubmit()
  await wait(()=>root.querySelector('[aria-invalid=true]'),'validation')
  for(const field of form.querySelectorAll('input,textarea,select')){
    if(field.type==='checkbox')field.click()
    else input(field,field.tagName==='SELECT'?field.options[1].value:field.type==='email'?'test@example.org':field.name==='country'?'Egypt':'Example')
  }
  await sleep(100)
  form.requestSubmit()
  await wait(()=>root.querySelector('dialog[open] textarea')?.value.includes('test@example.org'),'access draft')
  await go('/demo/assistant')
  const query=root.querySelector('[aria-label="Document query"]')
  await wait(()=>root.textContent.includes('Meeting minutes'),'Arabic query')
  input(query,'newsletter')
  await wait(()=>root.textContent.includes('Newsletter plan')&&root.textContent.includes('Suggested category · Editorial'),'English query')
  input(query,'xyznotfound')
  await wait(()=>root.textContent.includes('No matching document'),'unknown query')
  const sample=JSON.parse(localStorage.getItem('rm.workspace.demo.office.v2'))
  assert.equal(sample.folders.length,6)
  assert.equal(sample.folders.filter(f=>f.archived).length,1)
  assert.ok(sample.folders.every(f=>f.members.length===3 && f.files.length>=2 && f.notes.length===2 && f.disputes.length && f.reports.length))
  console.log('PASS document search, Arabic, English, no matches, six complete folders')
  await go('/demo/account-profile')
  await wait(()=>root.textContent.includes('DEMO-0047'),'demo identity')
  assert.ok(!signedIn)
  await go('/demo/research-cases/new')
  const fill=(name,value)=>input(root.querySelector('[name='+name+']'),value)
  fill('title','Quarterly review')
  fill('body','Plan meeting')
  root.querySelector('form').requestSubmit()
  await wait(()=>location.hash.includes('/overview?case=')&&root.textContent.includes('Quarterly review'),'create')
  const suffix=location.hash.split('?')[1]
  await go('/demo/research-cases/notes/new?'+suffix)
  fill('title','Review agenda')
  fill('body','Read the minutes')
  root.querySelector('form').requestSubmit()
  await wait(()=>root.querySelector('.list-link')?.textContent.includes('Review agenda'),'note saved')
  await go('/demo/research-cases/members/add?'+suffix)
  fill('name','Test teammate')
  root.querySelector('form').requestSubmit()
  await wait(()=>root.textContent.includes('Test teammate'),'add member')
  await go('/demo/research-cases/archive?'+suffix)
  root.querySelector('main button.primary').click()
  await wait(()=>root.textContent.includes('Restore case'),'archive')
  await go('/demo/research-cases/archive?'+suffix)
  root.querySelector('main button.primary').click()
  await wait(()=>root.textContent.includes('Edit case'),'restore')
  await go('/demo/research-cases')
  await wait(()=>root.textContent.includes('Quarterly review'),'case persisted')
  input(root.querySelector('input[type=search]'),'Quarterly review')
  await wait(()=>root.querySelectorAll('tbody tr').length===1,'search')
  session.user.role='admin'
  signedIn=true
  await go('/audit-events')
  await wait(()=>root.textContent.includes('Example event'),'admin events')
  await go('/audit-events/detail?id=x')
  await wait(()=>root.textContent.includes('created at'),'admin details')
  await go('/research-cases')
  assert.ok(!root.textContent.includes('Quarterly review'))
  console.log('PASS workspace, profile, admin audit, local cases, notes, members, archive, restore, search, isolation')
  assert.deepEqual(missing,[])
  assert.deepEqual(problems,[])
  console.log('PASS links, assets, login, protected route, both logout controls, recovery and access drafts')
}finally{
  dom.window.close()
}
