# Previous Android notes — supplementary archive

These are the pre-rebuild notes, preserved for their useful modern Android material. Their old unit numbering does not match the 2026 syllabus. Technical claims and examples below have not been independently rechecked; use the rebuilt chapter notes for examination scope.


## Previous Unit 1


[[00-Dashboard/Home|Home]] | [[02-Semester-VI/Semester-VI-Dashboard|Semester VI]] | [[Overview]] | [[Syllabus]] | [[Unit-1]] | [[Unit-2]] | [[Unit-3]] | [[Unit-4]] | [[Unit-5]] | [[Important-Questions|Imp. Qs]] | [[Revision]] | [[Interview-Prep]]


# Unit 1: Introduction to Android

> [!important] Learning Objectives
> After this unit, you should be able to:
> - Explain the Android architecture layers
> - Set up Android Studio and create an AVD
> - Understand the Activity lifecycle and all callback methods
> - Build basic UIs using LinearLayout, RelativeLayout, and ConstraintLayout
> - Use common views: TextView, EditText, Button, ImageView, CheckBox, RadioButton

---

## Topics at a Glance

```mermaid
mindmap
  root((Unit 1))
    History & Intro
      Android versions
      Open Handset Alliance
    Architecture
      Linux Kernel
      HAL
      Native Libraries
      ART
      App Framework
      Applications
    Android Studio
      Installation
      SDK Manager
      AVD Manager
    Project Structure
      src/main/java
      res/ folder
      manifests/
      Gradle
    Activity Lifecycle
      onCreate
      onStart
      onResume
      onPause
      onStop
      onDestroy
    Layouts
      LinearLayout
      RelativeLayout
      ConstraintLayout
    Views
      TextView
      EditText
      Button
      ImageView
      CheckBox
      RadioButton
```

---

## 1.1 Android History & Introduction

### What is Android?

==Android== is an open-source, **Linux-based mobile operating system** developed by Google and released in 2008. It is maintained by the **Open Handset Alliance (OHA)** - a consortium of hardware, software, and telecom companies.

**Key facts:**
- Language: primarily **Java** and **Kotlin** (Google's preferred since 2017)
- Market share: ~72% of global mobile OS market
- App distribution: **Google Play Store**

### Android Version History (Key Milestones)

| Version | Name | API Level | Year |
|---------|------|-----------|------|
| 1.0 | - | 1 | 2008 |
| 4.0 | Ice Cream Sandwich | 14 | 2011 |
| 5.0 | Lollipop | 21 | 2014 |
| 6.0 | Marshmallow | 23 | 2015 |
| 8.0 | Oreo | 26 | 2017 |
| 9.0 | Pie | 28 | 2018 |
| 10 | Q | 29 | 2019 |
| 11 | R | 30 | 2020 |
| 12 | S | 31 | 2021 |
| 13 | T | 33 | 2022 |
| 14 | U | 34 | 2023 |

---

## 1.2 Android Architecture

The Android architecture consists of **5 layers** (bottom to top):

```mermaid
graph TD
    L5[" Layer 5: Applications<br/>(Phone, Contacts, Browser, Maps, Your App)"]
    L4[" Layer 4: Application Framework<br/>(Activity Manager, Window Manager, Content Providers,<br/>View System, Package Manager, Notification Manager)"]
    L3a[" Layer 3a: Android Runtime - ART<br/>(Core Libraries + ART VM)"]
    L3b[" Layer 3b: Native C/C++ Libraries<br/>(libc, OpenGL ES, SQLite, WebKit, SSL)"]
    L2[" Layer 2: Hardware<br/>Abstraction Layer (HAL)<br/>(Camera, Bluetooth, Audio, GPS)"]
    L1[" Layer 1: Linux Kernel<br/>(Drivers: Display, Camera, Wi-Fi, Audio, Binder IPC, Power Management)"]

    L5 --> L4
    L4 --> L3a
    L4 --> L3b
    L3a --> L2
    L3b --> L2
    L2 --> L1
```

### Layer Details

| Layer | Components | Purpose |
|-------|-----------|---------|
| ==Linux Kernel== | Device drivers, memory management, process management | Core OS functions, hardware abstraction |
| ==HAL (Hardware Abstraction Layer)== | Camera, Bluetooth, Audio modules | Provides standard interface to hardware |
| ==Native Libraries== | libc, OpenGL ES, SQLite, WebKit | C/C++ libraries used by framework |
| ==ART (Android Runtime)== | AOT compiler, core Java libraries | Executes app bytecode |
| ==Application Framework== | Activity Manager, Content Providers, View System | APIs for app development |
| ==Applications== | Built-in + user apps | The apps users interact with |

### ART vs Dalvik

| Feature | Dalvik (old) | ART (Android 5.0+) |
|---------|-------------|-------------------|
| Compilation | JIT (Just-In-Time) | AOT (Ahead-Of-Time) |
| Performance | Slower at runtime | Faster execution |
| Install time | Fast | Slower (compiles at install) |
| Battery | More usage | Less usage |
| Storage | Less | More (compiled code stored) |

---

## 1.3 Android Studio Setup

### Installation

1. Download Android Studio from **developer.android.com/studio**
2. Run installer, install with default settings
3. Launch → Complete Setup Wizard (downloads Android SDK)
4. Accept SDK licenses

### SDK Manager

Access via: **Tools → SDK Manager**

| SDK Component | Purpose |
|--------------|---------|
| Android SDK Platform | Core platform files for target API |
| Android Emulator | Run apps without physical device |
| Android SDK Platform-Tools | `adb` (Android Debug Bridge) |
| Android SDK Build-Tools | Build tools, `aapt`, `dx` |

### AVD - Android Virtual Device

==AVD== is a software emulator of an Android device.

**Create AVD:** Tools → AVD Manager → Create Virtual Device
- Select hardware profile (Pixel 4, Nexus 5X, etc.)
- Select system image (Android version/API level)
- Configure AVD (RAM, storage, orientation)

---

## 1.4 Project Structure

When you create a new Android project, the structure is:

```
MyApp/
├── app/
│   ├── src/
│   │   └── main/
│   │       ├── java/com.example.myapp/
│   │       │   └── MainActivity.kt        ← Your Kotlin/Java code
│   │       ├── res/
│   │       │   ├── layout/                ← XML layout files
│   │       │   │   └── activity_main.xml
│   │       │   ├── drawable/              ← Images, icons
│   │       │   ├── values/
│   │       │   │   ├── strings.xml        ← String resources
│   │       │   │   ├── colors.xml         ← Color definitions
│   │       │   │   └── themes.xml         ← App theme
│   │       │   └── mipmap/                ← App launcher icons
│   │       └── AndroidManifest.xml        ← App declaration
│   ├── build.gradle (Module)              ← Module-level build config
│   └── proguard-rules.pro
├── build.gradle (Project)                 ← Project-level build config
├── settings.gradle
└── gradle.properties
```

### AndroidManifest.xml

==AndroidManifest.xml== is the **central configuration file** of every Android app. It declares:

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.myapp">

    <!-- Permissions -->
    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-permission android:name="android.permission.CAMERA"/>

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:theme="@style/Theme.MyApp">

        <!-- Main Activity (launcher) -->
        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>

        <!-- Other activities -->
        <activity android:name=".SecondActivity"/>

        <!-- Services, Receivers, Providers declared here -->
        <service android:name=".MyService"/>
        <receiver android:name=".MyReceiver"/>

    </application>
</manifest>
```

**What Manifest declares:**
- App package name
- All Activities, Services, BroadcastReceivers, ContentProviders
- Permissions required by the app
- Hardware features required (`uses-feature`)
- Minimum and target SDK versions

### build.gradle (Module level)

```groovy
android {
    compileSdk 34

    defaultConfig {
        applicationId "com.example.myapp"
        minSdk 24        // Minimum Android version supported
        targetSdk 34     // Target Android version
        versionCode 1    // Internal version number
        versionName "1.0"  // Display version
    }

    buildTypes {
        release {
            minifyEnabled false
            proguardFiles getDefaultProguardFile('proguard-android-optimize.txt')
        }
    }
}

dependencies {
    implementation 'androidx.appcompat:appcompat:1.6.1'
    implementation 'com.google.android.material:material:1.11.0'
    implementation 'androidx.constraintlayout:constraintlayout:2.1.4'
    // Retrofit for networking
    implementation 'com.squareup.retrofit2:retrofit:2.9.0'
    // Room for database
    implementation 'androidx.room:room-runtime:2.6.1'
}
```

---

## 1.5 Activity Lifecycle

### What is an Activity?

==Activity== represents a **single screen** in an Android application. It has a well-defined lifecycle managed by the Android OS.

```mermaid
stateDiagram-v2
    [*] --> Created: User launches app
    Created --> Started: onCreate() called
    Started --> Resumed: onStart() called
    Resumed --> Paused: onResume() called
    Paused --> Resumed: onPause() called<br/>(another activity partially covers)
    Paused --> Stopped: onStop() called<br/>(activity fully hidden)
    Stopped --> Resumed: onRestart() → onStart()
    Stopped --> Destroyed: onDestroy() called
    Destroyed --> [*]
```

### Lifecycle Callback Methods

| Method | Triggered When | Common Usage |
|--------|---------------|-------------|
| `onCreate()` | Activity is first created | Initialize UI, set content view, bind data |
| `onStart()` | Activity becomes visible | Start animations, connect to services |
| `onResume()` | Activity starts interacting with user | Start camera, play audio, resume sensors |
| `onPause()` | Another activity partially covers this | Pause animations, save draft data |
| `onStop()` | Activity is no longer visible | Release heavy resources, stop location updates |
| `onRestart()` | Activity returning from stopped state | Refresh data before becoming visible |
| `onDestroy()` | Activity is about to be destroyed | Final cleanup, release all resources |

### MainActivity.kt Example

```kotlin
class MainActivity : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        // Initialize views, set listeners, load data
        Log.d("Lifecycle", "onCreate called")
    }

    override fun onStart() {
        super.onStart()
        Log.d("Lifecycle", "onStart called")
    }

    override fun onResume() {
        super.onResume()
        Log.d("Lifecycle", "onResume called - activity interactive")
    }

    override fun onPause() {
        super.onPause()
        Log.d("Lifecycle", "onPause called - save draft/pause")
    }

    override fun onStop() {
        super.onStop()
        Log.d("Lifecycle", "onStop called - not visible")
    }

    override fun onDestroy() {
        super.onDestroy()
        Log.d("Lifecycle", "onDestroy called - cleanup")
    }
}
```

> [!warning] Always call super
> Always call `super.onCreate()`, `super.onStart()`, etc. before your code. Failing to do so causes a `RuntimeException`.

---

## 1.6 Layouts

### LinearLayout

==LinearLayout== arranges children **linearly** - either horizontally or vertically.

```xml
<!-- Vertical LinearLayout -->
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="16dp">

    <TextView
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Name:"
        android:layout_weight="1"/>

    <EditText
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Enter your name"
        android:layout_weight="2"/>

