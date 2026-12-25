---
layout: default
title: Paclitaxel
parent: تنبؤ نموذجي فقط (L5)
nav_order: 623
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "PACLITAXEL"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Paclitaxel: الاستطباب الجديد المتوقع Parameningeal embryonal rhabdomyosarcoma (مستوى الدليل L5). المنتجات المسجلة لدى SFDA: 7 (السارية: 7)"
---

# Paclitaxel
{: .fs-9 }

مستوى الأدلة: **L5** | دواعي الاستعمال المتوقعة: **2** 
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

## Paclitaxel: Parameningeal embryonal rhabdomyosarcoma
{: .text-alpha }

## ملخص في جملة واحدة

باكليتاكسيل دواء كيميائي سام للخلايا من فئة التاكسانات، وتشير البيانات المجمّعة إلى أن مؤشراته الأصلية تشمل سرطان المبيض (إضافةً إلى اضطرابات أخرى مرتبطة بالمعرفة الحاسوبية مثل ارتفاع ضغط الدم والزرق مفتوح الزاوية).
يتوقع نموذج TxGNN أنه قد يكون فعالاً في **سرطان الثدي لدى الإناث**،
وتدعم هذا الاتجاه **تجارب سريرية متعددة (بينها تجارب من المرحلة الثالثة)** و**مطبوعات علمية** عديدة.
ويجدر التنبيه إلى أن الباكليتاكسيل يُستخدم فعلياً في علاج سرطان الثدي، لذا فهذه النتيجة تدعم استخداماً قائماً أكثر مما تمثل اكتشافاً جديداً لإعادة التوظيف.

---

## نظرة سريعة

| البند | المحتوى |
|------|------|
| المؤشر الأصلي | غير مسجل في البيانات المحلية |
| المؤشر الجديد المتوقع | Parameningeal embryonal rhabdomyosarcoma |
| درجة تنبؤ TxGNN | 0.9973 |
| مستوى الأدلة | L5 (حسب التقييم المعطى؛ لا تجربة مرحلة ثالثة ضمن أهم التجارب المعروضة لهذا المؤشر تحديداً) |
| حالة السوق في السعودية | مُسوَّق (التراخيص السارية: 7 من 7) |
| عدد التراخيص | 7 (السارية: 7) |
| القرار الموصى به | المتابعة مع ضوابط (Proceed with Guardrails) |

---

## لماذا يُعد هذا التنبؤ معقولاً؟

وفقًا لقسم «Mechanism of Action» في معلومات الوصف المعتمدة من إدارة الغذاء والدواء الأمريكية (Prescribing Information) لـ Paclitaxel (ترجمة غير رسمية): «جسيمات باكليتاكسيل المرتبطة بالبروتين للمعلّق القابل للحقن (المرتبطة بالألبومين) مثبّط للأنيبيبات الدقيقة يعزّز تجميع الأنيبيبات الدقيقة من ثنائيات التوبولين ويثبّت الأنيبيبات الدقيقة عن طريق منع زوال بلمرتها. ويؤدي هذا الثبات إلى تثبيط إعادة التنظيم الديناميكي الطبيعي لشبكة الأنيبيبات الدقيقة الضرورية للوظائف الخلوية الحيوية في الطور البيني والانقسام الفتيلي.» النص الأصلي بالإنجليزية: "Paclitaxel protein-bound particles for injectable suspension (albumin-bound) is a microtubule inhibitor that promotes the assembly of microtubules from tubulin dimers and stabilizes microtubules by preventing depolymerization. This stability results in the inhibition of the normal dynamic reorganization of the microtubule network that is essential for vital interphase and mitotic cellular functions." ([DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c)، إصدار 2025-09-17؛ تاريخ الاطلاع 2026-11-20). واستناداً إلى المعروف، ينتمي الباكليتاكسيل إلى فئة التاكسانات التي تثبّت الأنابيب الدقيقة (microtubules) في الخلية، فتوقف الانقسام الخلوي وتحفّز موت الخلايا المبرمج في الأورام سريعة الانقسام.

سرطان المبيض وسرطان الثدي ورمان صلبان من أورام النساء، ويستجيبان معاً للعلاج الكيميائي القائم على التاكسانات. وتوضح المراجعات المتاحة (مثل PMID 10791395 و9282422) أن الباكليتاكسيل والدوسيتاكسيل من المكوّنات المعتمدة علمياً في علاج سرطانات الثدي والرئة والمبيض.

