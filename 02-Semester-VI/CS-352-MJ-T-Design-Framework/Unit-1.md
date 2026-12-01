---
title: "Introduction to Angular"
subject: "Design Framework"
subject_code: "CS-352-MJ-T"
semester: VI
unit: 1
hours: 4
type: unit-note
tags: [semester-vi, angular, typescript]
content_status: in-progress
study_status: not-started
---

# Chapter 1 — Introduction to Angular

## Chapter overview and motivation

A web application can grow from one page into many screens with shared navigation, state and remote data. Angular gives a structured way to build those screens as components, connect them to services, and update the displayed page when data changes. This four-hour chapter follows official 1.1–1.3 (SPPU PDF pp. 53–54) and establishes the TypeScript vocabulary needed for later chapters.

You know JavaScript and React; use that background to compare components and typed data, but learn Angular's template, dependency injection and router rules on their own terms. The old introductory note is preserved as [[08-Resources/Design-Framework-Previous-Introduction-Notes-Supplementary|unreviewed supplementary material]].

## Prerequisites, objectives and official checklist

Revise JavaScript variables, functions, ES modules, objects, DOM events and promises. You should be able to explain Angular's rendering/data flow, distinguish Angular from AngularJS, write a small typed model, and justify where component, service and template responsibilities belong.

- [ ] 1.1 Introduction to Angular Framework: 1.1.1 features/architecture, 1.1.2 SPA concepts, 1.1.3 Angular versus AngularJS
- [ ] 1.2 TypeScript Fundamentals: 1.2.1 data types/classes/interfaces; 1.2.2 functions/arrow functions; 1.2.2 modules/decorators (the PDF repeats the number)
- [ ] 1.3 Angular Design Philosophy: 1.3.1 component reusability; 1.3.2 maintainable structure; 1.3.3 separation of concerns

## 1.1 Introduction to Angular Framework

Angular is a TypeScript-based framework for building web user interfaces. You define component classes and templates; Angular creates and updates DOM nodes from those templates. A template binding connects displayed text or a DOM property to component data. Events flow back from the page to component methods. Services can provide reusable work; the router chooses which view appears for a URL. The CLI generates and builds projects. These are cooperating parts, not a requirement that every app have every possible feature.

### 1.1.1 Angular features and architecture

```mermaid
flowchart LR
  U[User event] --> C[Component state and methods]
  S[Service or API data] --> C
  C --> T[Template bindings]
  T --> D[Rendered DOM]
  D --> U
```

For a counter, a click event invokes `increment()` in a component; the method changes `count`; Angular checks/updates the `{{ count }}` binding; the browser shows the new number. The HTML template does not need to rebuild the whole page manually. With a **signal** such as `count = signal(0)`, Angular can track template reads and update the dependent view when `count.set(...)` changes it. Signals are a modern state primitive, not a replacement for understanding ordinary component fields or two-way form binding in later chapters.

Modern Angular components are **standalone by default** and declare template dependencies in the component's `imports`. Older projects use `NgModule` declarations/imports/providers and often bootstrap `AppModule`. NgModule concepts remain useful for reading legacy applications and the official syllabus's RouterModule/lazy-module wording, but they are not the only Angular architecture. AngularJS (version 1.x) is a separate older framework.

### 1.1.2 SPA concepts

A **single-page application (SPA)** usually loads a browser document once and uses client-side navigation to replace visible views. Angular's router can change `/students` to `/students/42`, update browser history and render a detail component inside an outlet. The server may still deliver JSON data to that component. Direct refresh of `/students/42` needs the web server to serve the app entry page for that path. A SPA is not inherently fast, accessible or search-friendly; outcomes depend on code splitting, data fetching, server rendering and design. Angular also supports server rendering when appropriate.

Compare two traces. Traditional full navigation: click link → browser requests another HTML document → browser loads it. Typical Angular client navigation: click a `routerLink` → router matches route → target component renders in the existing document, optionally requesting API data. The latter still uses network calls for code chunks and data.

### 1.1.3 Angular versus AngularJS

| Aspect | AngularJS (1.x) | Modern Angular |
|---|---|---|
| Main structure | Controllers, scopes, directives | Components, templates, services, router |
| Language style | JavaScript-centric | TypeScript-first tooling |
| Change handling | Digest/watch model | Angular rendering/change detection with modern signals available |
| Compatibility | Older framework | Rewritten framework with different APIs |

An AngularJS controller or `ng-repeat` example cannot simply be pasted into a modern Angular standalone component. When reading documentation, check its framework and version. The comparison explains lineage; it does not imply that an AngularJS app automatically upgrades to Angular.

## 1.2 TypeScript Fundamentals

TypeScript adds compile-time type checking to JavaScript source. Its type annotations are erased from emitted JavaScript, so `interface Student` alone cannot validate JSON received at runtime. A type error can be caught before running, but valid TypeScript can still contain incorrect business logic.

### 1.2.1 Data types, classes and interfaces

