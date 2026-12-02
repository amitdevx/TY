---
title: "Introduction to Sensor, actuation, Hardware Platforms & Cloud Integration"
subject: "Internet of Things"
subject_code: "CS-3511-MJ-T"
semester: VI
unit: 2
hours: 8
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, iot, elective]
---

# Chapter 2 — Introduction to Sensor, actuation, Hardware Platforms & Cloud Integration

## Chapter overview

Chapter 1 described an end-to-end IoT system. Here we choose physical inputs and outputs, connect them to a Raspberry Pi, and decide which work belongs locally or in a cloud service. A temperature reading is useful only if we know what was measured, how accurately, and what action follows. This is the official eight-hour chapter (SPPU PDF pp. 77–78).

## Prerequisites and official checklist

Revise voltage, current and ground at a basic level: a circuit needs a return path, and a GPIO input must stay within the board's electrical limits. Revise Python functions and conditions. Raspberry Pi GPIO is **3.3 V and not 5 V tolerant**; never connect an unadapted 5 V signal to a GPIO input.

- [ ] 2.1 Sensor classification and examples
- [ ] 2.2 Actuator concept and types
- [ ] 2.3.1–2.3.5 Raspberry Pi architecture, OS, installation, GPIO, LED/switch Python program
- [ ] 2.4.1–2.4.4 Cloud need, deployment models, service models, platform overview

## 2.1 Sensors: Classification and examples

A **sensor** converts a physical quantity into a signal that a controller can observe. A temperature sensor might report degrees Celsius; a switch reports open/closed. The measured quantity is the **measurand**. A reading also needs unit, time stamp and device identity. Without these, `28` could mean 28 °C, 28% humidity or an obsolete sample.

Classify sensors by what they measure (temperature, light, motion, distance, humidity), by output (digital on/off, digital numeric value, analog voltage) and by whether they need contact with the object. These are independent classifications. A PIR motion detector usually gives a digital indication; an LDR changes resistance with light and needs a suitable circuit. Raspberry Pi GPIO reads digital levels; it has no built-in general-purpose analog-to-digital converter, so an analog sensor needs an external ADC or a sensor module that provides digital output.

**Worked selection:** For a greenhouse, a DHT-style digital temperature/humidity sensor provides both measurements, while a separate soil probe addresses moisture in the soil. A room-temperature sensor cannot substitute for soil moisture. Ask about range, accuracy, calibration, response time, power and environment before choosing a part. If a sensor reads 0% moisture when disconnected, the controller should treat it as a possible fault rather than immediately run a pump indefinitely.

## 2.2 Actuators: Concept and Types of Actuators

An **actuator** converts a control signal into a physical effect. Examples: LED emits light; buzzer sounds; motor rotates; servo moves to a commanded position; solenoid valve opens/closes fluid flow; relay switches a separate circuit. A sensor is an input; an actuator is an output. Some modules combine both roles.

A GPIO pin supplies a logic signal, not arbitrary motor power. Drive a motor, pump or mains appliance through a correctly rated driver/relay with electrical isolation and separate power as appropriate. Never wire mains directly to the Pi in a student exercise. A relay command being sent does not prove the pump actually started: where reliability matters, add feedback sensing. For an LED, use a current-limiting resistor. The code example in 2.3.5 uses the low-power LED and push button only.

## 2.3 Hardware Platform in IoT

### 2.3.1 Introduction Raspberry Pi, Architecture Overview

A Raspberry Pi 4 is a **single-board computer**: processor, RAM, storage interface, network interfaces and GPIO header on one board. It runs an operating system, unlike many small microcontrollers that execute one firmware image directly. The Pi is useful for Python, local storage and network gateway tasks, but its OS is not a guarantee of hard real-time control. A time-critical or safety-critical loop needs an appropriate controller and design.

Follow one measurement: sensor changes electrical signal → GPIO/driver presents a value → Python program reads it → program logs or decides → network stack can publish a message. The program must know whether it is interpreting a physical header position or a BCM GPIO number; confusing the two can operate the wrong pin.

