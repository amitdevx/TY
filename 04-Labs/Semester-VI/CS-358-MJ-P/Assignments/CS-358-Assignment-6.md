---
title: "CS-358 Assignment 6 — Android SQLite programming"
subject_code: "CS-358-MJ-P"
semester: VI
assignment: 6
slots: 2
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, android, sqlite, practical]
---

# Assignment 6 — Android Database Programming with SQLite

**Official title/allocation:** Android Database Programming with SQLite, two slots (SPPU PDF p. 71). Aim: implement create/open, insert, update, delete and fetch using Java and SQLiteOpenHelper. Revise [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-5|Chapter 5]] and SQL primary keys. Use the Java/XML Android Studio project from Assignment 1, API 26+ emulator/device and package `com.example.students` consistently in both Java files. No database record or completed experiment is fabricated here.

## Design and algorithm

The `students` table has integer `id` primary key and nonblank `name`. UI actions read input, validate it, perform a database operation on an executor, then display a result on the UI thread. The helper uses parameterized selection arguments and closes query Cursors. This duplicates the Chapter 5 helper so the assignment contains a complete implementation.

## Complete implementation

`StudentDb.java`:

```java
package com.example.students;

import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;
import java.util.ArrayList;
import java.util.List;

public final class StudentDb extends SQLiteOpenHelper {
    private static final String FILE = "students.db";
    private static final int VERSION = 1;

    public StudentDb(Context context) {
        super(context, FILE, null, VERSION);
    }

    @Override
    public void onCreate(SQLiteDatabase db) {
        db.execSQL("CREATE TABLE students (" +
            "id INTEGER PRIMARY KEY, " +
            "name TEXT NOT NULL CHECK(length(trim(name)) > 0))");
    }

    @Override
    public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
        throw new UnsupportedOperationException(
            "Define a data-preserving migration before changing the schema");
    }

    public long insertStudent(long id, String name) {
        String clean = requireName(name);
        ContentValues values = new ContentValues();
        values.put("id", id);
        values.put("name", clean);
        return getWritableDatabase().insertOrThrow("students", null, values);
    }

    public int renameStudent(long id, String name) {
        ContentValues values = new ContentValues();
        values.put("name", requireName(name));
        return getWritableDatabase().update(
            "students", values, "id = ?", new String[]{String.valueOf(id)});
    }

    public int deleteStudent(long id) {
        return getWritableDatabase().delete(
            "students", "id = ?", new String[]{String.valueOf(id)});
    }

    public List<String> listStudents() {
        List<String> rows = new ArrayList<>();
        try (Cursor c = getReadableDatabase().query(
                "students", new String[]{"id", "name"},
                null, null, null, null, "id ASC")) {
            int idColumn = c.getColumnIndexOrThrow("id");
            int nameColumn = c.getColumnIndexOrThrow("name");
            while (c.moveToNext()) {
                rows.add(c.getLong(idColumn) + ": " + c.getString(nameColumn));
            }
        }
        return rows;
    }

    private static String requireName(String name) {
        if (name == null || name.trim().isEmpty()) {
            throw new IllegalArgumentException("Name is required");
        }
        return name.trim();
    }
}
```

`res/layout/activity_main.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent">
    <LinearLayout android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical" android:padding="24dp">
        <EditText android:id="@+id/student_id"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:hint="Student ID" android:inputType="number" />
        <EditText android:id="@+id/student_name"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:hint="Student name" android:inputType="textPersonName" />
        <Button android:id="@+id/add" android:layout_width="wrap_content"
            android:layout_height="wrap_content" android:text="Add" />
        <Button android:id="@+id/rename" android:layout_width="wrap_content"
            android:layout_height="wrap_content" android:text="Rename" />
        <Button android:id="@+id/delete" android:layout_width="wrap_content"
            android:layout_height="wrap_content" android:text="Delete" />
        <Button android:id="@+id/list" android:layout_width="wrap_content"
            android:layout_height="wrap_content" android:text="List all" />
        <TextView android:id="@+id/result"
            android:layout_width="match_parent"
            android:layout_height="wrap_content" android:text="Ready" />
    </LinearLayout>
</ScrollView>
```

