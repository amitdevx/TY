# Earlier Android lab assignments — supplementary archive

Preserved before syllabus remapping. These assignments were numbered differently from the 2026 SPPU list. The code has not been rebuilt or executed; consult the new official assignment files for course work.


## Earlier Assignment 1

[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 1: UI Layouts & Event Handling

## 1. Aim / Problem Statement
Design a basic Android Application utilizing `LinearLayout` or `ConstraintLayout` to create a User Registration Form. Capture user input, validate it on button click, and display a summary using a `Toast` or `TextView`.

## 2. Theory & Concept
### Layouts
Android provides various layout managers.
- **LinearLayout**: Arranges its children sequentially, either horizontally or vertically.
- **ConstraintLayout**: Allows positioning views relative to each other, optimizing flat view hierarchies.

### Views & Event Handling
UI components like `EditText` (for input), `Button` (for actions), and `TextView` (for display) are used. Interaction is captured using the `setOnClickListener` method attached to a View, which executes a block of code when the user taps it.

## 3. Fully Solved Code

We will use Java for this solution.

### XML Layout (`res/layout/activity_main.xml`)
```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="20dp"
    android:gravity="center_horizontal">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="User Registration"
        android:textSize="24sp"
        android:textStyle="bold"
        android:layout_marginBottom="20dp" />

    <EditText
        android:id="@+id/etName"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Enter Name"
        android:inputType="textPersonName"
        android:layout_marginBottom="10dp"/>

    <EditText
        android:id="@+id/etEmail"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Enter Email"
        android:inputType="textEmailAddress"
        android:layout_marginBottom="20dp"/>

    <Button
        android:id="@+id/btnSubmit"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Register" />

    <TextView
        android:id="@+id/tvResult"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="20dp"
        android:textSize="18sp"
        android:textColor="#008000"
        android:gravity="center"/>

</LinearLayout>
```

### Java Code (`MainActivity.java`)
```java
package com.example.registrationapp;

import android.os.Bundle;
import android.text.TextUtils;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import android.widget.Toast;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    private EditText etName, etEmail;
    private Button btnSubmit;
    private TextView tvResult;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        // Initialize views
        etName = findViewById(R.id.etName);
        etEmail = findViewById(R.id.etEmail);
        btnSubmit = findViewById(R.id.btnSubmit);
        tvResult = findViewById(R.id.tvResult);

        // Set click listener
        btnSubmit.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                String name = etName.getText().toString().trim();
                String email = etEmail.getText().toString().trim();

                // Validation
                if (TextUtils.isEmpty(name)) {
                    etName.setError("Name is required");
                    return;
                }
                if (TextUtils.isEmpty(email) || !email.contains("@")) {
                    etEmail.setError("Valid email is required");
                    return;
                }

                // Output
                String result = "Registered Successfully!\nName: " + name + "\nEmail: " + email;
                tvResult.setText(result);
                Toast.makeText(MainActivity.this, "Success!", Toast.LENGTH_SHORT).show();
            }
        });
    }
}
```

## 4. Expected Output
1. The app launches, showing "User Registration", two text fields, and a "Register" button.
2. If the user clicks "Register" without entering data, an inline error ("Name is required") appears on the EditText.
3. If valid data is entered (e.g., Name: John, Email: john@test.com), clicking "Register" displays a brief Toast "Success!" and the text below the button updates to show the registered details in green.

## Earlier Assignment 2

[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 2: Activities & Intents

## 1. Aim / Problem Statement
Create an application with two Activities. The first Activity should collect a user's name and message. Upon clicking a button, navigate to the second Activity using an Explicit Intent, passing the collected data, and display it on the second screen.

## 2. Theory & Concept
### Activity
An `Activity` represents a single screen with a user interface. An application usually consists of multiple activities loosely bound to each other.

### Intent
An `Intent` is an object that provides runtime binding between separate components (like two activities).
- **Explicit Intent**: Specifies the exact class name of the component to start. Used to navigate within the same application.
- **Passing Data**: Data can be attached to an Intent using `putExtra(key, value)`. The target activity retrieves this data using `getIntent().getStringExtra(key)`.

## 3. Fully Solved Code

### Activity 1 XML (`res/layout/activity_main.xml`)
```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="20dp"
    android:gravity="center">

    <EditText
        android:id="@+id/etUsername"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Enter your name" />

    <EditText
        android:id="@+id/etMessage"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Enter a message"
        android:layout_marginTop="10dp" />

    <Button
        android:id="@+id/btnSend"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Send to Next Screen"
        android:layout_marginTop="20dp"/>

</LinearLayout>
```

### Activity 1 Java (`MainActivity.java`)
```java
package com.example.intentapp;

import android.content.Intent;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    private EditText etUsername, etMessage;
    private Button btnSend;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        etUsername = findViewById(R.id.etUsername);
        etMessage = findViewById(R.id.etMessage);
        btnSend = findViewById(R.id.btnSend);

        btnSend.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                String name = etUsername.getText().toString();
                String msg = etMessage.getText().toString();

                // Create Explicit Intent
                Intent intent = new Intent(MainActivity.this, SecondActivity.class);

                // Attach Data
                intent.putExtra("USER_NAME", name);
                intent.putExtra("USER_MSG", msg);

                // Start the second activity
                startActivity(intent);
            }
        });
    }
}
```

### Activity 2 XML (`res/layout/activity_second.xml`)
```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="20dp"
    android:gravity="center">

    <TextView
        android:id="@+id/tvGreeting"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:textSize="22sp"
        android:textStyle="bold" />

    <TextView
        android:id="@+id/tvDisplayMessage"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:textSize="18sp"
        android:layout_marginTop="20dp" />

</LinearLayout>
```

### Activity 2 Java (`SecondActivity.java`)
```java
package com.example.intentapp;

import android.content.Intent;
import android.os.Bundle;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;

public class SecondActivity extends AppCompatActivity {

    private TextView tvGreeting, tvDisplayMessage;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_second);

        tvGreeting = findViewById(R.id.tvGreeting);
        tvDisplayMessage = findViewById(R.id.tvDisplayMessage);

        // Retrieve Intent and Data
        Intent incomingIntent = getIntent();
        if(incomingIntent != null) {
            String name = incomingIntent.getStringExtra("USER_NAME");
            String msg = incomingIntent.getStringExtra("USER_MSG");

            // Display Data
            tvGreeting.setText("Hello, " + (name != null ? name : "Guest") + "!");
            tvDisplayMessage.setText("Your message: " + (msg != null ? msg : "No message."));
        }
    }
}
```

*Note: Do not forget to declare `SecondActivity` in `AndroidManifest.xml`.*
```xml
<activity android:name=".SecondActivity" />
```

## 4. Expected Output
1. The app starts on `MainActivity`.
2. The user types "Alice" in the Name field and "Welcome to Android!" in the Message field.
3. Upon clicking "Send to Next Screen", `MainActivity` pauses and `SecondActivity` is launched.
4. `SecondActivity` displays "Hello, Alice!" and "Your message: Welcome to Android!".
5. Pressing the physical back button returns the user to `MainActivity`.

## Earlier Assignment 3

[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 3: RecyclerView & Adapters

## 1. Aim / Problem Statement
Develop an Android application that displays a scrollable list of items (e.g., a list of programming languages) using a `RecyclerView`. Implement a custom Adapter to populate the list and handle item-click events.

## 2. Theory & Concept
### RecyclerView
`RecyclerView` is an advanced and flexible version of `ListView` used to display large data sets efficiently. It recycles the views that scroll out of visibility, preventing the need to create new views constantly, thereby saving memory and improving performance.

### Core Components
1. **LayoutManager**: Positions the items within the RecyclerView (e.g., `LinearLayoutManager` for vertical/horizontal lists, `GridLayoutManager` for grids).
2. **Adapter**: Acts as a bridge between the data source (array/list) and the `RecyclerView`.
3. **ViewHolder**: Holds the references to the UI components for each individual item row, reducing the need to call `findViewById()` repeatedly.

## 3. Fully Solved Code

### Dependency
Ensure you have the RecyclerView dependency in `build.gradle` (usually included by default in modern Android Studio versions).

### 1. Main Layout (`res/layout/activity_main.xml`)
```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical">

    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/recyclerView"
        android:layout_width="match_parent"
        android:layout_height="match_parent" />

</LinearLayout>
```

### 2. Item Layout (`res/layout/item_language.xml`)
This defines how a single row will look.
```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="vertical"
    android:padding="16dp"
    android:layout_margin="8dp"
    android:background="#E0E0E0">

    <TextView
        android:id="@+id/tvLanguageName"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:textSize="20sp"
        android:textStyle="bold"
        android:textColor="#000000" />

</LinearLayout>
```

### 3. Custom Adapter (`LanguageAdapter.java`)
```java
package com.example.recyclerviewapp;

import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.TextView;
import android.widget.Toast;
import androidx.annotation.NonNull;
import androidx.recyclerview.widget.RecyclerView;
import java.util.List;

public class LanguageAdapter extends RecyclerView.Adapter<LanguageAdapter.LanguageViewHolder> {

    private List<String> languageList;

    // Constructor
    public LanguageAdapter(List<String> languageList) {
        this.languageList = languageList;
    }

    @NonNull
    @Override
    public LanguageViewHolder onCreateViewHolder(@NonNull ViewGroup parent, int viewType) {
        // Inflate the item layout
        View view = LayoutInflater.from(parent.getContext())
                .inflate(R.layout.item_language, parent, false);
        return new LanguageViewHolder(view);
    }

    @Override
    public void onBindViewHolder(@NonNull LanguageViewHolder holder, int position) {
        // Bind data to the views
        String lang = languageList.get(position);
        holder.tvLanguageName.setText(lang);

        // Handle item click
        holder.itemView.setOnClickListener(v -> {
            Toast.makeText(v.getContext(), "Clicked: " + lang, Toast.LENGTH_SHORT).show();
        });
    }

    @Override
    public int getItemCount() {
        return languageList.size();
    }

    // ViewHolder class
    public static class LanguageViewHolder extends RecyclerView.ViewHolder {
        TextView tvLanguageName;

        public LanguageViewHolder(@NonNull View itemView) {
            super(itemView);
            tvLanguageName = itemView.findViewById(R.id.tvLanguageName);
        }
    }
}
```

### 4. Main Activity (`MainActivity.java`)
```java
package com.example.recyclerviewapp;

import android.os.Bundle;
import androidx.appcompat.app.AppCompatActivity;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;
import java.util.ArrayList;
import java.util.List;

public class MainActivity extends AppCompatActivity {

    private RecyclerView recyclerView;
    private LanguageAdapter adapter;
    private List<String> dataList;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        recyclerView = findViewById(R.id.recyclerView);

        // Set LayoutManager
        recyclerView.setLayoutManager(new LinearLayoutManager(this));

        // Prepare Data
        dataList = new ArrayList<>();
        dataList.add("Java");
        dataList.add("Kotlin");
        dataList.add("Python");
        dataList.add("C++");
        dataList.add("Swift");
        dataList.add("Dart");
        dataList.add("JavaScript");

        // Set Adapter
        adapter = new LanguageAdapter(dataList);
        recyclerView.setAdapter(adapter);
    }
}
```

## 4. Expected Output
1. The app launches and displays a vertically scrolling list of programming languages.
2. Each item in the list is styled according to `item_language.xml` (grey background, padded text).
3. Clicking on any item (e.g., "Kotlin") displays a Toast message: "Clicked: Kotlin".

## Earlier Assignment 4

[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 4: SQLite Database Operations

## 1. Aim / Problem Statement
Create an Android application to perform local data storage using SQLite. Implement a simple "Student Database" app to perform Create (Insert) and Read (View) operations.

## 2. Theory & Concept
### SQLite in Android
Android comes with built-in SQLite database support. SQLite is a lightweight, relational database management system that stores data in a local file on the device.

### SQLiteOpenHelper
To use SQLite, we create a subclass of `SQLiteOpenHelper`. It provides two crucial callbacks:
- `onCreate()`: Called when the database is created for the first time. Used to create tables.
- `onUpgrade()`: Called when the database needs to be upgraded (e.g., adding a new column).

### ContentValues and Cursor
- `ContentValues`: Used to store a set of key-value pairs to be inserted or updated in the database.
- `Cursor`: Provides read-write access to the result set returned by a database query.

## 3. Fully Solved Code

### 1. Database Helper (`DBHelper.java`)
```java
package com.example.sqliteapp;

import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;

public class DBHelper extends SQLiteOpenHelper {

    private static final String DB_NAME = "StudentDB";
    private static final int DB_VERSION = 1;
    private static final String TABLE_NAME = "Students";
    private static final String COL_ID = "ID";
    private static final String COL_NAME = "Name";
    private static final String COL_MARKS = "Marks";

    public DBHelper(Context context) {
        super(context, DB_NAME, null, DB_VERSION);
    }

    @Override
    public void onCreate(SQLiteDatabase db) {
        String createTable = "CREATE TABLE " + TABLE_NAME + " (" +
                COL_ID + " INTEGER PRIMARY KEY AUTOINCREMENT, " +
                COL_NAME + " TEXT, " +
                COL_MARKS + " INTEGER)";
        db.execSQL(createTable);
    }

    @Override
    public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
        db.execSQL("DROP TABLE IF EXISTS " + TABLE_NAME);
        onCreate(db);
    }

    // Insert Method
    public boolean insertData(String name, int marks) {
        SQLiteDatabase db = this.getWritableDatabase();
        ContentValues contentValues = new ContentValues();
        contentValues.put(COL_NAME, name);
        contentValues.put(COL_MARKS, marks);

        long result = db.insert(TABLE_NAME, null, contentValues);
        return result != -1; // -1 means insertion failed
    }

    // Read Method
    public Cursor getAllData() {
        SQLiteDatabase db = this.getReadableDatabase();
        return db.rawQuery("SELECT * FROM " + TABLE_NAME, null);
    }
}
```

### 2. Main Layout (`res/layout/activity_main.xml`)
```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="20dp">

    <EditText
        android:id="@+id/etName"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Enter Student Name" />

    <EditText
        android:id="@+id/etMarks"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Enter Marks"
        android:inputType="number"
        android:layout_marginTop="10dp"/>

    <Button
        android:id="@+id/btnAdd"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Add Data"
        android:layout_marginTop="20dp" />

    <Button
        android:id="@+id/btnView"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="View Data"
        android:layout_marginTop="10dp" />

</LinearLayout>
```

### 3. Main Activity (`MainActivity.java`)
```java
package com.example.sqliteapp;

import android.database.Cursor;
import android.os.Bundle;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.Toast;
import androidx.appcompat.app.AlertDialog;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    private DBHelper myDB;
    private EditText etName, etMarks;
    private Button btnAdd, btnView;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        myDB = new DBHelper(this);

        etName = findViewById(R.id.etName);
        etMarks = findViewById(R.id.etMarks);
        btnAdd = findViewById(R.id.btnAdd);
        btnView = findViewById(R.id.btnView);

        // Add Data
        btnAdd.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                String name = etName.getText().toString();
                String marksStr = etMarks.getText().toString();

                if (name.isEmpty() || marksStr.isEmpty()) {
                    Toast.makeText(MainActivity.this, "Fill all fields", Toast.LENGTH_SHORT).show();
                    return;
                }

                int marks = Integer.parseInt(marksStr);
                boolean isInserted = myDB.insertData(name, marks);

                if (isInserted) {
                    Toast.makeText(MainActivity.this, "Data Inserted", Toast.LENGTH_SHORT).show();
                    etName.setText("");
                    etMarks.setText("");
                } else {
                    Toast.makeText(MainActivity.this, "Insertion Failed", Toast.LENGTH_SHORT).show();
                }
            }
        });

        // View Data
        btnView.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                Cursor cursor = myDB.getAllData();
                if (cursor.getCount() == 0) {
                    showMessage("Error", "Nothing found");
                    return;
                }

                StringBuilder buffer = new StringBuilder();
                while (cursor.moveToNext()) {
                    buffer.append("ID: ").append(cursor.getString(0)).append("\n");
                    buffer.append("Name: ").append(cursor.getString(1)).append("\n");
                    buffer.append("Marks: ").append(cursor.getString(2)).append("\n\n");
                }
                showMessage("Data", buffer.toString());
            }
        });
    }

    private void showMessage(String title, String message) {
        AlertDialog.Builder builder = new AlertDialog.Builder(this);
        builder.setCancelable(true);
        builder.setTitle(title);
        builder.setMessage(message);
        builder.show();
    }
}
```

## 4. Expected Output
1. The app launches with input fields for Name and Marks.
2. The user enters data and clicks "Add Data". A Toast confirms insertion.
3. The user clicks "View Data". An `AlertDialog` pops up displaying all stored records.
4. If the app is closed and reopened, the data persists and can still be viewed.

## Earlier Assignment 5

[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 5: API Fetching & JSON Parsing

## 1. Aim / Problem Statement
Fetch data from a public REST API over the internet and display the results in a `TextView`. Parse the JSON response dynamically.

## 2. Theory & Concept
### Networking in Android
Network operations cannot run on the Main UI thread because they block the app and cause an ANR (Application Not Responding) error. We must execute network calls on a background thread.

### Threading & Concurrency
We can use standard `Thread` objects combined with `runOnUiThread()`, or use asynchronous frameworks like Kotlin Coroutines or `ExecutorService` in Java.

### JSON Parsing
Most APIs return data in JSON format. Android provides built-in `JSONObject` and `JSONArray` classes to parse this string data into usable variables.

## 3. Fully Solved Code

We will fetch a random joke from `https://official-joke-api.appspot.com/random_joke` using `ExecutorService`.

### 1. Update AndroidManifest.xml
You must add the Internet permission before the `<application>` tag.
```xml
<uses-permission android:name="android.permission.INTERNET" />
```

### 2. Layout (`res/layout/activity_main.xml`)
```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="20dp"
    android:gravity="center">

    <TextView
        android:id="@+id/tvJokeSetup"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:textSize="20sp"
        android:textStyle="bold"
        android:text="Press button to fetch a joke!"
        android:gravity="center"/>

    <TextView
        android:id="@+id/tvJokePunchline"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:textSize="18sp"
        android:layout_marginTop="10dp"
        android:textColor="#555555"
        android:gravity="center"/>

    <Button
        android:id="@+id/btnFetch"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Fetch Joke"
        android:layout_marginTop="30dp" />

</LinearLayout>
```

### 3. Java Code (`MainActivity.java`)
```java
package com.example.apiapp;

import android.os.Bundle;
import android.widget.Button;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;
import org.json.JSONObject;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class MainActivity extends AppCompatActivity {

    private TextView tvJokeSetup, tvJokePunchline;
    private Button btnFetch;
    private ExecutorService executorService;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        tvJokeSetup = findViewById(R.id.tvJokeSetup);
        tvJokePunchline = findViewById(R.id.tvJokePunchline);
        btnFetch = findViewById(R.id.btnFetch);

        // Single thread for background tasks
        executorService = Executors.newSingleThreadExecutor();

        btnFetch.setOnClickListener(v -> fetchJoke());
    }

    private void fetchJoke() {
        tvJokeSetup.setText("Fetching...");
        tvJokePunchline.setText("");

        executorService.execute(new Runnable() {
            @Override
            public void run() {
                try {
                    URL url = new URL("https://official-joke-api.appspot.com/random_joke");
                    HttpURLConnection connection = (HttpURLConnection) url.openConnection();
                    connection.setRequestMethod("GET");

                    BufferedReader reader = new BufferedReader(new InputStreamReader(connection.getInputStream()));
                    StringBuilder stringBuilder = new StringBuilder();
                    String line;

                    while ((line = reader.readLine()) != null) {
                        stringBuilder.append(line);
                    }
                    reader.close();

                    String jsonResponse = stringBuilder.toString();

                    // Parse JSON
                    JSONObject jsonObject = new JSONObject(jsonResponse);
                    String setup = jsonObject.getString("setup");
                    String punchline = jsonObject.getString("punchline");

                    // Update UI on Main Thread
                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            tvJokeSetup.setText(setup);
                            tvJokePunchline.setText(punchline);
                        }
                    });

                } catch (Exception e) {
                    e.printStackTrace();
                    runOnUiThread(() -> tvJokeSetup.setText("Error fetching data."));
                }
            }
        });
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        executorService.shutdown();
    }
}
```

## 4. Expected Output
1. The user launches the app and clicks "Fetch Joke".
2. The UI briefly says "Fetching...".
3. Once the background thread completes the network request, the JSON string is parsed.
4. The `TextViews` are updated to display the joke's setup and punchline.
