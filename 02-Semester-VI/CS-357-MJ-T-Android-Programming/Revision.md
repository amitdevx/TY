---
title: "Android Programming — rapid revision"
subject_code: "CS-357-MJ-T"
semester: VI
type: revision
content_status: in-progress
study_status: not-started
tags: [semester-vi, android, revision]
---

# Android Programming — rapid revision

This is a recall companion to [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Overview|the teaching chapters]], not a substitute for the examples. The course is an elective with five chapters, 30 hours.

## Chapter 1 — Fundamentals

Android provides components, framework APIs, ART/native libraries, and a Linux kernel. Four components: Activity (screen), Service (work without UI), BroadcastReceiver (brief event response), ContentProvider (structured access). Dalvik is historical; ART is current. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-1|Full explanation]].

## Chapter 2 — Environment

IDE edits/builds, JDK supplies Java tools, Android SDK supplies platform/build tools, AVD describes a virtual device, emulator runs it. `R.layout.name` identifies compiled `res/layout/name.xml`. Manifest declares components and permissions. Eclipse ADT and Xamarin are syllabus terms, not the Java/XML workflow. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-2|Full explanation]].

## Chapter 3 — Activities, Intents and Layouts

Lifecycle: Create → Start → Resume → Pause → Stop → Destroy; returning from Stop may go through Restart. Do not rely on Destroy during process death. Explicit intent names a component; implicit intent names an action and must have a handler. View is a UI element; ViewGroup arranges children. Linear = one axis, Relative = sibling relation, Constraint = constraints, Frame = stacking, Table/Grid = small grid, ScrollView = vertical scrolling with one direct child. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-3|Full explanation]].

## Chapter 4 — UI design

TextView/ImageView display; AutoCompleteTextView is actually input with suggestions. EditText enters text; CheckBox permits independent choices; RadioGroup makes RadioButtons exclusive; Spinner selects from options. Buttons trigger actions; Toast gives temporary feedback. ListView/GridView use adapters. Alert/date/time/custom dialogs request decisions or values. Options menu belongs to activity, context menu to selected content, popup menu to an anchor view. Event source → registered listener → handler. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4|Full explanation]]. The PDF repeats 4.3.3; distinguish Toast from Time Picker.

## Chapter 5 — Components and SQLite

Started service: `onCreate` once → `onStartCommand` per request → stop → `onDestroy`; no `onStop`. Receiver is active during `onReceive`, so avoid long unmanaged work. SQLiteOpenHelper creates/versions; SQLiteDatabase performs CRUD; ContentValues supplies values; Cursor reads rows and must close. `update/delete` return affected row count; use `?` placeholders with selection arguments. Open/query off the UI thread. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-5|Full explanation]].

## Rapid recall

1. Why is a Service not a worker thread?
2. When should an implicit intent catch `ActivityNotFoundException`?
3. What distinguishes GridLayout from GridView?
4. Why can a repeated primary-key insert fail?
5. Why must a Cursor be closed?

Use [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Important-Questions|practice answers]] to check your reasoning. Do not treat old “SPPU exam weightage” estimates as official.
