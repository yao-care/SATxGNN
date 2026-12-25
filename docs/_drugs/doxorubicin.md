---
layout: default
title: Doxorubicin
parent: أدلة مرتفعة (L1-L2)
nav_order: 280
drugbank_id: DB00997
evidence_level: L1
indication_count: 8
last_modified_at: 2026-11-24
description: "Doxorubicin: الاستطباب الجديد المتوقع ساركوما إوينغ (مستوى الدليل L1). الاستطباب الأصلي: اللوكيميا الليمفاوية الحادة، لمفوما هودجكن، اللمفوما غير الهودجكنية،…"
monitor_inn: "Doxorubicin"
predicted_indications: ["Ewing sarcoma", "well-differentiated fetal adenocarcinoma of the lung", "primary pulmonary lymphoma", "pulmonary blastoma", "monocytic leukemia", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "parameningeal embryonal rhabdomyosarcoma", "rhabdomyosarcoma (disease)"]
---

# Doxorubicin
{: .fs-9 }

مستوى الأدلة: **L1** | دواعي الاستعمال المتوقعة: **8** 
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

## دوكسوروبيسين: من اللوكيميا والأورام اللمفاوية إلى ساركوما إوينغ
{: .text-alpha }

## ملخص في جملة واحدة

دوكسوروبيسين دواء كيميائي سام للخلايا من فئة الأنثراسيكلينات، يُستخدم أصلاً في علاج اللوكيميا الليمفاوية الحادة وأورام هودجكن واللمفوما غير الهودجكنية.
يتنبأ نموذج TxGNN بأنه قد يكون فعالاً في علاج **ساركوما إوينغ (Ewing sarcoma)**.
تدعم هذا الاتجاه **26 تجربة سريرية** و**20 منشوراً علمياً** ضمن البيانات المجمّعة لهذا التقرير، منها عدة تجارب عشوائية من المرحلة الثالثة.

---

## نظرة سريعة

| البند | المحتوى |
|------|------|
| الاستطباب الأصلي | اللوكيميا الليمفاوية الحادة، لمفوما هودجكن، اللمفوما غير الهودجكنية، لمفوما الخلايا المعطفية، تكاثر الخلايا الهيستيوسيتية لانغرهانس (مستخلصة من الرسم المعرفي، إذ لا يتوفر نص استطباب في تراخيص السوق) |
| الاستطباب الجديد المتنبأ به | ساركوما إوينغ |
| درجة تنبؤ TxGNN | 0.9990 |
| مستوى الأدلة | L1 |
| حالة السوق في السعودية | مُسوَّق (التراخيص السارية: 8 من 8) |
| عدد التراخيص | 8 (السارية: 8) |
| القرار الموصى به | المضي قدماً مع ضوابط حماية (Proceed with Guardrails) |

---

## لماذا يُعد هذا التنبؤ معقولاً؟

وفقًا لقسم «Mechanism of Action» في معلومات الوصف المعتمدة من إدارة الغذاء والدواء الأمريكية (Prescribing Information) لـ Doxorubicin (ترجمة غير رسمية): «يُعتقد أن التأثير السام للخلايا لهيدروكلوريد الدوكسوروبيسين على الخلايا الخبيثة وتأثيراته السامة على مختلف الأعضاء مرتبطة بنشاطَي الدوكسوروبيسين في الإقحام بين قواعد النوكليوتيدات والارتباط بدهون الغشاء الخلوي. ويثبط الإقحام تضاعف النوكليوتيدات وعمل إنزيمات بوليميراز DNA وRNA.» النص الأصلي بالإنجليزية: "The cytotoxic effect of doxorubicin hydrochloride on malignant cells and its toxic effects on various organs are thought to be related to nucleotide base intercalation and cell membrane lipid binding activities of doxorubicin. Intercalation inhibits nucleotide replication and action of DNA and RNA polymerases." ([DailyMed: Oxderys (doxorubicin hydrochloride) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280fb2e-5070-46e1-a4ed-ba191359cedd)، إصدار 2026-11-12؛ تاريخ الاطلاع 2026-11-20). استناداً إلى المعلومات المعروفة، دوكسوروبيسين مثبّط لإنزيم توبوإيزوميراز II (TOP2A) ومُقحِم في الحمض النووي DNA، مما يسبب تلفاً في الحمض النووي في الخلايا الورمية سريعة التكاثر. ولا تتوفر بيانات ارتباط منشورة تؤكد الهدف الجزيئي الأساسي بشكل قاطع.