```typescript
interface Student {
  id: number;
  name: string;
  email?: string; // optional property
}

class StudentLabel {
  constructor(private readonly prefix: string) {}
  text(student: Student): string {
    return `${this.prefix}: ${student.name}`;
  }
}

const asha: Student = { id: 1, name: 'Asha' };
const label = new StudentLabel('Learner');
console.log(label.text(asha)); // Learner: Asha
```

`number`, `string`, `boolean` and arrays such as `Student[]` describe values. `email?` may be absent. The interface specifies a structural contract; it has no runtime constructor. The class supplies executable behavior. `readonly` prevents assignment through the TypeScript type checker but is not a security mechanism. If an API sends `{id:'one'}`, TypeScript's declared `Student` return type does not repair the runtime value.

### 1.2.2 Functions and arrow functions

```typescript
function isPassing(mark: number): boolean { return mark >= 40; }
const names = (students: Student[]): string[] =>
  students.map(student => student.name);
```

Parameters and return values have types. The arrow callback receives each student and returns its name. Its lexical `this` behavior differs from a normal function, which matters when callbacks use component instance members. Test boundaries: `isPassing(39)` is false and `isPassing(40)` is true. A numeric value outside 0–100 is still accepted by this function; validation is a separate rule.

### 1.2.2 Modules and decorators (repeated official number)

A TypeScript **module** is a file with `export`/`import`. For example, `export interface Student { ... }` in `student.ts` and `import { Student } from './student';` in another file. Named imports must match exported names, and TypeScript may erase type-only imports. This ES-module idea is different from Angular's older `NgModule` class.

An Angular decorator supplies metadata to the framework:

```typescript
import { Component } from '@angular/core';

@Component({
  selector: 'app-greeting',
  standalone: true,
  template: '<p>Hello, {{ name }}!</p>'
})
export class GreetingComponent { name = 'Asha'; }
```

`@Component` marks the class as a component and gives a selector/template. Angular compiles that metadata with the class; `{{ name }}` reads the class field and displays `Hello, Asha!`. This snippet assumes Angular project setup and is **reviewed, not compiled here**. A plain JavaScript class with the same field does not become an Angular component without Angular metadata/bootstrap.

## 1.3 Angular Design Philosophy

### 1.3.1 Component reusability

A component bundles a view and its local behavior. A `StudentCard` can receive a student as input and display one record in a list or detail view. Reuse is useful when the same visual behavior appears in multiple places; making a one-off paragraph a component adds little value. Inputs carry data into a child; outputs/events carry user actions outward. A service is usually better for shared data fetching than placing the same HTTP call in every card.

### 1.3.2 Maintainable application structure

Organize by coherent features (e.g., `students/` containing list/detail components and a service) so related files can be found together. Give components narrow jobs, keep public input/output contracts clear, and keep API error handling deliberate. Angular CLI generation helps create consistent files, but folder naming alone does not guarantee maintainability. Later chapters show routing and DI as the app grows.

### 1.3.3 Separation of concerns

The **template** declares UI bindings; the **component** holds view state and event handling; a **service** handles reusable data/application work; an **API/server** validates and authorizes persistent operations. A counter can live entirely in a component. A student search that needs remote records belongs across component → service → API. This separation lets you test logic without rendering every screen and avoids duplicated database/API code in view classes.

## Solved example, mistakes and practice

**Trace:** In `GreetingComponent`, change `name` to `Bela`. The template binding reads the new field and displays `Hello, Bela!`. If you instead change a field in an unrelated service that the template never reads, the greeting does not change automatically. A binding must connect the source to the view. A signal read directly in a template or a service value copied into component state supplies that connection when updated correctly.

Do not call AngularJS `ng-repeat` a modern Angular directive; do not treat `NgModule` as obligatory in a new standalone project; do not assume TypeScript interfaces validate runtime API data; and do not equate client-side navigation with zero network traffic.

**Practice:** (1) Draw the flow from button click to displayed counter. (2) Define a `Course` interface with optional credits and write a `courseTitle` function. (3) Explain what happens on direct refresh of `/courses/7` if a deployment server only serves `/index.html` at `/`. (4) Decide whether a repeated student-fetch call belongs in a component or service and justify your choice.

> [!question]- Check your reasoning
> (3) The server may return 404 before Angular starts unless configured to serve the app entry page for deep routes. (4) A shared service avoids duplicated fetching/error policy; the component still owns loading/display state.

## Quick revision, references and navigation

Angular: component class + template + bindings; services supply shared work; router selects views. SPA navigation updates views in one loaded document but may make API requests. TypeScript types disappear at runtime. `interface` describes shape; class supplies behavior; ES modules use `import`/`export`; `@Component` supplies Angular metadata. Standalone is modern default; NgModule remains relevant to older code and syllabus terminology.

- [ ] I can explain each arrow in the user-event → component → template → DOM diagram.
- [ ] I can distinguish Angular, AngularJS, ES modules and NgModules.
- [ ] I can choose component versus service responsibility for a new feature.

- SPPU, *T.Y.B.Sc. (Computer Science), NEP CBCS 2026–27*, PDF pp. 53–54.
- [Angular component anatomy](https://angular.dev/guide/components).
- [Angular template binding](https://angular.dev/guide/templates/binding).
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/).

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-2|Next chapter]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Overview|Overview]]
