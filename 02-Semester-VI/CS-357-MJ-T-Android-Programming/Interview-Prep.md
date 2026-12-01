---
title: "Android Programming — supplementary interview preparation"
subject_code: "CS-357-MJ-T"
semester: VI
type: interview-prep
content_status: in-progress
study_status: not-started
tags: [semester-vi, android, interview, supplementary]
---

# Android Programming — supplementary interview preparation

This file is for placement preparation. The official syllabus is in [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Syllabus|Syllabus]] and is taught in [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-1|Chapters 1–5]]. Modern Kotlin, Jetpack Compose, Room, Retrofit, coroutines and MVVM are **supplementary**; the prescribed practical stack is Java/XML and SQLiteOpenHelper.

## Questions beyond the syllabus

**Why might a team choose Room instead of direct SQLiteOpenHelper?** Room can map objects to tables and check many queries at compile time. It still uses SQLite underneath. A migration still needs explicit design; adding a field without one can lose data or fail.

**What problem does MVVM address?** It separates UI state and behavior from a screen object, making logic easier to test and keeping data through some configuration changes. A ViewModel is not a durable database and does not survive all process deaths by itself.

**Why are Kotlin coroutines used?** They express asynchronous work without blocking the UI thread. A coroutine does not magically make a blocking call safe; select an appropriate dispatcher and cancellation behavior.

**How is Retrofit related to HTTP?** It maps an HTTP API declaration to requests and responses. The app must still handle network failures, non-success status codes, input validation and credentials.

**How do Compose and XML Views differ?** XML Views define and inflate a View hierarchy; Compose describes UI as functions of state and recomposes affected content. The course teaches the former. Be able to explain the platform lifecycle and state model before discussing either UI style.

## Preparation task

Build the prescribed Java/XML student list and SQLite CRUD first. Then, as a separate exercise, compare a Room version of the same database, documenting schema migration and error behavior. Do not claim either implementation was executed unless you ran it.

## References

[Android app architecture](https://developer.android.com/topic/architecture) · [Room](https://developer.android.com/training/data-storage/room) · [Compose](https://developer.android.com/develop/ui/compose) · [[08-Resources/Android-Programming-Previous-Notes-Supplementary|Previous modern notes (unreviewed)]]
