---
title: "Introduction to Android Environment"
subject: "Android Programming"
subject_code: "CS-357-MJ-T"
semester: VI
unit: 2
hours: 3
type: unit-note
tags: [semester-vi, android]
content_status: in-progress
study_status: not-started
---

# Chapter 2 — Introduction to Android Environment

## Chapter overview

This chapter turns Java and XML into an installable app. Learn what each tool and file does before memorizing menu clicks, which vary by IDE version.

## Learning objectives and prerequisites

After Chapter 1 and a review of Java inheritance and XML elements, you should distinguish the JDK, SDK, AVD and emulator; locate source, resources and manifest; and explain how an XML layout reaches the screen.

## Official syllabus checklist

- [ ] 2.1 Environment and 2.1.1–2.1.4 tools/runtime
- [ ] 2.2 Project folder structure
- [ ] 2.3 Resources and manifest
- [ ] 2.4 Hello World application

## 2.1 Android Environment

### 2.1.1 Android IDE — Android Studio, Eclipse, Visual Studio with Xamarin

An **IDE** edits code, invokes build tools and helps debug. Use Android Studio for this Java/XML exercise. Eclipse with Android Development Tools (ADT) and Visual Studio with Xamarin are syllabus terms with historical or alternative context. Xamarin is based on .NET/C#, so it is not the Java/XML workflow taught here.

### 2.1.2 Android SDK and JDK

The **JDK** supplies the Java compiler and development tools. The **Android SDK** supplies Android APIs, platform/build tools, emulator images and `adb`. Source is compiled and packaged into an APK. Compile SDK version, minimum supported device API and target behavior are different settings. Choose compatible versions offered by the installed IDE; copying numbers from an old screenshot can break a build.

### 2.1.3 Android Tools — ADT, AVD and Emulator

**ADT** was an Eclipse plugin. An **Android Virtual Device (AVD)** is a device profile plus system image. The **emulator** runs that virtual device. Thus, creating an AVD does not itself start an application. `adb` communicates with an emulator or authorized physical device, and Logcat shows diagnostic messages.

### 2.1.4 Dalvik Virtual Machine vs Java Virtual Machine

Desktop JVMs execute Java bytecode in class files. Earlier Android used Dalvik to execute DEX bytecode. Modern Android uses ART for DEX execution. A correct comparison identifies Dalvik as historical; a current Android app does not normally run on Dalvik. The Java source syntax can be shared while runtime and platform APIs differ.

## 2.2 Android App/Project folder structure

A Java project commonly has `app/src/main/java/.../MainActivity.java`, `app/src/main/res/layout/activity_main.xml`, `app/src/main/AndroidManifest.xml`, module build settings, and test folders. A build script may be `build.gradle` or `build.gradle.kts`. Files under `build/` are generated outputs. The resource compiler maps `activity_main.xml` to `R.layout.activity_main`.

## 2.3 Resources and Manifest file

Put layouts in `res/layout`, strings in `res/values/strings.xml`, and images in drawable resources. The manifest declares components and permissions. A launcher activity with an intent filter needs an explicit `android:exported="true"` for recent target versions; an internal screen without an intent filter should usually stay unexported. Do not add permissions merely because another sample does.

## 2.4 Android Application Hello World

Install Android Studio and an SDK through the official installer. Create a **Java, Views/XML** project using an Empty Views Activity; if the wizard defaults to Kotlin or Compose, select Java/Views. Keep its generated package and theme. Replace the layout with:

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:gravity="center"
    android:orientation="vertical">
    <TextView
        android:id="@+id/greeting"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Hello, Semester VI!" />
</LinearLayout>
```

In generated `MainActivity.java`, keep the package declaration and use:

```java
import android.app.Activity;
import android.os.Bundle;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
    }
}
```

The generated manifest must declare `MainActivity` as the launcher activity. `onCreate` runs when the activity is created; `setContentView` inflates the XML. Run on an AVD or authorized device. **Expected screen:** centered “Hello, Semester VI!”. If `R` is unresolved, inspect the layout name and XML syntax. If no emulator exists, create and start an AVD. This code was reviewed against Android documentation but **not executed** here.

## Practice and quick revision

Move the greeting into a string resource, then explain where its `R.string` identifier comes from. Trace source and XML to APK to screen. Remember: IDE edits/builds, SDK provides tools/APIs, AVD describes a virtual device, emulator runs it.

## References and navigation

[Android Studio installation](https://developer.android.com/studio/install) · [Resources](https://developer.android.com/guide/topics/resources/providing-resources) · [Manifest](https://developer.android.com/guide/topics/manifest/manifest-intro). [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-1|Previous]] · [[02-Semester-VI/CS-357-MJ-T-Android-Programming/Unit-3|Next: activities and layouts]]
