---
title: "Internet of Things — supplementary interview preparation"
subject: "Internet of Things"
subject_code: "CS-3511-MJ-T"
semester: VI
type: interview-prep
content_status: in-progress
study_status: not-started
tags: [semester-vi, iot, elective, interview-prep]
---

# Internet of Things — supplementary interview preparation

These are short career-oriented prompts. The [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Syllabus|official four-chapter syllabus]] and chapter notes carry the full academic explanations.

## System design

**Why process a threshold locally if data is uploaded to cloud?** Local control can respond during network loss or delay. It needs its own sensor validity check and safe limits; cloud history can support trends and review.

**How would you show stale data?** Store measurement time and last received time, compare with a defined freshness requirement, and display an explicit offline/stale state. Do not render the last value as if it is live.

**What is a gateway?** It connects a local sensor network to another network/service and may translate protocols, buffer data or enforce access policy. It is a role, not necessarily a dedicated hardware product.

## Hardware and protocols

**Why can a Pi not read an analog sensor directly through ordinary GPIO?** It lacks a general-purpose onboard ADC. Use a suitable ADC or digital sensor interface and respect 3.3 V GPIO limits.

**Why is MQTT not the same thing as LoRaWAN?** MQTT defines brokered application messaging; LoRaWAN defines a low-power wide-area network over LoRa radio. A gateway or application bridge can connect the two.

**What does QoS mean in an MQTT discussion?** It concerns message delivery protocol behavior. It does not prove an actuator moved, a sensor was calibrated or an application made the correct decision.

## Security and operations

**What would you check before accepting a sensor reading?** Device identity/authentication, authorized topic or endpoint, payload type/range/unit, timestamp/freshness and duplicate handling. Cryptographic transport alone cannot establish sensor physical accuracy.

**How do you update many field devices?** Maintain an inventory, authenticate and verify update packages, stage rollout, monitor failures and provide recovery. Test the process against power or network loss.

**What makes IoT privacy difficult?** Repeated small observations can reveal habits, location or operating patterns. Minimize collection, restrict access and define retention and deletion.

## Supplementary industry prompt

Design a fleet-monitoring service for 1,000 battery sensors. Explain your assumptions for message size/frequency, radio coverage, gateway count, identity provisioning, buffering, telemetry cost, stale-data alerts and failure tests. Provide measured evidence before claiming battery life or system capacity.

[[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Revision|Revision]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Important-Questions|Practice questions]]
