---
layout: page
title: "Cross-Site Request Forgery (CSRF)"
description: "Evaluating unintended authenticated state changes in the Elgg educational web application."
categories: ["Web Security"]
tags: ["CSRF", "HTTP", "Elgg", "Web Security"]
permalink: /labs/cross-site-request-forgery.html
---

> **Scope:** This work was completed in an authorized, isolated SEED Labs educational environment as part of my cybersecurity coursework. It does not involve testing production systems.

**Course:** CSS 578 — Ethical Penetration Testing (Assignment 2)  
**Project type:** Hands-on security lab


## Overview

I studied cross-site request forgery in the SEED Labs version of the Elgg social network. The objective was to understand how an authenticated browser can be used to perform an action the user did not intend to authorize.

## Objectives

- Inspect the structure of legitimate GET and POST requests.
- Demonstrate unintended account changes in a controlled lab session.
- Compare request methods and understand the role of session authentication.
- Identify server-side controls that prevent cross-site request forgery.

## Lab Environment & Tools

| Component | Role |
| --- | --- |
| Elgg educational application | Vulnerable lab web application |
| Firefox and HTTP Header Live | Viewing legitimate HTTP requests |
| Lab web page and JavaScript | Controlled cross-site request simulation |
| Test accounts | Simulated victim and attacker identities |

## Methodology & Execution

### Request inspection

I used HTTP Header Live to examine legitimate account actions and understand the difference between retrieving data and submitting a state-changing request. I identified the relevant fields while keeping session data out of my public documentation.

### GET-based scenario

I used a controlled lab page to simulate an unintended friend action while the test user was authenticated. I checked the victim's friend list to verify whether the change occurred.

### POST-based scenario

I examined a profile-editing request and simulated an unintended profile update from the authenticated browser. I then returned to the application and checked the modified description and visibility setting.

## Results & Observations

| Scenario | Observed outcome |
| --- | --- |
| GET request | The simulated attacker appeared in the test user's friend list. |
| POST request | The test user's profile description was modified; the original report also records a public visibility setting. |

Both state changes were performed in the intentionally vulnerable application. No real account or third-party website was targeted.

![Elgg test account friend list showing the added lab account](../assets/labs/cross-site-request-forgery/friend-list-result.png)

*Evidence: The test user’s friend list shows the unintended friendship change.*

![Elgg lab profile showing a modified description](../assets/labs/cross-site-request-forgery/profile-update-result.png)

*Evidence: The test profile displays the modified text after the simulated POST-based request.*

## Technical Analysis

CSRF exploits a browser's ability to send an authenticated request in a context the user did not intend. It is not necessarily an authentication bypass: the server may correctly recognize the session but fail to establish whether the user intended the action.

Using POST instead of GET is not sufficient to prevent CSRF. GET requests should not change application state, and sensitive state-changing requests require independent authorization and request-integrity checks.

## Mitigation & Recommendations

- Validate an unpredictable CSRF token tied to the user's session for state-changing requests.
- Avoid state changes through GET requests.
- Validate request origin where appropriate, and configure cookies with suitable SameSite, Secure, and HttpOnly attributes.
- Use re-authentication or explicit confirmation for high-risk operations.
- Test protections for each relevant endpoint. SameSite alone should not be treated as a complete defense.

## Key Takeaways

This exercise clarified the distinction between authentication and user intent. When reviewing web applications, I should examine how sensitive requests are validated rather than assuming that a valid session or a POST method makes an action safe.

## References

- [SEED Labs — CSRF Attack Lab (Elgg)](https://seedsecuritylabs.org/Labs_20.04/Web/Web_CSRF_Elgg/)
- [OWASP — CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)

*Based on my original course report. Selected evidence is reproduced from my own lab documentation.*
