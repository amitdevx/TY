---
title: "Advanced Java interview preparation"
subject: "Advanced Java"
subject_code: "CS-351-MJ-T"
semester: VI
type: interview-prep
tags: [semester-vi, advanced-java, interview]
content_status: in-progress
study_status: not-started
---

# Advanced Java — interview preparation

This page is **supplementary** career preparation. The [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Syllabus|official syllabus]] and [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-1|chapter notes]] are the primary academic material. These prompts focus on applying concepts rather than reproducing the chapters.

## Collections

**Why might a `HashMap` lookup degrade?** Keys map to buckets using hashes, then collisions require equality checks. Good `hashCode` distribution helps average lookup; tree bins may improve some collision cases. Do not promise O(1) worst-case behavior. If a key's fields used by `equals`/`hashCode` change after insertion, lookup may fail. See [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-1|Collections]].

**When is `LinkedList` a good fit?** When inserting/removing near a *known position* through an iterator. Finding an arbitrary index still costs traversal, so it is rarely a blanket replacement for `ArrayList`.

## Threads

**Why can a counter be wrong even if `int` reads are atomic?** `count++` has multiple operations. Atomicity of one read does not make the full update atomic. Use a shared lock or, supplementary, `AtomicInteger` when its semantics fit. See [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-2|Multithreading]].

**Why does `wait` need a loop?** It releases the object's monitor and may return after notification or a spurious wakeup. The condition might still be false or another thread may have consumed the resource. Hold the monitor, loop on the condition, and signal after changing state. `notify` selects one waiter; `notifyAll` wakes all to recheck.

## JDBC

**Does `PreparedStatement` always run faster than `Statement`?** No universal speed guarantee. Driver and database may prepare/cache in different ways. Its main correctness/security benefit for external values is separating SQL structure from bound data. See [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-3|Database Programming]].

**Why avoid one shared `Connection` field in a servlet?** Many requests can execute concurrently; a single shared connection creates contention and state/transaction coupling. Acquire a connection per operation, normally from a `DataSource` pool, and close it promptly.

## Servlet and JSP

**What is the difference between authentication, session tracking and authorization?** Authentication verifies identity; session tracking associates later requests with server state; authorization checks whether the identified user may perform an action. A cookie or hidden field claiming `role=admin` is not itself trustworthy. See [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-4|Servlets and JSP]].

**Why can a JSP declaration field be unsafe?** `<%! int count; %>` becomes a field on the generated servlet instance. Concurrent requests can race on it. A scriptlet local variable is request-local, although modern page design limits scriptlets.

**When does a redirect lose data?** It creates a new browser request, so request attributes do not survive. A server-side forward keeps the same request. Session attributes can persist across both while the session remains valid.

## Spring Boot and REST

**What does dependency injection improve?** A component receives its dependencies through a constructor or another injection mechanism. Its collaborators are explicit and can be replaced in tests; the Spring container manages creation/wiring. It does not automatically make logic correct. See [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-5|Spring Boot and REST API]].

**What is the difference between JPA, Hibernate and Spring Data JPA?** JPA is a persistence specification/API, Hibernate is a common implementation, and Spring Data JPA helps implement repository interfaces on top of JPA. A repository does not remove the need to design transactions and constraints.

**How would you explain a 404 from a REST controller?** The requested resource was not found. Return a suitable HTTP status with a deliberate response body instead of returning a successful empty entity by accident. Distinguish 400 for invalid input, 401 for unauthenticated access, and 403 for authenticated users lacking permission.

## Further supplementary topics

Connection pooling, modern concurrency utilities, Spring Security, and ORM internals are useful after the prescribed chapters. They are not substitutes for the official syllabus. The prior ORM/Hibernate note is preserved as [[08-Resources/Advanced-Java-Previous-ORM-Hibernate-Notes-Supplementary|unreviewed supplementary material]].

[[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Overview|Subject overview]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Important-Questions|Academic practice questions]]
