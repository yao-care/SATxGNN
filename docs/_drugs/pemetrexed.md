---
layout: default
title: Pemetrexed
parent: تنبؤ نموذجي فقط (L5)
nav_order: 641
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "PEMETREXED"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed: الاستطباب الجديد المتوقع Pleural adenomatoid tumor (مستوى الدليل L5). المنتجات المسجلة لدى SFDA: 8 (السارية: 8)"
---

# Pemetrexed
{: .fs-9 }

مستوى الأدلة: **L5** | دواعي الاستعمال المتوقعة: **3** 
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## ملخص في جملة واحدة

بيميتريكسيد دواء مضاد للأورام (مضاد للفولات)، يُستخدم أصلاً لعلاج سرطان الرئة غير صغير الخلايا وورم المتوسطة الجنبي الخبيث.
يتنبأ نموذج TxGNN بأنه قد يكون فعالاً في **ورم المتوسطة الصفاقي الخبيث**،
وتدعم هذا الاتجاه حالياً **6 تجارب سريرية** و**20 منشوراً علمياً**، ومعظمها من المرحلة الثانية وما دونها.

---

## نظرة سريعة

| البند | المحتوى |
|------|------|
| الاستطباب الأصلي | غير مسجل في البيانات المحلية |
| الاستطباب الجديد المتوقع | Pleural adenomatoid tumor |
| درجة تنبؤ TxGNN | 0.9999 |
| مستوى الأدلة | L5 |
| حالة السوق في السعودية | مُسوَّق (التراخيص السارية: 8 من 8) |
| عدد التراخيص | 8 (السارية: 8) |
| القرار الموصى به | المتابعة مع ضوابط (Proceed with Guardrails) |

---

## لماذا يُعد هذا التنبؤ معقولاً؟

وفقًا لقسم «Mechanism of Action» في معلومات الوصف المعتمدة من إدارة الغذاء والدواء الأمريكية (Prescribing Information) لـ Pemetrexed (ترجمة غير رسمية): «البيميتريكسيد مثبّط استقلابي مماثل للفولات يعطّل العمليات الاستقلابية المعتمدة على الفولات الضرورية لتضاعف الخلايا. وتُظهر الدراسات في المختبر أن البيميتريكسيد يثبّط سينثاز الثيميديلات (TS)، واختزال ثنائي هيدرو الفولات (DHFR)، وفورميل ترانسفيراز ريبونوكليوتيد الغليسيناميد (GARFT)، وهي إنزيمات معتمدة على الفولات تشارك في التخليق الحيوي من جديد لنوكليوتيدات الثيميدين والبيورين.» النص الأصلي بالإنجليزية: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0)، إصدار 2026-06-18؛ تاريخ الاطلاع 2026-11-20). وبحسب المعلومات المعروفة، يثبّط بيميتريكسيد عدة إنزيمات تعتمد على الفولات، منها thymidylate synthase وDHFR وGARFT، فيعطّل تخليق النيوكليوتيدات اللازمة لانقسام الخلايا السرطانية.

يشترك ورم المتوسطة الصفاقي مع الجنبي في البنية النسيجية والبيولوجيا العامة. وبيميتريكسيد مع البلاتين هو العلاج القياسي الراسخ للشكل الجنبي، وقد أظهرت تجربة من المرحلة الثالثة (Vogelzang 2003) تحسناً في البقاء مقارنة بالسيسبلاتين وحده. لذلك فإن تعميم العلاج على الموقع الصفاقي معقول بيولوجياً.

مع ذلك، فإن الأدلة الخاصة بالموقع الصفاقي تقتصر على المرحلة الثانية وما دونها، ولا توجد تجربة عشوائية من المرحلة الثالثة خاصة به. ويُذكر أن ورم المتوسطة الخبيث بوجه عام مدرج أصلاً ضمن الاستطبابات الأصلية، لذا فالتنبؤ يمثل توسيعاً نحو موقع تشريحي محدد أكثر من كونه استطباباً جديداً كلياً.

---

## أدلة التجارب السريرية