</LinearLayout>
```

**`layout_weight`** distributes remaining space proportionally.

---

### RelativeLayout

==RelativeLayout== positions children **relative to each other** or to the parent.

```xml
<RelativeLayout
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <TextView
        android:id="@+id/labelText"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Username:"
        android:layout_alignParentTop="true"
        android:layout_marginTop="16dp"/>

    <EditText
        android:id="@+id/usernameInput"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_below="@id/labelText"   <!-- Position relative to labelText -->
        android:layout_marginTop="8dp"/>

    <Button
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Login"
        android:layout_below="@id/usernameInput"
        android:layout_centerHorizontal="true"/>

</RelativeLayout>
```

**Key attributes:**
- `layout_below`, `layout_above`, `layout_toLeftOf`, `layout_toRightOf`
- `layout_alignParentTop/Bottom/Left/Right`
- `layout_centerInParent`, `layout_centerHorizontal`

---

### ConstraintLayout

==ConstraintLayout== is the most **flexible and recommended** layout. Each view is positioned using **constraints** to parent or sibling views.

```xml
<androidx.constraintlayout.widget.ConstraintLayout
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <Button
        android:id="@+id/loginButton"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:text="Login"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        android:layout_margin="16dp"/>

    <TextView
        android:id="@+id/messageText"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Welcome!"
        app:layout_constraintTop_toBottomOf="@id/loginButton"
        app:layout_constraintStart_toStartOf="parent"
        android:layout_marginTop="16dp"/>

</androidx.constraintlayout.widget.ConstraintLayout>
```

| Layout | Best For | Performance |
|--------|---------|-------------|
| LinearLayout | Simple lists/forms | Good |
| RelativeLayout | Moderate complexity | Moderate |
| ==ConstraintLayout== | Complex, flat layouts | **Best** (flat hierarchy) |

---

## 1.7 Basic Views (Widgets)

### Common Views

```xml
<!-- TextView -->
<TextView
    android:id="@+id/myText"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:text="Hello Android!"
    android:textSize="18sp"
    android:textColor="#000000"
    android:textStyle="bold"/>

<!-- EditText -->
<EditText
    android:id="@+id/nameInput"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:hint="Enter your name"
    android:inputType="text"/>

<!-- Button -->
<Button
    android:id="@+id/submitBtn"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:text="Submit"/>

<!-- ImageView -->
<ImageView
    android:id="@+id/profileImage"
    android:layout_width="100dp"
    android:layout_height="100dp"
    android:src="@drawable/ic_profile"
    android:contentDescription="Profile picture"/>

<!-- CheckBox -->
<CheckBox
    android:id="@+id/agreeCheck"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:text="I agree to terms"/>

<!-- RadioButton inside RadioGroup -->
<RadioGroup
    android:id="@+id/genderGroup"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:orientation="horizontal">

    <RadioButton
        android:id="@+id/maleRadio"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Male"/>

    <RadioButton
        android:id="@+id/femaleRadio"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Female"/>
</RadioGroup>
```

### Accessing Views in Kotlin

```kotlin
// Modern approach - ViewBinding (recommended)
private lateinit var binding: ActivityMainBinding

override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    binding = ActivityMainBinding.inflate(layoutInflater)
    setContentView(binding.root)

    // Access views
    binding.myText.text = "Hello from Kotlin!"
    binding.submitBtn.setOnClickListener {
        val name = binding.nameInput.text.toString()
        Toast.makeText(this, "Hello, $name!", Toast.LENGTH_SHORT).show()
    }

    // CheckBox
    binding.agreeCheck.setOnCheckedChangeListener { _, isChecked ->
        if (isChecked) Log.d("UI", "Agreed to terms")
    }

    // RadioGroup
    binding.genderGroup.setOnCheckedChangeListener { _, checkedId ->
        when (checkedId) {
            R.id.maleRadio -> Log.d("UI", "Male selected")
            R.id.femaleRadio -> Log.d("UI", "Female selected")
        }
    }
}
```

### Important View Attributes

| Attribute | Values | Description |
|-----------|--------|-------------|
| `layout_width` / `layout_height` | `match_parent`, `wrap_content`, exact dp | Size of the view |
| `android:id` | `@+id/viewId` | Unique identifier |
| `android:text` | String or `@string/key` | Displayed text |
| `android:textSize` | `14sp`, `18sp` | Text size (use sp, not dp) |
| `android:padding` | `8dp`, `16dp` | Inner spacing |
| `android:margin` | `8dp`, `16dp` | Outer spacing |
| `android:visibility` | `visible`, `invisible`, `gone` | View visibility |
| `inputType` | `text`, `number`, `email`, `password` | Keyboard type for EditText |

---

## Key Definitions

| Term | Definition |
|------|-----------|
| ==Activity== | A single screen with a user interface in Android |
| ==ART== | Android Runtime - compiles DEX bytecode to native code (AOT) |
| ==AVD== | Android Virtual Device - software emulator of an Android device |
| ==AndroidManifest.xml== | Central configuration file declaring all app components |
| ==LinearLayout== | Layout arranging children linearly (horizontal/vertical) |
| ==ConstraintLayout== | Flexible layout using constraints for positioning |
| ==ViewBinding== | Feature generating binding classes for XML layouts |
| ==dp== | Density-independent pixels - for dimensions |
| ==sp== | Scale-independent pixels - for text sizes |
| ==HAL== | Hardware Abstraction Layer - standard interface to hardware |

---

## Practice Questions

> [!question] Short Answer Questions
> 1. Draw and explain the Android architecture layers.
> 2. What is the difference between ART and Dalvik?
> 3. List and explain all Activity lifecycle methods with their purposes.
> 4. What is AndroidManifest.xml? What does it contain?
> 5. Differentiate between LinearLayout, RelativeLayout, and ConstraintLayout.
> 6. What is the difference between `match_parent` and `wrap_content`?
> 7. What is an AVD? How do you create one?
> 8. Why is `ConstraintLayout` preferred over other layouts?
> 9. What is `build.gradle` and what does `minSdk`/`targetSdk` mean?
> 10. Write XML code to create a login form with EditText and Button.

---

## Navigation

- [[Overview|← Overview]]
- [[Syllabus| Syllabus]]
- [[Unit-2|Unit 2: Activities and Intents →]]
- [[Important-Questions| Important Questions]]
- [[Revision| Revision]]


## Previous Unit 2


[[00-Dashboard/Home|Home]] | [[02-Semester-VI/Semester-VI-Dashboard|Semester VI]] | [[Overview]] | [[Syllabus]] | [[Unit-1]] | [[Unit-2]] | [[Unit-3]] | [[Unit-4]] | [[Unit-5]] | [[Important-Questions|Imp. Qs]] | [[Revision]] | [[Interview-Prep]]


# Unit 2: Activities and Intents

> [!important] Learning Objectives
> After this unit, you should be able to:
> - Use Explicit and Implicit Intents to start activities and system components
> - Pass data between activities using `putExtra()` and `getExtra()`
> - Use the modern Activity Result API
> - Implement Fragments with their lifecycle
> - Build scrollable lists with RecyclerView and Adapter pattern
> - Navigate between screens using the Navigation Component

---

## Topics at a Glance

```mermaid
mindmap
  root((Unit 2))
    Intents
      Explicit Intent
      Implicit Intent
      Intent Filters
    Data Passing
      putExtra
      getExtra
      Bundle
    Activity Result API
      registerForActivityResult
      ActivityResultLauncher
    Context
      App Context
      Activity Context
    Fragments
      Lifecycle
      FragmentManager
      Communication
    RecyclerView
      ViewHolder
      Adapter
      LayoutManager
    Navigation Component
      NavGraph
      NavController
      NavHostFragment
```

---

## 2.1 Intents

### What is an Intent?

An ==Intent== is a messaging object that can be used to request an action from another **Android component** (Activity, Service, BroadcastReceiver, ContentProvider).

```mermaid
graph LR
    A[Activity A] -->|Intent| B[Activity B]
    A -->|Implicit Intent| C[Camera App]
    A -->|Implicit Intent| D[Maps App]
    A -->|Implicit Intent| E[Browser]
```

**Two types:**

| Type | Description | Example |
|------|-------------|---------|
| ==Explicit Intent== | Specifies exact component (class) to start | Start your own `DetailActivity` |
| ==Implicit Intent== | Specifies action; system finds matching component | "Open a URL", "Take a photo" |

---

### Explicit Intents

```kotlin
// Starting another activity in your app
val intent = Intent(this, DetailActivity::class.java)
startActivity(intent)

// Starting with data
val intent = Intent(this, DetailActivity::class.java)
intent.putExtra("user_id", 42)
intent.putExtra("user_name", "Alice Johnson")
intent.putExtra("is_admin", true)
startActivity(intent)

// Or using apply{}
val intent = Intent(this, ProfileActivity::class.java).apply {
    putExtra("userId", userId)
    putExtra("fromNotification", true)
}
startActivity(intent)

// Finishing current activity after starting new one
startActivity(intent)
finish()  // removes current activity from back stack
```

---

### Implicit Intents

Implicit intents specify an **action** and optional data - the system finds the right component.

```kotlin
// Open a URL in browser
val intent = Intent(Intent.ACTION_VIEW, Uri.parse("https://www.example.com"))
startActivity(intent)

// Make a phone call
val intent = Intent(Intent.ACTION_DIAL, Uri.parse("tel:+919876543210"))
startActivity(intent)

// Send email
val intent = Intent(Intent.ACTION_SEND).apply {
    type = "message/rfc822"
    putExtra(Intent.EXTRA_EMAIL, arrayOf("support@example.com"))
    putExtra(Intent.EXTRA_SUBJECT, "Support Request")
    putExtra(Intent.EXTRA_TEXT, "Hello, I need help with...")
}
startActivity(Intent.createChooser(intent, "Send Email"))

// Take a photo
val intent = Intent(MediaStore.ACTION_IMAGE_CAPTURE)
startActivity(intent)

// Share text
val intent = Intent(Intent.ACTION_SEND).apply {
    type = "text/plain"
    putExtra(Intent.EXTRA_TEXT, "Check out this app!")
}
startActivity(Intent.createChooser(intent, "Share via"))

// Open map
val gmmIntentUri = Uri.parse("geo:19.0760,72.8777?q=Mumbai")
val intent = Intent(Intent.ACTION_VIEW, gmmIntentUri)
intent.setPackage("com.google.android.apps.maps")
startActivity(intent)
```

### Intent Filters (in Manifest)

```xml
<!-- Making your activity respond to implicit intents -->
<activity android:name=".ViewImageActivity">
    <intent-filter>
        <action android:name="android.intent.action.VIEW"/>
        <category android:name="android.intent.category.DEFAULT"/>
        <data android:mimeType="image/*"/>
    </intent-filter>
</activity>
```

> [!warning] Check if Intent can be resolved
> Always check before starting an implicit intent to avoid crashes:
> ```kotlin
> if (intent.resolveActivity(packageManager) != null) {
>     startActivity(intent)
> } else {
>     Toast.makeText(this, "No app can handle this action", Toast.LENGTH_SHORT).show()
> }
> ```

---

## 2.2 Passing Data Between Activities

### Sending Data with putExtra()

```kotlin
// MainActivity.kt - sending data
val intent = Intent(this, DetailActivity::class.java)

