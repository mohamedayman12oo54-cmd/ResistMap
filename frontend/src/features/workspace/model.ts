export type Entry = {id:string; title:string; text:string; date:string; by:string; history:string[]}
export type Folder = { id:string; title:string; description:string; archived:boolean; date:string; members:Entry[]; notes:Entry[]; disputes:Entry[]; reports:Entry[]; files:string[] }
export type Store = {folders:Folder[]; log:Entry[]}
export const uid=()=>crypto.randomUUID()
export const now=()=>new Date().toISOString()
export const stamp=(s:string)=>new Date(s).toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'})
export const docs=[
  ['DOC-001','Orientation handbook','Training','Guide for new team members and workspace navigation.'],
  ['DOC-002','Meeting agenda','Operations','Discuss onboarding, responsibilities and upcoming milestones.'],
  ['DOC-003','Writing checklist','Editorial','Review titles, clarity, accessibility and attribution.'],
  ['DOC-004','Calendar template','Operations','Plan team reviews and record deadlines.'],
  ['DOC-005','Layout guide','Editorial','Use consistent headings and descriptive link labels.'],
  ['DOC-006','Workshop outline','Training','Welcome, team introductions and feedback session.'],
  ['DOC-007','Training attendance','Training','Record workshop attendance and follow-up requests.'],
  ['DOC-008','Meeting minutes','Operations','Document decisions, owners and next actions after a meeting.'],
  ['DOC-009','Accessibility checklist','Editorial','Check image captions, headings and accessible navigation.'],
  ['DOC-010','Feedback survey','Training','Collect workshop participant feedback and suggestions.'],
  ['DOC-011','Shift handover','Operations','Identify rota changes and assign cover for each shift.'],
  ['DOC-012','Newsletter plan','Editorial','Confirm publication dates, authors and newsletter sections.']
]
export function entry(title:string,text:string,by:string):Entry{
  return {id:uid(),title,text,by,date:now(),history:[]}
}
export function folder(title:string,description:string,owner:string):Folder{
  return {id:uid(), title,description,date:now(),archived:false,members:[entry(owner,'Owner',owner)],notes:[],disputes:[],reports:[],files:[]}
}
export function seed(user:string): Store {
  const a=folder('Team orientation','Prepare the welcome session and assign responsibilities.',user)
  const b=folder('Documentation review','Improve readability and accessibility of the team handbook.',user)
  const c=folder('Workshop planning','Prepare the calendar and shared agenda.',user)
  a.files=['DOC-001','DOC-002']
  b.files=['DOC-003','DOC-005']
  c.files=['DOC-004']
  a.members.push(entry('Maya Ali','Contributor', user),entry('Karim Omar','Viewer',user))
  a.notes.push(entry('Welcome meeting','Confirm the meeting room and send the calendar invitation.','Maya Ali'))
  a.disputes.push(entry('Meeting time','The new time overlaps with the workshop. Review the calendar.','Karim Omar'))
  a.reports.push(entry('Orientation summary','Three team members are preparing the welcome session.',user))
  b.notes.push(entry('Editorial check','Review heading sizes and image descriptions.',user))
  return {folders:[a,b,c],log:[entry('Workspace initialized','Local examples created.',user)]}
}
export const capabilityLabels = {
  data_mode:'Data Mode',genomic:'Genomic Evidence',surveillance:'Surveillance',
  ml:'Machine Learning',external_disclosure:'External Disclosure',contract_version:'Contract Version'
}
export type Caps=Record<keyof typeof capabilityLabels,string>
export type Audit={id:string;action:string;actor_id:string|null;outcome:string;created_at:string;resource_type:string;resource_id:string|null;request_id:string|null}
export type AuditPage={items:Audit[];has_more:boolean}
export const caseRoot='/research-cases'
export const tabs=[
 ['Overview','overview'],['Evidence','evidence'],['Members','members'],['Eligibility','eligibility'],
 ['Comparison','comparison'],['Notes','notes'],['Disputes','disputes'],['Reports','reports']
]
export const titles: Record<string,string>={
  '/admin/requests':'Access Requests',
 '/ai-lab':'AI Research Lab','/ai-lab/data':'Data Intelligence','/ai-lab/models':'Practice Tests','/ai-lab/new':'New Prediction','/ai-lab/history':'Prediction History','/ai-lab/results':'Research Results','/ai-lab/performance':'Model Performance',
 '/assistant':'Document AI','/dashboard':'Research Dashboard','/account-profile':'Account Profile','/audit-events':'Audit Events','/audit-events/detail':'Audit Event Details',
 '/evidence/sources':'Evidence Sources','/evidence/source-releases':'Source Releases','/evidence/source-records':'Source Records','/evidence/source-records/detail':'Source Record Details',
 '/evidence/ast-observations':'AST Observations','/evidence/ast-observations/detail':'Observation Details',
 '/genome-explorer':'Genome Explorer','/genome-explorer/details':'Genome Details',
 '/identity-investigation':'Identity Investigation','/identity-investigation/workspace':'Investigation Results','/identity-investigation/search':'Identifier Search',
 '/research-analytics':'Research Analytics','/research-analytics/ast-distribution':'AST Distribution','/research-analytics/data-quality':'Data Quality',
 [caseRoot]:'Research Cases',
 ...Object.fromEntries(Object.entries({
 new:'Create Research Case',edit:'Edit Research Case',archive:'Archive Research Case',overview:'Case Overview',evidence:'Case Evidence', 'evidence/attach':'Attach Document','evidence/detach':'Detach Document',
 members:'Case Members','members/add':'Add Case Member','members/manage':'Manage Member Role','members/remove':'Remove Case Member',
 eligibility:'Case Eligibility',comparison:'Comparison Selection','comparison/results':'Comparison Results',
 notes:'Research Notes','notes/sample':'Research Notes','notes/new':'Add Note','notes/detail':'Note Details','notes/revise':'Revise Note',
 disputes:'Research Disputes','disputes/new':'Add Dispute','disputes/detail':'Dispute Details',
 reports:'Research Reports','reports/sample':'Report Details','reports/create':'Create Report Draft','reports/disclosure':'Disclosure Assessment'
 }).map(([key,value])=>[caseRoot+'/'+key,value]))
}
