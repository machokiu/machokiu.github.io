---
layout: page
title: "Packet Sniffing and Spoofing"
description: "Analyzing live network traffic and examining why unauthenticated packets can be forged."
categories: ["Network Security"]
tags: ["Scapy", "Python", "C", "libpcap", "Wireshark", "Packet Analysis"]
permalink: /labs/packet-sniffing-and-spoofing.html
---

> **Scope:** This work was completed in an authorized, isolated SEED Labs educational environment as part of my cybersecurity coursework. It does not involve testing production systems.

**Course:** CSS 537 — Network & System Security (Assignment 1)  
**Project type:** Hands-on security lab


## Overview

I investigated how network packets can be captured, filtered, and forged within an isolated network. I used both Python and C to understand packet handling at different levels, with particular attention to the trust placed in packet headers and the risks of unencrypted communication.

## Objectives

- Capture ICMP and TCP traffic and apply protocol and subnet filters.
- Compare packet capture with and without the required privileges.
- Examine source-address spoofing and forged ICMP responses.
- Identify the limitations of packet visibility and plaintext protocols.

## Lab Environment & Tools

| Component | Role |
| --- | --- |
| Linux VM and Docker bridge network | Isolated sender, receiver, and observation hosts |
| Python and Scapy | Capture, filtering, and experimental packet construction |
| C and libpcap | Lower-level packet capture and protocol parsing |
| Wireshark | Inspecting headers and traffic behavior |
| Ping and Telnet | Generating controlled ICMP and TCP traffic |

The original lab ran in a Linux VM hosted in a cloud environment. All experiments described here were confined to the assigned lab network.

## Methodology & Execution

### Traffic capture and filtering

I generated ICMP traffic between two lab hosts and captured it on the observation interface. I then used filters to restrict the capture to ICMP, Telnet-related TCP traffic, and traffic matching a subnet. Running the same capture without the necessary privilege produced a permission error.

### Packet construction and response analysis

I examined raw packet creation in Scapy and C, including how changing header fields can affect the apparent sender. In a separate sniff-and-spoof exercise, I observed forged ICMP echo replies, including responses attributed to an address that did not belong to a responding lab host.

### Lower-level implementation

I used libpcap to capture and parse live traffic in C and examined TCP and ICMP fields. I also implemented raw-socket experiments. A traceroute exercise was attempted, but an interface issue prevented me from completing routing validation.

## Results & Observations

| Test | Recorded result |
| --- | --- |
| Baseline ICMP traffic | Four requests received four replies without packet loss. |
| Non-privileged capture | Capture was denied with a permission error. |
| Telnet traffic | Application data, including a test password, was visible in plaintext. The password is omitted here. |
| Spoofed ICMP response | The lab report records responses with forged source addresses. |
| Traceroute | Incomplete because the relevant interface was down. |

The successful ping establishes a working baseline; it does not by itself prove spoofing.

![Terminal showing four successful ICMP replies](../assets/labs/packet-sniffing-and-spoofing/icmp-baseline.png)

*Evidence: The baseline ping completed with four replies and no packet loss.*

![Scapy capture listing ICMP echo requests and replies](../assets/labs/packet-sniffing-and-spoofing/icmp-capture.png)

*Evidence: Filtered traffic shows requests and replies between the controlled lab hosts.*

![Terminal displays a permission error for non-privileged packet capture](../assets/labs/packet-sniffing-and-spoofing/capture-permission-error.png)

*Evidence: The capture attempt was denied when the script ran without the required privilege.*

## Technical Analysis

Packet capture visibility depends on the interface, network design, and permissions. The observation host in this controlled bridge environment could see selected traffic; the same visibility should not be assumed on every switched network. On Linux, packet capture and raw sockets generally require elevated privileges or appropriate capabilities.

ICMP does not authenticate the sender, so a reply alone is not reliable proof of the remote host's identity. Similarly, Telnet does not encrypt its application data. An observer with access to the relevant traffic could read sensitive information, creating a confidentiality risk.

## Mitigation & Recommendations

- Prefer SSH and other encrypted protocols over Telnet.
- Restrict capture and raw-socket privileges to authorized processes.
- Apply source-address validation and appropriate ingress/egress anti-spoofing rules.
- Segment networks and control access to monitoring interfaces.
- Investigate inconsistent ICMP responses and suspicious address usage using network telemetry.

## Key Takeaways

This lab helped me understand that traffic visibility, packet authenticity, and application confidentiality are separate security concerns. It also reinforced the importance of validating a working network baseline before troubleshooting a security experiment.

## References

- [SEED Labs — Packet Sniffing and Spoofing](https://seedsecuritylabs.org/Labs_20.04/Networking/Sniffing_Spoofing/)

*Based on my original course report. Selected evidence is reproduced from my own lab documentation.*
