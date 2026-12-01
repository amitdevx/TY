---
title: "CS-358 Assignment 5 — Android adapter and menu"
subject_code: "CS-358-MJ-P"
semester: VI
assignment: 5
slots: 2
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, android, practical]
---

# Assignment 5 — Android Adapter and Menu

**Official title/allocation:** Android Adapter and Menu, two slots (SPPU PDF p. 71). Aim: bind data to a ListView, add entries from an options menu, delete a selected row via context menu and sort via a popup menu. Revise [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4#4.2 Data Display Controls|adapters]] and [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-4#4.4 Menus|menus]]. The older networking assignment with this number is archived as supplementary.

## Prerequisites, software and design

Use the Java/XML Android Studio project from Assignment 1 with a theme that supplies an action bar or options overflow. Package below is `com.example.menulist`; change it consistently if needed. `ArrayAdapter` turns `String` items into row Views. Options menu belongs to the Activity, context menu to a held row, PopupMenu to the Sort button.

## Complete implementation

`res/layout/activity_main.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical">
    <Button android:id="@+id/sort"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Sort" />
    <ListView android:id="@+id/students"
        android:layout_width="match_parent"
        android:layout_height="match_parent" />
</LinearLayout>
```

`res/menu/options.xml`:

```xml
<menu xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@+id/add_student" android:title="Add sample student" />
</menu>
```

`res/menu/row.xml`:

```xml
<menu xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@+id/delete_student" android:title="Delete student" />
</menu>
```

`res/menu/sort.xml`:

```xml
<menu xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:id="@+id/sort_az" android:title="A to Z" />
    <item android:id="@+id/sort_za" android:title="Z to A" />
</menu>
```

`MainActivity.java`:

```java
package com.example.menulist;

import android.app.Activity;
import android.os.Bundle;
import android.view.ContextMenu;
import android.view.Menu;
import android.view.MenuItem;
import android.view.View;
import android.widget.AdapterView;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.ListView;
import android.widget.PopupMenu;
import android.widget.Toast;
import java.util.ArrayList;
import java.util.Collections;

public class MainActivity extends Activity {
    private final ArrayList<String> names = new ArrayList<>();
    private ArrayAdapter<String> adapter;
    private int nextSample = 1;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_main);
        names.add("Asha");
        names.add("Bela");
        adapter = new ArrayAdapter<>(
            this, android.R.layout.simple_list_item_1, names);
        ListView list = findViewById(R.id.students);
        list.setAdapter(adapter);
        registerForContextMenu(list);
        list.setOnItemClickListener((parent, view, position, id) ->
            Toast.makeText(this, names.get(position),
                Toast.LENGTH_SHORT).show());
        Button sort = findViewById(R.id.sort);
        sort.setOnClickListener(view -> {
            PopupMenu popup = new PopupMenu(this, sort);
            popup.getMenuInflater().inflate(R.menu.sort, popup.getMenu());
            popup.setOnMenuItemClickListener(item -> {
                if (item.getItemId() == R.id.sort_az) {
                    Collections.sort(names);
                } else if (item.getItemId() == R.id.sort_za) {
                    names.sort(Collections.reverseOrder());
                } else return false;
                adapter.notifyDataSetChanged();
                return true;
            });
            popup.show();
        });
    }

    @Override
    public boolean onCreateOptionsMenu(Menu menu) {
        getMenuInflater().inflate(R.menu.options, menu);
        return true;
    }

    @Override
    public boolean onOptionsItemSelected(MenuItem item) {
        if (item.getItemId() == R.id.add_student) {
            names.add("Student " + nextSample++);
            adapter.notifyDataSetChanged();
            return true;
        }
        return super.onOptionsItemSelected(item);
    }

    @Override
    public void onCreateContextMenu(ContextMenu menu, View view,
            ContextMenu.ContextMenuInfo info) {
        super.onCreateContextMenu(menu, view, info);
        getMenuInflater().inflate(R.menu.row, menu);
    }

    @Override
    public boolean onContextItemSelected(MenuItem item) {
        if (item.getItemId() == R.id.delete_student) {
            AdapterView.AdapterContextMenuInfo info =
                (AdapterView.AdapterContextMenuInfo) item.getMenuInfo();
            if (info == null || info.position < 0 ||
                    info.position >= names.size()) return false;
            names.remove(info.position);
            adapter.notifyDataSetChanged();
            return true;
        }
        return super.onContextItemSelected(item);
    }
}
```

Menu XML files require a `res/menu` directory. The adapter is notified after each mutation so the visible rows refresh. This example keeps data only in memory; Activity recreation resets it. A persistent application would save data and use stable record IDs instead of a row position for deletion.

## Execution, expected output and tests

Initially the list shows Asha and Bela. Tap a row → a Toast with its name. Options menu → Add sample student → a third row. Hold a row → Delete student → one row removed. Sort button → A to Z or Z to A → list order changes. An empty list must not crash. These are expected results; the project has **not been built or run** here.

If the options menu is invisible, use a theme/action bar that exposes an overflow menu. If holding a row does nothing, confirm `registerForContextMenu(list)`. If a menu resource is unresolved, check `res/menu` filenames and rebuild.

## Viva, conclusion and references

**Q:** Adapter versus ListView? **A:** Adapter supplies item data and row Views; ListView displays/scrolls them. **Q:** Why call `notifyDataSetChanged`? **A:** The adapter must know its backing data changed. **Q:** Context versus popup menu? **A:** Context acts on selected content, popup is anchored to an explicit View. [Android menus](https://developer.android.com/develop/ui/views/components/menus) · [AdapterView](https://developer.android.com/reference/android/widget/AdapterView) · [[04-Labs/Semester-VI/CS-358-MJ-P/Lab-Overview|Lab map]].