| رقم التجربة | المرحلة | الحالة | عدد المشاركين | أبرز النتائج |
|---------|------|------|------|---------|
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | المرحلة 2 | مكتملة | 48 | بيميتريكسيد مع جيمسيتابين كخط أول في ورم المتوسطة الجنبي أو الصفاقي؛ تشمل مرضى الصفاق مباشرة |
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | المرحلة 2 | قيد التجنيد | 66 | عشوائية: كاربوبلاتين وبيميتريكسيد وبيفاسيزوماب مع أتيزوليزوماب أو بدونه في ورم المتوسطة الصفاقي |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | المرحلة 2 | قيد التجنيد | 28 | ذراع واحد: سينتيليماب وبيفاسيزوماب مع بيميتريكسيد وسيسبلاتين في ورم المتوسطة الصفاقي غير القابل للاستئصال |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | المرحلة 2 | معلّقة | 66 | عشوائية: PIPAC مع العلاج الكيميائي الجهازي (سيسبلاتين + بيميتريكسيد) مقابل العلاج الجهازي وحده |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | المرحلة 2 | قيد التجنيد | 64 | عشوائية: علاج كيميائي داخل الصفاق أو وريدي بعد الجراحة الاستئصالية وHIPEC؛ دور بيميتريكسيد غير واضح |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | المرحلة 1/2 | نشطة غير مجنِّدة | 30 | TRC102 مع سيسبلاتين وبيميتريكسيد في الأورام الصلبة المتقدمة؛ المتوسطة الصفاقية فئة فرعية صغيرة |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | المرحلة 1 | مكتملة | 19 | سيسبلاتين وبيميتريكسيد وإيماتينيب في المتوسطة الخبيثة؛ مرحلة مبكرة ومعظمها جنبي |

---

## أدلة الأدبيات العلمية

