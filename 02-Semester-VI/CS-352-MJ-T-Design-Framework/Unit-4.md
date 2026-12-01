---
title: "Services and Dependency Injection"
subject: "Design Framework"
subject_code: "CS-352-MJ-T"
semester: VI
unit: 4
hours: 6
type: unit-note
tags: [semester-vi, angular, services, dependency-injection]
content_status: in-progress
study_status: not-started
---

# Chapter 4 — Services and Dependency Injection

## Chapter overview and motivation

A component should decide *what to display* and respond to UI events. If several components each fetch students and each repeats URL handling, errors and sorting, updates become inconsistent. A **service** holds reusable work. **Dependency injection (DI)** lets Angular create and supply that service where needed. This chapter follows official 4.1–4.3 (SPPU PDF p. 55) with standalone Angular examples and clear notes about the older NgModule arrangement.

## Prerequisites, learning objectives and checklist

Revise TypeScript classes/interfaces and Angular components in [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-1|Chapter 1]] and [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-2|Chapter 2]]. Know what a REST GET request and JSON response are. After studying, you should trace component → injector → service → `HttpClient` → API → component state, explain provider scope and token resolution, and write a small service that handles success/error outcomes.

- [ ] 4.1 Introduction to Services: 4.1.1 creating a service; 4.1.2 built-in HTTP, routing and form services (PDF prints “From Services”)
- [ ] 4.2 Dependency Injection: 4.2.1 core ideas; 4.2.2 need; 4.2.3 benefits; 4.2.4 Angular framework; 4.2.5 providing dependencies; 4.2.6 injection tokens; 4.2.7 DI decorators
- [ ] 4.3 Providers: 4.3.1 types of providers; 4.3.2 RESTful services with DI

## 4.1 Introduction to Services

A service is usually an `@Injectable` TypeScript class that carries a focused responsibility: loading records, formatting rules, or coordinating application state. A component uses it through DI instead of constructing it with `new`. The service may be shared or scoped depending on where it is provided. Calling every class a service is unnecessary; use one when work is reused, needs a clear owner, or depends on another injectable facility.

```mermaid
flowchart LR
  A[Student list component] --> C[StudentService]
  B[Student detail component] --> C
  C --> D[HttpClient]
  D --> E[REST API]
```

The diagram means both components ask one service for student data. The service still needs its own error handling policy; sharing a class does not automatically make requests or data correct.

### 4.1.1 Creating a Service

Run `ng generate service student` in an Angular project, or create the file manually. The following small service needs no HTTP setup and shows the dependency clearly:

```typescript
import { Injectable } from '@angular/core';

export interface Student { id: number; name: string; }

@Injectable({ providedIn: 'root' })
export class StudentStore {
  private readonly students: Student[] = [{ id: 1, name: 'Asha' }];

  find(id: number): Student | undefined {
    return this.students.find(student => student.id === id);
  }
}
```

A component can write `private store = inject(StudentStore);` in a field initializer (import `inject` from `@angular/core`). Angular resolves `StudentStore` from the app's root injector because of `providedIn: 'root'`. `find(1)` returns Asha; `find(2)` returns `undefined`, so the caller must handle missing data. The array is illustrative in-memory data, not a completed lab submission.

### 4.1.2 Built-in services: HTTP, routing and forms

`HttpClient` constructs HTTP requests and returns Observables; `Router` navigates between routes; `ActivatedRoute` exposes current route information. Angular forms provide `FormBuilder` for constructing reactive controls. These are different responsibilities: a service wrapping HTTP should not navigate merely because a request failed unless the app deliberately assigns it that policy.

For standalone app configuration, `provideHttpClient()` in `app.config.ts` explicitly configures HTTP. Angular v21+ documentation says HttpClient can be available for injection by default, but explicit configuration remains useful for features such as interceptors. Older NgModule applications may use `HttpClientModule`; current Angular documentation marks that module API deprecated in favor of `provideHttpClient`. `RouterModule.forRoot` similarly describes the traditional routing setup; see [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-3|Chapter 3]].

## 4.2 Dependency Injection

### 4.2.1 Core concepts in DI

A **dependency** is an object a class needs to do its job. An **injection token** identifies what is requested. A **provider** tells Angular how to create or retrieve the value. An **injector** looks up that provider, creates the value if needed, and passes it to the requester. Example: `StudentApi` needs `HttpClient`; Angular uses the `HttpClient` token/provider rather than requiring `StudentApi` to call `new HttpClient(...)`.

```text
component asks for StudentApi
  → injector finds StudentApi provider
  → injector sees StudentApi needs HttpClient
  → injector resolves HttpClient provider
  → constructs/returns StudentApi
```

