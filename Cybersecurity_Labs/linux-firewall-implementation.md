---
layout: page
title: "Linux Firewall Implementation with Netfilter and iptables"
description: "Implementing and evaluating Linux packet filtering, network segmentation, and connection tracking."
categories: ["Network Security"]
tags: ["Linux", "Netfilter", "iptables", "Firewall", "Connection Tracking"]
permalink: /labs/linux-firewall-implementation.html
---

> **Scope:** This work was completed in an authorized, isolated SEED Labs educational environment as part of my cybersecurity coursework. It does not involve testing production systems.

**Course:** CSS 537 — Network & System Security (Assignment 2)  
**Project type:** Hands-on security lab


## Overview

I explored Linux firewall implementation from kernel-level Netfilter hooks to user-space iptables policies. The lab connected packet flow, access control, network segmentation, and connection state with observable network behavior.

## Objectives

- Load and unload a simple Linux kernel module and observe its messages.
- Observe packet traversal and implement controlled packet filtering.
- Configure router and forwarding policies for internal and external lab networks.
- Examine connection tracking, rate limiting, and basic traffic distribution.

## Lab Environment & Tools

| Component | Role |
| --- | --- |
| Linux VM and containers | Internal and external network hosts and router |
| C kernel module and Netfilter | Packet hook registration and filtering |
| iptables | INPUT and FORWARD policy configuration |
| conntrack | Inspection of tracked network flows |
| Ping, Telnet, and DNS queries | Controlled connectivity testing |

## Methodology & Execution

### Kernel-level filtering

I first verified kernel-module loading and unloading using kernel log messages. I then registered Netfilter hooks to examine where traffic travels through the networking stack. My test filter blocked selected DNS traffic, ICMP packets, and Telnet-related TCP traffic. When the first DNS destination did not respond reliably, I changed the test destination to establish a usable baseline.

### Router and firewall policy

I configured and adjusted rules for traffic addressed to the router and traffic forwarded between networks. I tested connectivity in both directions and introduced a selective policy to permit only an intended internal Telnet service from the external lab network.

### Stateful filtering and traffic controls

I observed connection tracking for ICMP, UDP, and TCP and configured a stateful firewall policy. Additional exercises demonstrated rate limiting and probabilistic forwarding. I recorded the outcomes but did not complete a comprehensive test matrix for the final stateful policy.

## Results & Observations

| Test | Recorded result |
| --- | --- |
| Kernel module | Load and unload messages appeared in the kernel log. |
| DNS filtering | A selected UDP DNS packet was dropped in the Netfilter log. |
| Segmentation | Outside host could ping the router but not an internal host under the tested policy. |
| Selective service | A designated internal Telnet server was reachable under the configured exception. |
| Connection tracking | ICMP, UDP, and TCP entries showed different timeout behavior. |
| Rate limiting and forwarding | Missing ping reply sequence numbers indicated drops; a three-request distribution sample was too small for statistical conclusions. |

The reported timeouts were observations of the specific lab configuration, not universal protocol constants.

![Ping results show blocked internal host and reachable router](../assets/labs/linux-firewall-implementation/segmentation-validation.png)

*Evidence: The external lab host received no replies from an internal host, while the router remained reachable.*

## Technical Analysis

Linux distinguishes traffic destined for the firewall itself from traffic passing through it. Correct placement of a rule is therefore important: INPUT and FORWARD have different roles. Netfilter hooks provide different points in the packet-processing path at which a rule can inspect or act on traffic.

Stateful filtering uses tracked connection information to allow appropriate return traffic without opening unrestricted inbound access. It does not replace explicit service restrictions and can introduce its own resource limits. Filtering decisions must also account for rule order and default policy.

## Mitigation & Recommendations

- Use a documented least-privilege policy for inbound and forwarded traffic.
- Review rule order, default actions, and permitted management access before deployment.
- Allow only required services and legitimate return traffic using connection state.
- Test positive and negative connectivity cases after each change.
- Monitor firewall drops and state-table utilization; validate rate limits with representative traffic.

## Key Takeaways

I gained a practical understanding of the difference between controlling access to a router and controlling traffic through it. This is particularly relevant to network operations, where successful connectivity alone does not establish that segmentation policies are correct.

## References

- [SEED Labs — Firewall Exploration](https://seedsecuritylabs.org/Labs_20.04/Networking/Firewall/)
- [Netfilter documentation](https://www.netfilter.org/documentation/)

*Based on my original course report. Selected evidence is reproduced from my own lab documentation.*
