---
title: "Advanced Java — overview"
subject: "Advanced Java"
subject_code: "CS-351-MJ-T"
semester: VI
credits: 2
hours: 30
type: overview
content_status: in-progress
study_status: not-started
tags: [semester-vi, advanced-java]
aliases: [Advanced Java, CS351]
---

# CS-351-MJ-T — Advanced Java

Major core theory: **2 credits, 2 hours/week, 15 internal + 35 university marks**. Five chapters occupy 4+4+6+6+10 = 30 teaching hours. [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Syllabus|The official syllabus]] supplies exact subsection wording, outcomes, books and PDF pages.

## What this subject teaches and why

Collections organize data; threads coordinate concurrent work; JDBC connects Java to SQL; Servlets/JSP handle web requests; Spring Boot and REST APIs assemble these ideas into services. Knowing Java syntax is a prerequisite, not proof that synchronization, result-set behavior or web lifecycles are understood. The course culminates in the 10-hour Spring Boot chapter; Hibernate/ORM explains part of data JPA but is not the chapter title.

## Prerequisites and outcomes

Revise Java classes/interfaces, exceptions, generics and SQL. HTTP request/response basics help for Chapters 4–5. Outcomes: choose collections, reason about thread safety, issue JDBC queries, explain Servlet/JSP request handling, and build a Spring Boot REST endpoint.

## Roadmap and recommended order

| Chapter | Hours | Personal difficulty estimate | Practical connection |
|---|---:|---|---|
| [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-1|1. Collections]] | 4 | Easy–moderate | CS-356 Assignment 1 |
| [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-2|2. Multithreading]] | 4 | Hard | CS-356 Assignment 2 |
| [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-3|3. Database Programming]] | 6 | Moderate | CS-356 Assignment 3 |
| [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-4|4. Servlets and JSP]] | 6 | Moderate–hard | CS-356 Assignment 4 |
| [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-5|5. Spring Boot and REST API]] | 10 | Hard | CS-356 Assignment 5 |

The difficulty labels are estimates for study planning, not official exam weights. Study in order; use the [[04-Labs/Semester-VI/CS-356-MJ-P/Lab-Overview|CS-356 lab]] to test each concept. The existing Units 1–4 and lab files still require detailed alignment with this official syllabus.

## Study progress

- [ ] Explain List/Set/Map and iteration choices
- [ ] Demonstrate a data race and a correct synchronization method
- [ ] Run a parameterized JDBC query and close resources
- [ ] Trace Servlet and JSP lifecycles and session options
- [ ] Explain IoC, MVC, JPA and a Spring Boot REST request
- [ ] Work [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Important-Questions|practice questions]]

## Revision and references

[[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Revision|Revision]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Interview-Prep|Supplementary interview preparation]]. [Java documentation](https://docs.oracle.com/en/java/) · [Jakarta Servlet](https://jakarta.ee/specifications/servlet/) · [Spring Boot](https://docs.spring.io/spring-boot/reference/). Official reference books appear in the syllabus.