// Primitive types
intent.putExtra("int_key", 42)
intent.putExtra("string_key", "Hello")
intent.putExtra("boolean_key", true)
intent.putExtra("double_key", 3.14)

// Array
intent.putExtra("int_array", intArrayOf(1, 2, 3))
intent.putExtra("string_array", arrayOf("a", "b", "c"))

// ArrayList
intent.putStringArrayListExtra("list_key", ArrayList(listOf("x", "y")))

startActivity(intent)
```

### Receiving Data with getExtra()

```kotlin
// DetailActivity.kt - receiving data
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    setContentView(R.layout.activity_detail)

    // Get extras (with default values)
    val userId = intent.getIntExtra("int_key", -1)            // default: -1
    val userName = intent.getStringExtra("string_key") ?: ""  // nullable
    val isAdmin = intent.getBooleanExtra("boolean_key", false) // default: false

    // Check if extra exists
    if (intent.hasExtra("user_id")) {
        val id = intent.getIntExtra("user_id", 0)
    }

    // Bundle approach
    val bundle = intent.extras
    val name = bundle?.getString("name")

    Log.d("Detail", "User: $userName, ID: $userId, Admin: $isAdmin")
}
```

### Parcelable (Passing Objects)

```kotlin
// Data class implementing Parcelable (use @Parcelize)
@Parcelize
data class User(
    val id: Int,
    val name: String,
    val email: String
) : Parcelable

// Sending
val user = User(1, "Alice", "alice@example.com")
intent.putExtra("user", user)

// Receiving
val user = intent.getParcelableExtra<User>("user")
// or in newer API:
val user = intent.getParcelableExtra("user", User::class.java)
```

---

## 2.3 Activity Result API

The modern way to get results back from activities (replaces deprecated `startActivityForResult`).

```kotlin
// In the calling activity
private val pickImageLauncher = registerForActivityResult(
    ActivityResultContracts.GetContent()
) { uri: Uri? ->
    uri?.let {
        // Handle selected image
        binding.imageView.setImageURI(it)
        Log.d("Image", "Selected: $it")
    }
}

// Launch the picker
binding.selectImageBtn.setOnClickListener {
    pickImageLauncher.launch("image/*")
}

// Custom result between activities
private val resultLauncher = registerForActivityResult(
    ActivityResultContracts.StartActivityForResult()
) { result ->
    if (result.resultCode == Activity.RESULT_OK) {
        val returnedData = result.data?.getStringExtra("result_key")
        binding.resultText.text = returnedData
    }
}

// In SecondActivity - returning result
val resultIntent = Intent()
resultIntent.putExtra("result_key", "Data from SecondActivity")
setResult(Activity.RESULT_OK, resultIntent)
finish()
```

---

## 2.4 Context

==Context== is an abstract class providing access to application-specific resources and classes.

| Type | When to Use | Lifecycle |
|------|-------------|-----------|
| `applicationContext` | Long-lived operations, singletons, Room, Retrofit | Lives as long as the app |
| `this` (Activity) | Creating UI elements, dialogs, toasts within activity | Lives as long as the activity |
| `requireContext()` | Inside Fragments | Fragment's host context |

```kotlin
// Application Context - for long-lived use
val sharedPrefs = applicationContext.getSharedPreferences("MyPrefs", Context.MODE_PRIVATE)

// Activity Context - for UI
val dialog = AlertDialog.Builder(this)  // 'this' = Activity context
val toast = Toast.makeText(this, "Hello!", Toast.LENGTH_SHORT)
```

> [!warning] Memory Leaks
> Don't store Activity context in objects that outlive the activity. Use `applicationContext` for database helpers, Retrofit instances, etc.

---

## 2.5 Fragments

### What is a Fragment?

A ==Fragment== represents a **reusable portion** of your app's UI. Fragments can be combined in a single activity to build multi-pane UIs and be reused across multiple activities.

### Fragment Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Attached: onAttach()
    Attached --> Created: onCreate()
    Created --> ViewCreated: onCreateView()
    ViewCreated --> Started: onViewCreated()<br/>onStart()
    Started --> Resumed: onResume()
    Resumed --> Paused: onPause()
    Paused --> Stopped: onStop()
    Stopped --> DestroyView: onDestroyView()
    DestroyView --> Destroyed: onDestroy()
    Destroyed --> Detached: onDetach()
    Detached --> [*]
```

### Creating a Fragment

```kotlin
// MyFragment.kt
class MyFragment : Fragment() {

    private var _binding: FragmentMyBinding? = null
    private val binding get() = _binding!!

    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View {
        _binding = FragmentMyBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)

        // Initialize UI here (after view is created)
        binding.myButton.setOnClickListener {
            Toast.makeText(requireContext(), "Fragment button!", Toast.LENGTH_SHORT).show()
        }

        // Get arguments passed to fragment
        val userId = arguments?.getInt("user_id")
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null  // Prevent memory leaks
    }

    companion object {
        // Factory method to create fragment with arguments
        fun newInstance(userId: Int): MyFragment {
            return MyFragment().apply {
                arguments = Bundle().apply {
                    putInt("user_id", userId)
                }
            }
        }
    }
}
```

### Adding Fragment to Activity

```kotlin
// Dynamic - programmatic
supportFragmentManager.beginTransaction()
    .replace(R.id.fragment_container, MyFragment.newInstance(42))
    .addToBackStack("MyFragment")  // Allow back navigation
    .commit()

// Using static XML in layout
// activity_main.xml:
// <fragment android:name="com.example.MyFragment" ... />
```

### Fragment Communication

```kotlin
// Fragment to Activity - via ViewModel (recommended)
// Shared ViewModel
class SharedViewModel : ViewModel() {
    val selectedUser = MutableLiveData<User>()
}

// Fragment A - selects user
class ListFragment : Fragment() {
    private val sharedViewModel: SharedViewModel by activityViewModels()

    fun onUserClicked(user: User) {
        sharedViewModel.selectedUser.value = user
    }
}

// Fragment B - observes selection
class DetailFragment : Fragment() {
    private val sharedViewModel: SharedViewModel by activityViewModels()

    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        sharedViewModel.selectedUser.observe(viewLifecycleOwner) { user ->
            binding.nameText.text = user.name
        }
    }
}
```

---

## 2.6 RecyclerView and Adapter Pattern

### Why RecyclerView?

==RecyclerView== efficiently displays large lists/grids by **recycling** views that are no longer visible, instead of creating new views for each item.

```mermaid
graph TD
    Data[Data List] --> Adapter
    Adapter --> VH[ViewHolder]
    VH --> RV[RecyclerView]
    RV --> Screen
    Note["When item scrolls off screen:<br/>ViewHolder is recycled and reused<br/>for the next item"]
```

### Implementation Steps

**1. Add dependency (build.gradle):**
```groovy
implementation 'androidx.recyclerview:recyclerview:1.3.2'
```

**2. XML Layout:**
```xml
<!-- activity_main.xml -->
<androidx.recyclerview.widget.RecyclerView
    android:id="@+id/recyclerView"
    android:layout_width="match_parent"
    android:layout_height="match_parent"/>

<!-- item_user.xml -->
<LinearLayout
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:orientation="horizontal"
    android:padding="16dp">

    <ImageView
        android:id="@+id/userAvatar"
        android:layout_width="48dp"
        android:layout_height="48dp"/>

    <LinearLayout android:orientation="vertical">
        <TextView android:id="@+id/userName" android:layout_width="wrap_content" android:layout_height="wrap_content"/>
        <TextView android:id="@+id/userEmail" android:layout_width="wrap_content" android:layout_height="wrap_content"/>
    </LinearLayout>
</LinearLayout>
```

**3. Adapter:**
```kotlin
// UserAdapter.kt
class UserAdapter(
    private val users: List<User>,
    private val onItemClick: (User) -> Unit
) : RecyclerView.Adapter<UserAdapter.UserViewHolder>() {

    // ViewHolder - holds references to views in one item
    inner class UserViewHolder(private val binding: ItemUserBinding)
        : RecyclerView.ViewHolder(binding.root) {

        fun bind(user: User) {
            binding.userName.text = user.name
            binding.userEmail.text = user.email
            binding.root.setOnClickListener { onItemClick(user) }
        }
    }

    // Called once - inflates the item layout and creates ViewHolder
    override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): UserViewHolder {
        val binding = ItemUserBinding.inflate(
            LayoutInflater.from(parent.context), parent, false
        )
        return UserViewHolder(binding)
    }

    // Called for each visible item - binds data to ViewHolder
    override fun onBindViewHolder(holder: UserViewHolder, position: Int) {
        holder.bind(users[position])
    }

    // Total number of items
    override fun getItemCount() = users.size
}
```

**4. Set up in Activity:**
```kotlin
// MainActivity.kt
val users = listOf(
    User(1, "Alice", "alice@example.com"),
    User(2, "Bob", "bob@example.com")
)

val adapter = UserAdapter(users) { user ->
    // Handle click
    val intent = Intent(this, DetailActivity::class.java)
    intent.putExtra("user_id", user.id)
    startActivity(intent)
}

binding.recyclerView.apply {
    layoutManager = LinearLayoutManager(this@MainActivity)  // Vertical list
    // or: GridLayoutManager(this, 2)  // 2-column grid
    // or: StaggeredGridLayoutManager(2, VERTICAL)
    this.adapter = adapter
    addItemDecoration(DividerItemDecoration(context, LinearLayoutManager.VERTICAL))
}
```

---

## 2.7 Navigation Component

The ==Navigation Component== handles fragment transactions and back stack management.

```bash
# build.gradle dependency
implementation 'androidx.navigation:navigation-fragment-ktx:2.7.6'
implementation 'androidx.navigation:navigation-ui-ktx:2.7.6'
```

**Navigation Graph (nav_graph.xml):**
```xml
<!-- res/navigation/nav_graph.xml -->
<navigation xmlns:android="..."
    android:id="@+id/nav_graph"
    app:startDestination="@id/homeFragment">

    <fragment
        android:id="@+id/homeFragment"
        android:name="com.example.HomeFragment">
        <action
            android:id="@+id/action_home_to_detail"
            app:destination="@id/detailFragment"/>
    </fragment>

    <fragment
        android:id="@+id/detailFragment"
        android:name="com.example.DetailFragment">
        <argument
            android:name="userId"
            app:argType="integer"/>
    </fragment>
</navigation>
```

**Activity Layout:**
```xml
<androidx.fragment.app.FragmentContainerView
    android:id="@+id/nav_host_fragment"
    android:name="androidx.navigation.fragment.NavHostFragment"
    app:navGraph="@navigation/nav_graph"
    app:defaultNavHost="true"/>
```

**Navigate between fragments:**
```kotlin
// In HomeFragment
val action = HomeFragmentDirections.actionHomeToDetail(userId = 42)
findNavController().navigate(action)

// Back navigation
findNavController().navigateUp()
```

