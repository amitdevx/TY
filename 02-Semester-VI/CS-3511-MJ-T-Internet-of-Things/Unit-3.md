---
title: "IoT Communication Protocols and Networking technologies"
subject: "Internet of Things"
subject_code: "CS-3511-MJ-T"
semester: VI
unit: 3
hours: 7
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, iot, elective]
---

# Chapter 3 — IoT Communication Protocols and Networking technologies

## Chapter overview and motivation

A moisture reading generated in a field must reach the right receiver without exhausting a battery or exposing an unauthenticated pump command. “Use IoT protocol” is too vague: a message format, an IP adaptation method, a radio link and an operator network solve different problems. This official seven-hour chapter (SPPU PDF p. 78) teaches the prescribed choices by first locating each in the communication path.

## Prerequisites, objectives and official checklist

Revise a network packet, IP address, local network and Internet gateway. A **publisher** produces data; a **subscriber** receives selected data; a **broker** routes messages between them. A **request/response** exchange starts with a request to a specific endpoint. After this chapter you should be able to select a path for a given range/power/data-rate need and explain where MQTT, CoAP and 6LoWPAN fit.

- [ ] 3.1 MQTT, CoAP, XMPP and 6LoWPAN
- [ ] 3.2 Zigbee, Z-Wave, NFC and Wi-Fi
- [ ] 3.3.1 LPLAN; 3.3.2 LPWAN; 3.3.3 LoRa, Sigfox, NB-IoT, LTE Cat-M

## 3.1 IoT Protocols: MQTT, CoAP, XMPP, 6LoWPAN

Think in layers: a sensor radio moves bits to a gateway; IP may address endpoints; an application protocol says what a reading or command means. The syllabus groups these four names together, but **6LoWPAN is an adaptation for IPv6 over low-power wireless links**, not another application messaging protocol. A product may combine 6LoWPAN with CoAP, or use Wi-Fi/IP with MQTT.

**MQTT** uses publish/subscribe. A device connects to a broker and publishes a payload to a topic such as `greenhouse/zone1/moisture`; a dashboard subscribes to that topic. Publishers need not know which subscribers are online. The broker is a dependency: plan authentication, authorization per topic, transport protection, reconnect behavior and stale-data handling. MQTT quality-of-service levels describe delivery handshake choices, not a promise that an actuator performed a physical action. A duplicate message is possible in some delivery patterns, so a command consumer may need an idempotent command ID. A retained message or persistent session can help a late subscriber learn state, but a retained measurement must carry a timestamp so old data is not mistaken for current data.

```mermaid
flowchart LR
    Device["Moisture device"] -->|publish reading| Broker["MQTT broker"]
    Broker -->|deliver subscribed topic| Dashboard["Dashboard"]
    Dashboard -->|publish command| Broker
    Broker -->|deliver command topic| Device
```

**CoAP** is a constrained web transfer protocol specified by RFC 7252. Its familiar model is request/response to a resource, such as a client requesting a reading from `/temperature`. It is designed for constrained nodes and networks, commonly using UDP with optional reliability mechanisms. This differs from MQTT's broker-mediated subscription model. CoAP is not automatically secure because it is compact; choose authentication and appropriate transport or object security for the deployment.

**XMPP** is an extensible XML-based messaging and presence protocol. Presence reports whether an entity is available; messaging and extensions can connect distributed participants. It may be useful for gateway-to-service communication or presence-aware applications, but XML and its ecosystem can be comparatively heavy for a tiny battery sensor. The syllabus requires understanding the protocol, not claiming it is the default best choice for all IoT nodes.

**6LoWPAN** adapts IPv6 datagrams for low-power wireless personal-area networks, especially IEEE 802.15.4 links with small frames. Header compression and fragmentation help IPv6 fit, but fragmentation raises loss and energy cost. Do not say 6LoWPAN is a radio by itself; it works with a lower-layer link. A sensor can use an 802.15.4 radio, 6LoWPAN for IPv6 adaptation and CoAP for application requests. Whether an actual stack supports all three must be checked on the chosen hardware.

| Item | Main role | Communication pattern / example | Common confusion |
|---|---|---|---|
| MQTT | Application messaging | Publisher → broker → subscribers | Broker delivery is not physical success |
| CoAP | Application resource transfer | Client requests a constrained resource | It is not just HTTP with a shorter name |
| XMPP | XML messaging and presence | Entities exchange messages/presence | Not a low-power radio |
| 6LoWPAN | IPv6 adaptation | IPv6 over constrained 802.15.4 links | Not an application message protocol |

**Worked selection:** A gateway has Internet and many moisture updates should go to several dashboards. MQTT topics suit fan-out through a broker. A battery node on a constrained IP-capable mesh might expose a CoAP resource over 6LoWPAN to a gateway. In either design, specify authentication and what occurs when the gateway is offline.

## 3.2 IoT communication technologies: Zigbee, Z-Wave, NFC, Wi-Fi

These technologies address link/network access in different contexts; they do not replace the application-level requirement. **Zigbee** is a low-power wireless ecosystem commonly used for local mesh networks; routers can forward traffic for end devices. **Z-Wave** is another low-power local mesh ecosystem, often used in home automation, with its own device compatibility requirements. **NFC** works over very short distances and is useful for deliberate tap interactions such as pairing or provisioning, not continuous field-wide telemetry. **Wi-Fi** offers familiar IP connectivity and higher data capacity over a local area but usually costs more power than a low-power sensor radio. Actual range, frequency, topology and battery life depend on model, region and installation; do not memorize one universal distance.

