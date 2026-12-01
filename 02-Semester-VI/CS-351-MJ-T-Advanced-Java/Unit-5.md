---
title: "Spring Boot and REST API"
subject: "Advanced Java"
subject_code: "CS-351-MJ-T"
semester: VI
unit: 5
hours: 10
type: unit-note
tags: [semester-vi, advanced-java, spring-boot]
content_status: in-progress
study_status: not-started
---

# Chapter 5 — Spring Boot and REST API

## Chapter overview

A JDBC/Servlet program can handle requests and store data, but manually constructing every dependency, configuring a server and mapping database rows becomes repetitive. Spring manages application objects, Spring Boot configures common defaults, Spring MVC routes HTTP, and Spring Data JPA maps repository operations to persistence. The official chapter has **10 hours and sections 5.1–5.7**.

## Learning objectives and prerequisites

Revise Java classes/interfaces, dependency injection by constructor, HTTP GET/POST/status codes, SQL tables and JDBC (Chapters 3–4). By the end, explain IoC without circular definitions, trace an HTTP request through MVC, build a small JPA-backed REST endpoint and distinguish framework, Boot, MVC and JPA.

## Official syllabus checklist

- [ ] 5.1 Spring framework
- [ ] 5.2 Spring modules
- [ ] 5.3 Inversion of Control and container types
- [ ] 5.4 Spring Boot basics
- [ ] 5.5 Spring Boot MVC fundamentals
- [ ] 5.6 Spring Boot with database and Data JPA
- [ ] 5.7 Spring Boot REST API

## 5.1 Introduction of Spring framework

Suppose `StudentController` needs a `StudentRepository`. Without a framework, controller code might create a repository and its database connection directly. This tangles request logic with construction and makes testing difficult. **Spring Framework** is a Java application framework whose container creates and wires application objects called **beans**. The controller declares what it needs; configuration and the container provide it.

This does not remove the need to design interfaces, validate requests or handle errors. Spring manages object assembly; your code still decides business behavior.

## 5.2 Spring Framework Modules

Spring is modular. **Core container** manages beans and dependency injection. **Spring MVC** maps web requests to controllers and responses. **Data access/transaction integration** helps coordinate persistence. **Testing support** helps run unit and integration tests with the container. **Spring Data JPA** is a related Spring project that supplies repository abstractions; **JPA** is the Java persistence specification, commonly implemented by Hibernate. This distinction matters: Spring Boot is not itself an ORM, and Hibernate is not the official title of this chapter.

## 5.3 Inversion of Control, Types Ioc Containers

**Inversion of Control (IoC)** means construction and assembly of dependencies is controlled by a container rather than each consumer creating its collaborators. **Dependency injection (DI)** is a common way to achieve this. With constructor injection, a required dependency is explicit and can be replaced in a test:

```java
final class StudentService {
    private final StudentRepository repository;
    StudentService(StudentRepository repository) {
        this.repository = repository;
    }
}
```

The snippet illustrates the idea; `StudentRepository` is defined in the complete example below. The container calls the constructor with an appropriate bean. If two beans have the same required type, the choice must be made explicit; if no bean exists, startup fails rather than silently constructing one.

The syllabus's “types of IoC containers” are **BeanFactory** (basic bean factory contract) and **ApplicationContext** (richer context, commonly used in applications). `ApplicationContext` builds on the bean factory functionality and offers facilities such as events and resource handling. Do not call constructor versus setter injection “types of containers”; those are injection styles.

## 5.4 Spring Boot Basics

**Spring Boot** supplies conventions, dependency starters, auto-configuration and an embedded server for common application setups. `@SpringBootApplication` combines configuration, component scanning and auto-configuration; place the main class in a root package so controllers and repositories in subpackages are discovered. Auto-configuration responds to dependencies and properties on the classpath; it is not a guarantee that any arbitrary library is configured correctly.