| PMID | السنة | النوع | المجلة | أبرز النتائج |
|------|-----|------|------|---------|
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | دراسة سريرية | Jpn J Clin Oncol | فعالية وسلامة بيميتريكسيد مع سيسبلاتين كخط أول في ورم المتوسطة الصفاقي المتقدم |
| [41133016](https://pubmed.ncbi.nlm.nih.gov/41133016/) | 2025 | دراسة مقارنة | Clin Med Insights Oncol | مقارنة بيميتريكسيد-بلاتين مع جيمسيتابين-بلاتين كخط أول في ورم المتوسطة الصفاقي |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | دراسة بأثر رجعي | Expert Rev Anticancer Ther | تقييم فعالية بيميتريكسيد وسيسبلاتين كخط أول في ورم المتوسطة الصفاقي |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | دراسة مركز واحد | Tumori | فعالية وسلامة بيميتريكسيد وسيسبلاتين في مرضى لم يتلقوا علاجاً كيميائياً سابقاً |
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | مراجعة | JNCCN | خيارات العلاج الجهازي؛ التوصيات مستمدة في الغالب من تجارب المتوسطة الجنبية |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | دراسة أترابية | Ann Surg Oncol | تحليل استراتيجيات العلاج والنتائج في دراسة متعددة المراكز |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | مراجعة | J Clin Med | علاج ورم المتوسطة الصفاقي؛ الجراحة الاستئصالية مع HIPEC هي العلاج الأولي المفضل لدى المرضى المناسبين |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | مراجعة | Cancers | مسار التشخيص والعلاج؛ بقاء 5 سنوات نحو 20% |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | مراجعة | Transl Lung Cancer Res | مراجعة لورم المتوسطة الصفاقي النادر ذي الإنذار السيئ |
| [26941986](https://pubmed.ncbi.nlm.nih.gov/26941986/) | 2016 | مراجعة | J Gastrointest Oncol | تشخيص وتدبير مرضى ورم المتوسطة الصفاقي الخبيث |

---

<!-- review:begin sa-lt-20261225-pemetrexed-1 -->

## التجارب السريرية المسجلة في السعودية

يعرض هذا الجدول التجارب السريرية التدخلية (interventional) المسجلة في ClinicalTrials.gov التي يكون فيها Pemetrexed تدخلاً، ويقع موقع بحث واحد على الأقل من مواقعها في السعودية. يختلف هذا الجدول عن قسم «الأدلة من التجارب السريرية» في هذه الصفحة، الذي يتناول تجارب الاستطبابات التي يتنبأ بها النموذج دون تقييد بالدولة؛ أما هذا الجدول فيجيب عن سؤال: هل للدواء تجارب مسجلة في السعودية؟ عناوين التجارب وأسماء مواقع البحث منقولة كما وردت في بيانات التسجيل، دون ترجمة. تسجيل التجربة ليس دليلاً على فعالية الدواء، ولا يغيّر مستوى الأدلة أو التوصيات في هذه الصفحة.

| رقم التسجيل | عنوان التجربة | المرحلة | الحالة | عدد المشاركين | مواقع البحث في السعودية | الفترة |
|------|------|------|------|------|------|------|
| [NCT06561386](https://clinicaltrials.gov/study/NCT06561386) | A Study to Compare the Efficacy of Nivolumab and Relatlimab Plus Chemotherapy vs Pembrolizumab Plus Chemotherapy for Stage IV/Recurrent Non-squamous N… | Phase 3 | Recruiting | 1000 | King Fahad Specialist Hospital - Dammam · King Faisal Specialist Hospital · King Abdulaziz Medical City - National Guard Hospital | 2024-10-07 – 2032-08-04 |
| [NCT02542293](https://clinicaltrials.gov/study/NCT02542293) | Study of Durvalumab With Tremelimumab Versus SoC as 1st Line Therapy in Metastatic Non Small-Cell Lung Cancer (NSCLC) (NEPTUNE) | Phase 3 | Active Not Recruiting | 953 | Research Site | 2015-11-03 – 2026-12-31 |
| [NCT06875310](https://clinicaltrials.gov/study/NCT06875310) | A Study of Adagrasib Plus Pembrolizumab Plus Chemotherapy vs. Placebo Plus Pembrolizumab Plus Chemotherapy in Participants With Previously Untreated N… | Phase 3 | Recruiting | 630 | King Faisal Specialist Hospital · King Abdulaziz Medical City - National Guard Hospital · King Faisal Specialist Hospital and Research Center | 2025-04-24 – 2032-04-30 |
| [NCT06667076](https://clinicaltrials.gov/study/NCT06667076) | A Study of Amivantamab in Combination With Lazertinib, or Amivantamab in Combination With Platinum-Based Chemotherapy, for Common Epidermal Growth Fac… | Phase 2 | Recruiting | 480 | King Saud University Medical City · King Faisal Specialist Hospital & Research Center · King Abdulaziz Medical City | 2024-12-16 – 2030-12-26 |
| [NCT03137771](https://clinicaltrials.gov/study/NCT03137771) | Maintenance Chemotherapy With or Without Local Consolidative Therapy in Treating Patients With Stage IV Non-small Cell Lung Cancer | Phase 2 | Active Not Recruiting | 218 | King Faisal Specialist Hospital and Research Centre | 2017-04-07 – 2028-12 |
| [NCT00606021](https://clinicaltrials.gov/study/NCT00606021) | A Study Comparing of Two Different Chemotherapy Regimens, in Patients With Advanced Non-Squamous Non-Small Cell Lung Cancer | Phase 2 | Completed | 106 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-01 – 2010-12 |

المصدر: ClinicalTrials.gov (عامل التصفية AREA[LocationCountry]Saudi Arabia AND AREA[StudyType]INTERVENTIONAL) — عدد التجارب: 6، ويُعرض منها في الجدول 6، مرتبة حسب المرحلة وعدد المشاركين. تاريخ الاطلاع: 2026-12-25

<!-- review:end sa-lt-20261225-pemetrexed-1 -->

## معلومات السوق في المملكة العربية السعودية

ولا تتضمن بيانات التراخيص شكلاً صيدلانياً أو نص استطباب.

<!-- licenses:begin -->

| اسم المنتج المسجل (بالإنجليزية كما في SFDA) | المادة الفعالة (بالإنجليزية) | الشركة المصنّعة | الحالة |
|------|------|------|------|
| ALMETRA | PEMETREXED | Jiangsu Hansoh Pharmaceutical Group Co | ساري |
| Pemitax 500 mg Vial | PEMETREXED | Gland Pharma Limited | ساري |
| Alix | PEMETREXED | Hetero Labs Limited Unit – V | ساري |
| PEMETREXED SPC 500 mg Powder for Solution for Infusion | PEMETREXED | Dr. Reddy’s Laboratories Ltd. Formulation Unit VII | ساري |
| ALIMTA 500MG POWDER FOR SOLUTION FOR INFUSION | PEMETREXED | ELI LILLY | ساري |

يعرض الجدول أعلاه 5 من أصل 8 من المنتجات المسجلة في البيانات.

<!-- licenses:end -->

---

## السمية الخلوية

| البند | المحتوى |
|------|------|
| تصنيف السمية الخلوية | سام للخلايا تقليدي (مضاد استقلاب/مضاد للفولات) |
| خطر تثبيط نقي العظم | مرتفع نسبياً؛ تشير بيانات قاعدة المعرفة إلى موانع مرتبطة بقلة العدلات ونقص الصفيحات وفقر الدم وندرة المحببات |
| تصنيف القيء المحتمل | منخفض إلى متوسط (بحسب فئة الدواء) |
| بنود المراقبة | تعداد الدم الكامل مع الصيغة التفريقية، وظائف الكلى والكبد |
| الحماية أثناء التداول | يجب اتباع إجراءات التعامل مع الأدوية السامة للخلايا |

يُراجع نشرة العبوة للتحذيرات والاحتياطات التفصيلية، ومنها المكملات الفيتامينية المصاحبة المعتادة (حمض الفوليك وفيتامين B12) التي لم ترد في البيانات المجمعة.

---

<!-- review:begin sa-lf-20261225-pemetrexed-1 -->

## ملخص وقائع التسجيل في السعودية

هذا الجدول يولّده البرنامج من بيانات التسجيل لدى الهيئة العامة للغذاء والدواء (SFDA) المستخدمة في هذا التقرير. عدد المستحضرات المسجلة لـ Pemetrexed في هذه البيانات: 8، منها مدرج حالياً: 8، ولم يعد مدرجاً: 0. الأعداد في الجدول تحسب المستحضرات المدرجة فقط، ونصوص عمود البند منقولة بالإنجليزية كما وردت لدى SFDA دون ترجمة.

| الفئة | البند (بالإنجليزية كما لدى SFDA) | عدد المستحضرات المسجلة |
|------|------|------|
| المادة الفعالة (كما وردت لدى SFDA) | PEMETREXED | 8 |
| الشركة المصنّعة | Jiangsu Hansoh Pharmaceutical Group Co | 1 |
| الشركة المصنّعة | Gland Pharma Limited | 1 |
| الشركة المصنّعة | Hetero Labs Limited Unit – V | 1 |
| الشركة المصنّعة | Dr. Reddy’s Laboratories Ltd. Formulation Unit VII | 1 |
| الشركة المصنّعة | ELI LILLY | 1 |
| الشركة المصنّعة | بنود أخرى: 3 | 3 |
| نوع التركيبة | مستحضر بمادة فعالة واحدة | 8 |

المصدر: قائمة المستحضرات المسجلة لدى SFDA (البيانات المفتوحة) كما وردت في هذا التقرير، محسوبة على المستحضرات المدرجة حالياً، وعددها 8. يعيد البرنامج حساب الجدول كلما تغيّرت بيانات التسجيل. تاريخ الاطلاع: 2026-12-25

<!-- review:end sa-lf-20261225-pemetrexed-1 -->

## اعتبارات السلامة

- **موانع الاستعمال المستمدة من قاعدة المعرفة (وليس من نشرة العبوة):** أمراض الكلى وضعف وظائف الكلى، قيح الحالب، نقص الصفيحات، قلة العدلات، ندرة المحببات، فقر الدم (بما فيه فقر الدم كبير الكريات).
- **التداخلات الدوائية:** سُجّل 100 تداخل دوائي، ومن أمثلة التداخلات المتوسطة الشدة: الفاموتيدين، الرانيتيدين، السيميتيدين، الميتفورمين، حمض أسيتيل الساليسيليك (الأسبرين)، الأموكسيسيلين، ليفوفلوكساسين، الفانكومايسين، الأمينوغليكوزيدات (كاناميسين، نيومايسين)، بوليميكسين B، أمفوتريسين B بأشكاله، الميسالازين ومشتقاته.
- لم تتوفر تحذيرات رئيسية أو موانع استعمال من نشرة العبوة السعودية؛ يُرجع إلى النشرة للتفاصيل.

---

## الخلاصة والخطوات التالية

**القرار: المتابعة مع ضوابط (Proceed with Guardrails)**

**المبررات:**
- يستند الاستطباب الصفاقي إلى أدلة المرحلة الثانية (مثل NCT00061477 المكتملة) ودراسات رجعية متعددة، إضافة إلى الاستقراء المعقول من المعيار القياسي في الورم الجنبي (مستوى الأدلة L2). ولا توجد تجربة من المرحلة الثالثة خاصة بالموقع الصفاقي.

**للمضي قدماً يلزم:**
- الحصول على نشرة العبوة المعتمدة من هيئة الغذاء والدواء السعودية لتحديد التحذيرات وموانع الاستعمال (بيانات سلامة حرجة، وتحول دونها حالياً الفجوة في هذه البيانات).
- استكمال بيانات آلية العمل من DrugBank.
- متابعة نتائج التجارب الجارية في الورم الصفاقي (NCT05001880 وNCT06543069 وNCT03875144).
- وخطة مراقبة سلامة تشمل وظائف الكلى وتعداد الدم.

<!-- review:begin sa-lic-20261106-pemetrexed-1 -->

> **تصحيح بعد المراجعة (2026-11-06)**: كان النص الأصلي: «تقييم الوضع التنظيمي للمنتجات الملغاة، وخطة مراقبة سلامة تشمل وظائف الكلى وتعداد الدم.» حُذف: القول بأن تراخيص الدواء ملغاة أو أنه لا يوجد ترخيص سارٍ لا يطابق بيانات تسجيل الهيئة العامة للغذاء والدواء (2026-11-06). الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في قسم معلومات السوق. المصدر: [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data)؛ [الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/).

<!-- review:end sa-lic-20261106-pemetrexed-1 -->

**ملاحظة بشأن الاستطبابات الأخرى المتنبأ بها:** الأشكال الجنبية (الظهارية والساركومية والثنائية الطور) مغطاة إلى حد كبير بالاستطباب الأصلي، وأدلتها موروثة من الورم الجنبي عموماً. أما سرطان التامور فمستوى أدلته L4 ويُعد سؤالاً بحثياً.

<!-- review:begin log -->

## سجل المراجعة

فيما يلي سجل المراجعة لهذه الصفحة: معلومات رُوجعت مقابل بيانات الهيئة العامة للغذاء والدواء (SFDA). تقتصر التصحيحات على المعلومات الأساسية، ولم تُعَد كتابة تنبؤات النموذج أو مستويات الأدلة أو الاستنتاجات. استُبدلت العبارة التي تفيد بعدم توفر بيانات عن آلية العمل بمقتطف من معلومات الوصف الرسمية أو قاعدة البيانات المذكورة (مع ترجمة غير رسمية).

| تاريخ المراجعة | البند | الإجراء | المصدر |
|------|------|------|------|
| 2026-11-06 | حُذف: «تقييم الوضع التنظيمي للمنتجات الملغاة» | صُحّح (عُدّل في 2026-11-24؛ النسخة السابقة محفوظة في السجل) | [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data)؛ [الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/) |
| 2026-11-20 | استُبدلت عبارة «لا تتوفر بيانات عن آلية العمل» بمقتطف من معلومات الوصف الأمريكية | استُبدلت عبارة عدم توفر بيانات آلية العمل بمقتطف موثق المصدر | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-25 | ملخص وقائع التسجيل في السعودية (عدد المستحضرات المدرجة حالياً: 8) | أُضيف قسم موثّق بالمصادر | [قائمة المستحضرات المسجلة لدى الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/en/drugs-list) |
| 2026-12-25 | تجارب سريرية مسجلة في السعودية: 6 (مصفاة من ClinicalTrials.gov حسب دولة موقع البحث) | أُضيف قسم موثّق بالمصادر | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## إخلاء المسؤولية

هذا المحتوى لأغراض البحث فقط ولا يشكل نصيحة طبية.
يلزم التحقق السريري قبل أي تطبيق سريري.

---

