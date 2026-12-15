import {docs,entry,folder,now,type Store} from './model.ts'

const projects=[
  ['New starter programme','Training','Hana Saleh','Welcome session','Reserve the training room and circulate the handbook.','Schedule conflict','Two presenters have overlapping time slots.','Attendance summary','Twelve participants attended. Two requested the recording.','001','006','007'],
  ['Quarterly planning','Operations','Youssef Adel','Review deadlines','Confirm team availability for the planning meeting.','Calendar review','The second meeting needs a new date.','Quarterly update','All teams submitted their draft schedules.','002','004','008'],
  ['Accessible publishing','Editorial','Nadia Karim','Review headings','Check heading order and descriptions before publication.','Style review','Choose one caption format for every table.','Editorial summary','Eight pages reviewed. Three captions still need revisions.','003','005','009'],
  ['Workshop feedback','Training','Omar Zaki','Feedback forms','Prepare anonymous questions for the closing session.','Form length','The current survey has too many questions.','Workshop summary','The team selected a shorter survey for the next workshop.','006','010'],
  ['Office handover','Operations','Layla Amin','Handover meeting','Confirm coverage and publish the updated rota.','Missing owner','Assign a substitute for the Friday afternoon shift.','Handover summary','The outgoing team has delivered the meeting minutes.','008','011'],
  ['Newsletter release','Editorial','Salma Ali','Proofread newsletter','Confirm authors and review the release checklist.','Image captions','Two illustrations still need attribution.','Release summary','The internal newsletter was approved for the archive.','009','012']
]
export function demoData(user:string):Store{
  const folders=projects.map(([title,group,author,task,body,issue,reason,report,summary,...numbers],i)=>{
    const f=folder(title,group+' · '+body,user)
    const date=new Date(Date.now()-i*86400000).toISOString()
    f.files=numbers.map(n=>'DOC-'+n).filter(id=>docs.some(d=>d[0]===id))
    f.members.push(entry(author,'Contributor',user),entry(projects[(i+1)%projects.length][2],'Viewer',user))
    const note=entry(task,body,author)
    note.history=['First draft — '+task]
    f.notes.push(note,entry('Review checklist','Review '+issue.toLowerCase()+' with '+author+' and record the decision.',user))
    f.disputes.push(entry(issue,reason,author))
    f.reports.push(entry(report,summary,user))
    f.archived=i===projects.length-1
    f.date=date
    for(const item of [...f.members,...f.notes,...f.disputes,...f.reports])item.date=date
    return f
  })
  return {folders,log:[{...entry('Welcome, '+user,'Fictional administrative workspace. Nothing is sent to the server.',user),date:now()},
    ...folders.map(f=>({...entry((f.archived?'Archived':'Prepared')+' · '+f.title,f.description,f.members[1].title),date:f.date}))]}
}
