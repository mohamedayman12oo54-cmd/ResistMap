import {defineConfig,type ViteDevServer} from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import {join} from 'node:path'
import {pathToFileURL} from 'node:url'

const local={host:'127.0.0.1',port:5173,strictPort:true}
const coreApiPort=process.env.RESISTMAP_CORE_API_PORT??'8000'
if(!['8000','8001','8002'].includes(coreApiPort))throw Error('Unsupported loopback API port')
async function attach(server:Pick<ViteDevServer,'middlewares'|'httpServer'>){
 const path=join(process.cwd(),'../backend/accounts-local/service.mjs')
 const {openAccounts}=await import(pathToFileURL(path).href+'?workspace=2')
 const accounts=openAccounts(join(process.env.USERPROFILE!,'Documents','Codex','ResistMap-Accounts'))
 server.httpServer?.once('close',()=>accounts.close())
 server.middlewares.use((req,res,next)=>{
   if(req.url?.startsWith('/api/v1/'))void accounts.handle(req,res)
   else next()
 })
}
export default defineConfig(({mode})=>mode==='core'?{
 server:{...local,proxy:{'/api/v1/':{target:'http://127.0.0.1:'+coreApiPort,changeOrigin:true}}},
 build:{outDir:'dist-core'},
 plugins:[react(),tailwindcss()]
}:{

 server:local,preview:local,
 plugins:[react(),tailwindcss(),{name:'local-accounts',configureServer:attach,configurePreviewServer:attach}]
})
