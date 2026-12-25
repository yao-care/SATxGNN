---
layout: default
title: Tyrosine
parent: تنبؤ نموذجي فقط (L5)
nav_order: 851
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Tyrosine: الاستطباب الجديد المتوقع متلازمة ذيل الفرس (مستوى الدليل L5). الاستطباب الأصلي: غير متوفر (نصوص المؤشرات في تراخيص الهيئة العامة للغذاء والدواء فارغة)"
monitor_inn: "tyrosine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "angle-closure glaucoma", "hyperthyroidism", "postural orthostatic tachycardia syndrome", "hyperthyroxinemia", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "traumatic glaucoma", "aqueous misdirection", "neovascular glaucoma"]
---

# Tyrosine
{: .fs-9 }

مستوى الأدلة: **L5** | دواعي الاستعمال المتوقعة: **10** 
{: .fs-6 .fw-300 }

---

## جدول المحتويات
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## تقرير التقييم الصيدلاني

</div>

## التيروسين: من دعم التغذية الوريدية إلى متلازمة ذيل الفرس
{: .text-alpha }

## ملخص في جملة واحدة

التيروسين حمض أميني يُستخدم مكوّنًا في محاليل التغذية الوريدية (مثل Aminoplasmal وOlimel وSmofKabiven)، ولا تتوفر بيانات رسمية عن مؤشراته المرخّصة. يتنبأ نموذج TxGNN بأنه قد يكون مفيدًا في **متلازمة ذيل الفرس (cauda equina syndrome)** بدرجة 0.9977، لكن هذا التنبؤ **لا تدعمه أي تجارب سريرية ولا أي دراسات منشورة**، فهو تنبؤ نموذجي فقط.

---

## نظرة سريعة

| البند | المحتوى |
|------|------|
| المؤشر الأصلي | غير متوفر (نصوص المؤشرات في تراخيص الهيئة العامة للغذاء والدواء فارغة) |
| المؤشر الجديد المتوقع | متلازمة ذيل الفرس |
| درجة تنبؤ TxGNN | 0.9977 |
| مستوى الأدلة | L5 |
| حالة السوق في السعودية | مُسوَّق (التراخيص السارية: 11 من 11) |
| عدد التراخيص | 11 (السارية: 11) |
| القرار الموصى به | Hold (إيقاف مؤقت) |

---

## لماذا هذا التنبؤ معقول (أو غير معقول)؟

لا تتوفر حاليًا بيانات تفصيلية عن آلية عمل التيروسين في البيانات المجمّعة لهذا التقرير. التيروسين حمض أميني يُعدّ سلفًا للناقلات العصبية الكاتيكولامينية (الدوبامين والنورإبينفرين) ولهرمونات الغدة الدرقية.

أما متلازمة ذيل الفرس فهي حالة انضغاطية تصيب الجذور العصبية العجزية والقطنية السفلية. وبحسب التحليل، لا يوجد مسار آلي واضح يربط التيروسين بإصابة هذه الجذور العصبية. الدرجة المرتفعة (0.9977) ناتجة عن النموذج فقط، ولا يدعمها أي دليل سريري أو منشور، لذلك لا يمكن اعتبار التنبؤ مقنعًا في هذه المرحلة.

### المؤشرات التالية في الترتيب (للإحاطة)

| الترتيب | المؤشر المتوقع | الدرجة | الأدلة | ملاحظة |
|---|---|---|---|---|
| 2 | القصور العصبي المثاني (مصطلح قديم في الأنطولوجيا) | 0.9955 | لا شيء | المصطلح مهجور، ما يضعف قيمته هدفًا |
| 3 | الزرق المغلق الزاوية | 0.9954 | 4 أوراق ارتباطية | لا تختبر التيروسين علاجًا |
| 4 | فرط نشاط الغدة الدرقية | 0.9951 | تجربة واحدة و19 ورقة | الاتجاه غير مواتٍ (انظر السلامة) |
| 5 | متلازمة تسرع القلب الانتصابي الوضعي | 0.9946 | تقرير حالة واحد | يتعلق بمثبّط للتيروسين هيدروكسيلاز (عكس التيروسين) |
| 6 | فرط ثيروكسين الدم | 0.9946 | 3 أوراق أساسية | لا تدخّل بالتيروسين |
| 7 | مقاومة هرمون الدرقية (طفرة THRB) | 0.9940 | 4 أوراق | لا منطق علاجيًا واضحًا |
| 8 | الزرق الرضحي | 0.9935 | ورقة مراجعة واحدة | لا ارتباط مباشر |
| 9 | سوء توجيه الخلط المائي | 0.9935 | لا شيء | اضطراب ميكانيكي تشريحي |
| 10 | الزرق الوعائي الجديد | 0.9932 | 4 مراجعات | العلاج المعياري مضادات VEGF |