---

## Key Definitions

| Term | Definition |
|------|-----------|
| ==Intent== | Message to start Android components (Activity, Service, etc.) |
| ==Explicit Intent== | Intent specifying exact component class to start |
| ==Implicit Intent== | Intent specifying action; system finds matching component |
| ==Bundle== | Key-value container for passing primitive data |
| ==Parcelable== | Android interface for efficiently passing objects via Intents |
| ==Fragment== | Reusable UI portion within an Activity |
| ==RecyclerView== | Efficient scrolling list view using ViewHolder recycling pattern |
| ==ViewHolder== | Object holding view references for one list item |
| ==NavController== | Manages navigation between destinations |
| ==Context== | Interface to global Android application environment |
| ==ActivityResultLauncher== | Modern API for starting activities and receiving results |

---

## Practice Questions

> [!question] Short Answer Questions
> 1. What is the difference between explicit and implicit intents? Give examples.
> 2. How do you pass data between activities using Intents?
> 3. What is the difference between `applicationContext` and Activity `this`?
> 4. Draw and explain the Fragment lifecycle.
> 5. What is the ViewHolder pattern and why is it used in RecyclerView?
> 6. Write code to create a RecyclerView adapter for a list of students.
> 7. How do you communicate between two fragments?
> 8. What is the Activity Result API and why was it introduced?
> 9. What are the three methods required in a RecyclerView.Adapter?
> 10. What is a NavGraph? Explain its components.

---

## Navigation

- [[Unit-1|← Unit 1: Introduction to Android]]
- [[Syllabus| Syllabus]]
- [[Unit-3|Unit 3: Data Storage →]]
- [[Important-Questions| Important Questions]]
- [[Revision| Revision]]


## Previous Unit 3


[[00-Dashboard/Home|Home]] | [[02-Semester-VI/Semester-VI-Dashboard|Semester VI]] | [[Overview]] | [[Syllabus]] | [[Unit-1]] | [[Unit-2]] | [[Unit-3]] | [[Unit-4]] | [[Unit-5]] | [[Important-Questions|Imp. Qs]] | [[Revision]] | [[Interview-Prep]]


# Unit 3: Data Storage

> [!important] Learning Objectives
> After this unit, you should be able to:
> - Read and write data using SharedPreferences
> - Create and perform CRUD operations with SQLite using SQLiteOpenHelper
> - Build a Room database with Entity, DAO, and Database classes
> - Use LiveData with Room for reactive UI updates
> - Store files in internal and external storage
> - Understand Content Providers and ContentResolver

---

## Topics at a Glance

```mermaid
mindmap
  root((Unit 3))
    SharedPreferences
      getSharedPreferences
      edit/commit/apply
      Reading values
    SQLite
      SQLiteOpenHelper
      onCreate/onUpgrade
      ContentValues
      Cursor
      CRUD
    Room Database
      Entity annotations
      DAO
      Database class
      LiveData
      Repository pattern
    File Storage
      Internal storage
      External storage
      FileOutputStream
    Content Providers
      ContentResolver
      URI-based access
      Query/Insert
```

---

## 3.1 SharedPreferences

### What is SharedPreferences?

==SharedPreferences== is an Android API for storing **small amounts of primitive data** as key-value pairs. Data persists across app sessions.

**Use cases:** User settings, login status, theme preference, last viewed item, small flags.

**Not suitable for:** Large datasets, complex objects, relational data.

---

### Writing to SharedPreferences

```kotlin
// Get SharedPreferences instance
val prefs = getSharedPreferences("MyAppPrefs", Context.MODE_PRIVATE)
// or: getPreferences(Context.MODE_PRIVATE) - activity-level prefs

val editor = prefs.edit()

// Write values
editor.putString("username", "Alice")
editor.putInt("user_id", 42)
editor.putBoolean("is_logged_in", true)
editor.putFloat("volume_level", 0.75f)
editor.putLong("last_login", System.currentTimeMillis())

// Commit changes
editor.apply()   // Asynchronous - preferred
// or: editor.commit()  // Synchronous - returns true/false

// Chaining (Kotlin)
prefs.edit()
    .putString("theme", "dark")
    .putBoolean("notifications_enabled", true)
    .apply()
```

### Reading from SharedPreferences

```kotlin
val prefs = getSharedPreferences("MyAppPrefs", Context.MODE_PRIVATE)

// Read values (with defaults)
val username = prefs.getString("username", "Guest")          // default: "Guest"
val userId = prefs.getInt("user_id", -1)                     // default: -1
val isLoggedIn = prefs.getBoolean("is_logged_in", false)     // default: false
val volume = prefs.getFloat("volume_level", 1.0f)
val lastLogin = prefs.getLong("last_login", 0L)

// Check if key exists
if (prefs.contains("username")) {
    val name = prefs.getString("username", "")
}

// Read all values
val allPrefs: Map<String, *> = prefs.all
```

### Deleting from SharedPreferences

```kotlin
val editor = prefs.edit()
editor.remove("username")  // Remove specific key
editor.clear()             // Remove ALL keys
editor.apply()
```

### Practical: Login State Management

```kotlin
// Save login state
fun saveLoginState(userId: Int, token: String) {
    getSharedPreferences("AuthPrefs", Context.MODE_PRIVATE).edit()
        .putBoolean("is_logged_in", true)
        .putInt("user_id", userId)
        .putString("auth_token", token)
        .apply()
}

// Check login state
fun isLoggedIn(): Boolean {
    return getSharedPreferences("AuthPrefs", Context.MODE_PRIVATE)
        .getBoolean("is_logged_in", false)
}

// Logout
fun logout() {
    getSharedPreferences("AuthPrefs", Context.MODE_PRIVATE).edit()
        .clear()
        .apply()
}
```

---

## 3.2 SQLite Database

### What is SQLite?

==SQLite== is a **lightweight, serverless relational database** built into Android. Every Android device has SQLite available.

**Database file location:** `/data/data/com.your.package/databases/your_db.db`

---

### SQLiteOpenHelper

```kotlin
// DatabaseHelper.kt
class DatabaseHelper(context: Context) :
    SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {

    companion object {
        const val DATABASE_NAME = "students.db"
        const val DATABASE_VERSION = 1
        const val TABLE_STUDENTS = "students"
        const val COL_ID = "id"
        const val COL_NAME = "name"
        const val COL_MARKS = "marks"
        const val COL_EMAIL = "email"
    }

    // Called when database is created for the FIRST time
    override fun onCreate(db: SQLiteDatabase) {
        val createTable = """
            CREATE TABLE $TABLE_STUDENTS (
                $COL_ID INTEGER PRIMARY KEY AUTOINCREMENT,
                $COL_NAME TEXT NOT NULL,
                $COL_MARKS REAL,
                $COL_EMAIL TEXT UNIQUE
            )
        """.trimIndent()
        db.execSQL(createTable)
    }

    // Called when DATABASE_VERSION increases (schema migration)
    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS $TABLE_STUDENTS")
        onCreate(db)
        // Production: use ALTER TABLE instead of dropping!
    }

    // ======================== CRUD OPERATIONS ========================

    // CREATE - Insert a student
    fun insertStudent(name: String, marks: Float, email: String): Long {
        val db = writableDatabase
        val values = ContentValues().apply {
            put(COL_NAME, name)
            put(COL_MARKS, marks)
            put(COL_EMAIL, email)
        }
        return db.insert(TABLE_STUDENTS, null, values)
        // Returns: row ID (-1 if failed)
    }

    // READ - Get all students
    fun getAllStudents(): List<Student> {
        val students = mutableListOf<Student>()
        val db = readableDatabase
        val cursor = db.query(
            TABLE_STUDENTS,  // table
            null,            // columns (null = all)
            null,            // WHERE clause
            null,            // WHERE args
            null,            // GROUP BY
            null,            // HAVING
            "$COL_NAME ASC"  // ORDER BY
        )

        cursor.use {  // Auto-closes cursor
            while (it.moveToNext()) {
                val student = Student(
                    id = it.getInt(it.getColumnIndexOrThrow(COL_ID)),
                    name = it.getString(it.getColumnIndexOrThrow(COL_NAME)),
                    marks = it.getFloat(it.getColumnIndexOrThrow(COL_MARKS)),
                    email = it.getString(it.getColumnIndexOrThrow(COL_EMAIL))
                )
                students.add(student)
            }
        }
        return students
    }

    // READ ONE - Get student by ID
    fun getStudentById(id: Int): Student? {
        val db = readableDatabase
        val cursor = db.rawQuery(
            "SELECT * FROM $TABLE_STUDENTS WHERE $COL_ID = ?",
            arrayOf(id.toString())
        )
        return cursor.use {
            if (it.moveToFirst()) {
                Student(
                    id = it.getInt(it.getColumnIndexOrThrow(COL_ID)),
                    name = it.getString(it.getColumnIndexOrThrow(COL_NAME)),
                    marks = it.getFloat(it.getColumnIndexOrThrow(COL_MARKS)),
                    email = it.getString(it.getColumnIndexOrThrow(COL_EMAIL))
                )
            } else null
        }
    }

    // UPDATE - Update a student
    fun updateStudent(id: Int, name: String, marks: Float): Int {
        val db = writableDatabase
        val values = ContentValues().apply {
            put(COL_NAME, name)
            put(COL_MARKS, marks)
        }
        return db.update(
            TABLE_STUDENTS,
            values,
            "$COL_ID = ?",
            arrayOf(id.toString())
        )
        // Returns: number of rows affected
    }

    // DELETE - Delete a student
    fun deleteStudent(id: Int): Int {
        val db = writableDatabase
        return db.delete(
            TABLE_STUDENTS,
            "$COL_ID = ?",
            arrayOf(id.toString())
        )
    }

    // Search students by name
    fun searchStudents(nameQuery: String): List<Student> {
        val db = readableDatabase
        val cursor = db.rawQuery(
            "SELECT * FROM $TABLE_STUDENTS WHERE $COL_NAME LIKE ?",
            arrayOf("%$nameQuery%")
        )
        val results = mutableListOf<Student>()
        cursor.use {
            while (it.moveToNext()) {
                results.add(/* ... parse cursor ... */ )
            }
        }
        return results
    }
}

// Data class
data class Student(val id: Int, val name: String, val marks: Float, val email: String)
```

---

## 3.3 Room Database

==Room== is Android's **recommended database solution** - an abstraction layer over SQLite that generates boilerplate code at compile time and validates SQL queries.

**Room components:**
```mermaid
graph TD
    UI[UI / Activity /<br/>Fragment] --> DAO
    DAO[DAO Interface] --> DB[(Room Database)]
    DB --> SQLite[(SQLite)]
    E[Entity / Data<br/>class] --> DB
    LD[LiveData / Flow] --> UI
    DAO --> LD
```

### Setup

```groovy
// build.gradle (Module)
plugins {
    id 'kotlin-kapt'  // For annotation processing
}

dependencies {
    def room_version = "2.6.1"
    implementation "androidx.room:room-runtime:$room_version"
    kapt "androidx.room:room-compiler:$room_version"
    implementation "androidx.room:room-ktx:$room_version"   // Coroutines support
}
```

