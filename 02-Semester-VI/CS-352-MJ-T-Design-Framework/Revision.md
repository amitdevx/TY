---
title: "Design Framework — quick revision"
subject: "Design Framework"
subject_code: "CS-352-MJ-T"
semester: VI
type: revision
content_status: in-progress
study_status: not-started
tags: [semester-vi, angular, revision]
---

# Design Framework — quick revision

This page recalls material taught in [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Syllabus|the official syllabus]] and the five chapter notes. It is for review after studying the explanations; no question here is certified as a previous-year question.

## Chapter 1 — Introduction to Angular

Angular builds a single-page application from components, templates, services and a router. A browser initially loads the application; later client-side navigation changes the view without requesting a new full HTML page. The server still supplies data and must authorize requests. AngularJS 1.x uses controllers and scopes; modern Angular uses components and TypeScript. TypeScript types help check code before execution but disappear from emitted JavaScript. A class describes behavior, an interface describes a type contract, a module exports/imports code, and a decorator supplies Angular metadata. Revisit [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-1|Chapter 1]].

## Chapter 2 — Components and Data Bindings

A component has a class, template and metadata. Data flows into a child through an input; events flow outward through an output or callback. Interpolation `{{ expression }}` and property binding `[disabled]="condition"` carry component data to the view; event binding `(click)="save()"` carries user action to the class. `[(ngModel)]` combines input and output conventions for two-way form binding and requires `FormsModule`. `ngOnChanges` responds to changed inputs, `ngOnInit` runs once after initial input setup, and `ngOnDestroy` releases resources. In new templates `@if` and `@for` are available; `*ngIf` and `*ngFor` are the traditional structural directives in the syllabus. Pipes format displayed values; they do not persist changed source data. Revisit [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-2|Chapter 2]].

## Chapter 3 — Angular Routing

A route maps a URL path to a component or lazy-loaded feature. `router-outlet` displays the selected view, while `routerLink` navigates. A parameter such as `:id` is read from the activated route. Put the empty/default route before a wildcard `**` route and use an explicit 404 component. Child routes render in a child outlet. `CanActivate` and `CanDeactivate` affect navigation, but the backend must enforce authorization. Lazy loading defers a feature until requested; preloading fetches selected lazy routes after initial navigation. `PreloadAllModules` and custom preloading policies are distinct. The official `RouterModule`/lazy NgModule language describes traditional apps; the current standalone style uses `provideRouter` and lazy route/component functions. Revisit [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-3|Chapter 3]].

## Chapter 4 — Services and Dependency Injection

A service centralizes shared behavior such as HTTP calls. The injector creates or supplies a dependency when a component or another service requests it. `providedIn: 'root'` provides one application-level instance in the root injector; a component-level provider creates an instance in that component's injector subtree. `InjectionToken` identifies dependencies that have no class token, such as configuration. `HttpClient` returns an Observable; an HTTP request is sent when subscribed to (directly or through an Angular facility such as the async pipe). In standalone setup, `provideHttpClient()` registers HTTP support; `HttpClientModule` belongs to older NgModule examples. Revisit [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-4|Chapter 4]].

## Chapter 5 — Forms and Validation

A template-driven form builds its model through directives such as `ngModel` and `ngModelGroup`; a reactive form declares `FormGroup` and `FormControl` in TypeScript. Both expose state such as valid, invalid, touched and dirty. Built-in validators include required, email and minimum length; a custom validator returns `null` when valid or an error object when invalid. Dynamic reactive forms add or remove controls from the model as requirements change. Show a message after interaction or submission and for the specific error key, such as `required`; server validation is still necessary. The PDF prints `ngGroup`; Angular's actual template-driven grouping directive is `ngModelGroup`. Revisit [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-5|Chapter 5]].

## Rapid recall and common mistakes

1. Trace click → handler → state update → Angular render → DOM change.
2. Explain why a route guard cannot secure an API.
3. Explain why adding a reactive control only to HTML does not update the form model.
4. Compare root and component provider scope.
5. Name the actual grouping directive when the printed syllabus says `ngGroup`.

Avoid treating AngularJS and Angular as interchangeable, importing only `RouterModule` in a standalone example, assuming every Observable emits repeatedly, or using a browser validator as the sole security check.

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Overview|Overview]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Important-Questions|Practice questions]]
