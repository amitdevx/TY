---
title: "Design Framework — supplementary interview preparation"
subject: "Design Framework"
subject_code: "CS-352-MJ-T"
semester: VI
type: interview-prep
content_status: in-progress
study_status: not-started
tags: [semester-vi, angular, interview-prep]
---

# Design Framework — supplementary interview preparation

These questions add industry context to the [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Syllabus|official Angular syllabus]]. Study the [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Overview|chapter notes]] first. The answers below are concise conversation prompts, not substitutes for worked examples.

## Architecture and rendering

**Why use Angular for a large interface?** Its component model, dependency injection, router, forms and tooling give a consistent way to organize many screens. The value depends on team needs and application size; AngularJS is a separate older framework.

**What is a standalone component?** It declares its own template dependencies in `imports` and can be bootstrapped without an application NgModule. Traditional Angular apps group declarations and imports in NgModules. Both styles may coexist during migration.

**What are signals?** A signal holds a value that Angular can track when read in a reactive context. Updating the signal can update dependent template output. Signals are additional state tools, not replacements for every Observable or HTTP request. **Supplementary current practice** beyond the syllabus's older NgModule wording.

## Components and data

**When do you use input and output?** Pass data from parent to child through an input; communicate a child event upward through an output. Shared services suit cross-component behavior or state, but avoid turning every local value into a global service.

**Why avoid changing the DOM directly in a component?** Angular's template bindings then no longer describe the full displayed state. Update the component's state and let Angular render it, except when integrating a DOM API through an appropriate Angular lifecycle or abstraction.

## Routing and security

**What does a guard protect?** It controls navigation experience. The API must independently authorize reads and writes, because a browser user can call endpoints without passing through the router.

**How can lazy loading hurt navigation?** A large feature chunk can delay first visit. A loading state and selective preloading can improve the experience; preloading everything may waste bandwidth.

## Services, HTTP and forms

**Why inject an HTTP service rather than construct it in each component?** Injection centralizes configuration and permits a test to substitute a controlled implementation. It also makes lifetime and scope explicit.

**What is the difference between an Observable and a Promise?** A Promise settles once. An Observable may emit zero or more values over time and is subscribed to; Angular `HttpClient` request Observables normally emit a response and complete. Do not claim every Observable emits repeatedly.

**How do you avoid a misleading validation message?** Show a specific error after a control is touched or the user submits, and keep server validation authoritative. In a dynamic reactive form, add or remove both the model control and its visible input.

## Supplementary interview prompt

Discuss how you would migrate one traditional `RouterModule`/NgModule feature to standalone route configuration. Identify the current route behavior, change providers and imports deliberately, preserve the 404 path and guards, then verify navigation and API authorization separately.

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Revision|Quick revision]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Important-Questions|Practice questions]]
