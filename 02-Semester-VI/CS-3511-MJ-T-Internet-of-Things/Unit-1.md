---
title: "IoT Fundamentals and System Architecture"
subject: "Internet of Things"
subject_code: "CS-3511-MJ-T"
semester: VI
unit: 1
hours: 8
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, iot, elective]
---

# Chapter 1 — IoT Fundamentals and System Architecture

## Chapter overview and motivation

A soil-moisture sensor can measure a number, but a farmer needs a trustworthy decision: should irrigation start, and can the system explain or override that decision? An Internet of Things (IoT) system connects physical sensing or actuation to computation, communication, data and people. This official 8-hour chapter (SPPU PDF p. 77) explains the whole chain before Chapter 2 connects devices and Chapter 3 chooses protocols.

The PDF specifies both the **seven-layer IoT World Forum (IoTWF) reference model** and **IoT Levels 1–5**. These are *different* ways of describing a system. The seven layers separate functions; the five deployment levels describe arrangements of nodes, local/cloud work and coordination. Do not map “Level 3” in one model to “Layer 3” in the other.

## Prerequisites, objectives and official checklist

Revise: a computer reads input, executes logic and produces output; a network carries data between endpoints; an IP address identifies a network interface; a sensor converts a physical property into a signal; a program can make a decision from data. You need not have built a circuit yet. By the end, trace sensor → decision → actuator/application, explain the IoTWF layers in order, distinguish WSN from the full IoT system, and classify the five IoT deployment levels with correct examples.

- [ ] 1.1 IoT definition, characteristics, application areas, things and smart objects
- [ ] 1.2 Industry 1.0 to Industry 4.0
- [ ] 1.3 Seven-layer IoTWF reference model
- [ ] 1.4 WSN, cloud, big data, embedded systems/boards, protocols and interfaces (concepts)
- [ ] 1.5 WSN architecture and node types
- [ ] 1.6 IoT Levels 1–5
- [ ] 1.7 IoT versus embedded systems and WSN

## 1.1 What is IoT? Definition, characteristics, application areas; things and smart objects

A **thing** is a physical object or identifiable device in the system: for example a moisture probe, pump controller, energy meter or wearable. A **sensor** observes a physical property; an **actuator** changes the physical world, such as opening a valve. A **smart object** combines a thing with processing, communication and a way to identify or control its behavior. A sensor by itself is not necessarily Internet-connected; an IoT system includes the wider communication and application chain.

A useful operational definition is: an IoT system links identifiable physical things through communication to applications that observe, analyze and sometimes control them. The system may use a local network, gateway and cloud; not every sensor has its own public Internet connection. “Internet of Things” describes the connected system, not merely attaching Wi-Fi to an object.

Consider an irrigation loop. The sensor measures moisture at time $t$; a controller compares it with an approved threshold; a valve actuator may open; a gateway sends a reading to a dashboard; the farmer can inspect status and override according to policy. The feedback matters: if the valve command failed, the dashboard should not claim watering succeeded simply because a command was sent.

```mermaid
flowchart LR
    Soil["Soil moisture"] --> Sensor["Sensor"]
    Sensor --> Controller["Local controller"]
    Controller --> Valve["Valve actuator"]
    Controller --> Gateway["Gateway or network link"]
    Gateway --> Store["Data storage"]
    Store --> Dashboard["Farmer dashboard"]
    Dashboard --> Decision["Human decision or policy"]
    Decision --> Controller
```

The arrows show a possible data/control flow, not a guarantee that every system uses a cloud. Characteristics include identification, sensing/actuation, connectivity, heterogeneity of devices, changing physical state and the need for security/reliability. Application areas include homes, agriculture, healthcare, logistics, energy and industrial monitoring. These are domains, not separate protocol layers.

> [!example] Classify components
> A temperature probe is a sensing thing. A Raspberry Pi reading it and sending observations is a controller/gateway. A relay that switches a fan is an actuator. A dashboard is an application interface. If the network fails, local over-temperature control may still need to operate; system design should state that requirement.

## 1.2 Overview of Industrial Revolutions: Industry 1.0 to Industry 4.0

The labels summarize broad changes in production, not exact dates for every country or factory. **Industry 1.0** is mechanization powered by water/steam; **2.0** uses electric power and mass production; **3.0** adds electronics, computers and programmable automation; **4.0** connects machines, sensors, data and software for more adaptive cyber-physical production. IoT is an enabling part of Industry 4.0, not the entire idea.

A factory motor illustrates the progression: a mechanically powered process, then electrified assembly, then a programmed controller, then connected vibration sensors that let maintenance staff see trends and intervene. Connectivity does not automatically make a plant “intelligent”; data quality, safety, integration and decisions are required. An automated but disconnected machine can be Industry 3.0 in this simplified scheme.

