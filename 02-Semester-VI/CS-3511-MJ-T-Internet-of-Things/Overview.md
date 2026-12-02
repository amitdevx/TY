---
title: "Internet of Things — overview"
subject: "Internet of Things"
subject_code: "CS-3511-MJ-T"
semester: VI
credits: 2
hours: 30
marks: 50
type: subject-overview
content_status: in-progress
study_status: not-started
tags: [semester-vi, iot, elective]
---

# CS-3511-MJ-T — Internet of Things

**Elective choice:** This 2-credit theory course (15 internal + 35 university marks) is paired with practical CS-3512-MJ-P (2 credits, 50 marks). It is an **alternative** to the Android and Software Testing Tools pairs. The official theory scheme is 2 hours/week and 30 teaching hours across **four** chapters. Source: SPPU PDF pp. 77–80 and [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Syllabus|official syllabus transcription]].

## What the subject is about and why it matters

IoT links physical sensing and actuation with computing, communication, data services and human decisions. A working Python sensor script is only one part of a trustworthy system. You must decide what happens when the network fails, a reading is stale, an actuator does not respond or an unauthorized command arrives. The course progresses from architecture to Pi hardware, protocol choice and real-world risk.

## Prerequisites and outcomes

The PDF expects basic networking/Internet/electronics, C or Python and introductory microcontroller knowledge. Revise GPIO voltage and ground before touching hardware. Your existing Python and cloud experience helps, but does not replace learning sensor accuracy or physical safety. The official objectives and six COs are in [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Syllabus#Official objectives and outcomes|the syllabus]]. By the end you should be able to draw a full data/control path, choose components under stated constraints, explain a small Pi program, and identify security/privacy risks.

## Chapter roadmap and recommended order

Study in the official order; each chapter assumes the previous system picture. Difficulty ratings are **personal estimates**, not university judgments.

| Chapter | Hours | Central question | Difficulty estimate | Note |
|---|---:|---|---:|---|
| 1. IoT Fundamentals and System Architecture | 8 | How does a physical observation become a useful decision? | 3/5 | [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-1|Chapter 1]] |
| 2. Introduction to Sensor, actuation, Hardware Platforms & Cloud Integration | 8 | How do we sense, control and store data? | 4/5 | [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-2|Chapter 2]] |
| 3. IoT Communication Protocols and Networking technologies | 7 | Which link and messaging method fit the constraints? | 4/5 | [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-3|Chapter 3]] |
| 4. IoT Challenges, Security and Real-World Application | 7 | What can fail or harm users in deployment? | 4/5 | [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-4|Chapter 4]] |

After Chapter 1, redraw the seven-layer IoTWF model and the separate Levels 1–5 without notes. After Chapter 2, explain each wire and program action of the LED/button example before running it on authorized hardware. After Chapter 3, justify a link and protocol for a stated farm or home scenario. Finish with a threat/failure analysis from Chapter 4.

## Practical mapping

The paired CS-3512-MJ-P lab has four groups A–D, with **any three** experiments from each group, plus **one** Section-II activity equivalent to three experiments. The PDF lists 16 candidate experiments involving Pi sensors/actuators, Wi-Fi/Bluetooth/MQTT, cloud dashboards and applications. Group A mainly applies Chapter 2; Group B Chapter 3; Group C Chapters 2–3; Group D all four chapters. Detailed assignment guides are deferred until the theory pass is finished. These options do not mean every candidate must be submitted.

## Learning progress

- [ ] Chapter 1: explain seven layers and five deployment levels independently
- [ ] Chapter 2: draw Pi wiring and predict LED/button behavior
- [ ] Chapter 3: choose protocols with explicit range, power and failure assumptions
- [ ] Chapter 4: trace one case study and its security/privacy controls

These boxes represent **your study**, not editorial verification. Editorial work and unresolved checks are recorded in [[11-Tracking/Semester-VI-Rebuild-Progress|the rebuild record]]. Use [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Revision|revision]], [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Important-Questions|practice answers]] and [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Interview-Prep|supplementary interviews]] after the chapters.

## Verified references and navigation

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF pp. 77–80.
- [Cisco IoTWF model](https://www.cisco.com/c/dam/m/en_hk/ciscoconnect/pdfs/CCGBA19_Cisco_IoT_Data_Platform_C4_BF.pdf), [Raspberry Pi documentation](https://www.raspberrypi.com/documentation/), [MQTT](https://mqtt.org/), [CoAP RFC](https://www.rfc-editor.org/info/rfc7252/) and [NIST IoT cybersecurity catalog](https://pages.nist.gov/IoT-Device-Cybersecurity-Requirement-Catalogs/).

[[02-Semester-VI/Semester-VI-Dashboard|Semester dashboard]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Syllabus|Official syllabus]]
