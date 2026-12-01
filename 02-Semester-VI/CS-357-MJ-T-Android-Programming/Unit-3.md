---
title: "Activities, Intents and Layouts"
subject: "Android Programming"
subject_code: "CS-357-MJ-T"
semester: VI
unit: 3
hours: 7
type: unit-note
tags: [semester-vi, android]
content_status: in-progress
study_status: not-started
---

# Chapter 3 — Activities, Intents and Layouts

## Chapter overview

A screen needs a lifecycle, a way to request navigation, and a hierarchy that positions controls. These are separate jobs: **activity** manages an interactive entry point, **intent** requests an action, and **layout** organizes views. Revise Chapters 1–2, Java method overrides and XML attributes.

## Learning objectives and official syllabus checklist

After working the examples, explain lifecycle callbacks, choose explicit versus implicit intents, and select a layout based on relationships among views.

- [ ] 3.1 Activity; 3.1.1 activity life cycle
- [ ] 3.2 Intent; 3.2.1 implicit and explicit
- [ ] 3.3 Layout; 3.3.1 View/ViewGroup; 3.3.2 Linear; 3.3.3 Relative; 3.3.4 Constraint; 3.3.5 Frame; 3.3.6 Table; 3.3.7 Grid; 3.3.8 Scroll

## 3.1 Introduction to Activity

An **Activity** is an entry point that typically displays an interactive screen. The operating system creates and stops activities as the user navigates. In a student app, `LoginActivity` may show credentials and `TimetableActivity` may show classes. The activity class is not the XML view itself: `setContentView` connects the class to a view hierarchy. Declare activity classes in the manifest. An internal screen needs no launcher intent filter.

### 3.1.1 Activity Life Cycle

```mermaid
flowchart LR
  C[onCreate] --> S[onStart] --> R[onResume: foreground]
  R --> P[onPause] --> T[onStop]
  P --> R
  T --> S
  T --> D[onDestroy]
```

The system calls `onCreate` for initial setup, `onStart` when visible, and `onResume` when interacting. Leaving the foreground calls `onPause`; becoming invisible calls `onStop`. Returning may call `onRestart`, then `onStart` and `onResume`. `onDestroy` occurs when an activity instance finishes or is destroyed, but **process death is not guaranteed to call it**. Save important UI state through the state-saving APIs or persistent storage as appropriate.

**Worked trace:** Open A: Create → Start → Resume. Start full-screen B: A Pause, B Create → Start → Resume, then A Stop. Press Back from B: B Pause; A Restart → Start → Resume; B Stop → Destroy. Exact callback interleaving can vary; rely on documented state transitions, not a fixed interleaving of two activities.

```java
@Override
protected void onCreate(Bundle state) {
    super.onCreate(state);
    setContentView(R.layout.activity_main);
}
```

Calling `super` lets framework initialization happen. Do not do long database or network work in `onCreate` on the UI thread.

## 3.2 Introduction to Intent

An **Intent** is a message describing an action or a particular component to start. It can carry extras, but extras are input from another component and must be validated. Calling `startActivity` asks the system to resolve the intent.

### 3.2.1 Types of Intents: Implicit, Explicit

An **explicit intent** names a known component. For an internal `DetailsActivity` declared in the manifest:

```java
Intent details = new Intent(this, DetailsActivity.class);
details.putExtra("student_id", 42);
startActivity(details);
```

In `DetailsActivity`, read `getIntent().getIntExtra("student_id", -1)` and reject -1 before loading a record. Use explicit intents for known internal screens.

An **implicit intent** describes an action and lets the system find a capable app. For example:

```java
Intent view = new Intent(Intent.ACTION_VIEW,
    android.net.Uri.parse("https://developer.android.com"));
try {
    startActivity(view);
} catch (android.content.ActivityNotFoundException e) {
    android.widget.Toast.makeText(this,
        "No app can open this link", android.widget.Toast.LENGTH_SHORT).show();
}
```

This may open a browser or chooser depending on installed apps. Do not assume a handler exists. An intent filter advertises which implicit actions a component can receive; it is not an authorization rule. Avoid sending secrets through implicit intents.

## 3.3 Introduction to Layout and Types