### 2.3.2 Operating System for Raspberry Pi

Raspberry Pi OS is the official Debian-based operating system. Desktop editions include a graphical environment; Lite is command-line oriented. The OS provides files, processes, networking and Python support. A program can run locally even when Internet access is down, provided the design does not require a remote API for that operation. Record the OS release and board model when reproducing a hardware problem because pin libraries and configuration can differ.

### 2.3.3 Installation & configuration

Use the official Raspberry Pi Imager on a computer to choose the **exact board model**, a compatible Raspberry Pi OS image and boot storage. Imager can set hostname, user, locale, Wi-Fi and SSH before first boot; choose SSH only if needed and protect credentials. Writing an image **erases the selected storage device**, so check its identity and back up data first. Boot the Pi with suitable power, connect monitor/keyboard or a configured remote connection, and verify OS/network before wiring a circuit. The installation procedure is documented here for study; no image was written or board tested in this repository.

### 2.3.4 GPIO architecture

GPIO means **general-purpose input/output**. An input samples a high/low level; a pull-up or pull-down gives a defined state when a switch is open. An output sets a high/low level within electrical current limits. Some pins provide alternate functions such as I²C, SPI, UART or PWM. The 40-pin physical header also contains power and ground pins, which are not interchangeable with GPIO pins.

GPIO Zero's `LED(17)` and `Button(2)` use **BCM GPIO numbering** by default. Physical header pin numbers are different; inspect the official pinout for the actual board before connecting. For the teaching circuit, connect LED anode through a suitable resistor to GPIO17 and cathode to ground. Connect a momentary push button between GPIO2 and ground; GPIO Zero's default pull-up makes `is_pressed` true when the button closes. Do not put 5 V onto the GPIO pin. If a board or wiring differs, recheck the model-specific pinout rather than copying these numbers blindly.

### 2.3.5 Interfacing of LED, Switch and its Programming using Python

The problem is to turn an LED on while a button is pressed, and off when released. The script below is a complete Raspberry Pi Python 3 example using GPIO Zero 2.x; it was **reviewed against documentation but not executed on hardware**. On Raspberry Pi OS, check whether GPIO Zero is installed with `python3 -c 'import gpiozero'`; use the OS package manager or the official GPIO Zero installation guidance if it is absent. Save as `button_led.py`:

```python
from signal import pause
from gpiozero import Button, LED

led = LED(17)
button = Button(2)  # BCM GPIO2; default pull-up, button to ground

button.when_pressed = led.on
button.when_released = led.off

try:
    print("Press the button to light the LED; Ctrl+C to exit")
    pause()
except KeyboardInterrupt:
    pass
finally:
    led.off()
    button.close()
    led.close()
```

Run `python3 button_led.py` **on the Pi** after wiring and checking voltage. Expected behavior: LED is off initially, on during a press, and off after release. GPIO Zero registers callbacks; `pause()` keeps the program alive for events. The `finally` block releases devices and turns the LED off on normal interrupt. If the LED stays dark, check resistor/LED polarity, common ground and BCM-versus-physical numbering. If input appears randomly pressed, inspect wiring and pull-up behavior. Do not claim a pin is faulty from code alone.

**More challenging case:** Replace the LED with a relay controlling a separate low-voltage load. The GPIO code now controls only the relay input, while the load has its own rated supply. Confirm whether the relay module is active-high or active-low; otherwise `on` can mean the opposite physical action. Add a sensor if the application must confirm that the load operated. This is a design exercise, not a suggestion to wire mains.

## 2.4 Cloud Computing for IoT

### 2.4.1 Need and advantages of Cloud integration in IoT

Cloud services can retain long histories, aggregate readings from many devices, run analysis and make a dashboard available to authorized remote users. A single Pi has limited storage and can be lost or disconnected. Cloud integration also adds network dependency, recurring cost, privacy obligations and failure modes. In the greenhouse example, keep a safe local threshold rule on the controller and upload time-stamped measurements for trends. If upload fails, buffer a bounded amount locally and mark the dashboard data as stale; do not pretend a command was delivered.