`inject(Token)` works only in an injection context, such as a constructor, field initializer or provider factory. Calling it later from an arbitrary click callback is an error; capture the injected service in a field first.

### 4.2.2 Need for DI in modern applications

Without DI, `new StudentApi(new HttpClient(...))` couples a component to construction details and makes tests harder. `HttpClient` itself needs framework configuration. DI centralizes wiring so a component states *what it needs* while the injector decides *how it is supplied*. A test can provide a fake service; a route can provide a scoped version. DI does not replace input validation or server access control.

### 4.2.3 Benefits of DI

DI makes dependencies explicit, supports focused tests, and lets a shared instance serve multiple consumers. Its **scope** matters. A root provider is typically one instance for the application injector; a component provider yields a separate instance for each component instance and its descendants. If a service stores a counter, placing it in `providers: [CounterService]` on two sibling components means they see different counters. Do not assume every service is globally singleton.

### 4.2.4 Angular DI framework

Angular uses a hierarchy of injectors. Resolution begins at the requesting element/route context and searches upward through suitable parents. The nearest provider for a token wins; if none is found, Angular reports a missing-provider error unless the lookup is optional. Environment injectors cover application/route configuration; element injectors cover components and directives. A diagram that has only “component → module → root” describes an older simplified NgModule view and can miss route-scoped providers.

**Worked trace:** root provides `ThemeService` as `light`; a subtree component provides another `ThemeService` as `dark`. That component and its descendants obtain `dark`; a sibling outside the subtree obtains root `light`. The instances need not be equal. Move the provider to root if shared state is desired.

### 4.2.5 Providing dependencies

The simple class pattern is `@Injectable({ providedIn: 'root' })`. A standalone app can also put providers in `ApplicationConfig.providers`; a route can use `Route.providers`; and a component can use `@Component({ providers: [...] })`. Traditional NgModule code can list providers in `@NgModule`; this is not required for a standalone component. Choose the lowest scope that reflects intended sharing, while avoiding accidental resets as components are recreated.

### 4.2.6 Injection tokens

Interfaces disappear when TypeScript compiles to JavaScript, so `inject(AppConfig)` cannot use a plain interface as a runtime token. Use `InjectionToken<AppConfig>`:

```typescript
import { InjectionToken, inject } from '@angular/core';

export interface AppConfig { apiBaseUrl: string; }
export const APP_CONFIG = new InjectionToken<AppConfig>('app.config');

// In ApplicationConfig.providers:
// { provide: APP_CONFIG, useValue: { apiBaseUrl: '/api' } }

// In an injectable class's field initializer:
// private config = inject(APP_CONFIG);
```

The generic parameter checks types at compile time; the token object provides the runtime identity. Two separately created `InjectionToken('app.config')` objects are not the same token even though their description text matches. Avoid putting secrets into front-end configuration: browser JavaScript is visible to the user.

### 4.2.7 DI decorators

`@Injectable` marks a class for injection and may register `providedIn`. `@Inject(TOKEN)` specifies a token for constructor parameter injection. `@Optional()` returns `null` when absent instead of throwing; code must handle null. `@Self()` restricts lookup to the local injector; `@SkipSelf()` begins at a parent; `@Host()` limits lookup at a host boundary. The equivalent `inject(Token, { optional: true })` options are common in standalone code. Do not use `@Self` for a root-only provider: it deliberately prevents reaching root. Example: a child that writes `inject(ThemeService, { skipSelf: true })` requests a parent's theme even if it has a local override.

## 4.3 Providers

### 4.3.1 Types of providers

A provider associates a token with a value creation rule. For the same token, a nearer provider overrides a farther one.

| Rule | Meaning | Example |
|---|---|---|
| `useClass` | Construct a class for this token | `{ provide: Logger, useClass: ConsoleLogger }` |
| `useValue` | Return an existing constant/object | `{ provide: APP_CONFIG, useValue: { apiBaseUrl: '/api' } }` |
| `useFactory` | Call a function to create the value | `{ provide: Clock, useFactory: () => new Clock() }` |
| `useExisting` | Alias another already provided token | `{ provide: OldLogger, useExisting: Logger }` |

With `useExisting`, both tokens resolve to the *same* provider instance. With a separate `useClass`, another instance may be created. For test doubles, `useValue` can supply a fake with the same methods. The exact class and token definitions must exist; this table illustrates provider forms, not an independent runnable program.

### 4.3.2 Using RESTful services with DI

A browser app should request student data from an API through `HttpClient`, then render success or a controlled error. `HttpClient.get<T>()` returns an Observable; the generic type describes what TypeScript expects but does not validate the JSON at runtime. Subscribing starts the request. The server remains responsible for authentication, authorization and input validation.

