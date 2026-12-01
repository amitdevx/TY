---
title: "CS-358 Assignment 2 — activity, layout and intent"
subject_code: "CS-358-MJ-P"
semester: VI
assignment: 2
slots: 2
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, android, practical]
---

# Assignment 2 — Activity, Layout and Intent

**Official title/allocation:** Activity, Layout and Intent, two slots (SPPU PDF p. 71). Aim: build two Java/XML screens, navigate using an explicit intent, and pass validated input. Revise [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-3|Chapter 3]]. Use the Android Studio Java/Views project from Assignment 1; code below assumes package `com.example.twoscreens`. If your generated package differs, change both Java package lines.

## Design

Screen 1 asks for a student name; the button rejects blank input, then sends a `name` extra to Screen 2. Screen 2 displays it. The sender knows the target Activity, so an **explicit** intent is appropriate. The second Activity is internal and remains unexported.

## Complete implementation

`res/layout/activity_main.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="24dp">
    <EditText android:id="@+id/name"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Student name"
        android:inputType="textPersonName" />
    <Button android:id="@+id/open"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Open greeting" />
</LinearLayout>
```

`MainActivity.java`:

```java
package com.example.twoscreens;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_main);
        EditText input = findViewById(R.id.name);
        Button open = findViewById(R.id.open);
        open.setOnClickListener(view -> {
            String name = input.getText().toString().trim();
            if (name.isEmpty()) {
                input.setError("Enter a name");
                return;
            }
            Intent intent = new Intent(this, GreetingActivity.class);
            intent.putExtra("name", name);
            startActivity(intent);
        });
    }
}
```

`res/layout/activity_greeting.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:gravity="center"
    android:orientation="vertical">
    <TextView android:id="@+id/greeting"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Greeting" />
</LinearLayout>
```

`GreetingActivity.java`:

```java
package com.example.twoscreens;

import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;

public class GreetingActivity extends Activity {
    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_greeting);
        String name = getIntent().getStringExtra("name");
        TextView greeting = findViewById(R.id.greeting);
        if (name == null || name.trim().isEmpty()) {
            greeting.setText("No student name supplied");
        } else {
            greeting.setText("Hello, " + name.trim() + "!");
        }
    }
}
```

Keep the generated launcher declaration and add this child under `<application>` in `AndroidManifest.xml`:

```xml
<activity android:name=".GreetingActivity" android:exported="false" />
```

## Execution, expected output and tests

Build/run. Empty input should show an inline error and stay on Screen 1. Input `Asha` should show “Hello, Asha!” on Screen 2. Back should return to Screen 1. The receiving Activity checks for a missing extra because another launch path or future code could omit it. This is expected behavior; the code has **not been built or run** here.

If tapping crashes, check the second Activity's manifest declaration, package names and layout ID. If the text is blank, check the extra key `name` on both sides. Never use intent extras as trusted authorization data.

## Viva, conclusion and references

**Q:** Why explicit? **A:** The sender knows the internal target class. **Q:** What is an Activity? **A:** A system-managed interactive component with lifecycle callbacks. **Q:** Does `putExtra` automatically persist data? **A:** No; it passes data with this intent. [Activities](https://developer.android.com/guide/components/activities/intro-activities) · [Intents](https://developer.android.com/guide/components/intents-filters) · [[04-Labs/Semester-VI/CS-358-MJ-P/Lab-Overview|Lab map]].
