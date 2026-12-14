import assert from 'node:assert/strict'
import {createServer} from 'vite'
import http from 'node:http'
const session={user:{username:'sample',role:'researcher',id:'00000000-0000-4000-8000-000000000001'},csrf_token:'fixture'}
let status=200, out=false, me=session
const api=http.createServer((req,res)=>{
  res.setHeader('Content-Type','application/json')
  if(req.url==='/api/v1/auth/logout' && req.method==='POST' && req.headers['x-csrf-token']==='fixture'){
    out=true
    res.writeHead(204).end()
  }else if(req.url==='/api/v1/auth/me') res.writeHead(status).end(JSON.stringify(status===201?{}:me))
  else if(req.url==='/api/v1/auth/login' && req.method==='POST') res.end(JSON.stringify(session))
  else res.writeHead(404).end()
})
await new Promise((resolve,reject)=>api.once('error',reject).listen(8000,'127.0.0.1',resolve))
const original=globalThis.fetch
let vite
try{
  vite=await createServer({server:{port:5197,open:false},optimizeDeps:{noDiscovery:true}})
  await vite.listen()
  const client=await vite.ssrLoadModule('/src/features/auth/api/authApi.ts')
  globalThis.fetch=(path,opts)=>original(new URL(path,'http://127.0.0.1:5197'),opts)
  assert.deepEqual(await client.signIn('sample','fixture'),session)
  await client.signOut(session)
  assert.ok(out)
  me={...session,user:{...session.user,id:'00000000-0000-4000-8000-000000000002'}}
  await assert.rejects(client.signIn('sample','fixture'),{kind:'unavailable'})
  status=401
  assert.equal(await client.readSession(),null)
  for(status of [201,503]) await assert.rejects(client.readSession())
  console.log('PASS login, session, logout, identity mismatch, expired, malformed, unavailable')
}finally{
  globalThis.fetch=original
  api.close()
  await vite?.close()
}