لذلك فإن آلية تثبيت الأنابيب الدقيقة قابلة للتطبيق على سرطان الثدي، وهو ما تؤكده الممارسة السريرية الحالية.

---

## الأدلة من التجارب السريرية

يعرض الجدول أبرز التجارب ذات الصلة بالمؤشر المتوقع (سرطان الثدي لدى الإناث):

| رقم التجربة | المرحلة | الحالة | عدد المشاركين | أبرز النتائج |
|---------|------|------|------|---------|
| [NCT00667251](https://clinicaltrials.gov/study/NCT00667251) | المرحلة 3 | مكتملة | 652 | مقارنة علاج قائم على التاكسان مع لابتينيب مقابل ترastuzumab كخط أول في سرطان الثدي النقيلي الإيجابي لـ HER2 |
| [NCT01822314](https://clinicaltrials.gov/study/NCT01822314) | المرحلة 3 | مكتملة | 632 | دراسة ETNA: ناب-باكليتاكسيل مقابل باكليتاكسيل بالمذيب كعلاج مساعد قبل الجراحة |
| [NCT00553358](https://clinicaltrials.gov/study/NCT00553358) | المرحلة 3 | مكتملة | 455 | Neo-ALTTO: لابتينيب و/أو ترastuzumab مع باكليتاكسيل قبل الجراحة في HER2 الإيجابي |
| [NCT00006459](https://clinicaltrials.gov/study/NCT00006459) | المرحلة 3 | مكتملة | غير متوفر | جيمسيتابين مع باكليتاكسيل مقابل باكليتاكسيل وحده في سرطان الثدي المتقدم |
| [NCT00075270](https://clinicaltrials.gov/study/NCT00075270) | المرحلة 3 | مكتملة | 580 | لابتينيب مع باكليتاكسيل مقابل باكليتاكسيل وحده كخط أول في سرطان الثدي المتقدم |
| [NCT00431080](https://clinicaltrials.gov/study/NCT00431080) | المرحلة 3 | مكتملة | 478 | مقارنة دوسيتاكسيل مقابل باكليتاكسيل بعد FEC كعلاج مساعد في سرطان الثدي الإيجابي العقد |
| [NCT00003539](https://clinicaltrials.gov/study/NCT00003539) | المرحلة 2 | مكتملة | 50 | باكليتاكسيل أسبوعي مع هيرسبتين في سرطان الثدي النقيلي (صُنّفت مباشرة الصلة: A) |
| [NCT00006120](https://clinicaltrials.gov/study/NCT00006120) | المرحلة 2 | غير معروفة | غير متوفر | مقارنة جدولين لدوسيتاكسيل أو باكليتاكسيل في سرطان الثدي النقيلي (صُنّفت: A) |
| [NCT05020860](https://clinicaltrials.gov/study/NCT05020860) | المرحلة 2 | قيد التجنيد | 185 | ربط الاستجابة السريرية المبكرة بالاستجابة المرضية في العلاج قبل الجراحة |
| [NCT00934895](https://clinicaltrials.gov/study/NCT00934895) | المرحلة 1/2 | منتهية مبكراً | 27 | ناب-باكليتاكسيل مع RAD001 في سرطان الثدي المتقدم؛ عدد صغير وصيغة مختلفة |

ملاحظة: في كثير من هذه التجارب يكون الباكليتاكسيل جزءاً من النظام العلاجي الأساسي أو مقارِناً، وليس المتغير المختبَر وحده.

---

## الأدلة من الأدبيات

| PMID | السنة | النوع | المجلة | أبرز النتائج |
|------|-----|------|------|---------|
| [10791395](https://pubmed.ncbi.nlm.nih.gov/10791395/) | 2000 | مراجعة | Lancet | تحديث عن التاكسانات؛ نشاط معتبر في سرطانات الثدي والرئة والمبيض، واعتماد الباكليتاكسيل في الولايات المتحدة كعلاج مساعد لسرطان الثدي المبكر الإيجابي العقد |
| [9282422](https://pubmed.ncbi.nlm.nih.gov/9282422/) | 1997 | مراجعة | Drug Ther Bull | مراجعة الباكليتاكسيل والدوسيتاكسيل في سرطان الثدي والمبيض |
| [11147586](https://pubmed.ncbi.nlm.nih.gov/11147586/) | 2000 | تجربة سريرية (م2) | Cancer | دوكسوروبيسين مع باكليتاكسيل في سرطان الثدي المتقدم، وأهمية العلاج المساعد السابق بالأنثراسيكلين |
| [11745249](https://pubmed.ncbi.nlm.nih.gov/11745249/) | 2001 | دراسة سريرية | Cancer | دور الباكليتاكسيل في العلاج متعدد الوسائل لسرطان الثدي الالتهابي |
| [9296218](https://pubmed.ncbi.nlm.nih.gov/9296218/) | 1997 | دراسة تحديد الجرعة | Ann Oncol | الجرعة القصوى المحتملة لباكليتاكسيل مع سيكلوفوسفاميد في سرطان الثدي المتقدم |
| [10898354](https://pubmed.ncbi.nlm.nih.gov/10898354/) | 2000 | مراجعة | Cancer | تطورات العلاج الكيميائي لسرطان الثدي |
| [24823476](https://pubmed.ncbi.nlm.nih.gov/24823476/) | 2014 | دراسة آلية | Nat Commun | تغيّرات TEKT4 ومقاومة سرطان الثدي للباكليتاكسيل |
| [39317691](https://pubmed.ncbi.nlm.nih.gov/39317691/) | 2024 | حاسوبية/آلية | Chem Biol Drug Des | إمكانات توليفات الباكليتاكسيل ضد سرطان الثدي ومؤشرات حيوية |
| [20665703](https://pubmed.ncbi.nlm.nih.gov/20665703/) | 2011 | ما قبل سريرية | J Cell Physiol | ZD6474 يعزز التأثير المضاد للتكاثر والمحفّز لموت الخلايا للباكليتاكسيل |

---

<!-- review:begin sa-lt-20261225-paclitaxel-1 -->

## التجارب السريرية المسجلة في السعودية

يعرض هذا الجدول التجارب السريرية التدخلية (interventional) المسجلة في ClinicalTrials.gov التي يكون فيها Paclitaxel تدخلاً، ويقع موقع بحث واحد على الأقل من مواقعها في السعودية. يختلف هذا الجدول عن قسم «الأدلة من التجارب السريرية» في هذه الصفحة، الذي يتناول تجارب الاستطبابات التي يتنبأ بها النموذج دون تقييد بالدولة؛ أما هذا الجدول فيجيب عن سؤال: هل للدواء تجارب مسجلة في السعودية؟ عناوين التجارب وأسماء مواقع البحث منقولة كما وردت في بيانات التسجيل، دون ترجمة. تسجيل التجربة ليس دليلاً على فعالية الدواء، ولا يغيّر مستوى الأدلة أو التوصيات في هذه الصفحة.

| رقم التسجيل | عنوان التجربة | المرحلة | الحالة | عدد المشاركين | مواقع البحث في السعودية | الفترة |
|------|------|------|------|------|------|------|
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | King Faisal Specialist Hospital and Research Center ( Site 5400) | 2025-06-30 – 2034-12-29 |
| [NCT01572038](https://clinicaltrials.gov/study/NCT01572038) | A Study of Pertuzumab in Combination With Trastuzumab (Herceptin) and a Taxane in First-Line Treatment in Participants With Human Epidermal Growth Fac… | Phase 3 | Completed | 1436 | King Faisal Specialist Hospital & Research Centre; Oncology · King Abdul Aziz Medical City, King Fahd National Guard; Oncology | 2012-06-01 – 2019-09-20 |
| [NCT01239732](https://clinicaltrials.gov/study/NCT01239732) | A Study of the Addition of Avastin (Bevacizumab) to Carboplatin and Paclitaxel Therapy in Patients With Ovarian Cancer | Phase 3 | Completed | 1021 | Dammam | 2010-12 – 2015-03 |
| [NCT02542293](https://clinicaltrials.gov/study/NCT02542293) | Study of Durvalumab With Tremelimumab Versus SoC as 1st Line Therapy in Metastatic Non Small-Cell Lung Cancer (NSCLC) (NEPTUNE) | Phase 3 | Active Not Recruiting | 953 | Research Site | 2015-11-03 – 2026-12-31 |
| [NCT05113251](https://clinicaltrials.gov/study/NCT05113251) | Trastuzumab Deruxtecan (T-DXd) Alone or in Sequence With THP, Versus Standard Treatment (ddAC-THP), in HER2-positive Early Breast Cancer | Phase 3 | Active Not Recruiting | 927 | Research Site | 2021-10-25 – 2027-04-30 |
| [NCT01414608](https://clinicaltrials.gov/study/NCT01414608) | Cisplatin and Radiation Therapy With or Without Carboplatin and Paclitaxel in Patients With Locally Advanced Cervical Cancer | Phase 3 | Completed | 926 | King Faisal Specialist Hospital and Research Centre | 2012-01-09 – 2021-07-09 |
| [NCT03997123](https://clinicaltrials.gov/study/NCT03997123) | Capivasertib+Paclitaxel as First Line Treatment for Patients With Locally Advanced or Metastatic TNBC | Phase 3 | Active Not Recruiting | 923 | Research Site | 2019-06-25 – 2026-03-16 |
| [NCT05296798](https://clinicaltrials.gov/study/NCT05296798) | A Study to Evaluate the Efficacy and Safety of Giredestrant in Combination With Phesgo (Pertuzumab, Trastuzumab, and Hyaluronidase-zzxf) Versus Phesgo… | Phase 3 | Active Not Recruiting | 922 | King Faisal Specialist Hospital & Research Centre · National Guard King Abdulaziz Medical City · King Fahad Medical City | 2022-07-18 – 2030-12-31 |
| [NCT04494425](https://clinicaltrials.gov/study/NCT04494425) | Study of Trastuzumab Deruxtecan (T-DXd) vs Investigator's Choice Chemotherapy in HER2-low, Hormone Receptor Positive, Metastatic Breast Cancer | Phase 3 | Active Not Recruiting | 866 | Research Site | 2020-07-24 – 2026-06-19 |
| [NCT03125902](https://clinicaltrials.gov/study/NCT03125902) | A Study of Atezolizumab and Paclitaxel Versus Placebo and Paclitaxel in Participants With Previously Untreated Locally Advanced or Metastatic Triple N… | Phase 3 | Completed | 653 | King Fahad Specialist Hospital; Oncology · International Medical Center (IMC) · King Fahad Medical City; Gastroentrology | 2017-08-25 – 2023-01-17 |
| [NCT01964391](https://clinicaltrials.gov/study/NCT01964391) | A Study of Participant Satisfaction and Safety With Subcutaneously Administered Trastuzumab (Herceptin) in Participants With Human Epidermal Growth Fa… | Phase 3 | Completed | 174 | International Medical Center (IMC) · King Khaled Uni Hospital; Oncology | 2014-02-21 – 2018-11-25 |
| [NCT03839823](https://clinicaltrials.gov/study/NCT03839823) | Study to Compare the Combination of Ribociclib Plus Goserelin Acetate With Hormonal Therapy Versus Combination Chemotherapy in Premenopausal or Perime… | Phase 2 | Completed | 222 | Novartis Investigative Site | 2019-02-25 – 2023-05-10 |

المصدر: ClinicalTrials.gov (عامل التصفية AREA[LocationCountry]Saudi Arabia AND AREA[StudyType]INTERVENTIONAL) — عدد التجارب: 13، ويُعرض منها في الجدول 12، مرتبة حسب المرحلة وعدد المشاركين. تاريخ الاطلاع: 2026-12-25

<!-- review:end sa-lt-20261225-paclitaxel-1 -->

## معلومات السوق في المملكة العربية السعودية

ولم تتوفر نصوص المؤشرات المعتمدة ولا الأشكال الصيدلانية في البيانات.

<!-- licenses:begin -->

| اسم المنتج المسجل (بالإنجليزية كما في SFDA) | المادة الفعالة (بالإنجليزية) | الشركة المصنّعة | الحالة |
|------|------|------|------|
| EBETAXEL 6MG-ML SOLU. FOR I.V. INFUSION | PACLITAXEL | Fareva Unterach GmbH | ساري |
| ABRAXANE | PACLITAXEL | Abraxis BioScience, LLC | ساري |
| ANZATAX 6MG-ML VIAL | PACLITAXEL | HOSPIRA AUSTRALIA | ساري |
| Ebetaxel 30mg/5ml | PACLITAXEL | Fareva Unterach GmbH | ساري |
| Ebetaxel 150mg/25ml | PACLITAXEL | Fareva Unterach GmbH | ساري |

يعرض الجدول أعلاه 5 من أصل 7 من المنتجات المسجلة في البيانات.

<!-- licenses:end -->

---

## السمّية الخلوية

| البند | المحتوى |
|------|------|
| تصنيف السمّية الخلوية | علاج كيميائي تقليدي سام للخلايا (فئة التاكسانات، مثبّت للأنابيب الدقيقة) |
| خطر تثبيط نقي العظم | مرتفع: يُعد قلة العدلات من أبرز السمّيات، وتدعم ذلك علاقات الرسم المعرفي مع قلة العدلات ونقص الصفيحات وفقر الدم |
| تصنيف القيء المحتمل | منخفض إلى متوسط |
| بنود المراقبة | تعداد الدم الكامل مع الصيغة التفريقية، ووظائف الكبد والكلى، وتقييم الاعتلال العصبي المحيطي |
| الحماية أثناء التداول | يلزم اتباع لوائح التعامل مع الأدوية السامة للخلايا |

يُرجى الرجوع إلى تحذيرات ونشرة العبوة للتفاصيل الكاملة.

---

<!-- review:begin sa-lf-20261225-paclitaxel-1 -->

## ملخص وقائع التسجيل في السعودية

هذا الجدول يولّده البرنامج من بيانات التسجيل لدى الهيئة العامة للغذاء والدواء (SFDA) المستخدمة في هذا التقرير. عدد المستحضرات المسجلة لـ Paclitaxel في هذه البيانات: 7، منها مدرج حالياً: 7، ولم يعد مدرجاً: 0. الأعداد في الجدول تحسب المستحضرات المدرجة فقط، ونصوص عمود البند منقولة بالإنجليزية كما وردت لدى SFDA دون ترجمة.

| الفئة | البند (بالإنجليزية كما لدى SFDA) | عدد المستحضرات المسجلة |
|------|------|------|
| المادة الفعالة (كما وردت لدى SFDA) | PACLITAXEL | 7 |
| الشركة المصنّعة | Fareva Unterach GmbH | 4 |
| الشركة المصنّعة | Abraxis BioScience, LLC | 1 |
| الشركة المصنّعة | HOSPIRA AUSTRALIA | 1 |
| الشركة المصنّعة | HAUPT PHARMA WOLFRATSHAUSEN GMBH | 1 |
| نوع التركيبة | مستحضر بمادة فعالة واحدة | 7 |

المصدر: قائمة المستحضرات المسجلة لدى SFDA (البيانات المفتوحة) كما وردت في هذا التقرير، محسوبة على المستحضرات المدرجة حالياً، وعددها 7. يعيد البرنامج حساب الجدول كلما تغيّرت بيانات التسجيل. تاريخ الاطلاع: 2026-12-25

<!-- review:end sa-lf-20261225-paclitaxel-1 -->

## اعتبارات السلامة

لم تتوفر نصوص التحذيرات وموانع الاستعمال من نشرة العبوة المعتمدة.

**موانع الاستعمال المحتملة (من الرسم المعرفي، وليست من نص النشرة):** أمراض الكبد، وأمراض الكلى، وقلة العدلات وندرة المحببات، ونقص الصفيحات، وفقر الدم، والاعتلال العصبي المحيطي، واحتشاء عضلة القلب والسكتة القلبية المفاجئة، والربو، والداء السكري، والصدفية، وفرط بيليروبين الدم ومتلازمة جيلبرت، واضطرابات القلق.

**التداخلات الدوائية:** أُجري الاستعلام بنجاح وبلغ العدد الكلي 100 تداخل، ومن أبرز التداخلات متوسطة الشدة: أبريبيتانت، وسيميتيدين، وكلاريثروميسين، وكلوتريمازول، وديكساميثازون، وإليغلوستات، ومترونيدازول، وميكونازول، وروكسابيتانت، وروسوفاستاتين، وسيمفاستاتين، وتينيدازول، وتروغليتازون. وهناك تداخلات طفيفة مع حمض الأسكوربيك وليفوفلوكساسين.

**تقارير من الأدبيات:** أبلغت حالات عن التهاب رئوي خلالي، والتهاب العنبية، وحمامى راحة اليد المصحوبة بانحلال الظفر، وآفات في ظهارة القرنية، واعتلال عصبي مرتبط بالتاكسانات.

---

## الخلاصة والخطوات التالية

**القرار: المتابعة مع ضوابط (Proceed with Guardrails)**

**المبررات:**
- تدعم الأدلة استخدام الباكليتاكسيل في سرطان الثدي بتجارب متعددة من المرحلتين 2 و3 ومراجعات علمية، لكنه استخدام قائم أصلاً وليس اكتشافاً جديداً.

**للمضي قدماً يلزم:**
- الحصول على نشرة العبوة من موقع الهيئة العامة للغذاء والدواء وتحليل التحذيرات وموانع الاستعمال (فجوة حرجة تمنع الانتقال إلى فحص السلامة).
- استكمال بيانات آلية العمل من DrugBank.
- وضع خطة لمراقبة تثبيط نقي العظم والاعتلال العصبي والتداخلات الدوائية.

<!-- review:begin sa-lic-20261106-paclitaxel-1 -->

> **تصحيح بعد المراجعة (2026-11-06)**: كان النص الأصلي: «توضيح الوضع التنظيمي بعد إلغاء التراخيص السبعة وإمكانية إعادة التسجيل. / وضع خطة لمراقبة تثبيط نقي العظم والاعتلال العصبي والتداخلات الدوائية.» حُذف: القول بأن تراخيص الدواء ملغاة أو أنه لا يوجد ترخيص سارٍ لا يطابق بيانات تسجيل الهيئة العامة للغذاء والدواء (2026-11-06). الأعداد الحالية للتراخيص وحالاتها في جدول النظرة السريعة وجدول التراخيص في قسم معلومات السوق. المصدر: [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data)؛ [الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/).

<!-- review:end sa-lic-20261106-paclitaxel-1 -->

**ملاحظة حول المؤشرات الأخرى المتوقعة:** المؤشرات ER-positive وER-negative وhormone-resistant حصلت على قرار «المتابعة مع ضوابط»، بينما حصلت المؤشرات الأخرى (ورم إيرليك، وسرطان الثدي الثنائي، وسرطان الحلمة، والساركوما العضلية المخططة الجنينية) على «سؤال بحثي» أو «تعليق» لضعف الأدلة.

<!-- review:begin log -->

## سجل المراجعة

فيما يلي سجل المراجعة لهذه الصفحة: معلومات رُوجعت مقابل بيانات الهيئة العامة للغذاء والدواء (SFDA). تقتصر التصحيحات على المعلومات الأساسية، ولم تُعَد كتابة تنبؤات النموذج أو مستويات الأدلة أو الاستنتاجات. استُبدلت العبارة التي تفيد بعدم توفر بيانات عن آلية العمل بمقتطف من معلومات الوصف الرسمية أو قاعدة البيانات المذكورة (مع ترجمة غير رسمية).

| تاريخ المراجعة | البند | الإجراء | المصدر |
|------|------|------|------|
| 2026-11-06 | حُذف: «توضيح الوضع التنظيمي بعد إلغاء التراخيص السبعة وإمكانية إعادة التسجيل» | صُحّح (عُدّل في 2026-11-24؛ النسخة السابقة محفوظة في السجل) | [SFDA – البيانات المفتوحة (قائمة الأدوية المسجلة)](https://www.sfda.gov.sa/en/open-data)؛ [الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/) |
| 2026-11-20 | استُبدلت عبارة «لا تتوفر بيانات عن آلية العمل» بمقتطف من معلومات الوصف الأمريكية | استُبدلت عبارة عدم توفر بيانات آلية العمل بمقتطف موثق المصدر | [DailyMed: Paclitaxel Protein-Bound Particles For Injectable Suspension (Albumin-Bound) (paclitaxel) prescribing information, NorthStar Rx LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e9d5093-fbfc-470a-8520-811c46a8870c) |
| 2026-12-25 | ملخص وقائع التسجيل في السعودية (عدد المستحضرات المدرجة حالياً: 7) | أُضيف قسم موثّق بالمصادر | [قائمة المستحضرات المسجلة لدى الهيئة العامة للغذاء والدواء (SFDA)](https://www.sfda.gov.sa/en/drugs-list) |
| 2026-12-25 | تجارب سريرية مسجلة في السعودية: 12 (مصفاة من ClinicalTrials.gov حسب دولة موقع البحث) | أُضيف قسم موثّق بالمصادر | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## إخلاء المسؤولية

هذا المحتوى لأغراض البحث فقط ولا يشكل نصيحة طبية.
يلزم التحقق السريري قبل أي تطبيق سريري.

---

