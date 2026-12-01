---
title: "Multithreading"
subject: "Advanced Java"
subject_code: "CS-351-MJ-T"
semester: VI
unit: 2
hours: 4
type: unit-note
tags: [semester-vi, advanced-java, multithreading]
content_status: in-progress
study_status: not-started
---

# Chapter 2 — Multithreading

## Chapter overview

A program often has independent work: receive input while loading data, or process two requests at once. A **thread** is an execution path inside a process. Threads share heap objects, so they can cooperate but can also interfere with one another. This chapter teaches the official 2.1–2.5.2 scope using Java 17-compatible code.

## Why we need this chapter and prerequisites

A single sequential task would block all following work until it finishes. Concurrency keeps independent tasks progressing, but correctness now depends on scheduling and shared state. Revise Java objects, method calls and exceptions. Study order: lifecycle → creation → priorities → synchronization → communication.

## Official syllabus checklist and objectives

- [ ] 2.1 Introduction of Thread
- [ ] 2.2 Life cycle of thread
- [ ] 2.3.1 Thread class; 2.3.2 Runnable interface
- [ ] 2.4 Thread priorities
- [ ] 2.5 Multiple Thread; 2.5.1 Synchronization; 2.5.2 Interthread communication

You should be able to distinguish a Thread object from its task, name the six Java states, explain a lost update, repair it with a monitor, and trace `wait`/`notifyAll`.

## 2.1 Introduction of Thread

When `main` executes, it runs on a thread. `new Thread(task).start()` asks the JVM to run `task.run()` concurrently on another thread. Calling `task.run()` directly is just a normal method call on the current thread. **Concurrent** means execution periods overlap; it does not guarantee two CPU cores or a fixed print order. Shared objects live in the same process, while each thread has its own call stack.

For example, if two threads both increment the same `count`, the source expression `count++` entails a read, an addition and a write. The JVM may interleave them. This is why multithreading is more than creating two Thread objects.

## 2.2 Life cycle of thread

Java's `Thread.State` defines six states, which differ from a simplified operating-system “running/ready” diagram:

| Java state | Meaning | Example |
|---|---|---|
| `NEW` | Object created, not started | `new Thread(...)` |
| `RUNNABLE` | Eligible/running in the JVM | After `start()` |
| `BLOCKED` | Waiting to enter a synchronized monitor | Another thread owns that monitor |
| `WAITING` | Waiting indefinitely for an action | `wait()` without timeout, `join()` |
| `TIMED_WAITING` | Waiting up to a time limit | `sleep(100)`, timed `wait` |
| `TERMINATED` | `run()` returned or threw | Task finished |

```mermaid
stateDiagram-v2
  [*] --> NEW
  NEW --> RUNNABLE: start()
  RUNNABLE --> BLOCKED: monitor unavailable
  BLOCKED --> RUNNABLE: monitor acquired
  RUNNABLE --> WAITING: wait() or join()
  WAITING --> RUNNABLE: notified or joined thread ends
  RUNNABLE --> TIMED_WAITING: sleep() or timed wait()
  TIMED_WAITING --> RUNNABLE: timeout or notification
  RUNNABLE --> TERMINATED: run() exits
```

The diagram omits some transitions (including interruption) to remain readable. `RUNNABLE` includes ready and actually running execution; Java has no separate `RUNNING` enum value. A thread may wake from `wait()` and then be `BLOCKED` while reacquiring the monitor. `Thread.getState()` is a snapshot; a concurrent thread can change immediately after you read it.

## 2.3 Creating threads

### 2.3.1 Thread class

Extend `Thread` and override `run()` when learning the lifecycle:

```java
public class ThreadClassDemo {
    static class Worker extends Thread {
        @Override public void run() {
            System.out.println("worker: " + Thread.currentThread().getName());
        }
    }
    public static void main(String[] args) throws InterruptedException {
        Worker worker = new Worker();
        worker.start();
        worker.join();
        System.out.println("main finished");
    }
}
```

Save as `ThreadClassDemo.java`; run `javac ThreadClassDemo.java && java ThreadClassDemo`. `join()` waits for Worker before main prints its final line. Starting the same Thread object twice throws `IllegalThreadStateException`. A subclass is bound to Thread inheritance, which is why reusable tasks often use Runnable.

### 2.3.2 Runnable interface

`Runnable` defines a `void run()` task independent of how it is executed. `new Thread(runnable)` associates the task with a Thread. A lambda works because Runnable has one abstract method:

```java
Runnable task = () ->
    System.out.println(Thread.currentThread().getName());
Thread worker = new Thread(task, "report-worker");
worker.start();
worker.join(); // enclosing method must handle InterruptedException
```

