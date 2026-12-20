---
layout: page
title: "MD5 Hash Collision Attacks"
description: "Demonstrating why identical MD5 digests do not establish that two files contain the same data."
categories: ["Cryptography"]
tags: ["MD5", "Hashing", "Cryptography", "File Integrity"]
permalink: /labs/md5-collision-attacks.html
---

> **Scope:** This work was completed in an authorized, isolated SEED Labs educational environment as part of my cybersecurity coursework. It does not involve testing production systems.

**Course:** CSS 517 — Information Assurance & Cybersecurity (Lab 2)  
**Project type:** Hands-on security lab


## Overview

I explored MD5 collision attacks by generating different files with matching digests and examining the impact of collisions on file- and executable-integrity checks. The lab demonstrated why cryptographic hash selection matters when the content being verified may be controlled by an adversary.

## Objectives

- Generate different files with an identical MD5 digest.
- Compare binary contents to confirm that the files are not identical.
- Examine whether a shared suffix preserves specially constructed collisions.
- Evaluate the implications for executable integrity and software trust.

## Lab Environment & Tools

| Component | Role |
| --- | --- |
| Kali Linux | Lab environment |
| MD5 collision-generation utility | Producing controlled collision pairs |
| md5sum and binary inspection tools | Comparing file digests and byte contents |
| C and compiler | Test executable construction |

## Methodology & Execution

### File collision experiment

I generated a pair of different files from a shared prefix and compared their MD5 digests. I also inspected the binary contents to confirm different bytes between the files.

### Shared suffix experiment

I appended the same suffix to each specially constructed collision file and recalculated the hashes. The new digest differed from the original digest, but the two modified files still matched each other.

### Executable integrity exercise

I used a controlled C program to examine how binary layout and specially constructed collision blocks can produce executables with matching MD5 digests. I tested two executables that printed different branch messages, then compared their hashes. This demonstrates a collision in the specially constructed test programs, not a general ability to modify arbitrary existing binaries.

## Results & Observations

| Test | Recorded result |
| --- | --- |
| Different binary files | Different byte values were identified. |
| Initial MD5 comparison | The two generated files had matching MD5 values. |
| Shared suffix comparison | Both modified files had the same new MD5 value. |
| Executable collision | Two test executables produced different branch messages while displaying matching MD5 digests. |

The shared-suffix screenshot directly demonstrates matching digests both before and after the common suffix is added. The executable screenshot also shows that two test programs print different branch labels while their MD5 digests match.

![Terminal showing matching file digests before and after the common suffix](../assets/labs/md5-collision-attacks/matching-md5-digests.png)

*Evidence: Both collision files have matching MD5 digests before and after an identical suffix is appended.*

![Two test executables print different branch messages and have matching MD5 hashes](../assets/labs/md5-collision-attacks/executable-collision-result.png)

*Evidence: The terminal shows different output labels for the two lab executables and matching MD5 values.*

## Technical Analysis

MD5 produces a 128-bit digest and processes input in 512-bit (64-byte) blocks. Finding a collision means finding distinct inputs with the same digest; it is different from finding an input for a specified digest. The collision-generation tool's prefix alignment is also distinct from MD5's formal message padding.

For the specially constructed equal-length collision pair, identical subsequent data preserves matching hash state. This does not mean arbitrary files that share a digest will always retain a collision after arbitrary changes. MD5 no longer provides the collision resistance required for adversarial integrity verification.

## Mitigation & Recommendations

- Replace MD5 with a modern collision-resistant hash such as SHA-256 for relevant security uses.
- Verify software with trusted digital signatures or authenticated expected digests.
- Review legacy workflows that depend on MD5 for security-sensitive integrity or trust decisions.
- Distinguish accidental corruption detection from adversarial integrity protection.

## Key Takeaways

This lab helped me understand that a matching hash is not always sufficient evidence that two files are identical or trustworthy. In practice, both the cryptographic algorithm and the source of the expected integrity information matter.

## References

- [SEED Labs — MD5 Collision Attack](https://seedsecuritylabs.org/Labs_20.04/Crypto/Crypto_MD5_Collision/)
- [RFC 6151 — Updated Security Considerations for MD5](https://www.rfc-editor.org/info/rfc6151/)

*Based on my original course report. Selected evidence is reproduced from my own lab documentation.*
