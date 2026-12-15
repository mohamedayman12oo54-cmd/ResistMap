import {docs} from './model.ts'
import {corpus,words} from './officeTerms.ts'

const categories=[...new Set(docs.map(d=>d[2]))]
function train(exclude=-1){
 const rows=corpus.map((tokens,i)=>({tokens,i})).filter(r=>r.i!==exclude)
 const vocabulary=new Set(rows.flatMap(r=>r.tokens))
 const classes=categories.map(label=>{
  const subset=rows.filter(r=>docs[r.i][2]===label)
  const tokens=subset.flatMap(r=>r.tokens)
  const counts=new Map<string,number>()
  for(const word of tokens)counts.set(word,1+(counts.get(word)??0))
  return {label,prior:Math.log(subset.length/rows.length),counts,total:tokens.length+vocabulary.size}
 })
 return (input:string)=>{
  const terms=[...new Set(words(input).filter(t=>vocabulary.has(t)))]
  const rank=classes.map(c=>({label:c.label,score:terms.reduce((v,t)=>v+Math.log((1+(c.counts.get(t)??0))/c.total),c.prior)})).sort((a,b)=>b.score-a.score)
  return {terms,label:terms.length&&rank[0].score-rank[1].score>0.05?rank[0].label:null}
 }
}
export const classify=train()
export const checks=docs.map(([id,title,expected,body],i)=>({id,title,expected,result:train(i)(title+' '+body).label}))
export const correct=checks.filter(r=>r.expected===r.result).length
