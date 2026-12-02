---
title: "Internet of Things — practice questions and model answers"
subject: "Internet of Things"
subject_code: "CS-3511-MJ-T"
semester: VI
type: important-questions
content_status: in-progress
study_status: not-started
tags: [semester-vi, iot, elective, practice-questions]
---

# Internet of Things — practice questions and model answers

These are **generated practice questions**, not verified previous-year papers or official mark predictions. Suggested short/long labels guide answer depth only.

## Chapter 1 — Fundamentals and architecture

**Short: What is a smart object?** An identifiable physical thing with sensing or actuation, processing/communication and behavior that can participate in a connected system. A bare sensor component is not automatically Internet-connected. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-1#1.1 What is IoT? Definition, characteristics, application areas; things and smart objects|1.1]].

**Diagram/long answer: Draw the seven IoTWF layers for irrigation.** Bottom up: device/probe/valve; connectivity/gateway; edge/local threshold; accumulation/time-series storage; abstraction/normalized API; application/dashboard; collaboration/farmer response. Explain what each layer receives and produces. The model describes responsibilities; one Pi may implement more than one layer. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-1#1.3 IoT Reference Model: seven-layer IoTWF model|1.3]].

**Difference: Level 2 versus Level 3 deployment.** Both can use one node and cloud data. Level 2 performs main analysis locally; Level 3 stores and analyzes data in the cloud. These are Bahga–Madisetti deployment levels, not IoTWF layers. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-1#1.6 IoT Levels: Level-1 to Level-5|1.6]].

## Chapter 2 — Hardware and cloud

**Conceptual: Why does an analog LDR need an interface for Pi?** A typical LDR changes resistance, whereas ordinary Pi GPIO samples a digital high/low level. An appropriate divider and ADC or a digital sensor module converts it into a usable value while keeping GPIO within 3.3 V limits. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-2#2.1 Sensors: Classification and examples|2.1]].

**Program trace: What does the GPIO Zero LED/button program do?** It creates LED on BCM17 and button on BCM2, registers `led.on` for press and `led.off` for release, waits for events, then turns off and closes devices on exit. The button is wired to ground with default pull-up behavior. Hardware execution has not been claimed. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-2#2.3 Hardware Platform in IoT|2.3]].

**Difference: Public/private/hybrid versus SaaS/PaaS/IaaS.** The first group classifies deployment/ownership of cloud infrastructure. The second classifies the capability supplied: application, platform or infrastructure. A public cloud can offer all three service models. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-2#2.4 Cloud Computing for IoT|2.4]].

## Chapter 3 — Protocols and networking

**Difference: MQTT versus CoAP.** MQTT uses brokered publish/subscribe topics; CoAP uses resource-oriented request/response designed for constrained nodes. Either needs appropriate security and failure handling. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-3#3.1 IoT Protocols: MQTT, CoAP, XMPP, 6LoWPAN|3.1]].

**Long answer: Why is 6LoWPAN distinct from Wi-Fi or CoAP?** 6LoWPAN adapts IPv6 to low-power small-frame links such as IEEE 802.15.4 through mechanisms including compression/fragmentation. Wi-Fi is a local network technology; CoAP is an application protocol. A design may combine a suitable link, 6LoWPAN and CoAP. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-3#3.1 IoT Protocols: MQTT, CoAP, XMPP, 6LoWPAN|3.1]].

**Problem: Choose an LPWAN for sparse farm telemetry.** State payload size/frequency, battery life, coverage, site topology, latency and cost. Check operator NB-IoT/LTE-M availability; compare LoRaWAN gateway or available managed alternatives. No one technology wins without these site facts. Keep urgent pump safety local. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-3#3.3 Networking technologies|3.3]].

## Chapter 4 — Challenges and applications

**Viva: Does “command delivered” prove a valve opened?** No. It may mean only a broker/gateway received a packet. Device acknowledgement and preferably independent valve/flow feedback are needed to confirm the physical outcome. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-4#4.1 Challenges in IoT|4.1]].

**Case study: Smart agriculture during a network outage.** A local controller validates fresh moisture readings, applies a bounded irrigation rule and preserves safe operation. It buffers only as much telemetry as storage allows. Cloud dashboard marks data stale; the farmer gets an alert when communication resumes. A sensor fault must not keep the valve open indefinitely. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-4#4.3 Case Study|4.3]].

**Conceptual: What evidence would validate an AI fault predictor?** Compare predictions with confirmed maintenance outcomes on data separate from training; report missed failures and false alarms in the intended environment. Account for sensor drift and operating conditions. A high score alone is not proof of failure. [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-4#4.3 Case Study|4.3]].

## Independent practice

1. Draw a smart-home system that works locally when the Internet fails; label privacy boundaries.
2. Compare four independent sensor nodes with four nodes behind one coordinator using deployment levels.
3. Select a network for a battery meter in a basement and explain what field measurement could overturn your choice.
4. Draft a test plan for an IoT dashboard that must mark readings stale after five minutes.

[[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Revision|Revision]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Overview|Overview]]
