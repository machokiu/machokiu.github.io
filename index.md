---
layout: default
title: Home
permalink: /
description: "Marci Ma's cybersecurity portfolio, with hands-on SEED Labs, CTF write-ups, and professional experience."
---
<section class="hero">
  <div class="hero-content">
    <p class="eyebrow">Network operations &amp; cybersecurity</p>
    <h1>Hi, I'm Marci<span class="gold-period">.</span></h1>
    <p class="hero-lead">I'm a network operations associate engineer and cybersecurity graduate building on my experience in incident response, infrastructure, and offensive security.</p>
    <p class="hero-description">This is where I document my hands-on security projects, share what I've learned, and continue developing my skills.</p>
    <div class="hero-actions">
      <a class="button button-primary" href="{{ '/labs/' | relative_url }}">Explore my projects <span aria-hidden="true">↗</span></a>
      <a class="button button-secondary" href="{{ '/resume/' | relative_url }}">View resume</a>
    </div>
    <div class="social-links hero-social">
      <a href="https://github.com/{{ site.github_username | default: 'machokiu' | escape }}">GitHub <span aria-hidden="true">↗</span></a>
      {% if site.linkedin_url and site.linkedin_url != '' %}
        <a href="{{ site.linkedin_url | escape }}">LinkedIn <span aria-hidden="true">↗</span></a>
      {% endif %}
    </div>
  </div>
  <aside class="focus-panel" aria-label="Professional focus">
    <h2>My focus</h2>
    <ul class="focus-list">
      <li><span class="focus-dot" aria-hidden="true"></span>Penetration testing</li>
      <li><span class="focus-dot" aria-hidden="true"></span>Network &amp; infrastructure security</li>
      <li><span class="focus-dot" aria-hidden="true"></span>Incident response</li>
      <li><span class="focus-dot" aria-hidden="true"></span>Security automation</li>
    </ul>
    <p class="focus-note">M.S. Cybersecurity Engineering<br>University of Washington Bothell</p>
  </aside>
</section>

<section class="portfolio-section" aria-labelledby="selected-heading">
  <div class="section-heading">
    <h2 id="selected-heading">Selected security projects</h2>
    <a href="{{ '/labs/' | relative_url }}">All eight labs <span aria-hidden="true">→</span></a>
  </div>
  <div class="project-grid">
    <a class="project-card" href="{{ '/labs/packet-sniffing-and-spoofing.html' | relative_url }}">
      <span class="project-category">Network security</span>
      <h3>Packet Sniffing &amp; Spoofing</h3>
      <p>Understanding packet visibility, protocol behavior, and traffic authenticity in a controlled network.</p>
      <span class="card-action">Read write-up <span aria-hidden="true">→</span></span>
    </a>
    <a class="project-card" href="{{ '/labs/cross-site-request-forgery.html' | relative_url }}">
      <span class="project-category">Web security</span>
      <h3>Cross-Site Request Forgery</h3>
      <p>Examining unintended authenticated requests and defensive web application controls.</p>
      <span class="card-action">Read write-up <span aria-hidden="true">→</span></span>
    </a>
    <a class="project-card" href="{{ '/labs/pki-and-mitm-attacks.html' | relative_url }}">
      <span class="project-category">Cryptography</span>
      <h3>PKI &amp; MITM Analysis</h3>
      <p>Exploring certificate validation, HTTPS trust, and the impact of a compromised certificate authority.</p>
      <span class="card-action">Read write-up <span aria-hidden="true">→</span></span>
    </a>
  </div>
</section>

<section class="portfolio-section" aria-labelledby="journey-heading">
  <div class="section-heading"><h2 id="journey-heading">Beyond the labs</h2></div>
  <div class="secondary-grid">
    <a class="secondary-card" href="{{ '/ctf/' | relative_url }}"><div><h3>CTF write-ups</h3><p>Challenge solutions and lessons learned. More to come.</p></div><span aria-hidden="true">→</span></a>
    <a class="secondary-card" href="{{ '/about/' | relative_url }}"><div><h3>About me</h3><p>My education, professional background, and cybersecurity goals.</p></div><span aria-hidden="true">→</span></a>
  </div>
</section>
