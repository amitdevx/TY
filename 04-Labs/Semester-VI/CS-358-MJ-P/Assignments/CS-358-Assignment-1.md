---
title: "CS-358 Assignment 1 — Android installation"
subject_code: "CS-358-MJ-P"
semester: VI
assignment: 1
slots: 2
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, android, practical]
---

# Assignment 1 — Introduction to Android and required installations

**Official title and allocation:** Introduction to Android and required installations, **two slots** (SPPU PDF p. 71). This is an installation and first-run exercise; it is not the old registration-form assignment. The old material remains in [[08-Resources/Android-Lab-Previous-Assignments-Supplementary|an unreviewed archive]].

## Aim and learning objectives

Install a Java/XML Android development environment, identify JDK, SDK, AVD and emulator, create a first app and record the actual versions. Read [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-1|fundamentals]] and [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-2|environment]]. Required hardware/software from the PDF: Linux lab PC, i3 or better, at least 8 GB RAM, compatible Android IDE, Java, XML layouts, Android SDK API level 26 (Android 8.0), SQLite compatibility. A modern Android Studio can be used with an installed API 26 platform and emulator image where available.

## Setup procedure

1. Install Android Studio from its official site and let the setup wizard install Android SDK/platform tools. Confirm JDK integration through the IDE.
2. In SDK Manager, install the API 26 platform if available. For an AVD, choose a compatible system image; document if you use a newer image because of host availability.
3. In Device Manager, create an AVD and start the emulator. Alternatively, connect an authorized device with USB debugging.
4. Create an **Empty Views Activity** project, language **Java**, XML layout, minimum SDK/API appropriate for the exercise. Name it `HelloSemesterVI`. Keep generated Gradle/manifest files.
5. Replace `res/layout/activity_main.xml` with the complete XML in [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-2#2.4 Android Application Hello World|Chapter 2's Hello World example]], and use its `MainActivity.java` body while preserving your generated package declaration.
6. Run the app. Expected display: centered “Hello, Semester VI!”. Use Logcat to inspect errors if it fails.

The implementation files are fully shown in Chapter 2 and linked here to avoid a divergent duplicate. For a lab record, include your own generated `MainActivity.java`, XML, manifest excerpt and environment versions.

## Test cases and troubleshooting

| Check | Expected |
|---|---|
| SDK Manager lists API 26 platform | Installed or explicitly documented unavailable |
| AVD boots | Android home screen appears |
| App builds and installs | No XML/resource errors |
| App launches | Greeting appears centered |
| Rotate device | Greeting remains visible |

If `R.layout.activity_main` is unresolved, fix XML syntax and filename. If the emulator is slow, check virtualization support and memory; a physical device may be used if authorized. A newer Gradle toolchain can require a newer JDK than the old syllabus reference—record actual versions instead of guessing.

## Viva, conclusion and references

**Q:** AVD versus emulator? **A:** The AVD is a configuration; the emulator executes it. **Q:** Why is the manifest required? **A:** It declares components and permissions. **Q:** What creates `R.layout.activity_main`? **A:** Android's resource build process. No installation or lab run has been claimed in this note. [Android Studio installation](https://developer.android.com/studio/install) · [Create and manage virtual devices](https://developer.android.com/studio/run/managing-avds) · [[04-Labs/Semester-VI/CS-358-MJ-P/Lab-Overview|Lab map]].
