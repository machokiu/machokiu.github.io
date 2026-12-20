---
layout: page
title: "TCP Protocol Attacks and Session Hijacking"
description: "Evaluating TCP connection availability, session integrity, and a SYN-cookie mitigation."
categories: ["Network Security"]
tags: ["TCP", "Scapy", "Wireshark", "Session Hijacking", "SYN Cookies"]
permalink: /labs/tcp-protocol-attacks.html
---

> **Scope:** This work was completed in an authorized, isolated SEED Labs educational environment as part of my cybersecurity coursework. It does not involve testing production systems.

**Course:** CSS 578 — Ethical Penetration Testing (Assignment 4)  
**Project type:** Hands-on security lab


## Overview

I investigated how TCP connection management can be disrupted in a controlled network. My experiments covered SYN flooding, connection resets, session hijacking, and a lab-only reverse shell scenario. I also evaluated SYN cookies as a mitigation for connection backlog exhaustion.

## Objectives

- Examine TCP connection establishment and resource exhaustion.
- Observe the behavior of an established connection after an injected reset.
- Understand the integrity risks of an unauthenticated plaintext session.
- Compare service availability before and after enabling SYN cookies.

## Lab Environment & Tools

| Component | Role |
| --- | --- |
| SEED Linux VM and containers | Isolated victim, user, and observation hosts |
| Python and Scapy; C | Controlled TCP packet experiments |
| Wireshark | Packet and connection-state observation |
| Telnet | Plaintext session for the authorized lab tests |
| Linux TCP settings | Enabling SYN-cookie mitigation |

## Methodology & Execution

### Connection availability

I compared normal Telnet connection behavior with behavior during a controlled SYN-flood experiment using Python and C implementations. I then enabled Linux SYN cookies and repeated a connection attempt to observe whether legitimate access improved.

### Established connection behavior

I studied the TCP reset and session-hijacking exercises using an existing lab Telnet connection. I examined packet behavior and verified the effects on the application's session, including termination and an unintended action involving a test file.

### Demonstrating session impact

In a final controlled scenario, I examined how hijacked session commands could establish a reverse connection within the lab. I validated the resulting access using harmless test-file operations. No production system or data was involved.

## Results & Observations

| Test | Recorded result |
| --- | --- |
| SYN flooding | Telnet connection establishment stalled during the controlled flood. |
| SYN cookies | The original report records successful legitimate access after enabling cookies, including during the C-based test. |
| TCP reset | An existing Telnet connection was terminated. |
| Session hijacking | An unintended action involving a lab-created file was observed. |
| Reverse shell | The report records harmless test-file creation and reading within the isolated environment. |

These results describe the tested lab conditions. They do not establish a universal bypass of TCP implementations or guarantee that SYN cookies stop all denial-of-service attacks.

![Telnet connection attempt remains at Trying](../assets/labs/tcp-protocol-attacks/connection-stall.png)

*Evidence: The legitimate client connection stalls during the SYN-flood test.*

![Linux terminal confirms the SYN-cookie setting is enabled](../assets/labs/tcp-protocol-attacks/syn-cookie-setting.png)

*Evidence: The system setting confirms SYN cookies were enabled before the mitigation test.*

![Telnet login succeeds in the lab after mitigation](../assets/labs/tcp-protocol-attacks/connection-recovery.png)

*Evidence: A subsequent test reached the lab login and shell; the password is not displayed.*

## Technical Analysis

A TCP server may reserve resources while waiting for the final handshake message. Excessive incomplete connections can consume that capacity and prevent legitimate access. SYN cookies reduce dependence on retained handshake state during certain overload conditions.

TCP resets and injected data have different effects: one disrupts connection availability, while the other threatens session integrity. TCP itself is not an application-layer authentication or encryption mechanism. The intentionally plaintext Telnet session illustrates why protected application protocols are important.

## Mitigation & Recommendations

- Enable and monitor appropriate SYN-flood safeguards and connection backlog settings.
- Apply rate limiting and upstream denial-of-service protections suited to the service.
- Replace Telnet with SSH or another authenticated, encrypted protocol.
- Enforce source-address validation and network segmentation.
- Monitor abnormal handshake ratios, reset patterns, and unexpected outbound connections.

## Key Takeaways

I gained practical context for interpreting TCP symptoms in network operations, including failed connection establishment and unexpected resets. The lab also illustrated that service availability controls and session-integrity controls address different risks.

## References

- [SEED Labs — TCP/IP Attack Lab](https://seedsecuritylabs.org/Labs_20.04/Networking/TCP_Attacks/)
- [RFC 9293 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293.html)
- [RFC 4987 — TCP SYN Flooding Attacks and Common Mitigations](https://www.rfc-editor.org/info/rfc4987/)

*Based on my original course report. Selected evidence is reproduced from my own lab documentation.*