## 1.3 IoT Reference Model: seven-layer IoTWF model

A reference model separates concerns so designers can ask where sensing, connectivity, processing, storage, application and human action occur. The IoTWF model runs **bottom to top**:

| Layer | Official function | Irrigation example | Key question |
|---:|---|---|---|
| 1 | Physical Devices and Controllers | Probe, valve, local controller | What interacts with the physical world? |
| 2 | Connectivity | Radio/Wi-Fi/IP link, gateway | How does data move? |
| 3 | Edge Computing | Local threshold check and filtering | What is processed near the device? |
| 4 | Data Accumulation | Store readings over time | How is streaming data retained? |
| 5 | Data Abstraction | Normalize readings and expose useful access | How do applications consume consistent data? |
| 6 | Application | Dashboard, alerts and control view | What software function does the user use? |
| 7 | Collaboration and Processes | Farmer/technician responds to alert | How does information change a real decision? |

If the sensor sends one reading per minute, Layer 3 might reject impossible values or turn off a pump during a dangerous condition without waiting for the network. Layer 4 stores the time series. Layer 5 converts mixed sensor formats into a common unit and provides an API. Layer 6 shows a trend. Layer 7 is the human or organizational workflow that decides maintenance or watering policy. A deployed product may combine layers in one computer; the model distinguishes responsibilities, not necessarily seven boxes of hardware.

**Check the ordering:** accumulation (storage) is Layer 4, abstraction (aggregation/access) is Layer 5. Reversing them is a common exam mistake. Cisco's published diagram uses these names; the model is distinct from the seven-layer OSI networking model and from the IoT deployment levels in 1.6.

## 1.4 IoT enabling Technology (concept only)

The syllabus requests concepts here; detailed protocol choices are in Chapter 3.

- A **wireless sensor network (WSN)** links sensor nodes that observe a physical environment and may forward readings to a sink/gateway. It can be one part of an IoT system.
- **Cloud computing** supplies remote storage, processing and application access that can scale beyond one device. A cloud is useful for history and aggregation; a safety-critical local decision should not depend blindly on a remote round trip.
- **Big data** becomes relevant when volume, arrival rate or variety of readings challenges simple storage/analysis. A single sensor recording 10 values is not automatically “big data.”
- **Embedded systems and boards** place computing near the physical device. A microcontroller may run a narrow control loop; a Raspberry Pi is a single-board computer that can run an operating system and Python.
- **Communication protocols** define how devices address, format and exchange data. Link/network technologies and application protocols solve different layers of the communication problem.
- **User interfaces** present status and controls. A good interface shows stale-data warnings and who may send commands, rather than hiding connectivity failure behind a green icon.

A complete design chooses these parts according to latency, power, range, reliability, security and cost constraints. There is no universal stack.

## 1.5 WSN: Architecture and types of nodes

A WSN consists of sensor nodes, communication links and a sink or gateway that collects information. A sensor node typically has a sensing element, small processor, radio and power source. Nodes may forward messages over multiple hops if direct range is insufficient. A **sink/collector** receives measurements; a **gateway** bridges the WSN to another network or application. A **relay/router node** forwards traffic; a **coordinator** may manage a local network depending on protocol. One physical device may combine roles.

```mermaid
flowchart LR
    S1["Sensor node A"] --> Relay["Relay node"]
    S2["Sensor node B"] --> Relay
    Relay --> Sink["Sink / gateway"]
    Sink --> App["Application"]
```

A reading from A passes through the relay to the sink; a failed relay may disconnect both A and B. The network must consider battery life, packet loss, time stamps, duplicate readings and security. A WSN can operate without the public Internet. When a gateway connects its data to a remote service and user workflow, it becomes part of an IoT solution.

**Worked design question:** Place sensors across a field where direct Wi-Fi to the farmhouse is unreliable. A local WSN can forward readings to a powered gateway. The gateway can batch uploads when Internet service returns; irrigation safety logic should remain local if needed. State power/range assumptions before choosing a radio. Chapter 3 compares communication options.

## 1.6 IoT Levels: Level-1 to Level-5

These deployment levels follow Bahga and Madisetti's *Internet of Things: A Hands-on Approach*, section 1.5, which is an official SPPU reference. They describe increasing arrangement complexity. They are **not** the IoTWF layers above.

| Deployment level | Nodes | Where data/analysis/application live | Example reasoning |
|---:|---|---|---|
| 1 | One node | Sensing/actuation, storage, analysis and application local to that node | Simple local home-control unit |
| 2 | One node | Local analysis; data stored in cloud; application usually cloud-based | Irrigation controller reacts locally and uploads history |
| 3 | One node | Data storage and analysis in cloud; cloud application | Package sensor sends readings for cloud analysis |
| 4 | Multiple independent nodes | Local analysis at nodes; cloud storage/application and broader analysis; observer nodes may consume data | Distributed noise monitors |
| 5 | Multiple end nodes plus one coordinator | Coordinator collects/forwards; cloud storage, analysis and application | Forest-fire sensor network with gateway |