### Step 1: Entity

```kotlin
// User.kt - Entity (maps to a table)
@Entity(tableName = "users")
data class User(
    @PrimaryKey(autoGenerate = true)
    val id: Int = 0,

    @ColumnInfo(name = "full_name")
    val name: String,

    @ColumnInfo(name = "email")
    val email: String,

    @ColumnInfo(name = "created_at")
    val createdAt: Long = System.currentTimeMillis()
)
```

### Step 2: DAO (Data Access Object)

```kotlin
// UserDao.kt - Database operations as interface
@Dao
interface UserDao {

    // Queries returning LiveData auto-update UI when data changes
    @Query("SELECT * FROM users ORDER BY full_name ASC")
    fun getAllUsers(): LiveData<List<User>>

    @Query("SELECT * FROM users WHERE id = :userId")
    suspend fun getUserById(userId: Int): User?

    @Query("SELECT * FROM users WHERE email = :email LIMIT 1")
    suspend fun getUserByEmail(email: String): User?

    @Query("SELECT * FROM users WHERE full_name LIKE :searchQuery")
    fun searchUsers(searchQuery: String): LiveData<List<User>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertUser(user: User): Long

    @Insert
    suspend fun insertAll(users: List<User>)

    @Update
    suspend fun updateUser(user: User)

    @Delete
    suspend fun deleteUser(user: User)

    @Query("DELETE FROM users WHERE id = :userId")
    suspend fun deleteUserById(userId: Int)

    @Query("SELECT COUNT(*) FROM users")
    suspend fun getUserCount(): Int
}
```

### Step 3: Database

```kotlin
// AppDatabase.kt - Singleton Room database
@Database(
    entities = [User::class, Product::class],  // All entities
    version = 1,
    exportSchema = false
)
abstract class AppDatabase : RoomDatabase() {

    abstract fun userDao(): UserDao
    abstract fun productDao(): ProductDao

    companion object {
        @Volatile
        private var INSTANCE: AppDatabase? = null

        fun getDatabase(context: Context): AppDatabase {
            return INSTANCE ?: synchronized(this) {
                val instance = Room.databaseBuilder(
                    context.applicationContext,
                    AppDatabase::class.java,
                    "app_database"
                )
                .fallbackToDestructiveMigration()  // Dev only!
                .build()
                INSTANCE = instance
                instance
            }
        }
    }
}
```

### Step 4: Using Room with LiveData

```kotlin
// ViewModel
class UserViewModel(application: Application) : AndroidViewModel(application) {

    private val db = AppDatabase.getDatabase(application)
    private val userDao = db.userDao()

    val allUsers: LiveData<List<User>> = userDao.getAllUsers()

    fun insertUser(name: String, email: String) {
        viewModelScope.launch {
            userDao.insertUser(User(name = name, email = email))
        }
    }

    fun deleteUser(user: User) {
        viewModelScope.launch {
            userDao.deleteUser(user)
        }
    }
}

// Activity
class MainActivity : AppCompatActivity() {
    private val viewModel: UserViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Observe LiveData - auto-updates when data changes
        viewModel.allUsers.observe(this) { users ->
            // Update RecyclerView adapter
            adapter.submitList(users)
        }

        binding.addButton.setOnClickListener {
            viewModel.insertUser("Alice", "alice@example.com")
        }
    }
}
```

---

## 3.4 File Storage

### Internal Storage

Internal files are **private** to the app - deleted when app is uninstalled.

```kotlin
// Write to internal storage
fun writeToInternalFile(filename: String, content: String) {
    openFileOutput(filename, Context.MODE_PRIVATE).use { fos ->
        fos.write(content.toByteArray())
    }
}

// Read from internal storage
fun readFromInternalFile(filename: String): String {
    return openFileInput(filename).bufferedReader().use { it.readText() }
}

// Check if file exists
val file = File(filesDir, "my_file.txt")
if (file.exists()) { /* ... */ }

// Get internal files directory path
val internalDir = filesDir  // /data/data/com.package/files/
val cacheDir = cacheDir     // /data/data/com.package/cache/
```

### External Storage

```kotlin
// Check permission and availability first
fun isExternalStorageWritable(): Boolean {
    return Environment.getExternalStorageState() == Environment.MEDIA_MOUNTED
}

// Write to external storage (requires WRITE_EXTERNAL_STORAGE permission for API < 29)
fun writeToExternalFile(filename: String, content: String) {
    val file = File(getExternalFilesDir(Environment.DIRECTORY_DOCUMENTS), filename)
    file.writeText(content)
}

// Read from external storage
fun readFromExternalFile(filename: String): String {
    val file = File(getExternalFilesDir(Environment.DIRECTORY_DOCUMENTS), filename)
    return file.readText()
}
```

---

## 3.5 Content Providers (Basics)

==Content Providers== manage access to a central repository of data, sharing it across applications.

```kotlin
// ContentResolver - access other apps' data
val contentResolver = contentResolver

// Query contacts
val cursor = contentResolver.query(
    ContactsContract.Contacts.CONTENT_URI,  // URI
    null,     // Projection (columns)
    null,     // Selection (WHERE)
    null,     // Selection args
    ContactsContract.Contacts.DISPLAY_NAME + " ASC"  // Sort order
)

cursor?.use {
    while (it.moveToNext()) {
        val name = it.getString(
            it.getColumnIndexOrThrow(ContactsContract.Contacts.DISPLAY_NAME)
        )
        Log.d("Contacts", "Contact: $name")
    }
}
```

**Requires permission in Manifest:**
```xml
<uses-permission android:name="android.permission.READ_CONTACTS"/>
```

---

## Key Definitions

| Term | Definition |
|------|-----------|
| ==SharedPreferences== | Key-value storage for small primitive data |
| ==SQLiteOpenHelper== | Helper class for creating and managing SQLite databases |
| ==ContentValues== | Container for storing a set of values that ContentResolver can process |
| ==Cursor== | Result set interface for database queries |
| ==Room== | Abstraction layer over SQLite with compile-time SQL validation |
| ==Entity== | Data class annotated with `@Entity` that maps to a DB table |
| ==DAO== | Data Access Object - interface with database query methods |
| ==LiveData== | Observable, lifecycle-aware data holder |
| ==ContentProvider== | Component sharing data between applications via URIs |
| ==Internal Storage== | Private, app-specific storage deleted with app |
| ==External Storage== | Shared storage (SD card or emulated external) |

---

## Practice Questions

> [!question] Short Answer Questions
> 1. What is SharedPreferences? What types of data can it store?
> 2. Explain the `apply()` vs `commit()` difference in SharedPreferences.
> 3. What is `SQLiteOpenHelper`? Explain `onCreate()` and `onUpgrade()`.
> 4. How do you perform a SELECT query with SQLite using Cursor?
> 5. What are the three main components of Room database?
> 6. Explain `@Entity`, `@Dao`, `@Database` annotations with examples.
> 7. Why should Room database operations be run on a background thread?
> 8. How does LiveData with Room automatically update the UI?
> 9. Differentiate between internal and external storage.
> 10. Write a complete Room Entity, DAO, and Database class for a "Notes" app.

---

## Navigation

- [[Unit-2|← Unit 2: Activities and Intents]]
- [[Syllabus| Syllabus]]
- [[Unit-4|Unit 4: Networking & Web Services →]]
- [[Important-Questions| Important Questions]]
- [[Revision| Revision]]


## Previous Unit 4


[[00-Dashboard/Home|Home]] | [[02-Semester-VI/Semester-VI-Dashboard|Semester VI]] | [[Overview]] | [[Syllabus]] | [[Unit-1]] | [[Unit-2]] | [[Unit-3]] | [[Unit-4]] | [[Unit-5]] | [[Important-Questions|Imp. Qs]] | [[Revision]] | [[Interview-Prep]]


# Unit 4: Networking and Web Services

> [!important] Learning Objectives
> After this unit, you should be able to:
> - Understand HTTP fundamentals and REST API consumption on Android
> - Implement API calls using the Retrofit library
> - Parse JSON responses using Gson
> - Use Kotlin Coroutines for background networking
> - Load images efficiently using Glide
> - Declare and handle runtime permissions

---

## Topics at a Glance

```mermaid
mindmap
  root((Unit 4))
    HTTP Basics
      Request/Response
      REST Principles
      Status Codes
    Retrofit
      Setup/Dependencies
      Service Interface
      GET POST PUT DELETE
      Call and Callback
      Enqueue
    Gson
      fromJson toJson
      Data classes/POJOs
      GsonConverterFactory
    AsyncTask vs Coroutines
      deprecated AsyncTask
      viewModelScope.launch
      suspend functions
      Dispatchers
    Image Loading
      Glide
      Picasso
    Permissions
      Internet permission
      Runtime permissions
```

---

## 4.1 HTTP Basics

### HTTP Request/Response

```mermaid
sequenceDiagram
    participant App
    participant Server

    App->>Server: GET /api/products<br/>Headers: Authorization: Bearer <token>
    Server-->>App: HTTP 200 OK<br/>Content-Type: application/json<br/>[{"id":1,"name":"Laptop",...}]

    App->>Server: POST /api/products<br/>Body: {"name":"Phone","price":15000}
    Server-->>App: HTTP 201 Created<br/>{"id":5,"name":"Phone","price":15000}
```

**HTTP Request Components:**
- **Method**: GET, POST, PUT, PATCH, DELETE
- **URL**: `https://api.example.com/products`
- **Headers**: `Authorization`, `Content-Type`, `Accept`
- **Body**: JSON payload (for POST/PUT/PATCH)

---

## 4.2 Retrofit Library

==Retrofit== is a **type-safe HTTP client** for Android/Java by Square. It turns HTTP API calls into Java/Kotlin interface methods.

### Setup

```groovy
// build.gradle (Module)
dependencies {
    implementation 'com.squareup.retrofit2:retrofit:2.9.0'
    implementation 'com.squareup.retrofit2:converter-gson:2.9.0'
    implementation 'com.squareup.okhttp3:logging-interceptor:4.11.0'
    // Coroutines support
    implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.1'
}
```

**Permission in Manifest:**
```xml
<uses-permission android:name="android.permission.INTERNET"/>
```

### Step 1: Data Classes (Models)

```kotlin
// Product.kt
data class Product(
    val id: Int,
    val name: String,
    val price: Double,
    val category: String,
    val description: String?
)

data class ApiResponse<T>(
    val success: Boolean,
    val data: T,
    val message: String?
)

data class CreateProductRequest(
    val name: String,
    val price: Double,
    val category: String
)
```

### Step 2: API Interface

