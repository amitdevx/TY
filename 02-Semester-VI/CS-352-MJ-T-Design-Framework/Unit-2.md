---
title: "Understanding Components & Data Bindings"
subject: "Design Framework"
subject_code: "CS-352-MJ-T"
semester: VI
unit: 2
hours: 7
type: unit-note
tags: [semester-vi, angular, components, data-binding]
content_status: in-progress
study_status: not-started
---

# Chapter 2 — Understanding Components & Data Bindings

## Chapter overview and motivation

A user interface needs a way to turn data into visible text and to turn user actions into state changes. Angular's **component** owns part of the screen, its **template** declares what to render, and **bindings** connect the two. This seven-hour chapter follows official 2.1–2.4 (SPPU PDF p. 54). The examples use standalone Angular; the NgModule syntax found in older projects is explained where the syllabus uses module-era terms. The earlier chapter is preserved as [[08-Resources/Design-Framework-Previous-Components-Binding-Notes-Supplementary|unreviewed supplementary material]].

## Prerequisites, objectives and official checklist

Revise TypeScript classes, functions and modules from [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-1|Chapter 1]], plus HTML elements, DOM properties and browser events. You should be able to create and run a component, trace parent-to-child data flow, predict lifecycle-hook order, distinguish the four bindings, and choose a directive or pipe for a display problem.

- [ ] 2.1 Angular CLI: 2.1.1 `ng new`, `ng generate`, `ng build`, `ng serve`; 2.1.2 project structure
- [ ] 2.2 Components and Templates: 2.2.1 creation/lifecycle (`ngOnInit`, `ngOnChanges`, `ngOnDestroy`); 2.2.2 template syntax
- [ ] 2.3 Data Binding: 2.3.1 interpolation, 2.3.2 property, 2.3.3 event, 2.3.4 two-way
- [ ] 2.4 Directives and Pipes: 2.4.1 structural, 2.4.2 attribute, 2.4.3 built-in pipes

## 2.1 Angular CLI (Angular Command Line Interface)

The CLI creates a project and runs the build tool. Check Angular's official version compatibility table before installing; Angular 22 requires a compatible Node and TypeScript pair. In a terminal with Node/npm installed, run:

```bash
npx @angular/cli@22 new student-ui --routing --style css
cd student-ui
npx ng serve
```

Open the local URL printed by `ng serve`, normally `http://localhost:4200/`. `npx ng generate component student-card` creates a component file set; `npx ng generate service students` creates a service; `npx ng build` produces an optimized output directory for deployment. CLI flags and generated filenames can vary by version/options, so inspect the created project rather than memorizing a fixed tree. `ng serve` is a development server, not a production deployment.

### 2.1.1 Commands in context

`ng new` creates the workspace; `ng generate` adds an artifact within it; `ng serve` rebuilds and serves during development; `ng build` writes deployable assets. If `ng` is not found after `cd`, use `npx ng` to invoke the project's local CLI. If a build fails, read the first relevant compiler error (often a missing import or template binding), fix it, and rerun. These commands were **not run here** because the Angular CLI/project dependencies are not installed in this repository.

### 2.1.2 Project structure

A generated standalone app commonly has `src/main.ts` to bootstrap, `src/app/app.config.ts` for providers, `src/app/app.routes.ts` for routes, and component `.ts`/template/style files under `src/app/`. `package.json` declares scripts and dependencies; `angular.json` configures build projects. An older NgModule project may have `app.module.ts` instead of the standalone bootstrap/configuration. `assets`/public files serve static content, while `dist` is generated build output. The structure supports locating responsibilities; changing a file name requires updating its imports.

## 2.2 Components and Templates

A component is a TypeScript class plus `@Component` metadata (selector, template and optional styles). Angular instantiates the class, evaluates its template bindings, and renders DOM. The template sees the component's public fields and methods. A service is injected when the component needs reusable work. A parent component places a child selector in its own template; the child becomes a distinct component instance with its own state.

### 2.2.1 Creating components and lifecycle hooks

Create `src/app/counter.ts` in a standalone Angular project:

