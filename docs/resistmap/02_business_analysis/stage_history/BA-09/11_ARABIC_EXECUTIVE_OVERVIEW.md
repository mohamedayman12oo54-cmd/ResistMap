# ResistMap — ملخص BA-09 بالعربي

> **BA-09 control notice | 5 November 2026.** BA-08 was approved by the Product Owner **as conditional desk-derived draft requirements**. BA-09 was separately authorized **for documentary verification and validation planning**. No stakeholder interviews, medical/lab/domain approvals, technical assessment, data-permission audit, benchmark or acceptance execution occurred here. BA-10 is **NOT STARTED**; implementation is **NOT AUTHORIZED**. Source BA08 snapshots remain unchanged.


## إحنا عملنا إيه؟
راجعنا **كل الـ66 Requirement** اللي اتكتبوا في BA08، مع مصادرهم وأصحاب قرارهم وربطهم بالاحتياجات. عملنا مراجعة لصياغتهم، واتساقهم، والأشياء اللي تخليهم قابلين للاختبار. **لكن ما عملناش مقابلات، ولا اختبارات علمية، ولا اعتمدنا أي سياسة حقوق بيانات أو موافقات مؤسسية.**

## أهم النتائج
1. **29 Functional-category entries** لها روابط من **32 Acceptance Scenario** مقترحة، لكن مفيش Scenario اتنفذت.
2. **37 Requirement تانية** مفيش لها Acceptance Scenario تفصيلي في BA08؛ جهزنا لها أسئلة تحقق مقترحة، مش اختبارات ناجحة.
3. **12 Quality Requirement** مش متحدد لها رقم نجاح أو Baseline معتمدة؛ معظم نصوصها بتقول “هنقيس”، مش “المعيار المقبول كام”.
4. `FR-25` لـ`FR-28` أقرب لمنهج مقارنة البدائل واتخاذ قرار Build/No-Build من كونها Features جوه M1. المعرفات الأصلية فضلنا محافظين عليها.
5. فيه مصطلحات محتاجة تعريف دقيق: `qualified`, `critical`, `available`, `comparable`, `reconstructable`, `approved`.
6. فصلنا بين مراجعة نتيجة علمية وبين اعتمادها رسميًا، وبين مشاهدة البيانات وبين تصريح تصديرها، وبين الـAST الأصلية والـGenomic Evidence.
7. الـ119 قضية القديمة انتقلت كلها بحالتها، وطلعنا 20 قضية جودة جديدة — الإجمالي **139**.

## الفرق بين Verification وValidation
- **Verification:** هل الـRequirement مكتوبة صح؟ واضحة؟ مش متعارضة؟ ليها مصدر؟ نقدر نحدد إزاي نختبرها؟ عملنا مراجعة وثائقية من النوع ده.
- **Validation:** هل الباحث الحقيقي محتاجها؟ هل الميكروبيولوجي موافق علميًا؟ هل المؤسسة مأذونة؟ هل M1 أحسن فعلًا من O0؟ **الجزء ده محتاج دليل بشري وتجارب وموافقات وما حصلش.**

## نتيجة المرحلة
اللي ينفع يتعتمد الآن هو **جودة مراجعة BA09 وخطة الاختبارات القادمة بصورة مشروطة**؛ مش الـ66 Requirement نفسها كجاهزة للتنفيذ. O0 لسه ممكن يكسب، I1 اختيار محدود، M1 مبدئي، M2 محجوب، وTrack B مؤجلة.

**BA10 لم تبدأ**، وممنوع انتقالنا ليها قبل موافقة منفصلة منك.