الاستطبابات الأصلية للدواء أورام دموية ولمفاوية، بينما ساركوما إوينغ ورم عظمي ونسيجي رخو يصيب الأطفال والشباب. يشترك المرضان في كون الخلايا الورمية سريعة الانقسام وحساسة للعوامل السامة للخلايا. ويُعد دوكسوروبيسين بالفعل ركيزة أساسية في النظام القياسي VDC/IE (فينكريستين، دوكسوروبيسين، سيكلوفوسفاميد بالتناوب مع إيفوسفاميد وإيتوبوسيد) لعلاج ساركوما إوينغ، مما يدعم معقولية تنبؤ النموذج.

---

## الأدلة من التجارب السريرية

يعرض الجدول أبرز التجارب (من أصل 26 تجربة مسجّلة):

| رقم التجربة | المرحلة | الحالة | عدد المشاركين | أبرز النتائج |
|---------|------|------|------|---------|
| [NCT00006734](https://clinicaltrials.gov/study/NCT00006734) | المرحلة 3 | مكتملة | 587 | مقارنة أنظمة كيميائية مضغوطة زمنياً مع العلاج الإشعاعي/الجراحة في ساركوما إوينغ |
| [NCT01231906](https://clinicaltrials.gov/study/NCT01231906) | المرحلة 3 | مكتملة | 642 | إضافة فينكريستين-توبوتيكان-سيكلوفوسفاميد إلى العلاج القياسي الخماسي (يتضمن دوكسوروبيسين) في ساركوما إوينغ غير النقيلية |
| [NCT02063022](https://clinicaltrials.gov/study/NCT02063022) | المرحلة 3 | مكتملة | 278 | تكثيف الجرعات مقابل العلاج القياسي في ساركوما إوينغ غير النقيلية |
| [NCT00020566](https://clinicaltrials.gov/study/NCT00020566) | المرحلة 3 | غير معروفة | 1200 | دراسة EURO-E.W.I.N.G.99 الأوروبية لأورام إوينغ |
| [NCT02306161](https://clinicaltrials.gov/study/NCT02306161) | المرحلة 3 | نشطة (لا تجنّد) | 312 | إضافة غانيتوماب إلى العلاج الكيميائي المتعدد في ساركوما إوينغ النقيلية حديثة التشخيص |
| [NCT00002516](https://clinicaltrials.gov/study/NCT00002516) | المرحلة 3 | غير معروفة | غير متوفر | دراسة EICESS 92 الأوروبية المقارنة لأنظمة العلاج الكيميائي |
| [NCT00003667](https://clinicaltrials.gov/study/NCT00003667) | المرحلة 2 | مكتملة | غير متوفر | VAC مع ديكسرازوكسان، مع أو بدون ImmTher، في ساركوما إوينغ عالية الخطورة |
| [NCT00038142](https://clinicaltrials.gov/study/NCT00038142) | المرحلة 2 | متوقفة | 46 | دراسة عشوائية لـ VACdxr؛ الأدلة محدودة لتوقفها المبكر |
| [NCT00002466](https://clinicaltrials.gov/study/NCT00002466) | المرحلة 2 | مكتملة | غير متوفر | نظام متعدد الأدوية يضم دوكسوروبيسين متبوعاً بالجراحة والعلاج الإشعاعي |
| [NCT01864109](https://clinicaltrials.gov/study/NCT01864109) | المرحلة 2 | نشطة (لا تجنّد) | 83 | إضافة إيرينوتيكان وتيموزولوميد إلى العلاج المعتمد على عوامل ألكلة في ساركوما إوينغ حديثة التشخيص |

**ملاحظة:** معظم هذه التجارب تختبر أنظمة علاجية مركّبة يكون دوكسوروبيسين أحد مكوناتها، لذا لا يمكن عزو الأثر إلى الدواء وحده.

---

## الأدلة من الأدبيات العلمية

| PMID | السنة | النوع | المجلة | أبرز النتائج |
|------|-----|------|------|---------|
| [12594313](https://pubmed.ncbi.nlm.nih.gov/12594313/) | 2003 | تجربة عشوائية | N Engl J Med | إضافة إيفوسفاميد وإيتوبوسيد إلى العلاج القياسي لساركوما إوينغ حديثة التشخيص |
| [36522207](https://pubmed.ncbi.nlm.nih.gov/36522207/) | 2022 | تجربة عشوائية (المرحلة 3) | Lancet | مقارنة نظامين كيميائيين في ساركوما إوينغ حديثة التشخيص (EE2012) |
| [36669140](https://pubmed.ncbi.nlm.nih.gov/36669140/) | 2023 | تجربة عشوائية (المرحلة 3) | J Clin Oncol | غانيتوماب مع علاج كيميائي مضغوط زمنياً في ساركوما إوينغ النقيلية |
| [23091096](https://pubmed.ncbi.nlm.nih.gov/23091096/) | 2012 | تجربة عشوائية | J Clin Oncol | العلاج الكيميائي المضغوط زمنياً في ساركوما إوينغ الموضعية |
| [31952545](https://pubmed.ncbi.nlm.nih.gov/31952545/) | 2020 | بروتوكول تجربة عشوائية | Trials | بروتوكول EURO EWING 2012 الدولي |
| [37403815](https://pubmed.ncbi.nlm.nih.gov/37403815/) | 2023 | مراجعة | Cancer | توصيات إجماعية من اللجنة الوطنية لأورام إوينغ |
| [25993235](https://pubmed.ncbi.nlm.nih.gov/25993235/) | 2015 | مراجعة | ASCO Educ Book | العلاج الجهازي للساركوما العظمية وساركوما إوينغ |
| [20152770](https://pubmed.ncbi.nlm.nih.gov/20152770/) | 2010 | مراجعة | Lancet Oncol | تحسّن البقاء من نحو 10% إلى نحو 75% في الأورام الموضعية بعد العلاج الكيميائي |
| [26304893](https://pubmed.ncbi.nlm.nih.gov/26304893/) | 2015 | مراجعة | J Clin Oncol | الإدارة الحالية لساركوما إوينغ والتوجهات المستقبلية |
| [37651654](https://pubmed.ncbi.nlm.nih.gov/37651654/) | 2023 | متابعة طويلة الأمد | J Clin Oncol | نتائج طويلة الأمد للعلاج المضغوط زمنياً (AEWS0031) |

---

<!-- review:begin sa-lt-20261225-doxorubicin-1 -->

## التجارب السريرية المسجلة في السعودية

يعرض هذا الجدول التجارب السريرية التدخلية (interventional) المسجلة في ClinicalTrials.gov التي يكون فيها Doxorubicin تدخلاً، ويقع موقع بحث واحد على الأقل من مواقعها في السعودية. يختلف هذا الجدول عن قسم «الأدلة من التجارب السريرية» في هذه الصفحة، الذي يتناول تجارب الاستطبابات التي يتنبأ بها النموذج دون تقييد بالدولة؛ أما هذا الجدول فيجيب عن سؤال: هل للدواء تجارب مسجلة في السعودية؟ عناوين التجارب وأسماء مواقع البحث منقولة كما وردت في بيانات التسجيل، دون ترجمة. تسجيل التجربة ليس دليلاً على فعالية الدواء، ولا يغيّر مستوى الأدلة أو التوصيات في هذه الصفحة.

| رقم التسجيل | عنوان التجربة | المرحلة | الحالة | عدد المشاركين | مواقع البحث في السعودية | الفترة |
|------|------|------|------|------|------|------|
| [NCT00312208](https://clinicaltrials.gov/study/NCT00312208) | Docetaxel in Breast Cancer | Phase 3 | Completed | 3299 | Sanofi-Aventis | 2001-11 – 2013-10 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | King Faisal Specialist Hospital and Research Center ( Site 5400) | 2025-06-30 – 2034-12-29 |
| [NCT05113251](https://clinicaltrials.gov/study/NCT05113251) | Trastuzumab Deruxtecan (T-DXd) Alone or in Sequence With THP, Versus Standard Treatment (ddAC-THP), in HER2-positive Early Breast Cancer | Phase 3 | Active Not Recruiting | 927 | Research Site | 2021-10-25 – 2027-04-30 |
| [NCT06356129](https://clinicaltrials.gov/study/NCT06356129) | Study to Compare the Effectiveness and Safety of Golcadomide Plus R-CHOP vs Placebo Plus R-CHOP in Participants With Previously Untreated High-risk La… | Phase 3 | Active Not Recruiting | 850 | Local Institution - 0439 · Local Institution - 0445 · Local Institution - 0438، ومواقع أخرى: 1 | 2024-06-19 – 2029-06-26 |
| [NCT01231906](https://clinicaltrials.gov/study/NCT01231906) | Combination Chemotherapy in Treating Patients With Non-Metastatic Extracranial Ewing Sarcoma | Phase 3 | Completed | 642 | King Faisal Specialist Hospital and Research Centre | 2010-11-24 – 2025-12-31 |
| [NCT03533582](https://clinicaltrials.gov/study/NCT03533582) | Cisplatin and Combination Chemotherapy in Treating Children and Young Adults With Hepatoblastoma or Liver Cancer After Surgery | Phase 3 | Active Not Recruiting | 537 | King Faisal Specialist Hospital and Research Centre | 2018-05-24 – 2027-03-31 |
| [NCT06911502](https://clinicaltrials.gov/study/NCT06911502) | A Study to Compare the Efficacy and Safety of Golcadomide in Combination With Rituximab (Golca + R) vs Investigator's Choice in Participants With Rela… | Phase 3 | Recruiting | 400 | Local Institution - 0099 · Local Institution - 0054 · Local Institution - 0052 | 2025-07-28 – 2030-07-31 |
| [NCT02176967](https://clinicaltrials.gov/study/NCT02176967) | Response and Biology-Based Risk Factor-Guided Therapy in Treating Younger Patients With Non-high Risk Neuroblastoma | Phase 3 | Active Not Recruiting | 391 | King Faisal Specialist Hospital and Research Centre | 2014-08-08 – 2027-10-06 |
| [NCT03007147](https://clinicaltrials.gov/study/NCT03007147) | Imatinib Mesylate and Combination Chemotherapy in Treating Patients With Newly Diagnosed Philadelphia Chromosome Positive Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 352 | King Faisal Specialist Hospital and Research Centre | 2017-08-08 – 2034-09-30 |
| [NCT00002539](https://clinicaltrials.gov/study/NCT00002539) | Combination Chemotherapy and Surgery With or Without G-CSF in Treating Patients With Osteosarcoma | Phase 3 | Completed | 214 | King Faisal Specialist Hospital and Research Centre | 1993-08 |
| [NCT01964391](https://clinicaltrials.gov/study/NCT01964391) | A Study of Participant Satisfaction and Safety With Subcutaneously Administered Trastuzumab (Herceptin) in Participants With Human Epidermal Growth Fa… | Phase 3 | Completed | 174 | International Medical Center (IMC) · King Khaled Uni Hospital; Oncology | 2014-02-21 – 2018-11-25 |
| [NCT04322318](https://clinicaltrials.gov/study/NCT04322318) | A Study of Combination Chemotherapy for Patients With Newly Diagnosed DAWT and Relapsed FHWT | Phase 2 | Recruiting | 256 | King Faisal Specialist Hospital and Research Centre | 2020-10-19 – 2027-07-01 |

المصدر: ClinicalTrials.gov (عامل التصفية AREA[LocationCountry]Saudi Arabia AND AREA[StudyType]INTERVENTIONAL) — عدد التجارب: 12، ويُعرض منها في الجدول 12، مرتبة حسب المرحلة وعدد المشاركين. تاريخ الاطلاع: 2026-12-25

<!-- review:end sa-lt-20261225-doxorubicin-1 -->

## معلومات السوق في المملكة العربية السعودية

الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في هذا القسم. نصوص الاستطباب المعتمدة وأشكال الجرعات غير متوفرة في البيانات المجمّعة.

<!-- review:begin sa-lic-20261201s-doxorubicin-1 -->

> **تصحيح بعد المراجعة (2026-12-01)**: كان النص الأصلي: «يوجد 8 تراخيص سارية من أصل 8 تراخيص، والدواء مسوَّق في هذا البلد.» حُذفت الأعداد والحالات الثابتة للتراخيص (مراجعة 2026-12-01) لأنها تتغير مع التحديث الأسبوعي لبيانات الهيئة العامة للغذاء والدواء؛ الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في قسم معلومات السوق. المصدر: [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data).

<!-- review:end sa-lic-20261201s-doxorubicin-1 -->

<!-- licenses:begin -->

| اسم المنتج المسجل (بالإنجليزية كما في SFDA) | المادة الفعالة (بالإنجليزية) | الشركة المصنّعة | الحالة |
|------|------|------|------|
| DOXORUBICIN 2MG-MLVIAL | DOXORUBICIN HYDROCHLORIDE | Fareva Unterach GmbH | ساري |
| ADRIBLASTINA 50MG/25ML VIAL | DOXORUBICIN HYDROCHLORIDE | PFIZER PERTH PTY LIMITED | ساري |
| ADRIBLASTINA 50MG VIAL & SOLV | DOXORUBICIN HYDROCHLORIDE | ACTAVIS | ساري |
| ADRIBLASTINA 10MG VIAL & SOLV | DOXORUBICIN HYDROCHLORIDE | ACTAVIS | ساري |
| Deroxi Liposomal 50 mg per 25 ml | DOXORUBICIN HYDROCHLORIDE | Natco Pharma Limited | ساري |

يعرض الجدول أعلاه 5 من أصل 8 من المنتجات المسجلة في البيانات.

<!-- licenses:end -->

---

## السمّية الخلوية

| البند | المحتوى |
|------|------|
| تصنيف السمّية الخلوية | سام للخلايا تقليدي (أنثراسيكلين، مثبّط توبوإيزوميراز II) |
| خطر تثبيط نقي العظم | مرتفع (قلة العدلات وقلة الصفيحات وفقر الدم شائعة) |
| تصنيف القيء المحدث | متوسط إلى مرتفع |
| بنود المراقبة | تعداد الدم الكامل مع الصيغة، وظائف الكبد والكلى، تقييم القلب (تخطيط صدى القلب/كسر القذف)، البيليروبين |
| الحماية أثناء التداول | يجب اتباع لوائح التعامل مع الأدوية السامة للخلايا |

يُنصح بالرجوع إلى تحذيرات النشرة الدوائية لتأكيد هذه البنود. كما أن السمّية القلبية التراكمية تستدعي تحديد الجرعة التراكمية القصوى ومراقبة القلب (وقد دُرس ديكسرازوكسان كعامل واقٍ للقلب).

---

<!-- review:begin sa-lf-20261225-doxorubicin-1 -->

## ملخص وقائع التسجيل في السعودية

هذا الجدول يولّده البرنامج من بيانات التسجيل لدى الهيئة العامة للغذاء والدواء (SFDA) المستخدمة في هذا التقرير. عدد المستحضرات المسجلة لـ Doxorubicin في هذه البيانات: 8، منها مدرج حالياً: 8، ولم يعد مدرجاً: 0. الأعداد في الجدول تحسب المستحضرات المدرجة فقط، ونصوص عمود البند منقولة بالإنجليزية كما وردت لدى SFDA دون ترجمة.

| الفئة | البند (بالإنجليزية كما لدى SFDA) | عدد المستحضرات المسجلة |
|------|------|------|
| المادة الفعالة (كما وردت لدى SFDA) | DOXORUBICIN HYDROCHLORIDE | 8 |
| الشركة المصنّعة | PFIZER PERTH PTY LIMITED | 2 |
| الشركة المصنّعة | ACTAVIS | 2 |
| الشركة المصنّعة | INTAS PHARMACEUTICALS LIMITED | 2 |
| الشركة المصنّعة | Fareva Unterach GmbH | 1 |
| الشركة المصنّعة | Natco Pharma Limited | 1 |
| نوع التركيبة | مستحضر بمادة فعالة واحدة | 8 |

المصدر: قائمة المستحضرات المسجلة لدى SFDA (البيانات المفتوحة) كما وردت في هذا التقرير، محسوبة على المستحضرات المدرجة حالياً، وعددها 8. يعيد البرنامج حساب الجدول كلما تغيّرت بيانات التسجيل. تاريخ الاطلاع: 2026-12-25

<!-- review:end sa-lf-20261225-doxorubicin-1 -->

## اعتبارات السلامة

استناداً إلى الرسم المعرفي (وليس نص النشرة الدوائية)، ترتبط حالات التالية بتعارض مع الدواء:

- **أمراض القلب:** قصور القلب الاحتقاني، اعتلال عضلة القلب (بما فيه الضخامي)، أمراض توصيل القلب، السكتة القلبية المفاجئة، أمراض القلب والأوعية عموماً.
- **اضطرابات الدم:** قلة العدلات، ندرة المحببات، قلة الكريات البيض، قلة الصفيحات، فقر الدم.
- **الكبد:** فشل الكبد وأمراض الكبد، فرط بيليروبين الدم ومتلازمة جيلبرت، أمراض المرارة.
- **أخرى:** العدوى (ومنها الفطرية)، نقص G6PD، فرط حمض اليوريك.

**التداخلات الدوائية:** لم تُسجَّل تداخلات دوائية سريرية؛ ويقتصر المسجّل على الارتباط الدوائي بالهدف الجزيئي TOP2A.

للحصول على التحذيرات وموانع الاستعمال المعتمدة يُرجى الرجوع إلى النشرة الدوائية.

---

## الاستنتاج والخطوات التالية

**القرار: المضي قدماً مع ضوابط حماية (Proceed with Guardrails)**

**المبررات:**
- يدعم الاستطباب عدة تجارب عشوائية مكتملة من المرحلة الثالثة (مستوى الأدلة L1)، ويُعد دوكسوروبيسين مكوناً أساسياً في النظام القياسي لساركوما إوينغ. غير أن الأدلة تخص أنظمة مركّبة، والسمّية القلبية تستدعي ضوابط.

<!-- review:begin sa-lic-20261201s-doxorubicin-2 -->

> **تصحيح بعد المراجعة (2026-12-01)**: كان النص الأصلي: «، والسمّية القلبية تستدعي ضوابط (الدواء مسوَّق في السعودية بـ 8 تراخيص سارية من أصل 8).» حُذفت الأعداد والحالات الثابتة للتراخيص (مراجعة 2026-12-01) لأنها تتغير مع التحديث الأسبوعي لبيانات الهيئة العامة للغذاء والدواء؛ الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في قسم معلومات السوق. المصدر: [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data).

<!-- review:end sa-lic-20261201s-doxorubicin-2 -->

**للمضي قدماً يلزم:**
- الحصول على نشرة الدواء المعتمدة من هيئة الغذاء والدواء السعودية (SFDA) واستخراج التحذيرات وموانع الاستعمال، وهي فجوة مانعة قبل الانتقال إلى فحص السلامة.
- استكمال بيانات آلية العمل التفصيلية من DrugBank.
- وضع خطة لمراقبة القلب وحدود الجرعة التراكمية، خاصة لدى الأطفال والشباب.
- تحديد مساهمة دوكسوروبيسين نفسه ضمن الأنظمة المركّبة.

<!-- review:begin sa-lic-20261106-doxorubicin-1 -->

> **تصحيح بعد المراجعة (2026-11-06)**: كان النص الأصلي: «توضيح مسار إعادة التسجيل أو الاستيراد في السعودية في ظل إلغاء جميع التراخيص. / تحديد مساهمة دوكسوروبيسين نفسه ضمن الأنظمة المركّبة.» حُذف: القول بأن تراخيص الدواء ملغاة أو أنه لا يوجد ترخيص سارٍ لا يطابق بيانات تسجيل الهيئة العامة للغذاء والدواء (2026-11-06). الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في قسم معلومات السوق. المصدر: [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data)؛ [الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/).

<!-- review:end sa-lic-20261106-doxorubicin-1 -->

---

### ملاحظة عن الاستطبابات الأخرى المتنبأ بها

فيما يلي ملخص موجز لبقية التنبؤات من حيث قوة الأدلة:

| الاستطباب المتنبأ به | مستوى الأدلة | التوصية |
|------|------|------|
| الساركوما الرابدية العضلية (Rhabdomyosarcoma) | L1 | المضي قدماً مع ضوابط حماية |
| الورم الأرومي الرئوي الجنبي (Pulmonary/pleuropulmonary blastoma) | L2 | المضي قدماً مع ضوابط حماية |
| ابيضاض الدم النخاعي المزمن BCR-ABL إيجابي | L2 | سؤال بحثي (الصلة محدودة بالمراحل المتقدمة) |
| الساركوما الرابدية العضلية الجنينية جنب السحائية | L3 | سؤال بحثي |
| اللمفوما الرئوية الأولية | L4 | سؤال بحثي |
| الورم العقدي العصبي الأرومي | L4 | تعليق (Hold) |
| الساركوما الرابدية العضلية الجنينية العنقودية للمهبل | L4 | تعليق (Hold) |
| الابيضاض الوحيدي | L5 | تعليق (Hold) |
| سرطان غدي جنيني متمايز جيداً في الرئة | L5 | تعليق (Hold) |

<!-- review:begin log -->

## سجل المراجعة

فيما يلي سجل المراجعة لهذه الصفحة: معلومات رُوجعت مقابل بيانات الهيئة العامة للغذاء والدواء (SFDA). تقتصر التصحيحات على المعلومات الأساسية، ولم تُعَد كتابة تنبؤات النموذج أو مستويات الأدلة أو الاستنتاجات. استُبدلت العبارة التي تفيد بعدم توفر بيانات عن آلية العمل بمقتطف من معلومات الوصف الرسمية أو قاعدة البيانات المذكورة (مع ترجمة غير رسمية).

| تاريخ المراجعة | البند | الإجراء | المصدر |
|------|------|------|------|
| 2026-11-06 | حُذف: «توضيح مسار إعادة التسجيل أو الاستيراد في السعودية في ظل إلغاء جميع التراخيص» | صُحّح (عُدّل في 2026-11-24؛ النسخة السابقة محفوظة في السجل) | [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data)؛ [الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/) |
| 2026-11-20 | استُبدلت عبارة «لا تتوفر بيانات عن آلية العمل» بمقتطف من معلومات الوصف الأمريكية | استُبدلت عبارة عدم توفر بيانات آلية العمل بمقتطف موثق المصدر | [DailyMed: Oxderys (doxorubicin hydrochloride) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280fb2e-5070-46e1-a4ed-ba191359cedd) |
| 2026-12-01 | «يوجد 8 تراخيص سارية من أصل 8 تراخيص، والدواء مسوَّق في هذا البلد.» ← «الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في هذا القسم.» | صُحّح | [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data) |
| 2026-12-01 | «، والسمّية القلبية تستدعي ضوابط (الدواء مسوَّق في السعودية بـ 8 تراخيص سارية من أصل 8).» ← «، والسمّية القلبية تستدعي ضوابط.» | صُحّح | [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data) |
| 2026-12-25 | ملخص وقائع التسجيل في السعودية (عدد المستحضرات المدرجة حالياً: 8) | أُضيف قسم موثّق بالمصادر | [قائمة المستحضرات المسجلة لدى الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/en/drugs-list) |
| 2026-12-25 | تجارب سريرية مسجلة في السعودية: 12 (مصفاة من ClinicalTrials.gov حسب دولة موقع البحث) | أُضيف قسم موثّق بالمصادر | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## إخلاء المسؤولية

هذا المحتوى لأغراض البحث فقط ولا يشكل نصيحة طبية.
يلزم التحقق السريري قبل أي تطبيق سريري.

---

