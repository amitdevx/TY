---
title: "CS-358 Assignment 4 — Android event handling"
subject_code: "CS-358-MJ-P"
semester: VI
assignment: 4
slots: 2
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, android, practical]
---

# Assignment 4 — Android Event Handling

**Official title/allocation:** Android Event Handling, two slots (SPPU PDF p. 71). Aim: respond to user input with listeners, validate it and update visible state. Revise [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4#4.5 Event driven programming in Android|event source/listener/handler]]. Use Java/XML with an API 26+ device/emulator. This illustrative counter app does not record a completed experiment.

## Problem and algorithm

The user enters a positive number of points and taps Add. The app validates the number, updates a score TextView and shows a short Toast. A Reset button confirms before clearing the score. Event source = button; listener = registered callback; handler = validation/update method. Preserve score across Activity recreation so rotation does not silently reset it.

## Complete implementation

`res/layout/activity_main.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="24dp">
    <TextView android:id="@+id/score"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Score: 0"
        android:textSize="24sp" />
    <EditText android:id="@+id/points"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Points to add"
        android:inputType="number" />
    <Button android:id="@+id/add"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Add" />
    <Button android:id="@+id/reset"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Reset" />
</LinearLayout>
```

`MainActivity.java` (keep your actual package name):

```java
package com.example.counter;

import android.app.Activity;
import android.app.AlertDialog;
import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import android.widget.Toast;

public class MainActivity extends Activity {
    private int score = 0;
    private TextView scoreView;
    private EditText points;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_main);
        if (state != null) score = state.getInt("score", 0);
        scoreView = findViewById(R.id.score);
        points = findViewById(R.id.points);
        renderScore();
        Button add = findViewById(R.id.add);
        Button reset = findViewById(R.id.reset);
        add.setOnClickListener(view -> addPoints());
        reset.setOnClickListener(view ->
            new AlertDialog.Builder(this)
                .setTitle("Reset score?")
                .setPositiveButton("Reset", (dialog, which) -> {
                    score = 0;
                    renderScore();
                })
                .setNegativeButton("Cancel", null)
                .show());
    }

    private void addPoints() {
        String raw = points.getText().toString().trim();
        int value;
        try {
            value = Integer.parseInt(raw);
        } catch (NumberFormatException error) {
            points.setError("Enter a whole number");
            return;
        }
        if (value <= 0 || value > Integer.MAX_VALUE - score) {
            points.setError("Enter a positive number that fits the score");
            return;
        }
        score += value;
        renderScore();
        points.setText("");
        Toast.makeText(this, "Points added", Toast.LENGTH_SHORT).show();
    }

    private void renderScore() {
        scoreView.setText("Score: " + score);
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        out.putInt("score", score);
        super.onSaveInstanceState(out);
    }
}
```

The integer-overflow condition prevents a large input from wrapping to a negative score. `onSaveInstanceState` covers ordinary Activity recreation, **not durable storage after every process/device failure**. For persistent scores, use SQLite or another appropriate storage method.

## Run, expected output and tests

Start at Score 0. Add 4 → Score 4 and toast. Add 3 → Score 7. Enter blank/letters/0/negative/too-large value → field error and no score change. Reset then Cancel → unchanged; Reset then confirm → Score 0. Rotate after adding → score retained. These are expected tests; no Android build/run was performed here.

## Troubleshooting, viva and references

If taps do nothing, confirm `setOnClickListener` ran and IDs match XML. If a crash occurs during parsing, ensure `NumberFormatException` is caught. **Q:** What invokes a listener? **A:** Android dispatches an event from its source. **Q:** Why update `TextView` after state changes? **A:** The displayed string otherwise remains stale. [View.OnClickListener](https://developer.android.com/reference/android/view/View.OnClickListener) · [Activity lifecycle](https://developer.android.com/guide/components/activities/activity-lifecycle) · [[04-Labs/Semester-VI/CS-358-MJ-P/Lab-Overview|Lab map]].
