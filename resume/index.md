---
layout: page
title: Resume
permalink: /resume/
---
My professional background includes network operations, systems administration, incident response, and cybersecurity. My resume summarizes my experience, education, technical skills, and certifications.

{% assign resume_pdf = site.static_files | where: "path", "/assets/documents/marci-ma-resume.pdf" | first %}
{% if resume_pdf %}
<a class="button button-primary" href="{{ resume_pdf.path | relative_url | escape }}" download>Download my resume (PDF) <span aria-hidden="true">↓</span></a>
{% else %}
My resume PDF will be available here shortly.
{% endif %}

Learn more about my [background and professional interests]({{ '/about/' | relative_url }}).
