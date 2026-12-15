import {useEffect,useId,useRef,useState,type ReactNode} from 'react'
import {Link} from 'react-router-dom'
import {ArrowUpRight,X} from 'lucide-react'

export type DataRow=Record<string,unknown>
const labels:Record<string,string>={id:'Reference',source_id:'Source reference',release_id:'Release reference',snapshot_key:'Release',provider_name:'Provider',provider_release:'Provider release',source_uri:'Source',source_kind:'Data type',retrieved_at:'Retrieved',record_kind:'Record type',row_ordinal:'Source row',antibiotic_raw:'Antibiotic',phenotype_raw:'Reported category',measurement_raw:'Measurement',method_raw:'Method',organism_raw:'Organism',country_raw:'Country',strain_raw:'Strain',collection_date_raw:'Collection date',question:'Research question',created_at:'Created',updated_at:'Updated',model_version_id:'Model reference',input_origin:'Input origin',case_id:'Research case',user_id:'Member',access_level:'Access level'}
const label=(key:string)=>labels[key]??key.replaceAll('_',' ').replace(/^./,s=>s.toUpperCase())
const short=(value:unknown)=>typeof value==='string'&&/^[0-9a-f-]{36}$/i.test(value)?value.slice(0,8)+'…'+value.slice(-4):String(value??'—')
const object=(value:unknown):value is DataRow=>typeof value==='object'&&value!==null&&!Array.isArray(value)
function Value({value}:{value:unknown}):ReactNode{
 if(value===null||value===undefined||value==='')return <span className="muted">Not reported</span>
 if(typeof value==='boolean')return value?'Yes':'No'
 if(Array.isArray(value))return value.length?<ul>{value.map((v,i)=><li key={i}><Value value={v}/></li>)}</ul>:<span className="muted">None</span>
 if(object(value))return <DataDetails row={value}/>
 return String(value)
}
export function DataDetails({row}:{row:DataRow}){return <dl className="core-details">{Object.entries(row).map(([key,value])=><div key={key}><dt>{label(key)}</dt><dd><Value value={value}/></dd></div>)}</dl>}
type Column={label:string;key:string;render:(row:DataRow)=>ReactNode}
const cell=(key:string,title?:string):Column=>({key,label:title??label(key),render:row=><Value value={row[key]}/>})
const ref=(row:DataRow)=>object(row.record)?row.record:row
const reference:Column={key:'reference',label:'Record',render:row=><span className="record-reference"><code title={String(ref(row).id??'')}>{short(ref(row).id)}</code>{ref(row).row_ordinal!==undefined&&<small>Source row {String(ref(row).row_ordinal)}</small>}</span>}
function columns(row:DataRow):Column[]{
 if('antibiotic_raw' in row)return [reference,cell('antibiotic_raw'),{key:'category',label:'Reported category',render:r=><span className={'data-tag '+(['S','I','R'].includes(String(r.phenotype_raw))?'category-'+r.phenotype_raw:'')}>{String(r.phenotype_raw??'Not reported')}</span>},{key:'measurement',label:'Measurement',render:r=>r.measurement_raw==null?'Not reported':[r.sign_raw,r.measurement_raw,r.unit_raw].filter(x=>x!=null&&x!=='').join(' ')},cell('method_raw')]
 if('organism_raw' in row)return [reference,cell('organism_raw'),cell('strain_raw'),cell('country_raw'),cell('collection_date_raw')]
 if('snapshot_key' in row)return [cell('snapshot_key'),cell('source_kind'),cell('provider_release'),cell('retrieved_at'),{key:'source',label:'Source reference',render:r=><code title={String(r.source_id)}>{short(r.source_id)}</code>}]
 if('provider_name' in row)return [cell('provider_name'),cell('namespace'),{key:'ref',label:'Source reference',render:r=><code title={String(r.id)}>{short(r.id)}</code>}]
 if('record_kind' in row)return [reference,cell('record_kind'),cell('source_kind'),{key:'release',label:'Release reference',render:r=><code title={String(r.release_id)}>{short(r.release_id)}</code>}]
 return Object.keys(row).filter(k=>!k.endsWith('sha256')&&!object(row[k])&&!Array.isArray(row[k])).slice(0,5).map(key=>({key,label:label(key),render:r=>typeof r[key]==='string'&&/^[0-9a-f-]{36}$/i.test(r[key] as string)?<code title={String(r[key])}>{short(r[key])}</code>:typeof r[key]==='string'&&(r[key] as string).length>160?<span title={String(r[key])}>{String(r[key]).slice(0,160)}…</span>:<Value value={r[key]}/>}))
}
export function DataTable({items,recordLinks=false}:{items:DataRow[];recordLinks?:boolean}){
 const [selected,setSelected]=useState<DataRow|null>(null)
 const modal=useRef<HTMLDialogElement>(null)
 const id=useId()
 useEffect(()=>{if(!selected)return;const el=modal.current;if(el&&!el.open)el.showModal();return()=>el?.close()},[selected])
 if(!items.length)return <div className="empty-state"><p>No records in this selection.</p><small>Choose another release or check your authorized evidence scope.</small></div>
 const fields=columns(items[0])
 return <><div className="scroll-table data-table" tabIndex={0} role="region" aria-label="Evidence records"><table><thead><tr>{fields.map(c=><th key={c.key} scope="col">{c.label}</th>)}<th scope="col">Details</th></tr></thead><tbody>{items.map((row,i)=><tr key={String(ref(row).id??i)}>{fields.map(c=><td key={c.key}>{c.render(row)}</td>)}<td>{(recordLinks||object(row.record))&&ref(row).id?<Link className="record-action" to={'/evidence/source-records/detail?id='+encodeURIComponent(String(ref(row).id))}>View record <ArrowUpRight size={16}/></Link>:<button className="record-action" onClick={()=>setSelected(row)}>View details <ArrowUpRight size={16}/></button>}</td></tr>)}</tbody></table></div>
 {selected&&<dialog className="record-dialog" ref={modal} aria-labelledby={id} onCancel={()=>setSelected(null)}><header><h2 id={id}>Record details</h2><button className="dialog-close" aria-label="Close record details" onClick={()=>setSelected(null)}><X/></button></header><DataDetails row={selected}/></dialog>}</>
}