```typescript
import { Component, Input, OnChanges, OnDestroy, OnInit,
         SimpleChanges } from '@angular/core';

@Component({
  selector: 'app-counter',
  standalone: true,
  template: `
    <h2>{{ title }}</h2>
    <p>Count: {{ count }}</p>
    <button type="button" [disabled]="count >= limit"
            (click)="increment()">Add</button>
  `
})
export class CounterComponent implements OnChanges, OnInit, OnDestroy {
  @Input() title = 'Counter';
  @Input() limit = 3;
  count = 0;

  ngOnChanges(changes: SimpleChanges): void {
    if (changes['limit'] && this.count > this.limit) this.count = this.limit;
  }
  ngOnInit(): void { console.log('Initial limit:', this.limit); }
  increment(): void { if (this.count < this.limit) this.count++; }
  ngOnDestroy(): void { console.log('Counter removed'); }
}
```

In a parent standalone component's `imports: [CounterComponent]`, the template can render `<app-counter title="Votes" [limit]="5" />`. The parent passes two inputs. `ngOnChanges` runs when an input changes and its first call runs **before** `ngOnInit`; `ngOnInit` runs once after initial inputs are set; `ngOnDestroy` runs once just before Angular destroys the component. Clicking Add changes the local count, while the `disabled` property stops further clicks at the limit; the method's own guard is still needed for programmatic calls. A parent can change `[limit]` to 2, triggering `ngOnChanges` to clamp a higher count. Do not rely on exact console log order across unrelated child components.

For a truly reusable child, use an output to report actions to the parent instead of reaching into the parent's fields. Modern Angular offers `input()`/`output()` APIs and signals; `@Input()` is retained here because it makes the syllabus's `ngOnChanges` behavior explicit. A new standalone component's `imports` lists the directives/components/pipes used by its template; older `standalone: false` components belong to an NgModule's declarations.

### 2.2.2 Template syntax

Templates combine ordinary HTML with Angular expressions/directives. `{{ count }}` evaluates an expression and writes escaped text. `[disabled]="count >= limit"` binds a **DOM property** to a Boolean. `(click)="increment()"` listens for an event. `@if (error) { ... }` and `@for (item of items; track item.id) { ... }` control whether/how elements are created. A template expression is not an arbitrary TypeScript program: avoid side effects and expensive method calls during rendering. Angular can reevaluate bindings as state changes; signals allow it to track template reads more precisely. Interpolation does not make arbitrary HTML safe to inject with `innerHTML`.

**Trace:** with `count=2`, `limit=3`, the paragraph shows `Count: 2` and button is enabled. One click calls `increment`, sets `count=3`, then Angular updates the text and disabled property. Another click from a disabled browser button does not call the handler; the method guard also prevents count > 3 if invoked elsewhere.

## 2.3 Data Binding

A binding connects a source value to the rendered view or an event to class logic. Angular does not need manual `document.querySelector` for these common cases. The direction matters:

```text
component → view: interpolation, property binding
view event → component: event binding
two-way: value down + change event up
```

### 2.3.1 Interpolation

`<p>{{ student.name }}</p>` renders a component field as text. If `student.name` changes and Angular observes/checks that state, the displayed text updates. Interpolation is for text; use property binding when you need an actual Boolean, object or DOM property value. An undefined `student` would fail when reading `.name`; initialize data or use a guarded/optional expression.

### 2.3.2 Property binding

`<button [disabled]="saving">Save</button>` sets a Boolean DOM property. Writing `disabled="false"` in plain HTML still leaves the Boolean attribute present, so the button is disabled; binding is different. `<img [src]="photoUrl" alt="Student">` sets `src` from state. Angular sanitizes certain URL/property contexts; do not bypass it. For HTML attributes without corresponding properties, Angular supports `[attr.aria-label]="label"`.

### 2.3.3 Event binding

`<button (click)="save()">Save</button>` calls `save` on click. A handler can receive `$event`: `<input (input)="onInput($event)">`. The `$event` type is an Event; its target needs appropriate narrowing/casting to read `.value`. A component can update state and Angular reflects it in bindings. Avoid calling an API on every keystroke without considering validation/debouncing.

### 2.3.4 Two-way binding

A text input needs both directions: component value appears in the field, and user typing changes the component. Angular's `[(ngModel)]` combines property and event behavior. Import `FormsModule` in the standalone component's `imports`:

```typescript
import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-name-editor',
  standalone: true,
  imports: [FormsModule],
  template: '<input [(ngModel)]="name"><p>Hello, {{ name }}</p>'
})
export class NameEditorComponent { name = 'Asha'; }
```

Initial text is Asha; typing Bela updates `name` and the paragraph. Inside a template-driven `<form>`, add a `name` attribute (or mark control standalone) so NgModel can register with the form. Reactive forms in [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-5|Chapter 5]] use `FormControl`/`formControlName` instead of using `ngModel` as their main source of state. Modern component two-way binding may use a `model()` input; that is a related but distinct API.

