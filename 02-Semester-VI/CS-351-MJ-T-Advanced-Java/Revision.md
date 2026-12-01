---
title: "Advanced Java revision"
subject: "Advanced Java"
subject_code: "CS-351-MJ-T"
semester: VI
type: revision
tags: [semester-vi, advanced-java, revision]
content_status: in-progress
study_status: not-started
---

# Advanced Java — revision

This is a recall aid for the five official chapters. Read the linked chapter when you cannot explain *why* a rule holds. The official syllabus specifies 15 internal + 35 external marks; it does not provide a verified question-paper pattern here.

## 1. Collections — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-1|full explanation]]

`List` preserves sequence and permits duplicates. `Set` does not permit duplicate elements. `Map` associates unique keys with values and does **not** extend `Collection`. `ArrayList` gives constant-time indexed access but middle insertion shifts elements. `LinkedList` traverses to an arbitrary index; insertion is constant time only when position/node is already reached. `HashSet`/`HashMap` do not promise iteration order; `TreeSet`/`TreeMap` sort by natural order or a supplied comparator. `Hashtable` is a legacy synchronized map that rejects null keys and values.

`Iterator`: `hasNext`, `next`, optional `remove`. `ListIterator`: additionally traverses backward; begin at `list.listIterator(list.size())` to see elements in reverse. `Comparator.compare(a,b)` should use `Integer.compare(a.marks(),b.marks())` for integer fields; subtraction can overflow. An `Enumeration` is a legacy forward-only traversal interface.

## 2. Multithreading — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-2|full explanation]]

A thread is an execution path in a process. `start()` schedules a new thread; calling `run()` directly is an ordinary method call. Java's `Thread.State` values are `NEW`, `RUNNABLE`, `BLOCKED`, `WAITING`, `TIMED_WAITING`, and `TERMINATED`; **RUNNING is not a separate enum value**. Priority is a scheduler hint, not a promise of order.

For a shared counter, `count++` is read → add → write; `synchronized` on the same monitor makes the critical section mutually exclusive and gives visibility at monitor boundaries. `wait()` releases that monitor and must be inside its synchronized region. Recheck the condition in a `while` loop after waking; `notifyAll()` is safer when different conditions share a monitor. `sleep()` does not release the lock. Restore interruption or propagate it.

## 3. Database Programming — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-3|full explanation]]

App → JDBC interfaces → driver → database. Driver types 1/2/3/4 translate through ODBC/native client/middleware/direct DB protocol respectively; pgJDBC is Type 4. `PreparedStatement` binds values with `?`, so input cannot change SQL structure. `executeQuery()` returns a `ResultSet`; `executeUpdate()` returns an update count. ResultSet cursor starts before row 1; call `next()` first. `TYPE_SCROLL_INSENSITIVE` permits backward movement when supported; `CONCUR_UPDATABLE` requests updates but driver/query may refuse. Close `ResultSet`, statement and connection with try-with-resources. Do not hardcode database credentials.

## 4. Servlets and JSP — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-4|full explanation]]

```text
Servlet interface → GenericServlet → HttpServlet → your servlet
container: instantiate → init once → service per request → destroy
```

`HttpServlet.service` dispatches GET to `doGet` and POST to `doPost`. The browser sends form fields under their `name` attributes; `getParameter` may return null. POST does not encrypt data: HTTPS is required. Bind database input in `PreparedStatement` and encode untrusted output for its context. A forward keeps the request and attributes; a redirect triggers a new browser request.

Authorization reads server-trusted identity and role, never a hidden field or unsigned client cookie. URL rewriting carries an ID in links; hidden fields travel only with their form; cookies travel in request headers; `HttpSession` keeps data server-side but needs a browser-carried identifier. JSP is translated/compiled into a servlet. Implicit objects: `request`, `response`, `out`, `session`, `application`, `config`, `pageContext`, `page`, and `exception` (error page only). `<%! ... %>` declares a servlet member, `<% ... %>` is request code, `<%= ... %>` outputs an expression, `<%-- ... --%>` is a JSP comment. A member counter can race across requests.

## 5. Spring Boot and REST API — [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-5|full explanation]]

Spring's IoC container creates/manages beans; dependency injection passes required collaborators, preferably through constructors. Spring Boot chooses configuration from dependencies and properties; it is built on Spring, not a replacement for it. MVC: controller accepts request, service applies rules, repository accesses data, view or response represents result. JPA maps entities; Spring Data JPA can implement repository methods. `@RestController` writes method results to the response body; `@Controller` typically resolves a view unless `@ResponseBody` is added. A REST API should distinguish successful reads/creates from invalid input and missing resources using appropriate HTTP statuses. ORM/Hibernate details beyond the official 5.1–5.7 are supplementary.

## Rapid recall

1. Why is `Map` outside the `Collection` hierarchy?
2. What state can a sleeping Java thread have? Does it release a monitor?
3. Why does `PreparedStatement` prevent data from changing SQL syntax?
4. Which session technique exposes an ID in a URL?
5. What happens to a request attribute after redirect?
6. Why can `<%! int visits; %>` race?
7. What does the IoC container inject, and where does a REST controller write its result?

[[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Important-Questions|Practice questions]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Overview|Overview]]