```kotlin
// ApiService.kt
interface ApiService {

    // GET all products
    @GET("api/products")
    suspend fun getProducts(
        @Query("page") page: Int = 1,
        @Query("limit") limit: Int = 10,
        @Query("category") category: String? = null,
        @Query("search") search: String? = null
    ): Response<ApiResponse<List<Product>>>

    // GET single product
    @GET("api/products/{id}")
    suspend fun getProductById(@Path("id") id: Int): Response<ApiResponse<Product>>

    // POST create product
    @POST("api/products")
    suspend fun createProduct(@Body request: CreateProductRequest): Response<ApiResponse<Product>>

    // PUT update product
    @PUT("api/products/{id}")
    suspend fun updateProduct(
        @Path("id") id: Int,
        @Body request: CreateProductRequest
    ): Response<ApiResponse<Product>>

    // DELETE product
    @DELETE("api/products/{id}")
    suspend fun deleteProduct(@Path("id") id: Int): Response<Unit>

    // Login with headers
    @POST("auth/login")
    suspend fun login(@Body credentials: Map<String, String>): Response<Map<String, String>>

    // Authenticated request with dynamic header
    @GET("api/profile")
    suspend fun getProfile(@Header("Authorization") token: String): Response<ApiResponse<User>>
}
```

**Retrofit Annotations:**

| Annotation | Usage |
|-----------|-------|
| `@GET("path")` | HTTP GET request |
| `@POST("path")` | HTTP POST request |
| `@PUT("path")` | HTTP PUT request |
| `@DELETE("path")` | HTTP DELETE request |
| `@Path("name")` | URL path variable `/users/{id}` |
| `@Query("key")` | URL query parameter `?page=2` |
| `@Body` | Request body (JSON object) |
| `@Header("Name")` | Single request header |
| `@Headers(...)` | Multiple headers |

### Step 3: Retrofit Instance (Singleton)

```kotlin
// RetrofitClient.kt
object RetrofitClient {
    private const val BASE_URL = "https://api.example.com/"

    private val loggingInterceptor = HttpLoggingInterceptor().apply {
        level = if (BuildConfig.DEBUG) HttpLoggingInterceptor.Level.BODY
                else HttpLoggingInterceptor.Level.NONE
    }

    private val okHttpClient = OkHttpClient.Builder()
        .addInterceptor(loggingInterceptor)
        .connectTimeout(30, TimeUnit.SECONDS)
        .readTimeout(30, TimeUnit.SECONDS)
        .build()

    val instance: ApiService by lazy {
        Retrofit.Builder()
            .baseUrl(BASE_URL)
            .client(okHttpClient)
            .addConverterFactory(GsonConverterFactory.create())
            .build()
            .create(ApiService::class.java)
    }
}
```

### Step 4: Making API Calls with Coroutines

```kotlin
// ProductViewModel.kt
class ProductViewModel : ViewModel() {
    private val api = RetrofitClient.instance

    private val _products = MutableLiveData<List<Product>>()
    val products: LiveData<List<Product>> = _products

    private val _loading = MutableLiveData<Boolean>()
    val loading: LiveData<Boolean> = _loading

    private val _error = MutableLiveData<String?>()
    val error: LiveData<String?> = _error

    fun fetchProducts(page: Int = 1) {
        viewModelScope.launch {  // Coroutine on main thread
            _loading.value = true
            _error.value = null

            try {
                val response = withContext(Dispatchers.IO) {  // Network on IO thread
                    api.getProducts(page = page)
                }

                if (response.isSuccessful) {
                    _products.value = response.body()?.data ?: emptyList()
                } else {
                    _error.value = "Error ${response.code()}: ${response.message()}"
                }
            } catch (e: Exception) {
                _error.value = "Network error: ${e.message}"
            } finally {
                _loading.value = false
            }
        }
    }

    fun createProduct(name: String, price: Double, category: String) {
        viewModelScope.launch {
            try {
                val request = CreateProductRequest(name, price, category)
                val response = withContext(Dispatchers.IO) { api.createProduct(request) }

                if (response.isSuccessful) {
                    fetchProducts()  // Refresh list
                } else {
                    _error.value = "Failed to create product"
                }
            } catch (e: Exception) {
                _error.value = e.message
            }
        }
    }
}

// Activity/Fragment
class ProductsActivity : AppCompatActivity() {
    private val viewModel: ProductViewModel by viewModels()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        viewModel.products.observe(this) { products ->
            adapter.submitList(products)
        }

        viewModel.loading.observe(this) { isLoading ->
            binding.progressBar.visibility = if (isLoading) View.VISIBLE else View.GONE
        }

        viewModel.error.observe(this) { errorMsg ->
            errorMsg?.let { Toast.makeText(this, it, Toast.LENGTH_LONG).show() }
        }

        viewModel.fetchProducts()
    }
}
```

---

## 4.3 AsyncTask vs Coroutines

### AsyncTask (Deprecated - API 30)

```kotlin
// OLD way - AsyncTask (DEPRECATED, don't use in new code!)
class FetchDataTask : AsyncTask<Void, Void, String>() {

    override fun doInBackground(vararg params: Void?): String {
        // Runs on background thread
        return URL("https://api.example.com/data").readText()
    }

    override fun onPostExecute(result: String) {
        // Runs on main thread
        Log.d("Data", result)
    }
}

// Usage: FetchDataTask().execute()
```

**Problems with AsyncTask:**
- Memory leaks (holds reference to Activity)
- Can't easily cancel
- Deprecated in API 30 (Android 11)
- Callback hell for complex operations

### Kotlin Coroutines (Modern)

```kotlin
// MODERN way - Kotlin Coroutines
viewModelScope.launch {
    // Runs on main thread by default
    binding.progressBar.visibility = View.VISIBLE

    val result = withContext(Dispatchers.IO) {
        // Moves to IO thread for network/DB operation
        apiService.getProducts()
    }

    // Back on main thread automatically
    binding.progressBar.visibility = View.GONE
    adapter.submitList(result.body()?.data)
}
```

**Coroutine Dispatchers:**

| Dispatcher | Use For |
|-----------|---------|
| `Dispatchers.Main` | UI updates, LiveData updates |
| `Dispatchers.IO` | Network calls, file I/O, database |
| `Dispatchers.Default` | CPU-intensive work (parsing, sorting) |

---

## 4.4 JSON Parsing with Gson

==Gson== is Google's library for converting Java/Kotlin objects to JSON and back.

```kotlin
val gson = Gson()

// Object to JSON string
val product = Product(1, "Laptop", 50000.0, "Electronics", null)
val json = gson.toJson(product)
// → {"id":1,"name":"Laptop","price":50000.0,"category":"Electronics"}

// JSON string to object
val jsonStr = """{"id":1,"name":"Laptop","price":50000.0}"""
val parsedProduct = gson.fromJson(jsonStr, Product::class.java)

// JSON to List
val jsonArray = """[{"id":1,"name":"Laptop"},{"id":2,"name":"Phone"}]"""
val type = object : TypeToken<List<Product>>() {}.type
val products: List<Product> = gson.fromJson(jsonArray, type)
```

**Custom field naming:**
```kotlin
data class Product(
    @SerializedName("product_id") val id: Int,      // Maps "product_id" JSON → "id" Kotlin
    @SerializedName("product_name") val name: String,
    val price: Double  // Same name - no annotation needed
)
```

---

## 4.5 Image Loading (Glide / Picasso)

### Glide

==Glide== is the recommended image loading library for Android by Google.

```groovy
implementation 'com.github.bumptech.glide:glide:4.16.0'
```

```kotlin
// Basic image loading
Glide.with(context)
    .load("https://example.com/product-image.jpg")
    .into(imageView)

// With options
Glide.with(context)
    .load(imageUrl)
    .placeholder(R.drawable.ic_placeholder)    // While loading
    .error(R.drawable.ic_broken_image)         // On error
    .centerCrop()                              // Scale type
    .diskCacheStrategy(DiskCacheStrategy.ALL)  // Cache strategy
    .transition(DrawableTransitionOptions.withCrossFade())
    .into(binding.productImage)

// Circular image
Glide.with(context)
    .load(avatarUrl)
    .circleCrop()
    .into(binding.userAvatar)

// Load from drawable/resource
Glide.with(context)
    .load(R.drawable.my_image)
    .into(imageView)

// Clear/cancel loading
Glide.with(context).clear(imageView)
```

### Picasso (Alternative)

```kotlin
Picasso.get()
    .load("https://example.com/image.jpg")
    .placeholder(R.drawable.placeholder)
    .error(R.drawable.error)
    .into(imageView)
```

| Feature | Glide | Picasso |
|---------|-------|---------|
| Maintainer | Google | Square |
| GIF support |  Yes |  No |
| Memory usage | Lower | Slightly higher |
| Bitmap format | RGB_565 (default) | ARGB_8888 |
| Preferred for | Most Android apps | Simple image loading |

---

## 4.6 Permissions

### Types of Permissions

| Type | Declared in | Grant method | Examples |
|------|-------------|-------------|---------|
| Normal | Manifest only | Auto-granted at install | INTERNET, VIBRATE |
| Dangerous | Manifest + Runtime | User must approve | CAMERA, READ_CONTACTS, LOCATION |

### INTERNET Permission (Normal)

```xml
<!-- AndroidManifest.xml - required for all network calls -->
<uses-permission android:name="android.permission.INTERNET"/>
<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
```

### Runtime Permissions (API 23+)

```kotlin
// Check and request permission
private val requestPermission = registerForActivityResult(
    ActivityResultContracts.RequestPermission()
) { isGranted ->
    if (isGranted) {
        // Permission granted - proceed with action
        openCamera()
    } else {
        Toast.makeText(this, "Camera permission denied", Toast.LENGTH_SHORT).show()
    }
}

// Check before using
fun checkCameraPermission() {
    when {
        ContextCompat.checkSelfPermission(this, Manifest.permission.CAMERA)
            == PackageManager.PERMISSION_GRANTED -> {
            // Already granted
            openCamera()
        }
        shouldShowRequestPermissionRationale(Manifest.permission.CAMERA) -> {
            // Show rationale dialog, then request
            showPermissionRationaleDialog()
        }
        else -> {
            // Request permission
            requestPermission.launch(Manifest.permission.CAMERA)
        }
    }
}

// Request multiple permissions
private val requestMultiplePermissions = registerForActivityResult(
    ActivityResultContracts.RequestMultiplePermissions()
) { permissions ->
    permissions.forEach { (permission, granted) ->
        if (!granted) {
            Log.d("Permission", "$permission denied")
        }
    }
}

requestMultiplePermissions.launch(arrayOf(
    Manifest.permission.READ_EXTERNAL_STORAGE,
    Manifest.permission.CAMERA
))
```

---

## Key Definitions

| Term | Definition |
|------|-----------|
| ==Retrofit== | Type-safe HTTP client library for Android by Square |
| ==Gson== | Library for converting Java/Kotlin objects to/from JSON |
| ==GsonConverterFactory== | Retrofit converter that uses Gson for (de)serialization |
| ==Coroutine== | Kotlin's lightweight thread-like concurrency mechanism |
| ==suspend function== | Function that can be paused/resumed by coroutines |
| ==viewModelScope== | Coroutine scope tied to ViewModel lifecycle |
| ==Dispatchers.IO== | Coroutine dispatcher optimized for I/O operations |
| ==Glide== | Google's image loading and caching library for Android |
| ==@SerializedName== | Gson annotation mapping JSON field name to Kotlin property |
| ==Runtime Permission== | Permission requiring explicit user approval at runtime (API 23+) |