### 2.4.2 Cloud Deployment Models: Public, Private, and Hybrid

A **public cloud** is offered for use by the general public or broad customer base; a **private cloud** is provisioned for exclusive use by one organization; a **hybrid cloud** composes distinct cloud infrastructures that exchange data or applications. These describe who uses/controls infrastructure, not which app feature runs there. A campus may keep identifiable student records in a private environment while using a public service for non-sensitive environmental sensor trends. Hybrid design still needs identity, data classification and secure transfer. NIST also defines a community cloud, but the SPPU chapter prescribes public/private/hybrid; community is supplementary.

### 2.4.3 Cloud Services: SaaS, PaaS, and IaaS

The service model asks **what the provider supplies and what the customer manages**. SaaS supplies an application, such as a hosted IoT dashboard; the consumer configures and uses it. PaaS supplies an application runtime/platform, where the developer deploys their data-processing code. IaaS supplies virtual compute/storage/network resources, where the customer manages the OS and software stack above them. They are not three deployment locations: a public cloud can offer all three. A hosted dashboard is SaaS to its user even if the dashboard provider runs it on IaaS underneath.

### 2.4.4 IoT cloud platforms (Overview)

An IoT platform commonly offers device identity/registration, ingestion endpoints or brokers, storage, rules/analytics, dashboards and access controls. The exact products change; understand the flow before selecting one. A sensor message should carry device ID, measurement, unit and timestamp; the platform authenticates the sending device, validates the payload, stores it, and exposes data only to authorized readers. Decide retention and deletion rules. Chapter 3 compares MQTT and other protocols for the uplink.

## Solved reasoning and independent practice

**Question:** A Pi measures temperature every minute, switches a fan when it exceeds a threshold, and uploads history to a dashboard. Classify each part. **Solution:** Temperature module = sensor; Pi reads/processes and issues a control signal; fan plus driver = actuator; local threshold is edge processing; upload link and remote storage/dashboard are cloud integration. If Internet fails, local fan control can still work if coded and powered independently of the cloud. That conclusion depends on the actual implementation; drawing an arrow alone is not proof.

Practice: (1) Why does an analog LDR not connect directly as a numeric analog reading to ordinary Pi GPIO? (2) Explain a floating input and how a pull-up changes the open-button state. (3) Distinguish public/private/hybrid from SaaS/PaaS/IaaS using one scenario. (4) What evidence would show that a pump physically started after a command? (5) Design how a dashboard should show data after a 20-minute network outage.

> [!question]- Check question 1
> Pi GPIO reads digital levels and has no built-in general-purpose ADC. Use an external ADC or a sensor module that provides a suitable digital output, while respecting 3.3 V input limits.

## Quick revision, mistakes and references

Sensor → controller → actuator is a physical loop; cloud storage and dashboard add remote history. GPIO is 3.3 V, not 5 V tolerant; the pin numbering scheme and electrical circuit must be checked. Cloud deployment model and service model answer different questions. A remote dashboard is only as current as its last authenticated reading.

- [ ] I can explain every code import, callback and expected LED state.
- [ ] I can select a sensor and actuator from a written measurement/action need.
- [ ] I can trace a failed network upload without assuming local control failed.

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF pp. 77–78.
- [Raspberry Pi OS](https://www.raspberrypi.com/documentation/computers/os.html), [Imager](https://www.raspberrypi.com/documentation/computers/imager.html), and [GPIO hardware limits](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html).
- [GPIO Zero recipes](https://gpiozero.readthedocs.io/en/stable/recipes.html); [NIST cloud definition](https://www.nist.gov/publications/nist-definition-cloud-computing).

[[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-1|Previous chapter]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Unit-3|Next chapter]] · [[02-Semester-VI/CS-3511-MJ-T-Internet-of-Things/Syllabus|Syllabus]]