This fragment belongs inside a method that declares or catches `InterruptedException`. Expected line: `report-worker`. A Runnable cannot directly return a value or checked exception through `run`; advanced executor/Callable APIs are supplementary to this chapter.

## 2.4 Thread priorities

Java priorities are integers from `Thread.MIN_PRIORITY` (1) through `NORM_PRIORITY` (5) to `MAX_PRIORITY` (10). `setPriority` changes a scheduling hint, not a correctness rule. The JVM/OS may schedule a lower-priority thread first, and a priority does not make `count++` atomic. Use synchronization for correctness and priorities only with measured scheduling reasons.

## 2.5 Multiple Thread

Two or more threads can act on the same object. If they only read immutable data, coordination may be simple. If they update shared data, a *race condition* occurs when the result depends on the unpredictable interleaving. Consider `count=0`: A reads 0; B reads 0; A writes 1; B writes 1. Two increments produced 1, not 2. A run may still print the expected value by chance; success once is not proof of thread safety.

### 2.5.1 Synchronization

A `synchronized` instance method acquires that object's monitor. Only one thread can own the same monitor at a time, and releasing/acquiring it also establishes the visibility relation needed for the protected data. Both reads and writes should follow a consistent synchronization policy. This complete example has a deterministic final count:

```java
public class CounterDemo {
    static final class Counter {
        private int count;
        synchronized void increment() { count++; }
        synchronized int value() { return count; }
    }

    public static void main(String[] args) throws InterruptedException {
        Counter counter = new Counter();
        Runnable thousand = () -> {
            for (int i = 0; i < 1000; i++) counter.increment();
        };
        Thread first = new Thread(thousand);
        Thread second = new Thread(thousand);
        first.start();
        second.start();
        first.join();
        second.join();
        System.out.println(counter.value()); // 2000
    }
}
```

Save as `CounterDemo.java` and run with Java 17+. `join` ensures both tasks finish before the final read; synchronized methods prevent lost updates. Removing `synchronized` creates a race, but a particular run **may still** print 2000. `volatile` alone would make an individual read/write visible; it does not make `count++` atomic.

### 2.5.2 Interthread communication

A producer should wait when a bounded buffer is full; a consumer should wait when it is empty. Busy polling wastes CPU. Java monitors support `wait()`, which releases the monitor and waits, and `notifyAll()`, which wakes waiting threads so they can compete to reacquire the monitor. The condition must be tested in a **while** loop because a wakeup does not guarantee the condition is now true. Calls must occur while owning the same object's monitor.

```java
public class BufferDemo {
    static final class OneSlot {
        private Integer value;

        synchronized void put(int item) throws InterruptedException {
            while (value != null) wait();
            value = item;
            notifyAll();
        }

        synchronized int take() throws InterruptedException {
            while (value == null) wait();
            int item = value;
            value = null;
            notifyAll();
            return item;
        }
    }

    public static void main(String[] args) throws InterruptedException {
        OneSlot slot = new OneSlot();
        Thread producer = new Thread(() -> {
            try {
                for (int n = 1; n <= 3; n++) slot.put(n);
            } catch (InterruptedException error) {
                Thread.currentThread().interrupt();
            }
        });
        Thread consumer = new Thread(() -> {
            try {
                for (int n = 1; n <= 3; n++)
                    System.out.println(slot.take());
            } catch (InterruptedException error) {
                Thread.currentThread().interrupt();
            }
        });
        producer.start();
        consumer.start();
        producer.join();
        consumer.join();
    }
}
```

Expected output is 1, 2, 3 on separate lines. The one-slot rule preserves their order, although the exact timing varies. In a real application, design cancellation/shutdown and consider `BlockingQueue`; the latter is a supplementary higher-level API. Do not swallow interruption silently.

## Common mistakes, active recall and practice

Do not call `run()` when you intend a new thread; do not add a separate RUNNING enum state; do not put `wait()` outside a synchronized region or replace its while with if. For independent practice, draw the lost-update interleaving for initial count 10; predict the result (11). Explain why both `join` and `synchronized` appear in CounterDemo. Modify OneSlot to hold at most two integers and prove it never exceeds capacity. A strong exam answer names the monitor, condition, wakeup and recheck.

## Quick revision, references and navigation

A thread is an execution path; Java exposes NEW/RUNNABLE/BLOCKED/WAITING/TIMED_WAITING/TERMINATED. Thread and Runnable create work; priorities are hints; synchronized protects shared state; `wait` releases the monitor and `notifyAll` wakes waiters. The three complete Java programs above were extracted, compiled with `javac --release 17` on JDK 25 and executed; outputs matched their stated examples. The Runnable fragment is illustrative, not a standalone compiled file. [Java Thread.State](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.State.html) · [Object wait/notifyAll](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html) · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Syllabus|Syllabus]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-1|Previous]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-3|Next]]
