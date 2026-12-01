---
title: "Android User Interface Design: GUI Components, menus and events"
subject: "Android Programming"
subject_code: "CS-357-MJ-T"
semester: VI
unit: 4
hours: 9
type: unit-note
tags: [semester-vi, android]
content_status: in-progress
study_status: not-started
---

# Chapter 4 — Android User Interface Design: GUI Components, menus and events

## Chapter overview

A layout positions views; this chapter makes them useful. A student form must display instructions, accept choices, show a collection, and respond when the student acts. The syllabus prints “4.3.3 Notification Component” under 4.1 and repeats “4.3.3” for Time Picker; both labels are retained below with context.

## Learning objectives and prerequisites

Revise View/ViewGroup and Java listeners from Chapter 3. You should be able to choose an appropriate control, use an adapter for a list/grid, distinguish four dialog types and three menu types, and trace a UI event from source to handler.

## Official syllabus checklist

- [ ] 4.1.1 display, 4.1.2 input, 4.1.3 action, printed 4.3.3 Toast
- [ ] 4.2.1 List View, 4.2.2 Grid View
- [ ] 4.3.1 Alert, 4.3.2 Date Picker, 4.3.3 Time Picker, 4.3.4 Custom Dialog
- [ ] 4.4.1 Option, 4.4.2 Context, 4.4.3 Popup Menu
- [ ] 4.5.1 source, 4.5.2 listener, 4.5.3 handler

## 4.1 GUI Components

Choose a control by the information and action needed, rather than by appearance alone. A text label is not an editable field; a group of mutually exclusive options is not a set of checkboxes.

### 4.1.1 Display Components — TextView, ImageView, AutoComplete TextView

`TextView` displays text; `ImageView` displays a drawable and should have a meaningful `contentDescription` when the image conveys information. `AutoCompleteTextView` is an **input** control that suggests matching entries while typing. Although the syllabus lists it under display, it does not merely display static text: it needs an adapter and a threshold. Example:

```java
String[] cities = {"Pune", "Mumbai", "Nashik"};
ArrayAdapter<String> citiesAdapter = new ArrayAdapter<>(
    this, android.R.layout.simple_dropdown_item_1line, cities);
AutoCompleteTextView city = findViewById(R.id.city);
city.setThreshold(1);
city.setAdapter(citiesAdapter);
```

The XML must contain an `AutoCompleteTextView` with ID `city`. Typing “P” suggests Pune; it does **not** prevent an arbitrary entry, so validate after selection/input if only listed cities are allowed.

### 4.1.2 Input Components — EditText, CheckBox, RadioButton, RadioGroup, Spinner

`EditText` accepts typed text; use an appropriate `inputType` such as `numberDecimal` for a number, then still validate the parsed value. `CheckBox` represents independent yes/no choices; three checkboxes can all be checked. `RadioButton` items inside one `RadioGroup` express mutually exclusive choices. `Spinner` displays a selection from adapter-backed options. A blank “Choose…” option is useful when selection is required; otherwise the first real option may be silently selected.

**Example:** “Select one semester” belongs in a RadioGroup or Spinner; “Select all languages you know” belongs in CheckBoxes. Neither UI choice replaces server-side validation when data is submitted.

### 4.1.3 Action Components — Button, ImageButton, ToggleButton

`Button` performs a labeled action. `ImageButton` uses an image and needs an accessible description. `ToggleButton` carries on/off state; check its `isChecked()` value rather than assume each tap means “on.” For a destructive action, an AlertDialog can confirm intent; an endlessly repeated confirmation for every harmless tap is poor interaction design.

### 4.3.3 Notification Component — Toast (printed number under 4.1)

A `Toast` is brief feedback, not a persistent error display. `Toast.makeText(this, "Saved", Toast.LENGTH_SHORT).show();` shows a transient message. For a form error the user must fix, place an error near the field, because a toast disappears and provides weak context. This subsection's number is a PDF numbering error; it is not part of Dialog Box 4.3.

## 4.2 Data Display Controls

### 4.2.1 List View

A `ListView` displays a scrolling vertical collection. It asks an **Adapter** for a View for each item. For a small demonstration, with a `ListView` whose ID is `students`:

```java
String[] names = {"Asha", "Bela", "Chinmay"};
ListView list = findViewById(R.id.students);
ArrayAdapter<String> adapter = new ArrayAdapter<>(
    this, android.R.layout.simple_list_item_1, names);
list.setAdapter(adapter);
list.setOnItemClickListener((parent, view, position, id) ->
    Toast.makeText(this, names[position], Toast.LENGTH_SHORT).show());
```

`position` indexes this fixed array; with a changing dataset, use the adapter's current item. Expected behavior: tapping the second row shows “Bela”. For larger production lists, RecyclerView is a common supplementary alternative, but this course explicitly prescribes ListView.

### 4.2.2 Grid View

`GridView` applies the same adapter concept in a scrolling two-dimensional arrangement. Set `numColumns` in XML or code, then provide an adapter. It suits a gallery of similarly sized items. It differs from `GridLayout` (3.3.7), which places a small fixed set of child views directly. A grid with hundreds of items should be adapter-backed rather than manually inflated into a GridLayout.