**Why Level 2 differs from Level 3:** both may have one node and cloud data, but Level 2 performs the main analysis locally, while Level 3 relies on cloud analysis. **Why Level 4 differs from Level 5:** Level 4 has multiple independent nodes; Level 5 introduces a coordinator/gateway collecting from end nodes before cloud communication. The table is a classification aid; a real design can combine patterns and should be described by its actual data flow.

> [!example] Classify a design
> Four remote temperature nodes send to one coordinator, which uploads data for cloud prediction and dashboard display. This matches Level 5 more closely than Level 4 because the coordinator aggregates the end nodes. It is not “IoTWF Layer 5”; that layer means data abstraction.

## 1.7 IoT Distinction: IoT versus Embedded Systems; IoT versus WSN

An **embedded system** is computing built for a specific purpose inside a device; it may be entirely local. A microwave controller is embedded but need not be IoT. An IoT device often contains embedded computing, but the IoT system also includes communication, data, application and people/processes.

A **WSN** is a network of sensing nodes and a collector, focused on gathering physical measurements. It may be disconnected from the Internet. An IoT solution can incorporate a WSN and add cloud history, remote monitoring, control, identity and user workflows. Conversely, not every IoT solution uses a WSN: a single connected smart meter can be IoT.

| Question | Embedded system | WSN | IoT system |
|---|---|---|---|
| Main focus | Dedicated device control | Distributed sensing and forwarding | End-to-end connected physical service |
| Internet required? | No | No | Internet/network integration is central, though individual nodes may be offline or local |
| Typical scope | One appliance/controller | Many sensing nodes + sink | Devices, connectivity, processing, data, application and users |

These are overlapping categories, not competitors. State the system boundary before classifying an example.

## Solved reasoning, examination preparation and practice

**Problem:** A local weather station stores readings and displays them on its own screen. A later design sends readings to a cloud app, where weather trends are analyzed. Classify each design and identify layers.

**Solution:** The first can be a Level-1 deployment if it is a single node performing sensing, storage, analysis and application locally. The revised single-node design with cloud storage and analysis is closer to Level 3. In both, the physical sensor belongs to IoTWF Layer 1, its network link to Layer 2, storage to Layer 4, app to Layer 6 and a human decision to Layer 7. If the station also processes a safety alert locally, Layer 3 edge computing is present. This mapping checks **functions** separately from **deployment level**.

For a long answer, start with the IoT definition, draw a correct seven-layer stack, then use one example to explain each layer. For deployment levels, compare node count and where analysis/data/application live; do not merely list numbers.

**Independent practice:** (1) Draw the data flow of a smart home with an offline fallback. (2) Place sensor, gateway, local filter, database, API, dashboard and technician action in the seven layers. (3) Explain why one cloud-connected node doing local threshold checks is Level 2 rather than Level 3. (4) Compare a five-node independent monitor system with one using a coordinator. (5) Is a standalone Bluetooth thermometer an IoT system? State your system boundary and assumptions.

> [!question]- Check practice 2
> Sensor Layer 1; gateway/network Layer 2; local filter Layer 3; database Layer 4; API/normalized access Layer 5; dashboard Layer 6; technician action Layer 7. A real gateway may do both Layer 2 and Layer 3 functions.

## Quick revision, mastery and references

An IoT system connects physical things to useful information/action. IoTWF layers 1–7: device, connectivity, edge, accumulation, abstraction, application, collaboration/process. Deployment Levels 1–5 describe arrangements from one local node to coordinated multi-node/cloud designs. WSN and embedded computing can be parts of IoT but do not automatically equal the whole system.

- [ ] I can trace an example through all seven layers in correct order.
- [ ] I can distinguish Levels 1–5 using node count and local/cloud analysis.
- [ ] I can explain IoT, WSN and embedded systems without treating them as exclusive categories.

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF p. 77.
- [Cisco IoT World Forum reference model diagram](https://www.cisco.com/c/dam/m/en_hk/ciscoconnect/pdfs/CCGBA19_Cisco_IoT_Data_Platform_C4_BF.pdf), for the seven official layer names.
- Bahga and Madisetti, *Internet of Things: A Hands-on Approach*, section 1.5 (IoT deployment levels); [publisher listing](https://orientblackswan.com/details?obsin=1681). This is a book reference, not an invented SPPU page citation.

[[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Overview|Overview]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-2|Next chapter]]
