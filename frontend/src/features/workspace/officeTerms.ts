import {docs} from './model.ts'
const keywords=[
  'دليل الموظفين الجدد التعريف الفريق onboarding welcome staff',
  'اجتماع الاجتماعات جدول اعمال المهام meetings agenda team',
  'كتابه الكتابه مراجعة تحرير النصوص writing proofreading',
  'مواعيد الاجازات تقويم جدول المواعيد deadlines scheduling',
  'تصميم تنسيق الخطوط العناوين layout formatting',
  'ورشة عمل تدريب ورش التدريب workshop learning',
  'تدريب المتدربين حضور الحضور attendance training',
  'محضر الاجتماع محاضر القرارات meetings decisions minutes',
  'الصور وصف اتاحة سهولة الوصول captions accessibility',
  'استبيان تقييم ملاحظات استطلاع survey feedback',
  'تسليم مناوبة وردية جدول العمل shift rota handover',
  'النشرة البريدية نشرة اخبار نشر newsletter publication'
]
export function words(text:string){
  return text.toLowerCase().replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/[\u064B-\u065F]/g,'').match(/[\p{L}\p{N}]+/gu)?.filter(w=>w.length>1&&!['to','the','for','and','من','في','عن'].includes(w))??[]
}
export const corpus=docs.map((d,i)=>words([d[1],d[2],d[3],keywords[i]].join(' ')))
