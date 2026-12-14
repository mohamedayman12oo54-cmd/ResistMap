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
  const routes=[...source.matchAll(/path="([^"]+)"/g)].flatMap(([,r])=>r==='*'?['/nonexistent-test']:r.includes(':stepIndex')?[1,2,3,4,5].map(i=>'/onboarding/'+i):[r])
  const links=new Set()
  const targets=new Set()
  let previews=0
  for(const route of routes){
    if(route==='/dashboard') signedIn=true
    await go(route)
    const expected=route==='/sign-in'?'/login':route==='/onboarding'?'/onboarding/1':route
    assert.equal(location.hash,'#'+expected)
    assert.equal(root.textContent.includes('Page not found'),route==='/nonexistent-test',route)
    assert.ok(!root.textContent.includes('Could not verify'),route)
    if(route==='/account-profile') assert.ok(root.textContent.includes(session.user.username))
    if(route==='/nonexistent-test') continue
    for(const a of root.querySelectorAll('a[href^="#/"]')) links.add(a.hash.slice(1))
    for(const el of root.querySelectorAll('[id]')) targets.add(route+'#'+el.id)
    for(const img of root.querySelectorAll('img')){
      const path=new URL(img.src).pathname
      if(path.startsWith('/assets/')) assert.ok(existsSync('dist'+path),path)
    }
    if(signedIn && route!=='/account-profile'){
      assert.ok(root.querySelector('img'),route)
      previews++
    }
  }
  console.log('Rendered',routes.length,'routes including aliases, tour and 404;',previews,'protected previews')
  const missing=[...links].filter(x=>x.includes('#')?!targets.has(x):!routes.includes(x.split('?')[0]))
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
  root.querySelector('button').click()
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
  assert.deepEqual(missing,[])
  assert.deepEqual(problems,[])
  console.log('PASS links, assets, login, protected route, both logout controls, recovery and access drafts')
}finally{
  dom.window.close()
}