## 2.4 Directives and Pipes

A **directive** changes element behavior/appearance or controls a view. A **pipe** transforms a value for display. Both must be available in the component's imports (or a containing NgModule's imports/exports). Do not confuse a pipe with changing the underlying value: `date` formats what the template shows; it does not rewrite the original Date object.

### 2.4.1 Structural directives

`*ngIf` and `*ngFor` are the traditional structural directives from `CommonModule` (or imported individually); they create/remove embedded views. Current Angular also supports built-in `@if`/`@for` control-flow blocks, which do not require importing `NgIf`/`NgFor`. Example: `@if (students.length === 0) { <p>No students</p> } @else { @for (s of students; track s.id) { <p>{{ s.name }}</p> } }`. The `track` expression helps Angular associate DOM nodes with records; a stable ID is better than array index if items reorder. Structural creation/removal affects child lifecycle: `ngOnDestroy` runs when a child view is removed.

### 2.4.2 Attribute directives

Attribute directives change behavior or styling of an existing element rather than creating/removing it. `[ngClass]="{ selected: isSelected }"` applies a class conditionally; `[ngStyle]="{ color: warning ? 'red' : 'black' }"` applies style values. Import `NgClass`/`NgStyle` (or `CommonModule`) in standalone components that use them. Simpler `[class.selected]="isSelected"` or `[style.color]="color"` bindings may be enough. A custom attribute directive can listen to events or set host properties, but should not hide essential application logic.

### 2.4.3 Built-in pipes

`{{ student.name | uppercase }}` displays uppercase without changing `student.name`. `{{ today | date:'dd MMM yyyy' }}` formats a Date; `{{ amount | currency:'INR' }}` formats a numeric amount and currency symbol according to locale behavior. Import `UpperCasePipe`, `DatePipe`, or `CurrencyPipe` in a standalone component's `imports` if its template uses them. Passing `amount='abc'` is not a valid numeric currency input; types and runtime input still matter. Pipes can be chained, but keep formatting readable.

## Solved example, mistakes and practice

For a student search result, keep the fetched array in component state, render `@for` with stable IDs, show an empty message with `@if`, and format a numeric mark with a pipe only for display. The component sends a click action to its service; the service fetches data. Predict three states: loading (no result yet), empty success (valid response with zero records), and error (request failed). They must not all display “No students.”

Common errors: calling a method without importing a used directive/pipe; treating `disabled="false"` as false; forgetting form `name` with `ngModel`; assuming `ngOnInit` runs after every input change; mutating DOM manually while Angular owns the binding; and calling a single change-detection cycle a complete page reload.

**Practice:** (1) Trace the counter at 0, 3 and after lowering its limit to 2. (2) Write a component that displays an empty state or a three-student list. (3) Bind a button's disabled state to `saving || !valid`; explain why a string attribute is inadequate. (4) Explain why a pipe does not validate API data.

> [!question]- Check your reasoning
> (1) At 3 with limit 3 it is disabled; lowering limit to 2 triggers `ngOnChanges` and clamps count to 2. (3) Boolean attribute presence is not the Boolean value false. (4) A pipe formats a value in the view; it does not prove the server returned a valid type.

## Quick revision, references and navigation

CLI: `new`, `generate`, `serve`, `build`. Component = class + `@Component` metadata + template. `ngOnChanges` reacts to inputs (first call before `ngOnInit`); `ngOnInit` once; `ngOnDestroy` on removal. Interpolation/property: data → view; event: view → class; `[(ngModel)]`: both directions with `FormsModule`. Structural directives/control flow create/remove views; attribute directives change existing elements; pipes format display values.

- [ ] I can explain how a click updates a binding and DOM property.
- [ ] I can predict a child hook sequence after input changes and removal.
- [ ] I can use all four bindings without mixing their directions.

- SPPU, *T.Y.B.Sc. (Computer Science), NEP CBCS 2026–27*, PDF p. 54.
- [Angular components](https://angular.dev/guide/components).
- [Angular lifecycle](https://angular.dev/guide/components/lifecycle).
- [Angular template binding](https://angular.dev/guide/templates/binding) and [two-way binding](https://angular.dev/guide/templates/two-way-binding).
- [Angular control flow](https://angular.dev/guide/templates/control-flow).

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-1|Previous chapter]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-3|Next chapter]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Overview|Overview]]
