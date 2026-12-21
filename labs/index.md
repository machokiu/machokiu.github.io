---
layout: page
title: Cybersecurity Labs
permalink: /labs/
---

I completed these projects during my cybersecurity coursework at the University of Washington Bothell. They document my hands-on work in controlled educational environments, including testing methods, observations, security analysis, and remediation recommendations.

{% assign reports = site.labs | sort: "order" %}
{% assign categories = reports | group_by_exp: "report", "report.categories.first" %}
{% for category in categories %}
<h2 id="{{ category.name | slugify | escape }}">{{ category.name | escape }}</h2>
<ul>
{% for report in category.items %}
  <li><a href="{{ report.url | relative_url | escape }}">{{ report.title | escape }}</a> — {{ report.description | escape }}</li>
{% endfor %}
</ul>
{% endfor %}
