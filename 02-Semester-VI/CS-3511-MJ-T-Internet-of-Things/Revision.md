---
title: "Internet of Things — quick revision"
subject: "Internet of Things"
subject_code: "CS-3511-MJ-T"
semester: VI
type: revision
content_status: in-progress
study_status: not-started
tags: [semester-vi, iot, elective, revision]
---

# Internet of Things — quick revision

This condenses the four official theory chapters. Study the worked examples in the linked chapters first.

## Chapter 1 — Fundamentals and architecture

An IoT system connects identifiable physical things to sensing/actuation, communication, processing, applications and decisions. IoTWF **layers** bottom to top: **1 devices/controllers → 2 connectivity → 3 edge computing → 4 data accumulation → 5 data abstraction → 6 application → 7 collaboration/processes**. Do not reverse accumulation and abstraction. Bahga–Madisetti **deployment levels** are separate: 1 one local node; 2 one node with local analysis and cloud data; 3 one node with cloud analysis; 4 multiple independent nodes with local work and cloud aggregation; 5 multiple end nodes through a coordinator to cloud. A WSN can be part of an IoT system; an embedded system can be offline. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-1|Full chapter]].

## Chapter 2 — Sensors, Pi and cloud

A sensor turns a measurand into a reading; an actuator makes a physical change. Readings need unit, timestamp, identity and validity checks. Pi GPIO is digital and **3.3 V, not 5 V tolerant**; analog sensors need a suitable ADC/interface. GPIO Zero `LED(17)` means BCM GPIO17. Check circuit, resistor and ground before running code. Cloud **deployment** asks public/private/hybrid; **service** asks SaaS/PaaS/IaaS. Local safe control should not silently depend on remote connectivity. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-2|Full chapter]].

## Chapter 3 — Communication

MQTT = brokered publish/subscribe topics; CoAP = constrained resource request/response; XMPP = XML messaging/presence; 6LoWPAN = IPv6 adaptation for constrained links. Zigbee and Z-Wave are low-power local network ecosystems, NFC serves very short-range interactions, Wi-Fi serves local IP traffic. LPLAN spans a site; LPWAN spans wider areas with small, power-conscious traffic. LoRa is radio modulation; LoRaWAN is a network protocol. Sigfox is a managed ecosystem; NB-IoT and LTE-M/Cat-M are cellular LPWA options. Choose by power, range, payload, latency, gateway/operator coverage and security. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-3|Full chapter]].

## Chapter 4 — Challenges and applications

For every home, agriculture or industrial case, trace **measurement → local decision → message → cloud data → user/action**. Mark stale data and distinguish a sent command from confirmed physical state. Device inventory, identity, interface access, protected data, updates and state monitoring reduce common security risks. Collect and retain only needed personal data. An AI prediction needs evaluation against real outcomes and should not be treated as a direct sensor measurement. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-4|Full chapter]].

## Rapid recall

1. Which IoTWF layer stores readings, and which normalizes access to them?
2. Why is a cloud-connected single node with local analysis Level 2 rather than Level 3?
3. Why cannot a 5 V sensor output be wired directly to Pi GPIO?
4. Is 6LoWPAN an application protocol or IP adaptation?
5. What does a broker acknowledgement prove, and what does it not prove?
6. How would you show that a smart-home reading is stale?

Common mistakes: mixing IoTWF layers with deployment levels, treating every sensor as Internet-connected, confusing LoRa with LoRaWAN, calling a command acknowledgement physical confirmation, and assuming cloud storage makes data private.

[[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Overview|Overview]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Important-Questions|Practice questions]]