---

## Practice Questions

> [!question] Short Answer Questions
> 1. What is Retrofit? What are its advantages over `HttpURLConnection`?
> 2. Write a Retrofit interface with GET, POST, and DELETE endpoints.
> 3. What is the purpose of `GsonConverterFactory` in Retrofit?
> 4. Why is `AsyncTask` deprecated? What replaces it?
> 5. Explain `viewModelScope.launch` and `Dispatchers.IO` in coroutines.
> 6. Write code to load an image from a URL using Glide with placeholder.
> 7. What is the difference between normal and dangerous permissions?
> 8. How do you check and request runtime permissions using the modern API?
> 9. What is `@Path`, `@Query`, `@Body` in Retrofit? Give examples.
> 10. Write a complete ViewModel that fetches a list from an API using Retrofit + Coroutines.

---

## Navigation

- [[Unit-3|← Unit 3: Data Storage]]
- [[Syllabus| Syllabus]]
- [[Unit-5|Unit 5: Advanced Android →]]
- [[Important-Questions| Important Questions]]
- [[Revision| Revision]]


## Previous Unit 5


[[Overview]] | [[Syllabus]] | [[Unit-1]] | [[Unit-2]] | [[Unit-3]] | [[Unit-4]] | [[Unit-5]]

---

# Unit 5: Data Storage in Android

> [!important]
> This unit carries 8 hours of lecture content and is high-weightage for SPPU exams. Focus on SQLite CRUD with complete Java code and SharedPreferences usage patterns.

## Learning Objectives

By the end of this unit, you will be able to:

1. Store and retrieve primitive data using SharedPreferences.
2. Design and implement a SQLite database using `SQLiteOpenHelper`.
3. Perform all four CRUD operations on a SQLite database in Java.
4. Understand the role of ContentProviders and when to use them.
5. Select the appropriate storage mechanism for a given use case.

---

## 5.1 Overview of Android Storage Options

Android offers several mechanisms for data persistence. The choice depends on the data type, its size, and whether other apps need to access it.

| Storage Mechanism | Best For | Scope |
|---|---|---|
| SharedPreferences | Small key-value pairs (settings, flags) | App-private |
| Internal Storage | Private files (text, binary) | App-private |
| External Storage | Large files, media | Public or private |
| SQLite Database | Structured relational data | App-private |
| ContentProvider | Sharing data between applications | Cross-app |

> [!note]
> From API level 29 (Android 10) onwards, scoped storage restrictions apply to external storage. Apps should use `MediaStore` or `Storage Access Framework` for accessing shared media.

---

## 5.2 SharedPreferences

==SharedPreferences== is an Android API that allows an application to store and retrieve small amounts of primitive data as key-value pairs. The data is persisted in an XML file in the app's private directory (`/data/data/<package_name>/shared_prefs/`).

### 5.2.1 Data Types Supported

SharedPreferences supports the following data types:
- `String`
- `int`
- `float`
- `boolean`
- `long`
- `Set<String>`

### 5.2.2 Obtaining a SharedPreferences Instance

There are two ways to get a SharedPreferences object:

**Method 1: `getSharedPreferences()`** - Use when you need multiple named preference files.

```java
SharedPreferences prefs = getSharedPreferences("MyPrefs", Context.MODE_PRIVATE);
```

**Method 2: `getPreferences()`** - Use within an Activity for a single preference file (automatically named after the Activity).

```java
SharedPreferences prefs = getPreferences(Context.MODE_PRIVATE);
```

> [!warning]
> Never use `MODE_WORLD_READABLE` or `MODE_WORLD_WRITEABLE`. These modes are deprecated and present a security risk. Always use `Context.MODE_PRIVATE`.

### 5.2.3 Writing Data with SharedPreferences.Editor

To write data, you must obtain an `Editor` object, apply your changes, and then call `apply()` or `commit()`.

```java
SharedPreferences prefs = getSharedPreferences("UserSettings", Context.MODE_PRIVATE);
SharedPreferences.Editor editor = prefs.edit();

editor.putString("username", "amitdevx");
editor.putInt("age", 21);
editor.putBoolean("isLoggedIn", true);
editor.putFloat("score", 98.5f);

editor.apply(); // Asynchronous - preferred
// editor.commit(); // Synchronous - use only when return value is needed
```

> [!tip]
> Always prefer `apply()` over `commit()`. The `apply()` method writes to the in-memory cache immediately and schedules the disk write asynchronously, whereas `commit()` writes synchronously and blocks the calling thread, which can cause UI lag on the main thread.

### 5.2.4 Reading Data from SharedPreferences

```java
SharedPreferences prefs = getSharedPreferences("UserSettings", Context.MODE_PRIVATE);

String username  = prefs.getString("username", "Guest");      // default = "Guest"
int age          = prefs.getInt("age", 0);                    // default = 0
boolean loggedIn = prefs.getBoolean("isLoggedIn", false);     // default = false
float score      = prefs.getFloat("score", 0.0f);             // default = 0.0f

Log.d("Prefs", "Username: " + username + ", Age: " + age);
```

The second argument to each `get` method is the ==default value==, returned when the key does not exist.

### 5.2.5 Removing and Clearing Data

```java
SharedPreferences.Editor editor = prefs.edit();

editor.remove("username");  // Remove a specific key
editor.clear();             // Remove all keys
editor.apply();
```

### 5.2.6 Practical Example: Login State Persistence

```java
public class LoginActivity extends AppCompatActivity {

    private static final String PREF_FILE    = "LoginPrefs";
    private static final String KEY_LOGGED   = "isLoggedIn";
    private static final String KEY_USERNAME = "username";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_login);

        SharedPreferences prefs = getSharedPreferences(PREF_FILE, Context.MODE_PRIVATE);
        boolean isLoggedIn = prefs.getBoolean(KEY_LOGGED, false);

        if (isLoggedIn) {
            String username = prefs.getString(KEY_USERNAME, "");
            Toast.makeText(this, "Welcome back, " + username, Toast.LENGTH_SHORT).show();
            startActivity(new Intent(this, HomeActivity.class));
            finish();
        }
    }

    private void saveLoginState(String username) {
        SharedPreferences.Editor editor =
            getSharedPreferences(PREF_FILE, Context.MODE_PRIVATE).edit();
        editor.putBoolean(KEY_LOGGED, true);
        editor.putString(KEY_USERNAME, username);
        editor.apply();
    }
}
```

---

## 5.3 SQLite Database

==SQLite== is a lightweight, serverless, self-contained relational database engine that is embedded in every Android device. Android provides a rich API through the `android.database.sqlite` package to interact with SQLite databases.

### 5.3.1 Key Classes in the SQLite API

| Class / Interface | Role |
|---|---|
| `SQLiteOpenHelper` | Abstract class for managing database creation and version management |
| `SQLiteDatabase` | Provides methods for SQLite operations (`insert`, `query`, `update`, `delete`, `execSQL`) |
| `ContentValues` | Key-value pairs used for `insert` and `update` operations |
| `Cursor` | Result set from a `query` operation; provides row-by-row access |

### 5.3.2 SQLiteOpenHelper

`SQLiteOpenHelper` is the standard way to manage a SQLite database in Android. You subclass it and override `onCreate()` and `onUpgrade()`.

```java
public class DatabaseHelper extends SQLiteOpenHelper {

    // Database metadata
    private static final String DATABASE_NAME    = "students.db";
    private static final int    DATABASE_VERSION = 1;

    // Table and column constants
    public static final String TABLE_STUDENTS  = "students";
    public static final String COL_ID          = "_id";
    public static final String COL_NAME        = "name";
    public static final String COL_MARKS       = "marks";
    public static final String COL_DEPARTMENT  = "department";

    // CREATE TABLE SQL statement
    private static final String SQL_CREATE_TABLE =
        "CREATE TABLE " + TABLE_STUDENTS + " (" +
        COL_ID         + " INTEGER PRIMARY KEY AUTOINCREMENT, " +
        COL_NAME       + " TEXT NOT NULL, " +
        COL_MARKS      + " REAL, " +
        COL_DEPARTMENT + " TEXT" +
        ");";

    public DatabaseHelper(Context context) {
        super(context, DATABASE_NAME, null, DATABASE_VERSION);
    }

    @Override
    public void onCreate(SQLiteDatabase db) {
        // Called when the database is created for the first time
        db.execSQL(SQL_CREATE_TABLE);
    }

    @Override
    public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
        // Called when the database version is incremented
        db.execSQL("DROP TABLE IF EXISTS " + TABLE_STUDENTS);
        onCreate(db);
    }
}
```

> [!important]
> `onCreate()` is called only once - when the database file does not exist. `onUpgrade()` is called whenever `DATABASE_VERSION` is incremented. Incrementing the version number is the only way to trigger schema migrations.

### 5.3.3 CRUD Operations

==CRUD== stands for Create, Read, Update, and Delete. These are the four fundamental operations on any persistent data store.

#### C - Create (INSERT)

Use `SQLiteDatabase.insert()` with a `ContentValues` object.

```java
public long insertStudent(String name, float marks, String department) {
    SQLiteDatabase db = this.getWritableDatabase();
    ContentValues values = new ContentValues();
    values.put(COL_NAME,       name);
    values.put(COL_MARKS,      marks);
    values.put(COL_DEPARTMENT, department);

    // insert() returns the row ID of the newly inserted row, or -1 on error
    long rowId = db.insert(TABLE_STUDENTS, null, values);
    db.close();
    return rowId;
}
```

#### R - Read (SELECT)

Use `SQLiteDatabase.query()` or `rawQuery()` and iterate through a `Cursor`.

```java
public List<String> getAllStudents() {
    List<String> studentList = new ArrayList<>();
    SQLiteDatabase db = this.getReadableDatabase();

    // query(table, columns, selection, selectionArgs, groupBy, having, orderBy)
    Cursor cursor = db.query(
        TABLE_STUDENTS,
        new String[]{COL_ID, COL_NAME, COL_MARKS, COL_DEPARTMENT},
        null, null, null, null,
        COL_NAME + " ASC"  // ORDER BY name ASC
    );

    if (cursor.moveToFirst()) {
        do {
            int    id   = cursor.getInt(cursor.getColumnIndexOrThrow(COL_ID));
            String name = cursor.getString(cursor.getColumnIndexOrThrow(COL_NAME));
            float marks = cursor.getFloat(cursor.getColumnIndexOrThrow(COL_MARKS));
            studentList.add(id + " | " + name + " | " + marks);
        } while (cursor.moveToNext());
    }
    cursor.close();
    db.close();
    return studentList;
}
```

> [!warning]
> Always close the `Cursor` after use to release resources. Unclosed cursors cause memory leaks. Use `cursor.close()` in a `finally` block for safety.

**Reading a single record with a WHERE clause:**

