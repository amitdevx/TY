---
title: "Advanced Java practice questions and model answers"
subject: "Advanced Java"
subject_code: "CS-351-MJ-T"
semester: VI
type: important-questions
tags: [semester-vi, advanced-java, exam-prep]
content_status: in-progress
study_status: not-started
---

# Advanced Java — practice questions with model answers

These are **generated practice questions**, organized by the official chapters and suggested answer length. They are not verified previous-year questions or a prediction of the 2026–27 paper. The syllabus states 15 internal and 35 external marks but no question distribution in the material reviewed. Try each answer before reading the model.

## Chapter 1: Collections — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-1|teaching note]]

### Short definition (suggested 2 marks)

**Q. Distinguish `List`, `Set`, and `Map`.** A `List` stores an ordered sequence and permits duplicate elements. A `Set` stores unique elements. A `Map` associates a unique key with a value; it is not a subtype of `Collection`. Ordering depends on the implementation: e.g., `TreeSet` sorts, but `HashSet` does not guarantee order.

### Difference and program (suggested 5 marks)

**Q. When is `ArrayList` preferable to `LinkedList`?** An `ArrayList` uses a resizable array and provides constant-time indexed access; inserting in the middle shifts later elements. A `LinkedList` uses linked nodes and must traverse to an arbitrary index; insertion/removal is constant time only once the position is known. For frequent `get(i)`, choose `ArrayList`. A claim that all linked-list insertion is O(1) omits the search cost.

**Q. Sort students by marks without subtraction.** A complete Java 17 example:

```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class SortStudents {
    record Student(String name, int marks) {}
    public static void main(String[] args) {
        List<Student> students = new ArrayList<>(List.of(
            new Student("Asha", 91), new Student("Bela", 73)));
        students.sort(Comparator.comparingInt(Student::marks));
        System.out.println(students);
    }
}
```

Expected order is Bela then Asha. `Integer.compare` or `comparingInt` avoids overflow from `a.marks - b.marks`. This snippet was reviewed, not executed in this pass.

## Chapter 2: Multithreading — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-2|teaching note]]

### Short definition (suggested 2 marks)

**Q. Name all `Thread.State` values.** `NEW`, `RUNNABLE`, `BLOCKED`, `WAITING`, `TIMED_WAITING`, `TERMINATED`. A thread using CPU is still represented by `RUNNABLE`; `RUNNING` is not an enum value.

### Conceptual/diagram answer (suggested 5 marks)

**Q. Why must `wait()` be in a loop?** A waiting thread releases the object's monitor. When woken, it must reacquire that monitor; the condition may have changed, and wakeups can occur without the desired condition becoming true. Therefore write `synchronized(lock) { while (!ready) lock.wait(); ... }`, with another thread changing `ready` while holding the same lock and calling `notifyAll()`. Unlike `wait`, `sleep` does not release the monitor.

### Long answer (suggested 8–10 marks)

**Q. Explain a race in a shared counter and one fix.** `count++` reads, increments, and writes in separate operations. Two threads can read the same value and each write the same next value, losing an increment. Protect every increment using `synchronized` on the same monitor; then only one thread performs the read-modify-write sequence at a time, and monitor entry/exit supplies the necessary visibility. Create and start two threads, `join()` both, and only then print the count. See the full, executed example in Chapter 2.

## Chapter 3: Database Programming — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-3|teaching note]]

### Short definition (suggested 2 marks)

**Q. What does a JDBC driver do?** It translates JDBC calls into the database protocol or another intermediate connection mechanism. A Type 4 driver such as pgJDBC speaks the database protocol directly in Java.

### Diagram and program (suggested 5 marks)

**Q. Trace a parameterized read.** Java program → JDBC API → driver → database → driver → `ResultSet`. Obtain `Connection`; prepare `SELECT name FROM students WHERE id = ?`; bind integer parameter with `setInt(1,id)`; call `executeQuery`; call `next()` before reading a row; close result, statement and connection. Binding a value keeps input separate from SQL syntax. Chapter 3 contains the complete compiled Java example; its database behavior remains untested here.