**Consistent example stack:** Java 17, Maven 3.6.3+, Spring Boot **3.5.16**, Spring Web, Spring Data JPA, Validation and H2. Spring Boot 3.5 uses `jakarta.*` packages for persistence/validation, matching modern Jakarta Servlet/JSP APIs. The syllabus does not prescribe a framework release. To set up, generate a Maven/Java project from [Spring Initializr](https://start.spring.io/) with these four dependencies, package `com.example.students`, and run `./mvnw spring-boot:run`. The generated POM pins the Boot version; check it is 3.5.16 for this example. No external database is needed for the H2 learning exercise.

## 5.5 Spring Boot MVC Fundamentals

**Model–View–Controller (MVC)** separates data/business state, request handling, and presentation. A browser request reaches a servlet dispatcher, which selects a controller method using the URL and HTTP method. The controller calls a service/repository and returns a view name for server-rendered HTML or a value to serialize. `@Controller` commonly serves views; `@RestController` writes response data (usually JSON), combining `@Controller` and response-body behavior.

For `GET /students/7`, the dispatcher routes to the controller, the repository fetches ID 7, and the controller returns `200` with JSON or `404` if absent. A missing record is not a successful empty Student object. MVC concerns HTTP routing; persistence is a separate layer.

## 5.6 Spring Boot with Database and Data JPA

JDBC lets you write SQL explicitly. **JPA** maps Java entities and relationships to relational storage; Spring Data JPA supplies repository interfaces whose common operations are implemented for you. Hibernate is often the JPA provider. This reduces boilerplate, but entities, queries, transactions and migrations still need careful design.

Create `src/main/java/com/example/students/Student.java`:

```java
package com.example.students;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;

@Entity
public class Student {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String name;

    protected Student() {} // JPA constructor

    public Student(String name) { this.name = name; }
    public Long getId() { return id; }
    public String getName() { return name; }
}
```

Create `StudentRepository.java` in the same package:

```java
package com.example.students;

import org.springframework.data.jpa.repository.JpaRepository;

public interface StudentRepository extends JpaRepository<Student, Long> {}
```

The entity maps to a table and `JpaRepository` offers `save`, `findById` and `findAll`. The generated ID is absent until persistence assigns it. H2 is an **in-memory** demonstration database: records disappear on restart. Add `src/main/resources/application.properties`:

```properties
spring.datasource.url=jdbc:h2:mem:students
spring.jpa.hibernate.ddl-auto=create-drop
```

`create-drop` is for this disposable exercise. It is destructive for persistent data; production requires managed schema migrations, persistent credentials and access controls.

## 5.7 Spring Boot — REST API

A **REST-style API** exposes resources through URLs and uses HTTP methods/status codes deliberately. `GET` retrieves, `POST` creates; a successful create should return a useful representation and `201 Created`. REST is not merely “return JSON from any endpoint.” Build the remaining classes in the same package.

`StudentsApplication.java`:

```java
package com.example.students;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class StudentsApplication {
    public static void main(String[] args) {
        SpringApplication.run(StudentsApplication.class, args);
    }
}
```

`StudentController.java`:

```java
package com.example.students;

import java.net.URI;
import java.util.List;
import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/students")
public class StudentController {
    private final StudentRepository repository;

    public StudentController(StudentRepository repository) {
        this.repository = repository;
    }

    public record NewStudent(@NotBlank String name) {}

    @GetMapping
    public List<Student> all() {
        return repository.findAll();
    }

    @GetMapping("/{id}")
    public ResponseEntity<Student> one(@PathVariable Long id) {
        return repository.findById(id)
            .map(ResponseEntity::ok)
            .orElseGet(() -> ResponseEntity.notFound().build());
    }

    @PostMapping
    public ResponseEntity<Student> create(@Valid @RequestBody NewStudent input) {
        Student saved = repository.save(new Student(input.name().trim()));
        return ResponseEntity.created(URI.create("/students/" + saved.getId()))
            .body(saved);
    }
}
```

**Execution flow:** `POST /students` JSON is deserialized into `NewStudent`; `@NotBlank` rejects blank names; the controller trims and saves an entity; JPA issues an insert; the response includes its ID and a Location header. `GET /students/1` calls `findById` and distinguishes found versus missing. With the app running, try:

```bash
curl -i -H 'Content-Type: application/json' -d '{"name":"Asha"}' http://localhost:8080/students
curl -i http://localhost:8080/students/1
curl -i http://localhost:8080/students/999
```

Expected statuses on a fresh run: 201, 200, 404. The first response contains an ID and name `Asha`; an empty name should return 400. The actual IDs depend on database state. **This example was reviewed against Spring's documentation but has not been built or executed here.** It has no authentication, pagination or durable database and is only a learning example. Do not expose it as a production student system.

## Common mistakes, practice and mastery

Do not confuse Spring Framework with Spring Boot, BeanFactory with constructor injection, or JPA with Hibernate. Do not return `200` for a missing resource, accept blank names, or use `create-drop` on important data. Practice: add `DELETE /students/{id}` with 204 when deleted and 404 when absent; test repeated deletion. Explain why data disappears on restart. You have mastered the chapter when you can trace one request from HTTP routing through JPA to a response and explain every bean the container supplies.

## References and navigation

[Spring IoC container](https://docs.spring.io/spring-framework/reference/6.2/core/beans/introduction.html) · [Spring Boot 3.5 requirements](https://docs.spring.io/spring-boot/3.5/system-requirements.html) · [Spring MVC](https://docs.spring.io/spring-boot/3.5/reference/web/servlet.html) · [Spring REST guide](https://spring.io/guides/gs/rest-service/) · [Spring Data JPA guide](https://spring.io/guides/gs/accessing-data-jpa/). [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-4|Previous]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Syllabus|Official syllabus]] · [[08-Resources/Advanced-Java-Previous-ORM-Hibernate-Notes-Supplementary|Earlier ORM notes (unreviewed)]]
