import {useState} from 'react'
import {Link} from 'react-router-dom'
import {Search, Sparkles} from 'lucide-react'
import {docs} from './model'

import {words,corpus} from './officeTerms'
function vector(tokens:string[]){
  const v=new Map<string,number>()
  for(const t of tokens){
    const freq=corpus.filter(row=>row.includes(t)).length
    if(freq)v.set(t,(v.get(t)??0)+1+Math.log((1+docs.length)/(1+freq)))
  }
  const norm=Math.hypot(...v.values())||1
  for(const [t,n] of v)v.set(t,n/norm)
  return v
}
const matrix=corpus.map(vector)
function search(text:string){
  const q=vector(words(text))
  const results=matrix.map((row,i)=>({
    doc:docs[i],
    score:[...q].reduce((total,[t,n])=>total+n*(row.get(t)??0),0)
  })).filter(r=>r.score>0).sort((a,b)=>b.score-a.score).slice(0,3)
  const votes=new Map<string,number>()
  for(const {doc,score} of results)votes.set(doc[2],(votes.get(doc[2])??0)+score)
  return {results,category:[...votes].sort((a,b)=>b[1]-a[1])[0]?.[0]}
}
export function DocumentAssistant({prefix}:{prefix:string}){
  const [query,setQuery]=useState('محضر الاجتماع')
  const {results,category}=search(query)
  return <div className="two wide">
    <section className="sheet">
      <h2><Sparkles/>Document finder</h2>
      <p>Search twelve example office documents in Arabic or English.</p>
      <input style={{width:'100%'}} maxLength={200} type="search" dir="auto" aria-label="Document query" value={query} onChange={e=>setQuery(e.target.value)}/>
      <div className="actions">{['محضر الاجتماع','تدريب','Newsletter','Accessibility'].map(s=><button type="button" key={s} className="minor" onClick={()=>setQuery(s)}>{s}</button>)}</div>
      <div aria-live="polite">
        {category?<h3>Suggested category · {category}</h3>:<p>No matching document. Try one of the examples.</p>}
        {results.map(({doc,score})=><Link key={doc[0]} className="list-link" to={prefix+'/evidence/source-records/detail?id='+doc[0]}>
          <span><Search/> {doc[1]}<small>{doc[3]}</small></span><small>{doc[0]} · Similarity {score.toFixed(2)}</small>
        </Link>)}
      </div>
    </section>
    <aside className="sheet"><h2>How it works</h2><p>Local TF-IDF search ranks sample documents by cosine similarity. Up to three neighbors vote for the category.</p><p>Scores measure text overlap. This tool does not search private content or make scientific predictions.</p><Link to={prefix+'/evidence/source-records'}>Browse all documents →</Link></aside>
  </div>
}