### Long answer (suggested 8–10 marks)

**Q. Explain scrollable and updatable result sets.** A forward-only cursor moves with `next`. Request `TYPE_SCROLL_INSENSITIVE` for backward/absolute positioning and `CONCUR_UPDATABLE` for row updates. The driver and query must support them; a join or unsupported driver may return a different concurrency or fail. Check `getType()`/`getConcurrency()`. Move to a valid row, call `updateXxx`, then `updateRow`; `updateXxx` alone changes only pending row data. Include a simple single-table example and explain why ordinary parameterized `UPDATE` is often clearer.

## Chapter 4: Servlets and JSP — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-4|teaching note]]

### Short definition (suggested 2 marks)

**Q. What is a servlet?** A container-managed Java component that receives requests and creates responses. For HTTP, an `HttpServlet` subclass commonly overrides `doGet` or `doPost`.

### Diagram and difference (suggested 5 marks)

**Q. Draw the lifecycle.** Container creates instance → `init()` once → `service()` for each request (possibly concurrently) → `destroy()` when retiring it. `HttpServlet.service()` dispatches by method. Avoid mutable per-request instance fields because one instance can serve simultaneous visitors.

**Q. Compare `forward` and `sendRedirect`.** `forward` transfers control within the server using the *same request*; its request attributes remain available and browser URL usually stays the same. `sendRedirect` sends a redirect response and the browser makes a *new request*; request attributes do not carry over. Neither action should be attempted after a response is committed.

### Long answer (suggested 8–10 marks)

**Q. Explain session tracking and authorization.** HTTP itself does not retain a user's application state. A hidden field passes data with one form; a cookie returns with matching requests; URL rewriting adds an ID to links; `HttpSession` stores attributes server-side but needs an ID transported by cookie or URL. Each client-provided value can be edited or exposed. After authentication, store trusted identity/role server-side, check it on protected requests, and reject unauthorized roles with 403. Use HTTPS and defend state-changing requests against CSRF. Do not accept a hidden `role=admin` as authorization.

**Q. Explain JSP scripting.** JSP is translated and compiled into a servlet. `<%! ... %>` declares members, `<% ... %>` executes statements per request, `<%= ... %>` outputs an expression, `<%-- ... --%>` is removed before HTML is sent. Literal HTML between scriptlet control braces is emitted according to that control flow. `exception` is an implicit object only on an error page. Raw expressions do not automatically escape HTML.

## Chapter 5: Spring Boot and REST API — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-5|teaching note]]

### Short definition (suggested 2 marks)

**Q. What is IoC?** Inversion of Control means a framework container manages creation and lifecycle of application components. Dependency injection is one way to supply one component's required collaborators without constructing them inside it.

### Conceptual answer (suggested 5 marks)

**Q. Explain the path of a REST request in Spring Boot.** An HTTP request reaches a mapped `@RestController` method. The controller validates/request-maps data and calls an injected service. The service applies rules and calls a Spring Data JPA repository. The repository uses JPA/database access. The controller returns a value or `ResponseEntity`, and Spring writes the body and status. A missing row should not be silently represented as a successful existing record.

### Long answer/program (suggested 8–10 marks)

**Q. Build a student REST API with JPA.** State the dependencies, database setup, entity with primary key, repository interface, service, controller mappings, input validation, status codes, and example GET/POST requests. Explain that JPA is a specification, Hibernate can be its implementation, and Spring Data JPA creates repository implementations. The full Java 17/Spring Boot example is in Chapter 5; it was reviewed but not built here because Maven is unavailable.

## Additional viva and self-check

- Why is `notifyAll` often safer than `notify` with several condition types? It wakes all waiting contenders, which can recheck their own conditions.
- Does POST hide credentials? No. HTTPS protects transport.
- Can a servlet's `private int visits` field be incremented safely by concurrent requests without synchronization? No.
- Is Hibernate the official name of Chapter 5? No; the official chapter is **Spring Boot and REST API**.

[[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Revision|Quick revision]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Syllabus|Official syllabus]]