For a wall-powered camera, Wi-Fi may be reasonable because image data is substantial and power is available. For dozens of small battery door sensors, a low-power mesh may fit better. NFC could help register a new sensor at installation, while the registered sensor later reports over another link. A technology choice must match data rate, coverage, power, interference, security, available gateway and interoperability.

## 3.3 Networking technologies

A **local-area** IoT network connects devices near a building, room or site. A **wide-area** network covers a larger geographic area, often with lower data rates to conserve power. “Low power” is a system goal, not a guarantee from an acronym: battery life depends on transmission frequency, payload size, retries and radio conditions.

### 3.3.1 Low power local area networking (LPLAN)

The PDF uses **LPLAN** for low-power local-area networking. A local sensor network can use a star (nodes to one coordinator) or mesh (some nodes relay). A mesh can reach around obstacles but relays need power and configuration. A gateway bridges the local network to the Internet or cloud; individual nodes need not be directly reachable from outside. Zigbee and some 6LoWPAN deployments are local low-power examples, but they are not identical protocols. For a smart home, draw which nodes are battery end devices, which are powered routers and where the gateway sits.

### 3.3.2 Low power wide area networking (LPWAN)

LPWAN connects sparse devices over a broad area using small, infrequent messages and power-saving behavior. It is suited to meters or field sensors, not live video. A long radio reach may come with limited throughput, duty-cycle or coverage constraints. Determine whether a public operator network exists at the deployment site, who manages gateways, and what latency is acceptable. If the application must close a valve immediately, keep a local control path; a delayed wide-area message should not be the sole safety mechanism.

### 3.3.3 Comparative study of LoRa, Sigfox, NB-IoT, LTE Cat-M

The PDF names **LoRa**, a radio modulation, while deployments commonly use **LoRaWAN** as the network protocol on top. Keep those terms distinct. **Sigfox** describes a managed low-data LPWAN ecosystem. **NB-IoT** and **LTE Cat-M (LTE-M)** are standardized cellular LPWA technologies using mobile-operator infrastructure. Availability and commercial status vary by country and operator, so verify locally before selecting a real product.

| Technology | Infrastructure/ownership question | Typical design tradeoff | Good fit to explore |
|---|---|---|---|
| LoRa with LoRaWAN | Can we operate gateways or use a network provider? | Long range and low data rate; local spectrum/regional rules matter | Remote small sensor readings |
| Sigfox | Is compatible managed coverage/service available? | Small messages and ecosystem dependence | Very sparse telemetry where service exists |
| NB-IoT | Does operator support it at the exact location? | Cellular managed coverage, power saving, modest data | Stationary meters and sensors |
| LTE-M / Cat-M | Does operator support it and required features? | Cellular LPWA with different mobility/data characteristics from NB-IoT | Mobile or more interactive devices |

Do not rank them by a single claimed kilometre value. Terrain, antenna, band, building penetration, payload, battery, subscription and regulations change the answer. GSMA describes NB-IoT and LTE-M as complementary rather than one replacing the other. A LoRa radio does not automatically speak IP or MQTT directly to the cloud; a gateway/network server may bridge it.

**Solved design problem:** A stationary soil probe sends a few bytes every 30 minutes across a farm without local Wi-Fi. First check whether an operator provides NB-IoT/LTE-M there. If not, assess a LoRaWAN gateway and regional rules; if a managed Sigfox service is available, compare its message constraints and operational dependence. The final decision requires measured coverage and cost, not merely a generic table. Keep irrigation actuation local if a missed cloud message would damage crops.

## Examination preparation and independent practice

For a long answer, draw device → local link → gateway/IP → application protocol → service and label each. Explain why 6LoWPAN and MQTT solve different layers. For a comparison, use the exact design variables: range, power, throughput, infrastructure, latency and security.

Practice: (1) Trace an MQTT reading through publisher, topic, broker and subscriber; what if the subscriber is offline? (2) Explain why an 802.15.4 node might need 6LoWPAN before using IPv6. (3) Choose a link for a battery door sensor and for a wall-powered camera, stating assumptions. (4) Why is NFC suitable for provisioning but not field telemetry? (5) A delayed cloud command opens a valve twice; propose a command ID and acknowledgement design.

> [!question]- Check question 2
> IPv6 datagrams and headers are too large for the small link frame without adaptation. 6LoWPAN specifies mechanisms including compression and fragmentation; a particular implementation still needs compatible hardware and software.

## Quick revision and references

MQTT = brokered publish/subscribe; CoAP = constrained resource request/response; XMPP = XML messaging/presence; 6LoWPAN = IPv6 adaptation. Zigbee/Z-Wave serve local low-power networking, NFC short-range interaction, Wi-Fi local IP access. LPWAN is for broad-area low-power traffic; distinguish LoRa from LoRaWAN and confirm operator coverage for cellular choices.

- [ ] I can separate application, adaptation and radio/link layers in a new example.
- [ ] I can justify a protocol choice with explicit constraints and failure handling.

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF p. 78.
- [MQTT project](https://mqtt.org/), [CoAP RFC 7252](https://www.rfc-editor.org/info/rfc7252/), [6LoWPAN RFC 4944](https://datatracker.ietf.org/doc/rfc4944/), [XMPP Standards Foundation](https://xmpp.org/about/).
- [Connectivity Standards Alliance Zigbee](https://csa-iot.org/all-solutions/zigbee/), [LoRa Alliance overview](https://lora-alliance.org/resource_hub/what-is-lorawan/), [GSMA Mobile IoT deployment guide](https://www.gsma.com/solutions-and-impact/technologies/internet-of-things/wp-content/uploads/2026/02/Mobile-IoT-Deployment-Guide-digital-1.pdf).

[[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-2|Previous chapter]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-4|Next chapter]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Syllabus|Syllabus]]