`MainActivity.java`:

```java
package com.example.students;

import android.app.Activity;
import android.database.sqlite.SQLiteConstraintException;
import android.database.sqlite.SQLiteException;
import android.os.Bundle;
import android.widget.EditText;
import android.widget.TextView;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class MainActivity extends Activity {
    private final ExecutorService databaseWorker = Executors.newSingleThreadExecutor();
    private StudentDb database;
    private TextView result;
    private EditText idInput;
    private EditText nameInput;
    private volatile boolean destroyed;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_main);
        database = new StudentDb(getApplicationContext());
        result = findViewById(R.id.result);
        idInput = findViewById(R.id.student_id);
        nameInput = findViewById(R.id.student_name);
        findViewById(R.id.add).setOnClickListener(v -> run("add"));
        findViewById(R.id.rename).setOnClickListener(v -> run("rename"));
        findViewById(R.id.delete).setOnClickListener(v -> run("delete"));
        findViewById(R.id.list).setOnClickListener(v -> run("list"));
    }

    private void run(String action) {
        final String idText = idInput.getText().toString().trim();
        final String name = nameInput.getText().toString();
        final long id;
        if (!action.equals("list")) {
            try {
                id = Long.parseLong(idText);
                if (id <= 0) throw new NumberFormatException();
            } catch (NumberFormatException error) {
                idInput.setError("Enter a positive whole-number ID");
                return;
            }
        } else id = 0;
        result.setText("Working...");
        databaseWorker.execute(() -> {
            String message;
            try {
                switch (action) {
                    case "add":
                        database.insertStudent(id, name);
                        message = "Student added";
                        break;
                    case "rename":
                        message = database.renameStudent(id, name) == 1
                            ? "Student renamed" : "ID not found";
                        break;
                    case "delete":
                        message = database.deleteStudent(id) == 1
                            ? "Student deleted" : "ID not found";
                        break;
                    default:
                        message = database.listStudents().toString();
                }
            } catch (IllegalArgumentException error) {
                message = "Enter a nonblank student name";
            } catch (SQLiteConstraintException error) {
                message = "ID already exists or name is invalid";
            } catch (SQLiteException error) {
                message = "Database operation failed";
            }
            final String display = message;
            runOnUiThread(() -> {
                if (!destroyed) result.setText(display);
            });
        });
    }

    @Override
    protected void onDestroy() {
        destroyed = true;
        databaseWorker.execute(() -> database.close());
        databaseWorker.shutdown();
        super.onDestroy();
    }
}
```

The worker serializes operations and places `close()` after queued work. `onDestroy` stops this Activity from displaying a late result. For a larger app, put persistence in a longer-lived data layer and model UI state across recreation. The helper's `onUpgrade` deliberately refuses an undefined schema upgrade instead of deleting user data.

## Execution, sample input/output and tests

Run on a device/emulator. On a fresh install, List all should display `[]`. Enter ID `7`, name `Asha`, tap Add, then List all → `[7: Asha]`. Rename ID 7 to `Asha P.` → list `[7: Asha P.]`. Delete 7 → `[]`. Repeat ID 7 before deletion → duplicate error; rename missing ID 99 → `ID not found`; blank name → validation error. Uninstalling the app normally removes its private database, so do not use uninstall as a casual reset on real data. These are expected outcomes; **the Android code has not been built or run** here.

## Troubleshooting, viva and references

If the UI freezes, confirm database access stays on the executor. If a Cursor error appears, inspect `try (Cursor ...)` and column names. If inserts fail after a schema edit, define a proper migration and increment version; do not drop the table. **Q:** What invokes `onCreate(SQLiteDatabase)`? **A:** The helper when a new database is first opened. **Q:** Why use `?` selection arguments? **A:** To keep values separate from SQL and avoid unsafe concatenation. **Q:** What does `update` return? **A:** Affected row count. [Android SQLite guide](https://developer.android.com/training/data-storage/sqlite) · [[04-Labs/Semester-VI/CS-358-MJ-P/Lab-Overview|Lab map]].