```java
public String getStudentById(int studentId) {
    SQLiteDatabase db = this.getReadableDatabase();
    Cursor cursor = db.query(
        TABLE_STUDENTS,
        null,                                           // null = select all columns
        COL_ID + " = ?",                               // selection (WHERE clause)
        new String[]{String.valueOf(studentId)},        // selectionArgs
        null, null, null
    );

    String result = "Not found";
    if (cursor != null && cursor.moveToFirst()) {
        result = cursor.getString(cursor.getColumnIndexOrThrow(COL_NAME));
        cursor.close();
    }
    db.close();
    return result;
}
```

#### U - Update (UPDATE)

Use `SQLiteDatabase.update()`.

```java
public int updateStudent(int studentId, String newName, float newMarks) {
    SQLiteDatabase db = this.getWritableDatabase();
    ContentValues values = new ContentValues();
    values.put(COL_NAME,  newName);
    values.put(COL_MARKS, newMarks);

    // update() returns the number of rows affected
    int rowsAffected = db.update(
        TABLE_STUDENTS,
        values,
        COL_ID + " = ?",
        new String[]{String.valueOf(studentId)}
    );
    db.close();
    return rowsAffected;
}
```

#### D - Delete (DELETE)

Use `SQLiteDatabase.delete()`.

```java
public int deleteStudent(int studentId) {
    SQLiteDatabase db = this.getWritableDatabase();

    // delete() returns the number of rows deleted
    int rowsDeleted = db.delete(
        TABLE_STUDENTS,
        COL_ID + " = ?",
        new String[]{String.valueOf(studentId)}
    );
    db.close();
    return rowsDeleted;
}
```

### 5.3.4 Using rawQuery for Complex Queries

For complex SQL that cannot be easily expressed using the `query()` method, use `rawQuery()`.

```java
public Cursor searchByDepartment(String dept) {
    SQLiteDatabase db = this.getReadableDatabase();
    String sql = "SELECT * FROM " + TABLE_STUDENTS +
                 " WHERE " + COL_DEPARTMENT + " = ?" +
                 " ORDER BY " + COL_MARKS + " DESC";
    return db.rawQuery(sql, new String[]{dept});
}
```

### 5.3.5 CRUD Data Flow Diagram

```mermaid
flowchart LR
    A[Activity or<br/>Fragment] --> B{Operation Type}
    B -->|INSERT| C[getWritableDatabase]
    B -->|SELECT| D[getReadableDatabase]
    B -->|UPDATE| C
    B -->|DELETE| C
    C --> E[ContentValues]
    E -->|insert / update /<br/>delete| F[SQLiteDatabase]
    D -->|query /<br/>rawQuery| G[Cursor]
    F --> H[Returns row ID or<br/>count]
    G --> I[moveToFirst /<br/>moveToNext]
    I --> J[Read columns by<br/>index]
    J --> K[cursor.close]
    F --> L[db.close]
    K --> L
```

### 5.3.6 Complete Activity Integration Example

```java
public class MainActivity extends AppCompatActivity {

    DatabaseHelper dbHelper;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        dbHelper = new DatabaseHelper(this);

        // INSERT
        long id = dbHelper.insertStudent("Amit Kumar", 89.5f, "Computer Science");
        Toast.makeText(this, "Inserted with ID: " + id, Toast.LENGTH_SHORT).show();

        // READ ALL
        List<String> students = dbHelper.getAllStudents();
        for (String s : students) {
            Log.d("DB_READ", s);
        }

        // UPDATE
        int updated = dbHelper.updateStudent((int) id, "Amit K. Sharma", 92.0f);
        Log.d("DB_UPDATE", "Rows updated: " + updated);

        // DELETE
        int deleted = dbHelper.deleteStudent((int) id);
        Log.d("DB_DELETE", "Rows deleted: " + deleted);
    }
}
```

---

## 5.4 ContentProviders

A ==ContentProvider== manages access to a central repository of data. It is one of the four fundamental Android application components (along with Activity, Service, and BroadcastReceiver). ContentProviders are the standard mechanism for sharing data between different applications.

### 5.4.1 When to Use a ContentProvider

> [!tip]
> Use a ContentProvider when:
> - You want to share your app's data with other applications.
> - You want to provide a search suggestion in the system search dialog.
> - You need to copy complex data or files from your app to another.
>
> For data used only within your own app, SQLiteDatabase directly (or Room) is simpler and sufficient.

### 5.4.2 ContentProvider Architecture

```mermaid
flowchart TD
    A[Client Application] -->|ContentResolver| B["content://authority/path"]
    B --> C[ContentProvider]
    C --> D[SQLiteDatabase or other data<br/>source]
    D --> C
    C -->|Cursor| A
```

The client never directly accesses the ContentProvider. Instead, it uses a ==ContentResolver== object to interact with the provider through a ==content URI==.

### 5.4.3 Content URI Structure

```
content://com.example.app.provider/students/1
   |              |                    |     |
scheme       authority              path   ID
```

- `content://` - scheme (always this for ContentProviders)
- `authority` - unique identifier for the provider (typically the package name + `.provider`)
- `path` - the table or data type
- `id` - optional, specifies a single row

### 5.4.4 Abstract Methods to Override

When creating a ContentProvider, you must override six abstract methods:

| Method | Description |
|---|---|
| `onCreate()` | Initialize the provider. Return `true` if successful. |
| `query()` | Return a `Cursor` for the requested data. |
| `insert()` | Insert new data. Return the URI of the new row. |
| `update()` | Update existing data. Return the number of rows affected. |
| `delete()` | Delete data. Return the number of rows deleted. |
| `getType()` | Return the MIME type for the given URI. |

### 5.4.5 Declaring a ContentProvider in AndroidManifest.xml

```xml
<provider
    android:name=".StudentProvider"
    android:authorities="com.example.myapp.provider"
    android:exported="false" />
```

> [!note]
> Setting `android:exported="false"` ensures only your own app can access the provider. Set it to `true` only when you intentionally want to share data with other apps.

### 5.4.6 Accessing Built-in ContentProviders

Android ships with several built-in ContentProviders (Contacts, CallLog, Calendar, MediaStore). Here is an example of reading contacts:

```java
// Permission required in AndroidManifest.xml: android.permission.READ_CONTACTS
// Runtime permission also required on API 23+

ContentResolver resolver = getContentResolver();
Cursor cursor = resolver.query(
    ContactsContract.CommonDataKinds.Phone.CONTENT_URI,
    new String[]{
        ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME,
        ContactsContract.CommonDataKinds.Phone.NUMBER
    },
    null, null,
    ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME + " ASC"
);

if (cursor != null) {
    while (cursor.moveToNext()) {
        String name   = cursor.getString(0);
        String number = cursor.getString(1);
        Log.d("Contacts", name + ": " + number);
    }
    cursor.close();
}
```

---

## 5.5 Choosing the Right Storage Mechanism

```mermaid
flowchart LR
    A{What kind of data?} --> B[Small key-value pairs<br/>e.g. user settings]
    A --> C[Structured or relational<br/>data]
    A --> D[Files, images,<br/>documents]
    A --> E[Share data with other<br/>apps]
    B --> F[SharedPreferences]
    C --> G{Used only in<br/>your app?}
    G -->|Yes| H[SQLite or Room]
    G -->|No| I[ContentProvider]
    D --> J{Private to app?}
    J -->|Yes| K[Internal Storage]
    J -->|No| L[External Storage or<br/>MediaStore]
    E --> I
```

---

## Interview Questions

> [!question] Q1. What is SharedPreferences and what types of data can it store?
> **Answer:** SharedPreferences is an Android API that provides a persistent storage mechanism for small amounts of primitive data in key-value pairs. It stores data as an XML file in the app's private directory. It supports the following types: `String`, `int`, `float`, `boolean`, `long`, and `Set<String>`. It is ideal for storing application settings, user preferences, login states, and similar lightweight data. It should not be used for large datasets or complex structured data.

> [!question] Q2. What is the difference between `apply()` and `commit()` in SharedPreferences.Editor?
> **Answer:**
> - `apply()` - Writes changes to the in-memory cache immediately and schedules the disk write asynchronously. It does not return a value. It is non-blocking and should be used on the main thread.
> - `commit()` - Writes changes synchronously to both the in-memory cache and the disk. It returns a `boolean` indicating success or failure. Since it is a blocking call, using it on the main thread can cause UI jank or ANR errors.
>
> Best practice: Use `apply()` unless you specifically need the success/failure return value.

> [!question] Q3. What is SQLiteOpenHelper? Explain its key methods.
> **Answer:** `SQLiteOpenHelper` is an abstract helper class in Android used to manage database creation and version management. You subclass it and provide implementations for:
> - **`onCreate(SQLiteDatabase db)`**: Called when the database is created for the first time. You execute your `CREATE TABLE` statements here.
> - **`onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion)`**: Called when the database version number is incremented. You handle schema migrations here.
> - **`getReadableDatabase()`**: Opens the database for reading. Returns a `SQLiteDatabase` object.
> - **`getWritableDatabase()`**: Opens the database for reading and writing.

> [!question] Q4. What is a Cursor in Android SQLite? How do you iterate over query results?
> **Answer:** A `Cursor` is an interface that provides random read-write access to the result set returned by a database query. It acts as a pointer into the result set of rows. Key methods: `moveToFirst()`, `moveToNext()`, `getInt()`, `getString()`, `getColumnIndexOrThrow()`, `close()`. Always call `cursor.close()` after use to prevent memory leaks.

> [!question] Q5. What is a ContentProvider? When would you use one instead of SQLite directly?
> **Answer:** A ContentProvider is an Android application component that manages access to a central repository of data and provides a standard interface for sharing that data across application boundaries. Use ContentProvider when you need to share data with other apps or integrate with Android system features. Use SQLite directly (or Room) when the data is consumed only within your own application, as ContentProviders add significant boilerplate overhead.

---

## Revision Summary

> [!summary]
> **Unit 5 Key Points:**
>
> **SharedPreferences:**
> - Stores key-value pairs as an XML file in app-private storage.
> - Use `getSharedPreferences(name, MODE_PRIVATE)` to obtain an instance.
> - Write with `Editor.put*()` then `apply()` (async) or `commit()` (sync).
> - Read with `prefs.get*(key, defaultValue)`.
>
> **SQLite with SQLiteOpenHelper:**
> - Subclass `SQLiteOpenHelper`; override `onCreate()` and `onUpgrade()`.
> - `onCreate()` runs once on first launch; `onUpgrade()` runs on version bump.
> - Use `ContentValues` for INSERT and UPDATE.
> - Use `Cursor` to read query results; always call `cursor.close()`.
> - Return values: `insert()` returns row ID, `update()` and `delete()` return rows affected.
>
> **ContentProvider:**
> - Used to share data across applications.
> - Client uses `ContentResolver` with a content URI.
> - Must declare in `AndroidManifest.xml` with an `authority`.
> - Override six abstract methods: `onCreate`, `query`, `insert`, `update`, `delete`, `getType`.

---

[[Unit-4]] | [[Revision]] | [[Important-Questions]]
