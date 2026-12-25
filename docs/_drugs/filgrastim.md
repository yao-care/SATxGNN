---
layout: default
title: Filgrastim
parent: تنبؤ نموذجي فقط (L5)
nav_order: 354
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Filgrastim: الاستطباب الجديد المتوقع اضطراب إفراز الصفائح الدموية الأولي (primary release disorder of plat… (مستوى الدليل L5). الاستطباب الأصلي: نقص العدلات الخلقي الشديد، ونقص العدلات التكويني، واضط…"
monitor_inn: "FILGRASTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "C1 inhibitor deficiency", "serpinopathy with toxic serpin polymerization", "fetal and neonatal alloimmune thrombocytopenia", "platelet-type bleeding disorder"]
---

# Filgrastim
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

## فيلغراستيم: من نقص العدلات الخلقي إلى اضطراب إفراز الصفائح الدموية الأولي
{: .text-alpha }

## ملخص في جملة واحدة

فيلغراستيم هو عامل منبّه لمستعمرات الخلايا المحببة (G-CSF)، يُستخدم في الأصل لعلاج نقص العدلات (الخلقي الشديد، والتكويني، ونقص العدلات العائلي المزمن، واضطراب تكوّن الدم الدوري).
يتوقع نموذج TxGNN أنه قد يكون فعّالًا في **اضطراب إفراز الصفائح الدموية الأولي**، لكن التوقع حسابي بحت، إذ لا توجد **أي تجارب سريرية أو منشورات** تدعمه حاليًا.

---

## نظرة سريعة

| البند | المحتوى |
|------|------|
| الاستطباب الأصلي | نقص العدلات الخلقي الشديد، ونقص العدلات التكويني، واضطراب تكوّن الدم الدوري، ونقص العدلات العائلي المزمن (من الرسم المعرفي لـ TxGNN) |
| الاستطباب الجديد المتوقع | اضطراب إفراز الصفائح الدموية الأولي (primary release disorder of platelets) |
| درجة توقع TxGNN | 1.0000 |
| مستوى الأدلة | L5 |
| حالة السوق في السعودية | مُسوَّق (التراخيص السارية: 8 من 8) |
| عدد التراخيص | 8 (السارية: 8) |
| القرار الموصى به | Hold (إيقاف مؤقت) |

---

## لماذا يُعدّ هذا التوقع محل تساؤل؟

وفقًا لقسم «Mechanism of Action» في معلومات الوصف المعتمدة من إدارة الغذاء والدواء الأمريكية (Prescribing Information) لـ Filgrastim (ترجمة غير رسمية): «عوامل تحفيز المستعمرات بروتينات سكرية تؤثر في الخلايا المكونة للدم بالارتباط بمستقبلات نوعية على سطح الخلية وتحفيز التكاثر والالتزام بالتمايز وبعض التفعيل الوظيفي للخلايا النهائية. وG-CSF الداخلي المنشأ عامل محفز للمستعمرات نوعي للسلالة تنتجه الخلايا الوحيدة والأرومات الليفية والخلايا البطانية.» النص الأصلي بالإنجليزية: "Colony-stimulating factors are glycoproteins which act on hematopoietic cells by binding to specific cell surface receptors and stimulating proliferation‚ differentiation commitment‚ and some end-cell functional activation. Endogenous G-CSF is a lineage-specific colony-stimulating factor that is produced by monocytes‚ fibroblasts, and endothelial cells." ([DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7)، إصدار 2026-11-10؛ تاريخ الاطلاع 2026-11-20). وبحسب المعروف، فيلغراستيم عامل G-CSF يرتبط بمستقبل G-CSF على سلالة العدلات فيحفّز تكاثرها وتمايزها وإطلاقها من نقي العظم، وقد ثبتت فعاليته في أنواع نقص العدلات.

أما اضطرابات إفراز الصفائح فهي عيوب في وظيفة الصفائح (إفراز الحبيبات والتنشيط)، وليست نقصًا في العدلات. ولا توجد في البيانات المتاحة صلة آلية معقولة بين إشارات G-CSF وهذه الاضطرابات. لذلك يُعدّ التوقع ناتجًا حسابيًا لا تدعمه أدلة، ويحتاج إلى تحقق مختبري وسريري قبل أي استنتاج.

وينطبق التقييم نفسه على بقية التوقعات ذات الدرجات المرتفعة (مثل داء فون ويلبراند الكاذب، ووهن الصفائح لغلانزمان، ومتلازمة سكوت، ونقص C1 inhibitor)، فجميعها بلا أدلة سريرية وبلا رابط آلي واضح، ومصنّفة L5 وبقرار Hold.

---

## الأدلة السريرية

لا توجد حاليًا تجارب سريرية مسجلة ذات صلة باضطراب إفراز الصفائح الدموية الأولي.

للعلم، ارتبطت سبع تجارب بتوقع آخر هو «اضطراب نزفي صفيحي» (rank 10)، لكنها كلها بروتوكولات زراعة خلايا جذعية مكوّنة للدم، ويُرجّح أن فيلغراستيم فيها عامل داعم (تحريك الخلايا الجذعية أو استعادة العدلات)، وليست مختبِرة له كعلاج لاضطراب صفيحي (تصنيف الصلة C):

| رقم التجربة | المرحلة | الحالة | عدد المشاركين | أبرز النتائج |
|---------|------|------|------|---------|
| [NCT00296023](https://clinicaltrials.gov/study/NCT00296023) | غير منطبقة | مكتملة | 25 | زراعة خلايا جذعية محيطية خيفية بجرعات منخفضة للأورام الدموية عالية الخطورة |
| [NCT00004232](https://clinicaltrials.gov/study/NCT00004232) | المرحلة 1 | مكتملة | غير متاح | تعزيز نقي العظم بخلايا CD34 المخصّبة في الزراعة الخيفية |
| [NCT00054236](https://clinicaltrials.gov/study/NCT00054236) | المرحلة 1 | مكتملة | 55 | زراعة وحدات متعددة من دم الحبل السري بعد تهيئة غير مدمّرة للنقي |
| [NCT00301912](https://clinicaltrials.gov/study/NCT00301912) | المرحلة 2 | مسحوبة | 0 | بوسلفان وفludarabine كتهيئة قبل الزراعة؛ لم تُجرَ فعليًا |
| [NCT00295997](https://clinicaltrials.gov/study/NCT00295997) | غير منطبقة | غير معروفة | 35 | زراعة خيفية غير مدمّرة من متبرعين غير أقارب متطابقين |
| [NCT00080925](https://clinicaltrials.gov/study/NCT00080925) | المرحلة 1 | مكتملة | 20 | زراعة منخفضة الشدة من متبرعين أقارب متطابقين جزئيًا مع استنزاف الخلايا التائية |
| [NCT00004904](https://clinicaltrials.gov/study/NCT00004904) | المرحلة 1 | مكتملة | غير متاح | زراعة من متبرع قريب متطابق جزئيًا مع استنزاف الخلايا التائية وخلايا CD34 «veto» |

---

<!-- review:begin sa-lt-20261225-filgrastim-1 -->

## التجارب السريرية المسجلة في السعودية

يعرض هذا الجدول التجارب السريرية التدخلية (interventional) المسجلة في ClinicalTrials.gov التي يكون فيها Filgrastim تدخلاً، ويقع موقع بحث واحد على الأقل من مواقعها في السعودية. يختلف هذا الجدول عن قسم «الأدلة من التجارب السريرية» في هذه الصفحة، الذي يتناول تجارب الاستطبابات التي يتنبأ بها النموذج دون تقييد بالدولة؛ أما هذا الجدول فيجيب عن سؤال: هل للدواء تجارب مسجلة في السعودية؟ عناوين التجارب وأسماء مواقع البحث منقولة كما وردت في بيانات التسجيل، دون ترجمة. تسجيل التجربة ليس دليلاً على فعالية الدواء، ولا يغيّر مستوى الأدلة أو التوصيات في هذه الصفحة.

| رقم التسجيل | عنوان التجربة | المرحلة | الحالة | عدد المشاركين | مواقع البحث في السعودية | الفترة |
|------|------|------|------|------|------|------|
| [NCT03007147](https://clinicaltrials.gov/study/NCT03007147) | Imatinib Mesylate and Combination Chemotherapy in Treating Patients With Newly Diagnosed Philadelphia Chromosome Positive Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 352 | King Faisal Specialist Hospital and Research Centre | 2017-08-08 – 2034-09-30 |
| [NCT00438958](https://clinicaltrials.gov/study/NCT00438958) | Sibling Donor Peripheral Stem Cell Transplant or Sibling Donor Bone Marrow Transplant in Treating Patients With Hematologic Cancers or Other Diseases | Phase 3 | Completed | 230 | King Faisal Specialist Hospital and Research Center | 2007-03 |
| [NCT00002539](https://clinicaltrials.gov/study/NCT00002539) | Combination Chemotherapy and Surgery With or Without G-CSF in Treating Patients With Osteosarcoma | Phase 3 | Completed | 214 | King Faisal Specialist Hospital and Research Centre | 1993-08 |
| [NCT02275663](https://clinicaltrials.gov/study/NCT02275663) | Azacytidine Plus FLAG for Relapsed or Refractory AML | Phase 2 | Unknown | 37 | King Fahad Medical City | 2014-12 – 2018-10 |

المصدر: ClinicalTrials.gov (عامل التصفية AREA[LocationCountry]Saudi Arabia AND AREA[StudyType]INTERVENTIONAL) — عدد التجارب: 4، ويُعرض منها في الجدول 4، مرتبة حسب المرحلة وعدد المشاركين. تاريخ الاطلاع: 2026-12-25

<!-- review:end sa-lt-20261225-filgrastim-1 -->

## معلومات السوق في السعودية

الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في هذا القسم. بيانات شكل الجرعة والاستطباب المعتمد غير متوفرة في السجلات.

<!-- review:begin sa-lic-20261201s-filgrastim-1 -->

> **تصحيح بعد المراجعة (2026-12-01)**: كان النص الأصلي: «توجد 8 تراخيص سارية من أصل 8 تراخيص، والدواء مسوَّق.» حُذفت الأعداد والحالات الثابتة للتراخيص (مراجعة 2026-12-01) لأنها تتغير مع التحديث الأسبوعي لبيانات الهيئة العامة للغذاء والدواء؛ الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في قسم معلومات السوق. المصدر: [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data).

<!-- review:end sa-lic-20261201s-filgrastim-1 -->

<!-- licenses:begin -->

| اسم المنتج المسجل (بالإنجليزية كما في SFDA) | المادة الفعالة (بالإنجليزية) | الشركة المصنّعة | الحالة |
|------|------|------|------|
| NEUPOGEN 48 MU | FILGRASTIM | ROCHE | ساري |
| NEUPOGEN 30 MU | FILGRASTIM | ROCHE | ساري |
| Accofil 480 mcg/0.5 ml solution For injection/infusion | FILGRASTIM | INTAS PHARMACEUTICALS LIMITED | ساري |
| NIVESTIM 960 mcg Solution for Injection/ Infusion | FILGRASTIM | HOSPIRA ZAGREB D.O.O. | ساري |
| NIVESTIM 600 mcg Solution for Injection/ Infusion | FILGRASTIM | HOSPIRA ZAGREB D.O.O. | ساري |

يعرض الجدول أعلاه 5 من أصل 8 من المنتجات المسجلة في البيانات.

<!-- licenses:end -->

---

<!-- review:begin sa-lf-20261225-filgrastim-1 -->

## ملخص وقائع التسجيل في السعودية

هذا الجدول يولّده البرنامج من بيانات التسجيل لدى الهيئة العامة للغذاء والدواء (SFDA) المستخدمة في هذا التقرير. عدد المستحضرات المسجلة لـ Filgrastim في هذه البيانات: 8، منها مدرج حالياً: 8، ولم يعد مدرجاً: 0. الأعداد في الجدول تحسب المستحضرات المدرجة فقط، ونصوص عمود البند منقولة بالإنجليزية كما وردت لدى SFDA دون ترجمة.

| الفئة | البند (بالإنجليزية كما لدى SFDA) | عدد المستحضرات المسجلة |
|------|------|------|
| المادة الفعالة (كما وردت لدى SFDA) | FILGRASTIM | 8 |
| الشركة المصنّعة | ROCHE | 2 |
| الشركة المصنّعة | INTAS PHARMACEUTICALS LIMITED | 2 |
| الشركة المصنّعة | HOSPIRA ZAGREB D.O.O. | 2 |
| الشركة المصنّعة | IDT Biologika GmbH | 2 |
| نوع التركيبة | مستحضر بمادة فعالة واحدة | 8 |

المصدر: قائمة المستحضرات المسجلة لدى SFDA (البيانات المفتوحة) كما وردت في هذا التقرير، محسوبة على المستحضرات المدرجة حالياً، وعددها 8. يعيد البرنامج حساب الجدول كلما تغيّرت بيانات التسجيل. تاريخ الاطلاع: 2026-12-25

<!-- review:end sa-lf-20261225-filgrastim-1 -->

## اعتبارات السلامة

**التفاعلات الدوائية:** أظهر الاستعلام 100 تفاعل مسجّل، وفيما يلي أبرز ما ورد في القائمة المتاحة (جميعها بمستوى متوسط، من قاعدة DDInter):
- أدوية مشعّة وعلاجات مناعية إشعاعية: Iobenguane (I-131)، Fludeoxyglucose (18F)، Ibritumomab tiuxetan، Tositumomab، Tositumomab (I-131)
- أدوية كيميائية وخافضة للمناعة: Levamisole، Trimetrexate، Mercaptopurine، Paclitaxel، Azacitidine، Bendamustine، Altretamine، Arsenic trioxide، Asparaginase
- علاجات موجّهة وبيولوجية: Abemaciclib، Acalabrutinib، Aldesleukin، Alemtuzumab، Avapritinib، Belantamab mafodotin

وبالنسبة لبقية بيانات السلامة (التحذيرات وموانع الاستعمال)، يُرجى الرجوع إلى النشرة الدوائية.

---

## الخلاصة والخطوات التالية

**القرار: Hold (إيقاف مؤقت)**

**المبررات:**
- التوقع قائم على النموذج الحسابي فقط (L5) دون أي تجارب أو منشورات داعمة، ولا توجد صلة آلية واضحة بين G-CSF واضطرابات وظيفة الصفائح.
- بيانات السلامة الأساسية ناقصة.

<!-- review:begin sa-lic-20261201s-filgrastim-2 -->

> **تصحيح بعد المراجعة (2026-12-01)**: كان النص الأصلي: «يوجد 8 تراخيص سارية من أصل 8 في السعودية، والدواء مسوَّق، وبيانات» حُذفت الأعداد والحالات الثابتة للتراخيص (مراجعة 2026-12-01) لأنها تتغير مع التحديث الأسبوعي لبيانات الهيئة العامة للغذاء والدواء؛ الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في قسم معلومات السوق. المصدر: [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data).

<!-- review:end sa-lic-20261201s-filgrastim-2 -->

**للمضي قدمًا يلزم:**
- الحصول على النشرة الدوائية من موقع الهيئة العامة للغذاء والدواء (SFDA) واستخلاص التحذيرات وموانع الاستعمال، وهو شرط لازم قبل أي فحص سلامة.
- استكمال بيانات آلية العمل من DrugBank.
- إجراء مراجعة منهجية للأدبيات وأبحاث ما قبل سريرية لاختبار أي صلة بين إشارات G-CSF ووظيفة الصفائح.
- التحقق من إمكانية إعادة الترخيص أو توفر منتج بديل مرخّص في السعودية.

<!-- review:begin log -->

## سجل المراجعة

فيما يلي سجل المراجعة لهذه الصفحة: معلومات رُوجعت مقابل بيانات الهيئة العامة للغذاء والدواء (SFDA). تقتصر التصحيحات على المعلومات الأساسية، ولم تُعَد كتابة تنبؤات النموذج أو مستويات الأدلة أو الاستنتاجات. استُبدلت العبارة التي تفيد بعدم توفر بيانات عن آلية العمل بمقتطف من معلومات الوصف الرسمية أو قاعدة البيانات المذكورة (مع ترجمة غير رسمية).

| تاريخ المراجعة | البند | الإجراء | المصدر |
|------|------|------|------|
| 2026-11-20 | استُبدلت عبارة «لا تتوفر بيانات عن آلية العمل» بمقتطف من معلومات الوصف الأمريكية | استُبدلت عبارة عدم توفر بيانات آلية العمل بمقتطف موثق المصدر | [DailyMed: Releuko (filgrastim) prescribing information, Amneal Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=74e1ec6e-1630-4654-895c-2bd355f939e7) |
| 2026-12-01 | «توجد 8 تراخيص سارية من أصل 8 تراخيص، والدواء مسوَّق.» ← «الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في هذا القسم.» | صُحّح | [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data) |
| 2026-12-01 | «- يوجد 8 تراخيص سارية من أصل 8 في السعودية، والدواء مسوَّق، وبيانات» ← «- بيانات» | صُحّح | [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data) |
| 2026-12-25 | ملخص وقائع التسجيل في السعودية (عدد المستحضرات المدرجة حالياً: 8) | أُضيف قسم موثّق بالمصادر | [قائمة المستحضرات المسجلة لدى الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/en/drugs-list) |
| 2026-12-25 | تجارب سريرية مسجلة في السعودية: 4 (مصفاة من ClinicalTrials.gov حسب دولة موقع البحث) | أُضيف قسم موثّق بالمصادر | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## إخلاء المسؤولية

هذا المحتوى لأغراض البحث فقط ولا يشكل نصيحة طبية.
يلزم التحقق السريري قبل أي تطبيق سريري.

---

