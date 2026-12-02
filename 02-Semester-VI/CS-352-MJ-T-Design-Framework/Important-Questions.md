---
title: "Design Framework — practice questions with model answers"
subject: "Design Framework"
subject_code: "CS-352-MJ-T"
semester: VI
type: important-questions
content_status: in-progress
study_status: not-started
tags: [semester-vi, angular, practice-questions]
---

# Design Framework — practice questions and model answers

These are **generated practice questions**, selected for syllabus coverage and conceptual importance. The PDF gives 15 internal + 35 university marks but does not establish the question pattern below. Suggested answer lengths are study aids, not official marks. No 2026–27 previous-year paper has been verified.

## Chapter 1 — Introduction to Angular

**Short definition: What is a single-page application?** A SPA loads a client application and changes its displayed view through browser-side navigation. It still makes HTTP requests for data and may use server rendering; “single page” does not mean no server communication. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-1#1.1 Introduction to Angular Framework|1.1]].

**Conceptual comparison: Angular versus AngularJS.** AngularJS 1.x organizes views around scopes/controllers and JavaScript. Modern Angular uses components with TypeScript support and a distinct framework architecture. They are different frameworks, so code and APIs are not interchangeable. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-1#1.1 Introduction to Angular Framework|1.1]].

**Long answer: Why separate components and services?** A component owns a part of the view and responds to user actions. A service holds behavior shared by several components, such as fetching students. This makes the interface easier to reuse and the data operation easier to test. The injector supplies the service, so the component does not construct its dependency manually. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-1#1.3 Angular Design Philosophy|1.3]] and [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-4#4.1 Introduction to Services|4.1]].

## Chapter 2 — Components and Data Bindings

**Diagram question: Trace a button click that updates a list.** `click` event → Angular event binding → component handler → component state changes → Angular checks affected binding → view updates. An input binding carries values into a child; an output carries an event out to its parent. The handler must update state, not directly rewrite the DOM, for the component view to stay coherent. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-2#2.3 Data Binding|2.3]].

**Difference question: Interpolation, property, event and two-way binding.** `{{ name }}` formats a value in template text; `[disabled]="busy"` sets a DOM property; `(click)="save()"` reacts to a DOM event; `[(ngModel)]="name"` combines property and event flow for a form control. `ngModel` needs the forms directives in scope. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-2#2.3 Data Binding|2.3]].

**Conceptual question: What do lifecycle hooks solve?** Input values may change after construction, so `ngOnChanges` can respond to those changes. `ngOnInit` initializes after initial inputs are set. `ngOnDestroy` releases subscriptions or timers when the view disappears. A hook has a specific trigger; do not list them as an arbitrary sequence for every change. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-2#2.2 Components and Templates|2.2]].

## Chapter 3 — Angular Routing

**Long answer: Default, parameter, child and wildcard routes.** A default route handles an empty path, a parameter route such as `students/:id` identifies a particular student, a child route renders inside its parent layout, and a wildcard `**` handles unmatched URLs. The matching order and `pathMatch` choice for redirects matter. A 404 view should explain that no route matched. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-3#3.2 Route Configuration|3.2]] and [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-3#3.3 Advanced Routing Concepts|3.3]].

**Conceptual question: Does a `CanActivate` guard secure data?** No. It controls client navigation, which a user can bypass by calling the API directly. The server must check identity and permissions on every protected request. A `CanDeactivate` guard can warn about unsaved form data. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-3#3.3 Advanced Routing Concepts|3.3]].

**Difference question: Lazy loading versus preloading.** Lazy loading downloads feature code when that route is first needed. Preloading downloads configured lazy routes in the background after initial navigation; `PreloadAllModules` preloads all eligible routes, whereas a custom strategy chooses by route data or other rules. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-3#3.4 Preloading Strategies|3.4]].

## Chapter 4 — Services and Dependency Injection

**Short definition: What is an injection token?** It is a runtime key used by Angular's injector to identify a provider, especially for a value such as an API URL that has no injectable class constructor. The consumer requests the same token to receive the value. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-4#4.2 Dependency Injection|4.2]].

**Long answer: Why choose provider scope carefully?** A root provider shares an application-level service instance. A component provider gives that component subtree its own instance. Choose root scope for shared application data and local scope when a feature needs isolated state; creating a provider in every component can accidentally split data that should be shared. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-4#4.3 Providers|4.3]].

## Chapter 5 — Forms and Validation

**Difference question: Template-driven versus reactive forms.** Template-driven forms create control state mainly from `ngModel` directives in the template. Reactive forms declare controls and groups in the component model and bind the template to them. Both can validate and display errors; reactive forms are especially useful when controls change dynamically. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-5#5.2 Template driven forms|5.2]] and [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-5#5.3 Reactive forms|5.3]].

**Programming/design question: Build a dynamic registration form.** Start with a `FormGroup` containing required name and email controls. When the user selects “company,” add a required company-name `FormControl`; remove it when “individual” is selected. Bind each visible input to an existing model control. On submit, mark controls as touched, check `form.invalid`, display each relevant error key, and send only valid data to the server, which must validate again. The complete pattern appears in [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-5#5.3 Reactive forms|5.3]].

**Viva question: What is `ngGroup`?** The PDF prints that name, but Angular's template-driven group directive is `ngModelGroup`; in reactive forms use `FormGroup` and `formGroupName` as appropriate. See [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-5#5.5 Use of `ngModel` & `ngGroup` (PDF wording)|5.5]].

## Independent practice

1. Draw the injector tree for a root service and a component-scoped service.
2. Explain how to preserve an unsaved form when navigating away.
3. Write a route table for student list, student detail and a 404 page; explain first-match behavior.
4. Design a validator that rejects end dates before start dates and describe where the group error appears.

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Revision|Quick revision]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Overview|Overview]]
