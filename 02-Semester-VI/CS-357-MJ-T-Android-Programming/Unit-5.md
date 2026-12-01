---
title: "Android Components and SQLite Database"
subject: "Android Programming"
subject_code: "CS-357-MJ-T"
semester: VI
unit: 5
hours: 8
type: unit-note
tags: [semester-vi, android, sqlite]
content_status: in-progress
study_status: not-started
---

# Chapter 5 — Android Components and SQLite Database

## Chapter overview

A working Android app must handle more than a visible Activity. The system can deliver an event to a receiver, start or bind to a service, or let a client access data through a provider. The chapter then builds a small local SQLite store using the Java/XML stack prescribed by the course.

## Learning objectives and prerequisites

Revise component declarations (Chapter 1), intents (Chapter 3), and SQL `CREATE TABLE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`. You should be able to explain component purpose and lifecycle, choose private SQLite storage versus a provider, and implement safe CRUD with selection arguments and closed cursors.

## Official syllabus checklist

- [ ] 5.1 Activity, Services, Broadcast Receiver, Content Provider
- [ ] 5.2 Service and Broadcast Receiver life cycles
- [ ] 5.3.1 SQLite introduction
- [ ] 5.3.2 SQLite, OpenHelper and SQLiteDatabase
- [ ] 5.3.3 Creating, opening and closing
- [ ] 5.3.4 Insert, update, delete
- [ ] 5.3.5 Fetching data

## 5.1 Components in Android: Activity, Services, Broadcast Receiver, Content Provider

An **Activity** is an interactive entry point. A **Service** performs work without a user interface; it does *not* automatically run on a background thread. A **BroadcastReceiver** reacts to a broadcast intent and has a short active lifetime. A **ContentProvider** exposes structured data through content URIs and a `ContentResolver`, with permissions when needed. These components are declared or registered as appropriate; their purpose is distinct from merely splitting Java classes.

**Choice example:** a timetable screen is an Activity. A short “battery low” event can be handled by a receiver. An ongoing, user-visible playback operation might use a foreground service, subject to current platform restrictions. If another app is authorized to query timetable rows, a provider can expose them; a private database alone does not make them available. Modern background work policies are more complex than “start a service for every task.”

## 5.2 Life Cycle of Android Components: Services, Broadcast Receiver

For a **started service**, the system calls `onCreate()` once for setup, then `onStartCommand()` for each start request. It remains started until `stopSelf()` or `stopService()`, even after `onStartCommand()` returns. There is no service `onStop()` callback; cleanup occurs in `onDestroy()`. A **bound service** receives `onBind()`, returns an `IBinder`, and may be destroyed when all clients unbind if it was not also started. A service can be both started and bound. These callbacks run on the app's main thread by default, so move long work to suitable background execution.

```mermaid
flowchart LR
  A[startService] --> B[onCreate if new] --> C[onStartCommand]
  C --> D[Service remains started]
  D --> E[stopSelf or stopService] --> F[onDestroy]
```

For a **broadcast receiver**, registration or a matching manifest filter allows delivery. The system calls `onReceive(Context, Intent)`; after it returns, the receiver is no longer active. Do not start an unmanaged long-running thread in `onReceive`: the process may be reclaimed. Register/unregister dynamic receivers at an appropriate owner lifecycle, and follow current platform restrictions for manifest broadcasts. Treat broadcast data as untrusted; an exported receiver should have a deliberate exposure/permission design.

**Trace:** A receiver gets a relevant event, checks the action, records or schedules bounded work, and returns promptly. A service may be created once but receive several start commands; `onCreate()` does not run for each one.

## 5.3 SQLite Database

### 5.3.1 Introduction to SQLite Database

SQLite is an embedded relational database stored in a file. It suits repeated structured data such as student IDs and names. A table enforces columns and constraints. The app-private database is inaccessible to other ordinary apps by default, but do not treat it as encrypted storage. A content provider is needed only when controlled sharing or a provider API is required. Room is a modern abstraction over SQLite, but this syllabus specifically teaches `SQLiteOpenHelper` and `SQLiteDatabase`; [[08-Resources/Android-Programming-Previous-Notes-Supplementary|older Room notes]] are supplementary and unreviewed.

