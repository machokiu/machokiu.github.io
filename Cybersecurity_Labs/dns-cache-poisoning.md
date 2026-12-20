---
layout: page
title: "DNS Spoofing and Cache Poisoning"
description: "Examining forged DNS replies, cached records, and resolver trust boundaries."
categories: ["Network Security"]
tags: ["DNS", "BIND", "Scapy", "Python", "Cache Poisoning"]
permalink: /labs/dns-cache-poisoning.html
---

> **Scope:** This work was completed in an authorized, isolated SEED Labs educational environment as part of my cybersecurity coursework. It does not involve testing production systems.

**Course:** CSS 537 — Network & System Security (Assignment 3)  
**Project type:** Hands-on security lab


## Overview

I investigated local DNS spoofing and cache poisoning using a controlled DNS resolver. The lab explored the difference between misleading a single client query and influencing information stored in the resolver's cache for subsequent requests.

## Objectives

- Validate the resolver configuration and compare baseline DNS answers.
- Examine the effect of forged DNS responses on a client and a resolver.
- Inspect cached A and NS records and compare how different DNS response sections are handled.
- Identify controls that limit unauthorized DNS record acceptance.

## Lab Environment & Tools

| Component | Role |
| --- | --- |
| Linux and Docker lab network | Isolated client, resolver, and observation hosts |
| BIND local DNS resolver | Query forwarding and cache inspection |
| dig | Comparing DNS query results |
| Python and Scapy | Controlled DNS packet experiments |

The lab uses a local observation position and intentionally configured DNS infrastructure; it does not establish remote attack capability.

## Methodology & Execution

### Baseline DNS behavior

I verified the resolver configuration and compared legitimate query results with responses from the controlled local DNS infrastructure. This established a reference for detecting unexpected answer changes.

### Client response and resolver cache

I examined forged response behavior and then inspected the local resolver's cache to determine whether modified address records persisted after the original query.

### Authority and additional records

I compared cache entries after controlled responses containing answer, authority, and additional information. I examined whether relevant and unrelated records were accepted or ignored.

## Results & Observations

| Test | Recorded result |
| --- | --- |
| Baseline | The local resolver returned the expected controlled address in a configuration test. |
| Direct response spoofing | A modified answer was observed for the test name. |
| Cache poisoning | A modified A record was found in the resolver cache. |
| Authority records | The report records acceptance of a relevant authority record, but an unrelated NS record was not retained. |
| Additional records | The tested unrelated additional record was not found in the cache. |

The cache observations distinguish a persistent resolver change from a transient response received by a client.

![Resolver cache excerpt containing the test address record](../assets/labs/dns-cache-poisoning/cached-address-record.png)

*Evidence: A modified address record was present in the local cache.*

![Terminal showing cache searches for relevant and unrelated records](../assets/labs/dns-cache-poisoning/cache-record-comparison.png)

*Evidence: The cache inspection shows retained answer and authority data; the final unrelated-record search returns no match.*

## Technical Analysis

DNS entries can influence which system a user contacts. A poisoned resolver cache can affect multiple clients until the record expires or is replaced. However, not every record in a DNS reply is accepted. The lab's results are consistent with resolver checks that restrict which records are considered relevant; the specific implementation logic was not independently verified.

Source-port and transaction-ID randomization help against off-path forged responses, but do not provide cryptographic authentication. DNSSEC validation is designed to verify signed DNS data where a valid trust chain exists.

## Mitigation & Recommendations

- Enable DNSSEC validation on recursive resolvers where supported.
- Keep resolver software patched and apply appropriate query and cache acceptance controls.
- Limit access to recursive resolvers and restrict unnecessary traffic between network segments.
- Ensure adequate source-port and transaction-ID randomization for conventional DNS.
- Monitor suspicious answer changes, cache behavior, and resolver configuration.

## Key Takeaways

I learned to validate DNS security using more than a single query. Inspecting the resolver cache helped me distinguish an unexpected client response from a change that could affect subsequent users.

## References

- [SEED Labs — Local DNS Attack](https://seedsecuritylabs.org/Labs_20.04/Networking/DNS/DNS_Local/)
- [RFC 5452 — Measures for Making DNS More Resilient against Forged Answers](https://www.rfc-editor.org/info/rfc5452/)

*Based on my original course report. Selected evidence is reproduced from my own lab documentation.*
