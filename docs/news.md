---
layout: default
title: أخبار صحية
nav_order: 30
permalink: /news/
has_children: true
description: "أخبار صحية تُجمع تلقائيًا عن أدوية SATxGNN ودواعي استعمالها المتوقعة"
---

# أخبار صحية

<div class="key-takeaway">
أخبار صحية تُجمع تلقائيًا عن أدوية SATxGNN ودواعي استعمالها المتوقعة. تربط كل صفحة بتقرير الدواء وتوضح سبب ربط كل خبر.
</div>

---

## كل الأخبار

{% assign items = site.news | where_exp: "n", "n.layout != 'id_redirect'" | sort: 'title' %}
{% if items.size == 0 %}
لا توجد أخبار ذات صلة حتى الآن.
{% else %}
{% for item in items %}- [{{ item.title }}]({{ item.url | relative_url }})
{% endfor %}
{% endif %}

---

<div class="disclaimer">
<strong>إخلاء المسؤولية</strong><br>
تُجمع أخبار هذه الصفحة تلقائيًا وهي للاطلاع البحثي فقط ولا تشكل نصيحة طبية.
</div>