The following complete *service and component pair* assumes an Angular standalone project with `provideHttpClient()` in `app.config.ts`, plus a same-origin API at `/api/students` returning JSON arrays. Create the two files shown. This code has been reviewed against Angular documentation but **not compiled or run here**.

`src/app/student-api.ts`:

```typescript
import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface Student { id: number; name: string; }

@Injectable({ providedIn: 'root' })
export class StudentApi {
  private http = inject(HttpClient);

  list(): Observable<Student[]> {
    return this.http.get<Student[]>('/api/students');
  }
}
```

`src/app/student-list.ts`:

```typescript
import { Component, inject, OnInit } from '@angular/core';
import { StudentApi, Student } from './student-api';

@Component({
  selector: 'app-student-list',
  standalone: true,
  template: `
    @if (loading) { <p>Loading...</p> }
    @else if (error) { <p role="alert">{{ error }}</p> }
    @else {
      <ul>@for (student of students; track student.id) {
        <li>{{ student.name }}</li>
      }</ul>
    }
  `
})
export class StudentList implements OnInit {
  private api = inject(StudentApi);
  students: Student[] = [];
  loading = true;
  error = '';

  ngOnInit(): void {
    this.api.list().subscribe({
      next: students => { this.students = students; this.loading = false; },
      error: () => { this.error = 'Could not load students.'; this.loading = false; }
    });
  }
}
```

For response `[{"id":1,"name":"Asha"}]`, the expected page shows Asha. For an HTTP error, it shows a controlled message, not the raw server exception. HttpClient request Observables usually complete after one response; for long-lived streams use explicit cleanup. Template interpolation escapes text in ordinary text context; never bypass Angular sanitization to render arbitrary HTML. A real API should validate its response shape before relying on fields, and mutations need separate POST/PUT/DELETE methods with error handling and appropriate authorization.

**Execution steps:** Install a Node version compatible with the chosen Angular release, create a standalone Angular project with the CLI, add `provideHttpClient()` to the app's providers, add these two files, render `<app-student-list />` from the root component, and serve a same-origin `/api/students` endpoint or configure a development proxy. `ng serve` starts the app; inspect Network tab to see request/status/body. Without that endpoint, an HTTP error message is the expected outcome. Angular 22 documentation specifies its own Node and TypeScript compatibility; check the official version table before installing.

## Common mistakes, examination answer and practice

- An `InjectionToken` description string is not its identity; import the **same token object** wherever used.
- A `useValue` object in browser code is visible to users; it cannot hold a secret API key.
- Component-scoped providers make new service instances and can reset state.
- `HttpClient.get<Student[]>` does not prove the server returned valid `Student` objects.
- Injecting `Router` into a service does not make navigation a substitute for server authorization.
- Do not present `HttpClientModule` as the only setup on a standalone app.

**Exam-style answer:** Define service, token, provider and injector. Trace one request through the injector hierarchy, compare root and component scope, give all four provider rules, then show a `StudentApi` method returning `Observable<Student[]>`. Explain the subscription success/error branches and the server's separate security role.

**Practice:** (1) Two sibling components each provide `CartService`; predict whether they share cart items. (2) Replace root `APP_CONFIG` with a route-scoped value; explain which descendants receive it. (3) Add `getById(id: number)` using `HttpClient.get<Student>` and a path parameter; validate `id` before calling. (4) Make `StudentList` distinguish an empty array from a failed request.

> [!question]- Check your reasoning
> (1) No, each component instance owns its local provider. (2) The route and its descendants resolve the nearer route provider. (3) Reject non-positive/non-integer IDs before constructing the URL. (4) Empty success means “No students”; an HTTP error means “Could not load students.”

## Quick revision, references and navigation

A service owns reusable work. A token identifies a dependency; a provider says how to create it; an injector resolves it. `providedIn: 'root'` shares one root-scoped instance; component providers isolate instances. `useClass` constructs, `useValue` returns a value, `useFactory` calls a factory, `useExisting` aliases. `HttpClient` returns Observables; subscribe or use an async integration to execute and consume the request.

- [ ] I can predict which provider wins in a hierarchy.
- [ ] I can explain why an interface needs an InjectionToken for runtime injection.
- [ ] I can trace loading, success, error and empty REST outcomes.

- SPPU, *T.Y.B.Sc. (Computer Science), NEP CBCS 2026–27*, PDF p. 55.
- [Angular DI overview](https://angular.dev/guide/di).
- [Angular dependency providers](https://angular.dev/guide/di/defining-dependency-providers).
- [Angular hierarchical DI](https://angular.dev/guide/di/hierarchical-dependency-injection).
- [Angular HttpClient setup](https://angular.dev/guide/http/setup) and [requests](https://angular.dev/guide/http/making-requests).

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-3|Previous chapter]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-5|Next chapter]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Revision|Revision]]
