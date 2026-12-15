import {useState, type ReactNode} from 'react'
import {Link} from 'react-router-dom'
import {ArrowLeft, ArrowRight, Info, Layers, Plus} from 'lucide-react'
import {caseRoot as base,docs,entry,folder,now,stamp,tabs,titles,type Folder,type Store} from './model'

type Props={store:Store;path:string;prefix:string;params:URLSearchParams;user:string;save:(next:Store,action:string,to:string)=>void}
function Editor({name,description,onSave,button,children}:{name:string;description:string;button:string;onSave:(name:string,text:string)=>void;children?:ReactNode}){
  return <form onSubmit={e=>{
    e.preventDefault()
    const data=new FormData(e.currentTarget)
    onSave(String(data.get('title')).trim(),String(data.get('body')).trim())
  }}>
    <label>Title<input required pattern=".*\S.*" maxLength={110} name="title" defaultValue={name}/></label>
    <label>Description<textarea required maxLength={2000} name="body" rows={5} defaultValue={description} onInput={e=>e.currentTarget.setCustomValidity(e.currentTarget.value.trim()?'':'Enter a description.')}/></label>
    <div className="actions"><button className="primary">{button}</button>{children}</div>
  </form>
}
export function Cases({store,path,prefix,params,user,save}:Props){
  const [q,setQ]=useState('')
  const [status,setStatus]=useState('Active')
  const [notice,setNotice]=useState('')
  const [section,action]=path.slice(base.length+1).split('/')
  const item=params.get('item')
  const list=prefix+base
  const selected=params.get('case')
  const current=selected?store.folders.find(f=>f.id===selected):store.folders[0]
  const back=<Link className="minor" to={list}><ArrowLeft/>Back to Research Cases</Link>
  const info=<section className="sheet"><h2><Info/>Case context</h2><p>Entries are saved to your account. Listing a member does not grant access.</p></section>
  if(!section){
    const view=params.get('view')
    if(view==='members'||view==='notes')return <section className="sheet"><h2>{view==='members'?'Team members':'Case notes'}</h2>
      <Link className="minor" to={list}>All cases</Link>
      {store.folders.filter(f=>!f.archived).map(f=><Link key={f.id} className="list-link" to={list+'/'+view+'?case='+f.id}>
        <span>{f.title}<small>{f[view].map(n=>n.title).join(' · ')||'No entries'}</small></span><ArrowRight/>
      </Link>)}</section>
    const filtered=store.folders.filter(f=>(status==='All'||f.archived===(status==='Archived')) && (f.title+' '+f.description).toLowerCase().includes(q.trim().toLowerCase()))
    return <div className="two wide"><section className="sheet">
      <div className="row"><h2><Layers/>Your research cases</h2><Link to={list+'/new'} className="primary"><Plus/>Create Research Case</Link></div>
      <div className="actions"><input aria-label="Search cases" placeholder="Search cases" type="search" value={q} onChange={e=>setQ(e.target.value)}/><select aria-label="Case status" value={status} onChange={e=>setStatus(e.target.value)}><option>Active</option><option>Archived</option><option>All</option></select></div>
      <div className="scroll-table"><table><thead><tr><th>Case title</th><th>Status</th><th>Last updated</th><th>Actions</th></tr></thead>
      <tbody>{filtered.map(f=><tr key={f.id}><td>{f.title}</td><td>{f.archived?'Archived':'Active'}</td><td>{stamp(f.date)}</td><td><Link to={list+'/overview?case='+f.id}>Open →</Link></td></tr>)}</tbody></table></div>
      {!filtered.length&&<p>No matching cases.</p>}</section>{info}</div>
  }
  if(section==='new')return <div className="two wide"><section className="sheet"><h2>Case information</h2>
    <Editor name="" description="" button="Create case" onSave={(name,body)=>{
      const f=folder(name,body,user)
      save({...store,folders:[f,...store.folders]},'Created '+name,base+'/overview?case='+f.id)
    }}>{back}</Editor></section>{info}</div>
  if(!current)return <section className="sheet"><p>Case not found.</p>{back}</section>
  const f=current
  const url=(part:string,id?:string)=>base+'/'+part+'?case='+encodeURIComponent(f.id)+(id?'&item='+encodeURIComponent(id):'')
  const link=(part:string,id?:string)=>prefix+url(part,id)
  const cancel=<Link className="minor" to={link(action?section:'overview')}>Cancel</Link>
  function update(patch:Partial<Folder>,event:string,part='overview'){
    if(f.archived && patch.archived!==false)return
    const folders=store.folders.map(c=>c.id===f.id?{...c,...patch,date:now()}:c)
    save({...store,folders},event+' · '+f.title,url(part))
  }
  const add=(part:string,label:string)=>!f.archived&&<Link className="primary" to={link(part)}><Plus/>{label}</Link>
  const notFound=<p>Select a valid item from the list.</p>
  function panel(){
    if(section==='archive')return <><p>{f.archived?'Return this case to the active list?':'Archive this case? You can restore it from the archived list.'}</p><div className="actions"><button className="primary" onClick={()=>update({archived:!f.archived},f.archived?'Restored':'Archived')}>{f.archived?'Restore':'Archive'}</button>{cancel}</div></>
    if(f.archived&&(section==='edit'||['new','create','revise','remove','manage','add','attach','detach'].includes(action)))return <p>Restore this case before making changes.</p>
    if(section==='overview')return <><h3>{f.title}</h3><p className="body-text">{f.description}</p><p>{f.members.length} members · {f.notes.length} notes · {f.files.length} documents</p><div className="actions">{!f.archived&&<Link className="primary" to={link('edit')}>Edit case</Link>}<Link className="minor" to={link('archive')}>{f.archived?'Restore case':'Archive case'}</Link></div></>
    if(section==='edit')return <Editor name={f.title} description={f.description} button="Save changes" onSave={(title,description)=>update({title,description},'Edited')}>{cancel}</Editor>
    if(section==='evidence'){
      const choices=docs.filter(d=>!f.files.includes(d[0]))
      if(action==='attach')return !choices.length?<p>All sample documents are attached.</p>:<form onSubmit={e=>{
        e.preventDefault()
        const file=String(new FormData(e.currentTarget).get('doc'))
        update({files:[...f.files,file]},'Attached '+file,section)
      }}><label>Sample document<select name="doc">{choices.map(d=><option value={d[0]} key={d[0]}>{d[1]}</option>)}</select></label><div className="actions"><button className="primary">Attach document</button>{cancel}</div></form>
      if(action==='detach')return !item||!f.files.includes(item)?notFound:<><p>Remove {item} from this case?</p><div className="actions"><button className="primary" onClick={()=>update({files:f.files.filter(d=>d!==item)},'Detached '+item,section)}>Detach</button>{cancel}</div></>
      return <>{add('evidence/attach','Attach document')}{docs.filter(d=>f.files.includes(d[0])).map(d=><div className="row" key={d[0]}><Link to={prefix+'/evidence/source-records/detail?id='+d[0]}>{d[1]}</Link>{!f.archived&&<Link className="minor" to={link('evidence/detach',d[0])}>Detach</Link>}</div>)}{!f.files.length&&<p>No documents attached.</p>}</>
    }
    if(section==='members'){
      const member=action==='add'?undefined:f.members.find(m=>m.id===item)
      if(action&&action!=='add'&&(!member||member.text==='Owner'))return notFound
      if(action==='remove')return <><p>Remove {member?.title} from the sample team?</p><div className="actions"><button className="primary" onClick={()=>update({members:f.members.filter(m=>m.id!==item)},'Removed member',section)}>Remove</button>{cancel}</div></>
      if(action)return <form onSubmit={e=>{
        e.preventDefault()
        const data=new FormData(e.currentTarget)
        const name=String(data.get('name')).trim()
        const role=String(data.get('role'))
        if(f.members.some(m=>m.id!==member?.id&&m.title.toLowerCase()===name.toLowerCase())){setNotice('This name already exists.');return}
        update({members:member?f.members.map(m=>m.id===item?{...m,text:role}:m):[...f.members,entry(name,role,user)]},member?'Updated role':'Added member',section)
      }}><label>Display name<input required name="name" pattern=".*\S.*" maxLength={70} readOnly={!!member} defaultValue={member?.title}/></label><label>Case role<select name="role" defaultValue={member?.text}><option>Contributor</option><option>Viewer</option></select></label>
        {notice&&<p role="alert">{notice}</p>}<div className="actions"><button className="primary">Save member</button>{cancel}</div></form>
      return <>{add('members/add','Add member')}{f.members.map(m=><div key={m.id} className="row"><strong>{m.title}</strong><span>{m.text}</span>
        {m.text!=='Owner'&&!f.archived&&<div className="actions"><Link to={link('members/manage',m.id)}>Manage role</Link><Link to={link('members/remove',m.id)}>Remove</Link></div>}</div>)}</>
    }
    if(section==='notes'||section==='disputes'||section==='reports'){
      const key=section
      const items=f[key]
      const label=key==='notes'?'note':key==='reports'?'report':'dispute'
      const active=item?items.find(n=>n.id===item):items[0]
      const detail=key==='reports'?'sample':'detail'
      if(action==='disclosure')return <p>External disclosure is disabled. No document has been shared.</p>
      if(['new','create','revise'].includes(action)){
        const prior=action==='revise'?active:null
        if(action==='revise'&&!prior)return notFound
        return <Editor name={prior?.title??''} description={prior?.text??''} button={prior?'Save revision':'Save '+label} onSave={(title,text)=>{
          const next=entry(title,text,user)
          const revised=prior?items.map(n=>n.id===prior.id?{...next,id:prior.id,history:[prior.title+' — '+prior.text,...prior.history]}:n):[next,...items]
          update({[key]:revised},(prior?'Revised ':'Created ')+label,key)
        }}>{cancel}</Editor>
      }
      if(action===detail)return !active?notFound:<><h3>{active.title}</h3><p>{active.by} · {stamp(active.date)}</p><p className="body-text">{active.text}</p>
        {active.history.length>0&&<details><summary>Previous versions</summary>{active.history.map((text,i)=><p key={i}>{text}</p>)}</details>}
        <div className="actions">{key==='notes'&&!f.archived&&<Link className="primary" to={link('notes/revise',active.id)}>Revise note</Link>}{key==='reports'&&<Link to={link('reports/disclosure',active.id)}>Disclosure status</Link>}<Link to={link(key)}>Back to {key}</Link></div></>
      return <>{add(key+(key==='reports'?'/create':'/new'),key==='reports'?'Create draft':'Add '+label)}
        {items.map(n=><Link className="list-link" key={n.id} to={link(key+'/'+detail,n.id)}><span>{n.title}<small>{n.by} · {stamp(n.date)}</small></span><ArrowRight/></Link>)}
        {!items.length&&<p>No {key} for this case yet.</p>}</>
    }
    return <p>Scientific evaluation and comparison are unavailable. The sample workspace contains administrative documents only.</p>
  }
  return <>{back}<nav className="sheet tabs">{tabs.map(([label,part])=><Link key={part} aria-current={section===part?'page':undefined} to={link(part)}>{label}</Link>)}</nav>
    <div className="two wide"><section className="sheet"><h2><Layers/>{titles[path]}</h2><p>{f.title} · {f.archived?'Archived':'Active'}</p>{panel()}</section>{info}</div></>
}