### 5.3.2 SQLite, OpenHelper, and SQLite Database

`SQLiteOpenHelper` owns database creation/versioning. `SQLiteDatabase` executes operations. `ContentValues` holds column/value pairs for insert/update. A `Cursor` walks query results; close it when done. The example below is one complete Java helper class for an app package such as `com.example.students`; keep the package line generated by your project.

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

The `CHECK` constraint is a second boundary even if another caller bypasses the Java helper. `insertOrThrow` reports duplicate primary keys rather than silently replacing a row. `update` and `delete` return the number of affected rows: 0 means no matching ID. Placeholders and separate selection arguments avoid concatenating an untrusted ID into SQL. In this example the ID is already a `long`; for user text, validate before parsing. A real schema change requires a migration in `onUpgrade`, not dropping the table to make a demo pass.

### 5.3.3 Creating, Opening and Closing databases

Constructing `StudentDb` does not necessarily open the file. The first `getWritableDatabase()` or `getReadableDatabase()` opens it and invokes `onCreate` if the database does not exist. Future opens may reuse a cached connection. Close the helper when its owning component is done; always close each Cursor, as the try-with-resources block does. Opening/upgrading can be slow, so call the CRUD methods on a background executor rather than the main UI thread. On a new app install the schema is version 1; upgrading an existing user's data needs an explicit migration plan.

### 5.3.4 Insert, Update, Delete operations in database

Start with an empty table. `insertStudent(7, "Asha")` returns row ID 7; repeating ID 7 throws a constraint exception. `renameStudent(7, "Asha P.")` returns 1, while `renameStudent(99, "Nobody")` returns 0. `deleteStudent(7)` returns 1, and calling it again returns 0. These are distinct outcomes; do not report “saved” when an operation affected no row.

In an Activity, run the operation on a background executor, catch database/validation errors, then post a result back to the UI thread for a Toast or persistent error. The helper above is teaching code reviewed against API documentation; it has **not been built or run** on an Android device in this repository.

### 5.3.5 Fetching data from database

`listStudents()` queries `id` and `name`, sorts by `id ASC`, and advances the Cursor with `moveToNext()`. After inserting (7, Asha) and (3, Bela), expected output is `["3: Bela", "7: Asha"]`. An empty table returns an empty list, not `null`. If a query uses a `WHERE` clause, use `?` placeholders and selection arguments. Never assume a Cursor initially points to the first row: you must move it.

## Problems, common mistakes and mastery

1. Modify the helper to fetch exactly one student by ID. Return an explicit “not found” result and close the Cursor in every path.
2. Add a nonempty course column. Write an `onUpgrade` migration from version 1 to 2 that preserves existing rows, then test both fresh-install and upgrade paths.
3. Explain why a long database query in an Activity click handler can freeze the screen.
4. Compare a private SQLite table with an exported ContentProvider. Which boundary controls access by other apps?

Do not confuse a Service with a worker thread, assume `onReceive` stays active, put raw values into SQL strings, leave cursors open, or delete user data during a schema upgrade. Mastery means you can trace each component's lifetime and predict the exact CRUD outcomes above.

## Quick revision and references

Four components: Activity, Service, Receiver, Provider. Service creation/start/bind/stop are distinct; a receiver has a short `onReceive` window. SQLiteOpenHelper creates/versions, SQLiteDatabase reads/writes, ContentValues supplies fields, Cursor reads rows. [Android components](https://developer.android.com/guide/components/fundamentals) · [Services](https://developer.android.com/develop/background-work/services) · [Broadcasts](https://developer.android.com/develop/background-work/background-tasks/broadcasts) · [Content providers](https://developer.android.com/guide/topics/providers/content-provider-basics) · [SQLite](https://developer.android.com/training/data-storage/sqlite). [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4|Previous]] · [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Syllabus|Syllabus]] · [[04-Labs/Semester-VI/CS-358-MJ-P/Lab-Overview|Practical]]
