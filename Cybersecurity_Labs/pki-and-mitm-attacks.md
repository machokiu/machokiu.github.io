---
layout: page
title: "Public Key Infrastructure and MITM Attack Analysis"
description: "Examining certificate trust, HTTPS configuration, and simulated impersonation under a compromised CA."
categories: ["Cryptography"]
tags: ["PKI", "TLS", "OpenSSL", "Certificates", "MITM"]
permalink: /labs/pki-and-mitm-attacks.html
---

> **Scope:** This work was completed in an authorized, isolated SEED Labs educational environment as part of my cybersecurity coursework. It does not involve testing production systems.

**Course:** CSS 517 — Information Assurance & Cybersecurity (Lab 3)  
**Project type:** Hands-on security lab


## Overview

I investigated Public Key Infrastructure (PKI) and how a browser establishes trust in an HTTPS server. I created a test certificate authority, configured a lab web server, and explored the effects of certificate validation and a simulated compromised certificate authority.

## Objectives

- Create and inspect a test CA certificate and understand its key components.
- Issue a server certificate and configure HTTPS in a controlled environment.
- Observe how browser trust and hostname verification affect certificate acceptance.
- Analyze a simulated man-in-the-middle (MITM) scenario involving CA compromise.

## Lab Environment & Tools

| Component | Role |
| --- | --- |
| Linux lab environment | Controlled certificate and server configuration |
| OpenSSL | Certificate inspection, key generation, and signing |
| Apache | HTTPS service |
| Browser and local hostname mapping | Testing certificate warnings and trust decisions |

All certificate material was generated for coursework. Private keys, private RSA parameters, real organization names from the simulation, and sensitive certificate setup details are not reproduced.

## Methodology & Execution

### Establishing a test CA

I generated a local CA and inspected the certificate fields, including basic constraints, issuer, subject, and RSA key components. I examined the relationship between the certificate and its signing key.

### Issuing and trusting a server certificate

I generated a server key and certificate signing request, included subject alternative names, and issued a test certificate through my lab CA. I configured Apache for HTTPS and imported the local CA into the browser's test trust store.

### Simulated server impersonation

I used controlled hostname mapping to examine what happens when a browser reaches a different lab server. I first observed a certificate warning, then examined the scenario where the already-trusted test CA issues a certificate for the simulated target. This demonstrated how CA compromise affects the trust decision without requiring any attack on a real service.

## Results & Observations

| Test | Recorded result |
| --- | --- |
| CA certificate inspection | Basic constraints showed CA:TRUE, and subject and authority key identifiers matched. |
| HTTPS configuration | The original report records a working HTTPS lab server after certificate setup. |
| Untrusted impersonation scenario | The browser displayed a certificate warning. |
| Compromised-CA simulation | The report records browser acceptance of a test certificate issued by the trusted lab CA. |

No real third-party traffic was intercepted. The final scenario models a compromised trust anchor rather than proving compromise of an external CA.

![OpenSSL certificate output showing CA:TRUE](../assets/labs/pki-and-mitm-attacks/ca-basic-constraints.png)

*Evidence: Public certificate extensions indicate that the lab certificate is a CA and show matching key identifiers.*

## Technical Analysis

A CA certificate identifies its signing authority through certificate extensions such as basic constraints. Matching issuer and subject indicates that a certificate is self-issued; verifying the signature with its own public key establishes that it is self-signed. RSA public parameters include the modulus and public exponent; private key parameters must remain confidential.

TLS certificate validation involves hostname matching, validity, trust-chain and signature checks, and applicable policy. An HTTPS port alone does not establish encryption or identity. If a trusted CA can issue an unauthorized certificate for a hostname, a browser may accept an impersonating endpoint unless other applicable controls detect or prevent it.

## Mitigation & Recommendations

- Protect CA and server private keys, restrict access, and use suitable hardware-backed key storage.
- Maintain a controlled trust store and remove temporary lab CA certificates when the lab ends.
- Validate names, certificate chains, expiry, and relevant policies; never ignore unexpected certificate warnings.
- Monitor certificate issuance where applicable and follow incident procedures for suspected CA compromise, including revocation and trust-store changes.
- Use modern TLS configurations and document certificate renewal and ownership.

## Key Takeaways

This lab helped me understand that encryption and identity validation are linked but not identical. A securely encrypted connection is useful only when the endpoint's identity can be trusted. Protecting certificate authorities is therefore a critical part of PKI security.

## References

- [SEED Labs — Public Key Infrastructure](https://seedsecuritylabs.org/Labs_20.04/Crypto/Crypto_PKI/)
- [RFC 5280 — Internet X.509 PKI Certificate and CRL Profile](https://www.rfc-editor.org/info/rfc5280/)

*Based on my original course report. Selected evidence is reproduced from my own lab documentation.*
