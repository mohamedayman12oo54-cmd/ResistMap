# ResistMap — ملخص BA-08 (Requirements Definition & Modeling)

> **Control notice — BA-08 v0.1 | 5 November 2026:** The Product Owner authorized **starting BA-08**, but has not approved this requirements package. Prior BA-01–BA-07 approvals were conditional documentary/desk analyses. Every listed BA-08 requirement is a **draft candidate**, even when it restates an approved scope boundary. No organism, antibiotic, AI model, source-join, real-world role, AST reinterpretation policy, database, API, UI or implementation scope is approved. **BA-09 has NOT started.**

## وصلنا لإيه؟

الـBusiness Analysis ما هيش مجرد كتابة قائمة Features. في BA-08 حوّلنا الاحتياجات اللي درسناها لبيانات Requirements **مرشحة ومتصلة بمصادرها**، من غير ما نقول إن فيه قرار ببناء المنصة.

- **66 Requirement مرشح** متقسمين إلى **8 Business** و**11 Stakeholder** و**29 Functional / Evaluation** و**12 Quality** و**6 Transition**.
- **9 Use Cases** مقترحة مبنية على Research Workflow، مش على SOP معمل فعلي.
- **32 Acceptance Scenarios** — كلها مصممة للاختبار، وما تنفذش واحد منها.
- **119 قضية** غير محسومة، فيهم 101 موروثة و18 جديدة.

## الفرق المهم بين الأنواع

**Business:** عايزين الباحث يقدر يرجّع المصدر ويعرف حدود أي استنتاج. ده هدف، مش شاشة.

**Stakeholder:** الباحث أو المراجع محتاجين معلومات وصلاحيات واضحة؛ والأطراف الفعلية لسه ما اتأكدتش.

**Functional:** لو قررنا M1 بعد المقارنة، فيه سلوك مرشح زي الحفاظ على الـAST الأصلية، وإظهار نقص البيانات، وتسجيل المراجعة. **مش وظائف معتمدة للتطوير**.

**Quality:** مطلوب نقيس صحة التفسير والتتبع وتكاليف المراجعة. **مفيش Accuracy أو وقت أو نسبة نجاح مخترعة**.

**Transition:** لو تغيرت طريقة العمل، مين هيدرب، ومين يوافق على مشاركة البيانات، ومين هيشغل ويصون الحل.

## O0 / I1 / M1

O0 يفضل له حق الفوز بالكامل: أدوات موجودة + SOP وNotebook جيدة. I1 قد تكفي لتحسين بسيط. M1 ما زالت مفضلة **للاختبار فقط**. M2 تحت المراجعات العلمية والفنية، وTrack B مؤجلة.

## أهم الحالات اللي خدت بالنا منها

عينة بجينوم من غير AST؛ نفس العزلة لها أكتر من Sequencing Run؛ MIC مكتوبة `>32`؛ تفسير قديم لـ`I` من غير معيار؛ جين مقاومة لا يتفق ظاهريًا مع AST؛ باحث مش مخول بالاعتماد؛ تصدير ممنوع؛ واتنين مراجعين مختلفين. ولا واحدة من دي اتعاملنا معاها كحالة حقيقية من معمل.

## الحالة النهائية

BA-08 **مسودة متطلبات موثقة مستنية اعتمادك المشروط**. BA-09 لم تبدأ، ومفيش أي Feature أو Policy أو AI Model أو Data Schema أو Implementation Scope اتعتمد.
