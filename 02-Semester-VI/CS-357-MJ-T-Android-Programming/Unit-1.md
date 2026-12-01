---
title: "Fundamentals of Android Programming"
subject: "Android Programming"
subject_code: "CS-357-MJ-T"
semester: VI
unit: 1
hours: 3
type: unit-note
tags: [semester-vi, android]
content_status: in-progress
study_status: not-started
---

# Chapter 1 — Fundamentals of Android Programming

## Chapter overview

An Android app is more than a Java program with a screen. The operating system can start one part of the app, pause another, and reclaim its process. This chapter supplies the platform model needed for later examples. The official scope is 1.1–1.4; tools belong to Chapter 2.

## Learning objectives and prerequisites

After revising Java classes, methods and interfaces, you should be able to define Android, explain the mobile environment, identify its architectural layers, and trace an interaction through them.

## Official syllabus checklist

- [ ] 1.1 Introduction to Android
- [ ] 1.2 Overview and History of Android
- [ ] 1.3 Need and features of Android
- [ ] 1.4 Android Architecture

## 1.1 Introduction to Android

Android is an operating system and application platform for devices such as phones and tablets. An app is packaged and installed, usually runs in its own process and sandbox, and declares entry points called **components** instead of relying on one permanent `main()` method. The four types are activities (interactive screens), services (work without a screen), broadcast receivers (responses to broadcast events), and content providers (structured data access). Chapter 5 develops their lifecycles.

For example, in a timetable app an activity displays the timetable, a database stores it, and an intent can request that another app share it. The system mediates these interactions. An intent is a request, not automatic permission to access another app's private data.

## 1.2 Overview and History of Android

Android began as a mobile platform and expanded to other device classes. The syllabus names **Dalvik Virtual Machine** because early Android executed app bytecode through Dalvik. Modern Android uses **Android Runtime (ART)**. Neither is the ordinary desktop JVM. Chapter 2 compares Dalvik and JVM in its historical context.

Apps may be written in Java or Kotlin. The prescribed course exercises use Java and XML layouts. This teaching stack does not mean the entire operating system is implemented in Java.

## 1.3 Need and features of Android

A phone platform must coordinate limited battery and memory, wireless connectivity, touch input, sensors, storage and apps that interrupt one another. Android supplies APIs for these capabilities and manages application processes. Its important features include component based entry points, application isolation, permissions, resource variants for screen sizes and languages, and a tool ecosystem.

Consider rotation while a user enters a form. The activity may be recreated, so important state must be saved or restored. Similarly, a slow network call on the UI thread can freeze the screen. These constraints explain why lifecycle and responsive UI design matter.

## 1.4 Android Architecture

```mermaid
flowchart TB
  A[Java/XML app] --> B[Android framework APIs]
  B --> C[ART and native libraries]
  C --> D[Linux kernel and device drivers]
  D --> E[Hardware]
```

The **application layer** contains installed apps. The **framework** supplies activity, view and notification services. **ART** executes application code; native libraries provide facilities including graphics and SQLite. The **Linux kernel** manages lower level processes, memory and devices. A button tap passes through lower layers and the framework to an app listener; the app does not usually read raw touch hardware.

The diagram is a simplification: system services and native code cross these boundaries. Ordinary apps use documented APIs and appropriate permissions rather than assuming direct hardware access.

## Solved example

A student presses “Save” in a timetable app. The activity receives the click through the framework. App code chooses the row to store and calls a database API. SQLite implements the query and the operating system handles file operations. Saying only “Linux saves the timetable” omits the app's decision and the database layer.

## Common mistakes and independent practice

- An activity is one component, not the whole application.
- Dalvik is historical; current Android uses ART.
- Explain why rotation may lose unsaved form input. Name two values to preserve and where their restoration would begin.
- Draw the architecture and explain how a tap reaches a listener.

## Quick revision and mastery

Android supplies components, framework APIs, runtime/libraries and a kernel. The prescribed examples use Java/XML. You can proceed when you can name all four components, redraw the architecture and explain the Save example.

## References and navigation

[Android application fundamentals](https://developer.android.com/guide/components/fundamentals). [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-2|Next: environment]] · [[08-Resources/Android-Programming-Previous-Notes-Supplementary|Earlier notes (unreviewed supplementary)]]