---

## الأدلة من التجارب السريرية

لا توجد حاليًا تجارب سريرية مسجلة ذات صلة بمتلازمة ذيل الفرس.

للعلم، أقرب تجربة ضمن التنبؤات الأخرى (فرط نشاط الغدة الدرقية):

| رقم التجربة | المرحلة | الحالة | عدد المشاركين | أبرز النتائج |
|---------|------|------|------|---------|
| [NCT06264544](https://clinicaltrials.gov/study/NCT06264544) | غير محددة (NA) | لم يبدأ التجنيد بعد | 150 | مكمّل يضم الزنك والسيلينيوم والتيروسين للوقاية من التسمم الدرقي لدى حاملي تعدد الأشكال r25191G/A في SEPP1؛ التقييم لا يعزل أثر التيروسين، فلا يوفر دليلًا مباشرًا |

---

## الأدلة من الأدبيات

لا توجد حاليًا أدبيات ذات صلة بمتلازمة ذيل الفرس.

---

## معلومات السوق في المملكة العربية السعودية

الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في هذا القسم. نصوص المؤشرات المعتمدة وأشكال الجرعات غير متوفرة. أبرز المنتجات:

<!-- review:begin sa-lic-20261201s-tyrosine-1 -->

> **تصحيح بعد المراجعة (2026-12-01)**: كان النص الأصلي: «جميع التراخيص الـ11 سارية (11 ترخيصاً صالحاً من 11).» حُذفت الأعداد والحالات الثابتة للتراخيص (مراجعة 2026-12-01) لأنها تتغير مع التحديث الأسبوعي لبيانات الهيئة العامة للغذاء والدواء؛ الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في قسم معلومات السوق. المصدر: [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data).

<!-- review:end sa-lic-20261201s-tyrosine-1 -->

<!-- licenses:begin -->

| اسم المنتج المسجل (بالإنجليزية كما في SFDA) | المادة الفعالة (بالإنجليزية) | الشركة المصنّعة | الحالة |
|------|------|------|------|
| AMINOPLASMAL B BRAUN 10% | TYROSINE,SERINE,PROLINE,GLUTAMIC ACID,ASPARTIC ACID,GLYCINE,ALANINE,ARGININE,TRYPTOPHAN,TH… | B. BRAUN | ساري |
| AMINOPLASMAL 15 % I.V INFUSION SOLN | TYROSINE,SERINE,GLUTAMIC ACID,ACETYLCYSTEINE,ASPARTIC ACID,PROLINE,ALANINE,HISTIDINE,VALIN… | B. BRAUN | ساري |
| OLIMEL N9 emulsion for infusion | GLUCOSE,OLIVE OIL,SOYA OIL,ALANINE,ARGININE,LYSINE,LEUCINE,PHENYLALANINE,GLYCINE,VALINE,PR… | Baxalta manufacturing Sarl | ساري |
| OLIMEL N5E emulsion for infusion | GLUCOSE,OLIVE OIL,SOYA OIL,ALANINE,SODIUM GLYCEROPHOSPHATE,ARGININE,LYSINE,GLYCINE,PHENYLA… | Baxalta Belgium Manufacturing SA | ساري |
| SMOFKABIVEN PERIPHERAL EMULSION for infusion | GLUCOSE,SOYA OIL,TRIGLYCERIDES MEDIUM CHAIN,OLIVE OIL,FISH OIL,ALANINE,ARGININE,GLYCINE,HI… | FRESENIUS KABI | ساري |

يعرض الجدول أعلاه 5 من أصل 11 من المنتجات المسجلة في البيانات.

<!-- licenses:end -->

---

<!-- review:begin sa-lf-20261225-tyrosine-1 -->

## ملخص وقائع التسجيل في السعودية

هذا الجدول يولّده البرنامج من بيانات التسجيل لدى الهيئة العامة للغذاء والدواء (SFDA) المستخدمة في هذا التقرير. عدد المستحضرات المسجلة لـ Tyrosine في هذه البيانات: 11، منها مدرج حالياً: 11، ولم يعد مدرجاً: 0. الأعداد في الجدول تحسب المستحضرات المدرجة فقط، ونصوص عمود البند منقولة بالإنجليزية كما وردت لدى SFDA دون ترجمة.

| الفئة | البند (بالإنجليزية كما لدى SFDA) | عدد المستحضرات المسجلة |
|------|------|------|
| المادة الفعالة (كما وردت لدى SFDA) | TYROSINE,SERINE,PROLINE,GLUTAMIC ACID,ASPARTIC ACID,GLYCINE,ALANINE,ARGININE,TRYPTOPHAN,THREONINE,PHENYLALANINE,METHIONINE,LYSINE,LEUCINE,ISOLEUCINE5,VALINE,HISTIDINE | 1 |
| المادة الفعالة (كما وردت لدى SFDA) | TYROSINE,SERINE,GLUTAMIC ACID,ACETYLCYSTEINE,ASPARTIC ACID,PROLINE,ALANINE,HISTIDINE,VALINE,TRYPTOPHAN,THREONINE,PHENYLALANINE,METHIONINE,LYSINE,LEUCINE,ISOLEUCINE5,ARGININE,GLYCINE | 1 |
| المادة الفعالة (كما وردت لدى SFDA) | GLUCOSE,OLIVE OIL,SOYA OIL,ALANINE,ARGININE,LYSINE,LEUCINE,PHENYLALANINE,GLYCINE,VALINE,PROLINE,GLUTAMIC ACID,THREONINE,ISOLEUCINE5,METHIONINE,SERINE,HISTIDINE,ASPARTIC ACID,TRYPTOPHAN,TYROSINE | 1 |
| المادة الفعالة (كما وردت لدى SFDA) | GLUCOSE,OLIVE OIL,SOYA OIL,ALANINE,SODIUM GLYCEROPHOSPHATE,ARGININE,LYSINE,GLYCINE,PHENYLALANINE,POTASSIUM CHLORIDE,VALINE,HISTIDINE,PROLINE,GLUTAMIC ACID,ISOLEUCINE5,METHIONINE,THREONINE,SODIUM ACETATE,SERINE,ASPARTIC ACID,MAGNESIUM CHLORIDE,TRYPTOPHAN, CALCIUM CHLORIDE,TYROSINE | 1 |
| المادة الفعالة (كما وردت لدى SFDA) | OLIVE OIL,SOYA OIL,ALANINE,ARGININE,ASPARTIC ACID,GLUTAMIC ACID,GLYCINE,HISTIDINE,ISOLEUCINE5,LEUCINE,METHIONINE,PHENYLALANINE,PROLINE,SERINE,THREONINE,TRYPTOPHAN,TYROSINE,VALINE,SODIUM ACETATE,SODIUM GLYCEROPHOSPHATE,POTASSIUM CHLORIDE,MAGNESIUM CHLORIDE, CALCIUM CHLORIDE,GLUCOSE,LYSINE | 1 |
| المادة الفعالة (كما وردت لدى SFDA) | OLIVE OIL,SOYA OIL,ALANINE,ARGININE,ASPARTIC ACID,GLUTAMIC ACID,GLYCINE,HISTIDINE,ISOLEUCINE5,LEUCINE,LYSINE,METHIONINE,PHENYLALANINE,PROLINE,SERINE,THREONINE,TRYPTOPHAN,TYROSINE,VALINE,GLUCOSE,SODIUM ACETATE,SODIUM GLYCEROPHOSPHATE,POTASSIUM CHLORIDE,MAGNESIUM CHLORIDE, CALCIUM CHLORIDE | 1 |
| المادة الفعالة (كما وردت لدى SFDA) | بنود أخرى: 5 | 5 |
| الشركة المصنّعة | Baxalta Belgium Manufacturing SA | 6 |
| الشركة المصنّعة | B. BRAUN | 2 |
| الشركة المصنّعة | FRESENIUS KABI | 2 |
| الشركة المصنّعة | Baxalta manufacturing Sarl | 1 |
| نوع التركيبة | مستحضر مركّب | 11 |

المصدر: قائمة المستحضرات المسجلة لدى SFDA (البيانات المفتوحة) كما وردت في هذا التقرير، محسوبة على المستحضرات المدرجة حالياً، وعددها 11. يعيد البرنامج حساب الجدول كلما تغيّرت بيانات التسجيل. تاريخ الاطلاع: 2026-12-25

<!-- review:end sa-lf-20261225-tyrosine-1 -->

## اعتبارات السلامة

- **مؤشر مقلق في التنبؤات المصاحبة:** التيروسين ركيزة في تخليق هرمونات الغدة الدرقية، لذا قد يزيد المكمّل نظريًا حالات فرط نشاط الغدة الدرقية أو فرط الثيروكسين بدل علاجها. هذه مسألة سلامة وليست إشارة لإعادة توظيف الدواء.
- لم تُرصد تفاعلات دوائية في البيانات المتاحة.

لمعلومات التحذيرات وموانع الاستعمال، يُرجى الرجوع إلى النشرة الدوائية المعتمدة.

---

## الخلاصة والخطوات التالية

**القرار: Hold (إيقاف مؤقت)**

**المبررات:**
- التنبؤ يعتمد على النموذج وحده (L5)، دون تجارب أو أدبيات أو ارتباط آلي معقول بمتلازمة ذيل الفرس.
- لا تتوفر نشرة دوائية لتقييم السلامة، وهي فجوة مانعة للتقدم.

<!-- review:begin sa-lic-20261201s-tyrosine-2 -->

> **تصحيح بعد المراجعة (2026-12-01)**: كان النص الأصلي: «التراخيص السعودية سارية (11 ترخيصاً صالحاً من 11)، ولا تتوفر» حُذفت الأعداد والحالات الثابتة للتراخيص (مراجعة 2026-12-01) لأنها تتغير مع التحديث الأسبوعي لبيانات الهيئة العامة للغذاء والدواء؛ الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في قسم معلومات السوق. المصدر: [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data).

<!-- review:end sa-lic-20261201s-tyrosine-2 -->

**للمضي قدمًا يلزم:**
- الحصول على النشرة الدوائية من موقع الهيئة العامة للغذاء والدواء وتحليل التحذيرات وموانع الاستعمال.
- استكمال بيانات آلية العمل من DrugBank.
- إجراء مراجعة منهجية للأدبيات حول التيروسين والاضطرابات العصبية الانضغاطية، أو دراسات ما قبل سريرية تبرر الفرضية.
- التحقق من تصنيف المؤشر وتقييم جدوى إعادة تفعيل منتج مرخّص، مع استبعاد المؤشرات ذات الاتجاه غير المواتي (أمراض فرط الدرقية).

<!-- review:begin log -->

## سجل المراجعة

فيما يلي سجل المراجعة لهذه الصفحة: معلومات رُوجعت مقابل بيانات الهيئة العامة للغذاء والدواء (SFDA). تقتصر التصحيحات على المعلومات الأساسية، ولم تُعَد كتابة تنبؤات النموذج أو مستويات الأدلة أو الاستنتاجات.

| تاريخ المراجعة | البند | الإجراء | المصدر |
|------|------|------|------|
| 2026-12-01 | «جميع التراخيص الـ11 سارية (11 ترخيصاً صالحاً من 11).» ← «الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في هذا القسم.» | صُحّح | [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data) |
| 2026-12-01 | «- التراخيص السعودية سارية (11 ترخيصاً صالحاً من 11)، ولا تتوفر» ← «- لا تتوفر» | صُحّح | [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data) |
| 2026-12-25 | ملخص وقائع التسجيل في السعودية (عدد المستحضرات المدرجة حالياً: 11) | أُضيف قسم موثّق بالمصادر | [قائمة المستحضرات المسجلة لدى الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/en/drugs-list) |

<!-- review:end log -->

## إخلاء المسؤولية

هذا المحتوى لأغراض البحث فقط ولا يشكل نصيحة طبية.
يلزم التحقق السريري قبل أي تطبيق سريري.

---

