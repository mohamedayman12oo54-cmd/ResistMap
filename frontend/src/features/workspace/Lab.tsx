
import {useState} from 'react'
import {Link} from 'react-router-dom'
import {Sparkles,ArrowRight} from 'lucide-react'
import {caseRoot,docs,stamp,type Folder} from './model'

import './lab.css'

import {classify} from './officeModel'
function Practice({folders}:{folders:Folder[]}){
 const [term,search]=useState('')
 const [filter,choose]=useState('All')
 const [runs,run]=useState(0)
 const [limit,show]=useState(10)
 const groups=folders.filter(f=>f.id.startsWith('office-check-v1-'))
 const tests=groups.flatMap(f=>f.notes.filter(n=>/^QA-\d+ · /.test(n.title)).map(n=>{
 const expected=n.title.split(' · ')[1]
 const result=runs?classify(n.text).label:null
 return {f,n,result,expected,match:result===expected}
 }))
 const matches=tests.filter(t=>t.match).length
 const list=tests.filter(t=>(filter==='All'||t.match===(filter==='Matched'))&&(t.n.title+' '+t.n.text).toLowerCase().includes(term.trim().toLowerCase()))
 return <section className="sheet office-tests"><h2><Sparkles/>Office classification test</h2>
 {!tests.length?<Link className="primary" to="/assistant">Try a document</Link>:<>
 <div className="actions"><button className="primary run-office" onClick={()=>{run(r=>r+1);choose('All');search('');show(10)}}>{runs?'Run again':'Run '+tests.length+' tests'}</button>
 <input type="search" placeholder="Search tests" aria-label="Search tests" value={term} onChange={e=>{search(e.target.value);show(10)}}/></div>
 {runs>0&&<><p role="status">Run {runs} · {matches} matched · {tests.length-matches} need review</p>
 <progress aria-label="Matched" max={tests.length} value={matches} style={{width:'100%',accentColor:'#085542'}}/>
 <div className="actions">{['All','Matched','Needs review'].map(v=><button className={filter===v?'primary':'minor'} aria-pressed={v===filter} key={v} onClick={()=>{choose(v);show(10)}}>{v}</button>)}</div></>}
 <p>{list.length} tests</p>
 {list.slice(0,limit).map(({n,f,result,expected,match})=><Link className="list-link" key={n.id} to={caseRoot+'/notes/detail?case='+f.id+'&item='+n.id}><span>{n.text}<small>{n.title.slice(0,6)} · Expected {expected}</small></span>{runs>0&&<b style={{color:match?'#075345':'#93082a'}}>{match?'✓ ':'Review · '}{result??'No match'}</b>}<ArrowRight/></Link>)}
 {limit<list.length&&<button className="minor" onClick={()=>show(limit+10)}>Show more</button>}
 <h3>Saved test reports</h3>{groups.map(f=>f.reports[0]&&<Link key={f.id} className="list-link office-report" to={caseRoot+'/reports/sample?case='+f.id+'&item='+f.reports[0].id}>{f.reports[0].title}<ArrowRight/></Link>)}
 </>}</section>
}
const tabs=[['','Overview'],['/data','Data Intelligence'],['/models','Practice'],['/new','New Prediction'],['/history','Prediction History']]
export function LabCard(){
 return <section className="sheet lab-launch"><div><h2><Sparkles/>AI Research Lab</h2><p>Run office tests and review the results.</p></div><Link className="primary" to="/ai-lab">Open lab <ArrowRight/></Link><Link className="minor" to="/ai-lab/models">Run tests</Link></section>
}
function Documents({folders}:{folders:Folder[]}){
 const [id,choose]=useState('')
 const [term,search]=useState('')
 const [category,filter]=useState('')
 const folder=folders.find(f=>f.id===id)
 const items=docs.filter(d=>!id||folder?.files.includes(d[0]))
 const visible=items.filter(d=>(!category||category===d[2])&&d.join(' ').toLowerCase().includes(term.trim().toLowerCase()))
 const categories=[...new Set(items.map(d=>d[2]))]
 return <section className="sheet lab-docs"><h2>Office document coverage</h2>
 <div className="actions"><label>Source<select value={id} onChange={e=>{choose(e.target.value);filter('');search('')}}><option value="">Sample library</option>{folders.map(f=><option key={f.id} value={f.id}>{f.title}</option>)}</select></label>
 <label>Category<select value={category} onChange={e=>filter(e.target.value)}><option value="">All categories</option>{categories.map(c=><option key={c}>{c}</option>)}</select></label>
 <label>Search<input type="search" value={term} onChange={e=>search(e.target.value)}/></label></div>
 <p>{items.length} documents · {items.filter(d=>d[3].trim()).length} with descriptions · {categories.length} categories</p>
 {categories.map(c=>{const n=items.filter(d=>d[2]===c).length;return <label className="lab-bar" key={c}>{c}<progress value={n} max={items.length}/>{n}</label>})}
 {folder&&<div className="actions">{['evidence/attach','comparison','reports'].map((s,i)=><Link className="minor" key={s} to={caseRoot+'/'+s+'?case='+id}>{['Attach document','Compare documents','Reports'][i]}</Link>)}</div>}
 <p aria-live="polite">{!items.length?'No documents attached.':visible.length+' matching documents'}</p>
 {visible.map(d=><Link className="list-link" key={d[0]} to={'/evidence/source-records/detail?id='+d[0]}>{d[1]} · {d[2]}<ArrowRight/></Link>)}</section>
}
export function Lab({path,folders}:{path:string;folders:Folder[]}){
 const saved=folders.flatMap(f=>f.notes.filter(n=>n.title==='Document classification'&&n.text.includes('Office Naive Bayes')).map(n=>({n,f}))).sort((a,b)=>b.n.date.localeCompare(a.n.date))
 return <><nav aria-label="Lab sections" className="sheet lab-nav">{tabs.map(([suffix,title])=><Link key={title} aria-current={path==='/ai-lab'+suffix?'page':undefined} to={'/ai-lab'+suffix}>{title}</Link>)}</nav>

 {path==='/ai-lab/data'&&<Documents folders={folders}/>}
 {path==='/ai-lab/models'&&<Practice folders={folders}/>}
 {path==='/ai-lab/new'&&<section className="sheet"><h2>Research predictions unavailable</h2><p>This service provides no research prediction endpoint. Office text classification is available separately.</p><Link className="minor" to="/assistant">Open document classifier</Link></section>}
 {path==='/ai-lab/history'&&<section className="sheet"><h2>Saved office classifications</h2><p>Research prediction history is unavailable. These are editable notes in active cases.</p>{!saved.length&&<p>No saved classifications.</p>}{saved.map(({n,f})=><Link className="list-link" key={f.id+n.id} to={caseRoot+'/notes/detail?case='+f.id+'&item='+n.id}>{f.title} · {stamp(n.date)} · {n.text.slice(0,75)}<ArrowRight/></Link>)}</section>}</>
}


