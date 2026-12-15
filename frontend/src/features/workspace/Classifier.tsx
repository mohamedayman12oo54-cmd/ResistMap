import {useState} from 'react'
import {Link} from 'react-router-dom'
import {Sparkles} from 'lucide-react'
import {caseRoot,type Folder} from './model'
import {classify,checks,correct} from './officeModel'
const examples=['Schedule a workshop and collect participant feedback','محضر الاجتماع وتوثيق القرارات','Review captions and headings for accessibility']
export function Classifier({folders,onSave,busy}:{folders:Folder[];onSave:(id:string,text:string)=>void;busy:boolean}){
 const [input,edit]=useState(examples[0])
 const [run,setRun]=useState('')
 const [id,choose]=useState(folders[0]?.id??'')
 const {label,terms}=classify(run)
 function change(s:string){edit(s);setRun('')}
 return <section className="sheet classifier"><div className="two">
 <div><h2><Sparkles/>Office document classifier</h2>
 <p>Try a sample or enter an English or Arabic office note. Processing stays in this browser until you save.</p>
 <div className="actions">{['Workshop','اجتماع','Editorial'].map((v,i)=><button className="minor" key={v} onClick={()=>change(examples[i])}>{v}</button>)}</div>
 <textarea dir="auto" aria-label="Office text" maxLength={1200} value={input} onChange={e=>change(e.target.value)}/>
 <button className="primary" disabled={!input.trim()||busy} onClick={()=>setRun(input.trim())}>Run classification</button></div>
 <div aria-live="polite"><h2>Suggested category</h2>
 {!run?<p>Run the classifier to review the result before saving.</p>:!label?<p>No clear match. Add more office terms.</p>:<>
 <div className="class-result"><strong>{label}</strong><p dir="auto">Recognized terms · {terms.join(' · ')}</p></div>
 {folders.length?<><label>Save to case<select value={id} onChange={e=>choose(e.target.value)}>{folders.map(f=><option key={f.id} value={f.id}>{f.title}</option>)}</select></label>
 <button className="primary" disabled={busy||!id} onClick={()=>onSave(id,[run,'Suggested category — '+label,'Office Naive Bayes · '+checks.length+' documents'].join('\n'))}>Save as case note</button></>:<Link to={caseRoot+'/new'}>Create a case to save notes →</Link>}</>}
 </div></div>
 <details><summary>Model check · {correct} of {checks.length} correctly classified</summary>
 <p>Multinomial Naive Bayes uses office titles, descriptions and bilingual keywords. Each check excludes one document from training and tests its title and description. This small sample only measures office categorization.</p>
 {checks.map(r=><p key={r.id}>{r.title} · Expected {r.expected} · Predicted {r.result??'No match'}</p>)}</details>
 </section>
}
