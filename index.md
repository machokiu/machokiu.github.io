---
layout: default
title: Home
permalink: /
description: "Marci Ma works in network operations and is pursuing security operations and penetration testing through hands-on cybersecurity labs."
---
<section class="hero" aria-labelledby="hero-title">
  <div>
    <p class="eyebrow">Cybersecurity portfolio</p>
    <h1 id="hero-title">Network Operations &amp; <span>Offensive Security</span></h1>
    <p class="hero-lead">I’m a network operations associate engineer. I monitor infrastructure, triage alerts, and coordinate incident response. Through hands-on labs, I’m working toward a role in a security operations center (SOC) or in penetration testing.</p>
    <div class="hero-actions">
      <a class="button button-primary" href="{{ '/labs/' | relative_url }}">Explore My Work</a>
      <a class="button button-secondary" href="{{ '/about/' | relative_url }}">About Me</a>
    </div>
  </div>
  <aside class="exploring" aria-labelledby="exploring-title">
    <h2 id="exploring-title">Currently Exploring</h2>
    <ul>
      <li>SIEM &amp; Detection Engineering</li>
      <li>Incident Response &amp; Threat Investigation</li>
      <li>Penetration Testing &amp; Offensive Security</li>
    </ul>
  </aside>
</section>

<section class="portfolio-section" aria-labelledby="certifications">
  <h2 id="certifications">Certifications</h2>
  <div class="cert-grid">
    {% for cert in site.data.certifications %}
    <div class="card credential">
      <p>{{ cert.issuer | escape }}</p>
      <h3>{{ cert.name | escape }}</h3>
    </div>
    {% endfor %}
  </div>
</section>

<section class="portfolio-section" aria-labelledby="skills">
  <h2 id="skills">Technical Skills</h2>
  <p class="skills-note">My experience spans network operations at work and hands-on cybersecurity labs.</p>
  <div class="skill-grid">
    {% for group in site.data.skills %}
    <div class="card">
      <h3>{{ group.title | escape }}</h3>
      <ul class="tags">
        {% for skill in group.skills %}<li>{{ skill | escape }}</li>{% endfor %}
      </ul>
    </div>
    {% endfor %}
  </div>
</section>