A **layout** is a tree of UI objects. XML declares its initial hierarchy; `setContentView` inflates it into runtime objects. `match_parent` requests available parent dimension, while `wrap_content` sizes to content. Density-independent pixels (`dp`) are used for layout dimensions; scalable pixels (`sp`) for text.

### 3.3.1 View and View Group

A `View` draws or receives input, such as `TextView` or `Button`. A `ViewGroup` contains children and determines their placement. In the Hello World XML, `LinearLayout` is a ViewGroup and `TextView` is a child View. Deep nesting complicates measurement and readability, so choose a hierarchy that expresses actual relationships.

### 3.3.2 Linear Layout

`LinearLayout` arranges children in one row or column using `orientation`. For a vertical login form, place labels, fields and a button in order. `layout_weight` can distribute remaining space, but weighting does not mean absolute pixel widths. Use `0dp` in the weighted dimension when distributing it.

### 3.3.3 Relative Layout

`RelativeLayout` positions one child relative to a parent or another child. For example, `layout_below="@id/name"` places a field below a view with that ID. Referenced views must exist, and circular positioning rules are invalid. It remains in the syllabus even though ConstraintLayout is often more flexible for complex screens.

### 3.3.4 Constraint Layout

`ConstraintLayout` positions a child by constraints to other views or the parent. A centered button needs horizontal and vertical constraints; an unconstrained view may appear at an unexpected position. It is supplied by the AndroidX ConstraintLayout library, so a project must include the corresponding dependency. Example within a ConstraintLayout:

```xml
<Button
    android:id="@+id/save"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:text="Save"
    app:layout_constraintStart_toStartOf="parent"
    app:layout_constraintEnd_toEndOf="parent"
    app:layout_constraintTop_toTopOf="parent"
    app:layout_constraintBottom_toBottomOf="parent" />
```

The root must declare `xmlns:app="http://schemas.android.com/apk/res-auto"`. The four constraints center the button within its parent. This fragment is not a complete layout file.

### 3.3.5 Frame layout

`FrameLayout` stacks children, useful for a single content region or overlay. Overlapping children can hide one another, so it is a poor default for a multi-field form. A later child normally draws above an earlier one, subject to elevation and drawing rules.

### 3.3.6 Table Layout

`TableLayout` groups children in `TableRow` rows and can align columns. It suits a small fixed grid, such as a two-column summary, but a variable dataset usually belongs in a list control. A `TableRow` is not a database row; it is a UI container.

### 3.3.7 Grid Layout

`GridLayout` places children in rows and columns, for example a small calculator keypad. Set row/column counts or per-child specifications deliberately. Unlike `GridView`, it is a layout container for a relatively small known set of views, not an adapter-backed data control.

### 3.3.8 Scroll Layout

The syllabus's “Scroll Layout” refers to a scroll container such as `ScrollView`. It lets content taller than the viewport move vertically. A `ScrollView` has one direct child, usually a layout containing multiple views. Do not put a large `ListView` inside it: the list already manages scrolling and recycling.

## Solved layout choice

A login page with two fields and one button can use a vertical LinearLayout inside a ScrollView, because a small screen or keyboard may otherwise hide the button. A 500-student roster should use ListView (Chapter 4) rather than manually create 500 TextViews inside a GridLayout. The deciding factor is whether the content is a small fixed hierarchy or a changing dataset.

## Common mistakes, practice and mastery

Common errors: forgetting to declare an activity; treating implicit intents as private; assuming `onDestroy` always runs; using `ScrollView` as a multi-child direct parent; confusing `GridLayout` with `GridView`. Draw the callback path after opening an internal screen and returning. Write XML for a two-field vertical form with a ScrollView, then explain each parent/child relation. Mastery means you can defend your intent and layout choice, not merely recite their names.

## References and navigation

[Activity lifecycle](https://developer.android.com/guide/components/activities/activity-lifecycle) · [Intents and filters](https://developer.android.com/guide/components/intents-filters) · [Layouts in views](https://developer.android.com/develop/ui/views/layout/declaring-layout) · [ConstraintLayout](https://developer.android.com/reference/androidx/constraintlayout/widget/ConstraintLayout). [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-2|Previous]] · [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4|Next: UI design]]