## 4.3 Dialog Box

A dialog interrupts the current screen to request a focused decision or value. Keep its purpose narrow and handle cancellation. A dialog is not a substitute for a full multi-step form.

### 4.3.1 Alert Dialog

```java
new AlertDialog.Builder(this)
    .setTitle("Delete draft?")
    .setMessage("This local draft will be removed.")
    .setPositiveButton("Delete", (dialog, which) -> deleteDraft())
    .setNegativeButton("Cancel", null)
    .show();
```

This fragment belongs inside an Activity with a defined `deleteDraft()` method. The positive action runs only after the user selects Delete. It is reviewed code, not an executed example. If a draft can be recovered, say so accurately in the message.

### 4.3.2 Date Picker Dialog

`DatePickerDialog` lets the user pick year, month and day. Its Java callback gives a **zero-based month** in the platform API, a common off-by-one trap when formatting a human date. Validate limits such as “date cannot be in the past” after picking or configure the picker accordingly. A date picker does not by itself validate business rules.

### 4.3.3 Time Picker Dialog

`TimePickerDialog` supplies hour and minute; the callback's hour is 0–23. Present it in the desired 12- or 24-hour notation for the user. Unlike the PDF's earlier Toast label, this is the actual 4.3.3 item within dialogs.

### 4.3.4 Custom Dialog

When standard alert choices are insufficient, inflate an XML layout and pass its View to `AlertDialog.Builder.setView`. Retrieve fields from that inflated View, not from the Activity's unrelated root. Validate input before accepting; if validation fails, keep the dialog open so the user can correct it. Use a full screen when the interaction becomes complex.

## 4.4 Menus

A menu groups actions. Use verbs that predict effects; a menu item titled “Save” should actually save or give a clear error.

### 4.4.1 Option Menu

The options menu holds actions for the activity, often shown in the app bar or overflow. Define a `res/menu/actions.xml` resource and inflate it in `onCreateOptionsMenu(Menu)`; handle selections in `onOptionsItemSelected(MenuItem)`. Check `item.getItemId()`, return `true` when handled and call `super` otherwise. Availability can depend on the activity's theme/app bar setup.

### 4.4.2 Context Menu

A context menu acts on a selected item. For a floating menu, register a View with `registerForContextMenu`, populate `onCreateContextMenu`, and handle `onContextItemSelected`. Touch-and-hold commonly opens it. The selected row's identity matters: deleting “the third row” without checking current data can delete the wrong record after the list changes.

### 4.4.3 Popup Menu

A `PopupMenu` is anchored to a View such as a three-dot button: construct it with the Activity and anchor, inflate a menu, set a click listener and call `show()`. It differs from an options menu, which belongs to the activity, and from a context menu, which is associated with selected content. Choose based on the relationship between action and target.

## 4.5 Event driven programming in Android

Instead of running a continuous loop checking buttons, the app registers callbacks. The framework invokes them when an event occurs.

### 4.5.1 Event Source

The **source** is the object producing the event, such as a Button, ListView row or menu item. A touch does not directly call your entire program; it is dispatched to the relevant UI object.

### 4.5.2 Event Listener

A **listener** is the callback interface or function registered with a source. For example, `View.OnClickListener` receives a click through `onClick(View)`. Registering it with `save.setOnClickListener(...)` connects the source to response logic.

### 4.5.3 Event Handler

The **handler** is the code run by the listener. In `save.setOnClickListener(v -> saveRecord())`, the button is the source, the lambda is the listener implementation, and `saveRecord()` is the handler action. The handler should validate input, perform appropriate work, and show feedback. Long work must not block the UI thread. A listener can fire more than once; disable or guard against duplicate submissions when necessary.

## Solved scenario and independent practice

For a student registration screen: TextViews label EditTexts, a Spinner chooses a course, CheckBoxes choose independent interests, and Save is a Button. A listener validates fields. A ListView shows saved students. A context menu can act on a selected student; an options menu can open Settings. Explain why each choice matches the data and action.

Practice: draw the event path for tapping Save; sketch a GridView of subjects; explain when a Toast is inadequate; and write the callback steps for a DatePicker that rejects a past date. A correct answer identifies the source, listener, handler, validation and feedback.

## Quick revision and mastery

Display, input and action controls serve different jobs. ListView/GridView use adapters. Dialogs request a focused decision; menus organize actions; listeners route events to handlers. You have mastered the chapter when you can design a small form and justify every component without confusing the PDF's duplicated 4.3.3 labels.

## References and navigation

[Layouts and adapters](https://developer.android.com/develop/ui/views/layout/declaring-layout) · [Dialogs](https://developer.android.com/develop/ui/views/components/dialogs) · [Menus](https://developer.android.com/develop/ui/views/components/menus) · [Click listener API](https://developer.android.com/reference/android/view/View.OnClickListener). [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-3|Previous]] · [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-5|Next: components and SQLite]]
