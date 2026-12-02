---
title: "Android Programming — practice questions with model answers"
subject_code: "CS-357-MJ-T"
semester: VI
type: question-bank
content_status: in-progress
study_status: not-started
tags: [semester-vi, android, practice]
---

# Android Programming — practice questions

These are **generated practice questions**, not verified previous-year questions. Suggested short/long categories are study aids, not a claim about the official paper pattern.

## Chapter 1 — Fundamentals

**Short:** Name the four components. **Answer:** Activity, Service, BroadcastReceiver and ContentProvider. Each is a different entry point, explained in [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-1#1.1 Introduction to Android|1.1]].

**Diagram/long:** Draw the architecture and trace a button tap. **Answer:** App → framework → ART/native libraries → kernel/hardware is a simplified layered diagram. Touch input passes upward to the framework, which dispatches the event to the app's listener; the app calls framework APIs for subsequent work. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-1#1.4 Android Architecture|1.4]].

## Chapter 2 — Environment

**Difference:** AVD versus emulator. **Answer:** An AVD is configuration/system image; the emulator runs it. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-2#2.1 Android Environment|2.1]].

**Program explanation:** How does Hello World display XML? **Answer:** `res/layout/activity_main.xml` is compiled to `R.layout.activity_main`. Activity `onCreate` calls `setContentView(R.layout.activity_main)`, inflating its View hierarchy. Manifest declares the launcher. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-2#2.4 Android Application Hello World|2.4]].

## Chapter 3 — Activities, Intents and Layouts

**Diagram:** Trace an activity becoming visible, then hidden. **Answer:** Create → Start → Resume, then Pause → Stop. On return from stopped state: Restart → Start → Resume. Process death does not guarantee Destroy. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-3#3.1 Introduction to Activity|3.1]].

**Difference/program:** Explicit versus implicit intent. **Answer:** Explicit names a component, e.g. `new Intent(this, DetailsActivity.class)`; implicit specifies action/data, e.g. `ACTION_VIEW` for a URL, and system resolution selects a handler. Catch missing-handler errors. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-3#3.2 Introduction to Intent|3.2]].

**Design:** Choose a layout for a small form and a list of 500 students. **Answer:** Small form: LinearLayout inside ScrollView; list: adapter-backed ListView. Hand-creating 500 child TextViews wastes effort and loses list behavior. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-3#3.3 Introduction to Layout and Types|3.3]].

## Chapter 4 — UI design

**Conceptual:** CheckBox versus RadioGroup. **Answer:** CheckBoxes allow independent multiple selections; a RadioGroup allows one selected RadioButton at a time. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4#4.1 GUI Components|4.1]].

**Viva:** Why does ListView need an adapter? **Answer:** It asks the adapter for data and a View for each displayed row; this separates data from the collection widget. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4#4.2 Data Display Controls|4.2]].

**Long/design:** Pick a menu to delete one selected student. **Answer:** A context menu acts on a selected row. Preserve the selected student's ID; do not rely only on an index if data can change. Confirm a destructive action as appropriate. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4#4.4 Menus|4.4]].

**Short:** Identify source, listener and handler in `save.setOnClickListener(v -> saveRecord())`. **Answer:** `save` is source, lambda is listener implementation, `saveRecord` is handler action. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4#4.5 Event driven programming in Android|4.5]].

## Chapter 5 — Components and SQLite

**Difference:** Started service versus broadcast receiver. **Answer:** A started service can remain active until stopped; a receiver is active for its `onReceive` call and should finish quickly. A Service still runs callbacks on the main thread by default. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-5#5.2 Life Cycle of Android Components: Services, Broadcast Receiver|5.2]].

**Program:** What happens after insert ID 7/name Asha, then repeat ID 7? **Answer:** First insert returns row ID 7; repeating violates the primary key and `insertOrThrow` throws. A subsequent `renameStudent(7, "Asha P.")` affects one row. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-5#5.3 SQLite Database|5.3]].

**Long:** Explain safe SQLite fetch. **Answer:** Open off the UI thread, select named columns, use selection placeholders and arguments for conditions, call `moveToNext`, read by column index, close Cursor on all paths, and present empty result as an empty collection. [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-5#5.3 SQLite Database|5.3]].
