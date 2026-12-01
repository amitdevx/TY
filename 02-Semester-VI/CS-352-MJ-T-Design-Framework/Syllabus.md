---
title: "Design Framework — official syllabus"
subject: "Design Framework"
subject_code: "CS-352-MJ-T"
semester: VI
credits: 2
hours: 30
type: syllabus
content_status: syllabus-checked
study_status: not-started
tags: [semester-vi, angular, syllabus]
---

# CS-352-MJ-T — Design Framework syllabus

Source: SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF pp. 53–55. Major core, 2 theory hours/week, 2 credits, 15 internal + 35 university marks. Official hours: **4 + 7 + 7 + 6 + 6 = 30**. Angular and TypeScript are the subject focus.

## Official course outcomes

- CO1: Explain modern Angular fundamentals and single-page application concepts.
- CO2: Develop Angular applications with standalone components and signals.
- CO3: Implement Angular routing.
- CO4: Develop validated forms and integrate REST APIs using services.
- CO5: Build and deploy an Angular SPA mini-project.
- CO6: Develop responsive and scalable Angular web applications.

## Chapter 1 — Introduction to Angular (4 hours, PDF pp. 53–54)

- [ ] **1.1** Introduction to Angular Framework
  - [ ] **1.1.1** Angular Features and Architecture
  - [ ] **1.1.2** SPA Concepts
  - [ ] **1.1.3** Angular vs AngularJS
- [ ] **1.2** TypeScript Fundamentals
  - [ ] **1.2.1** Data Types, Classes, Interfaces
  - [ ] **1.2.2** Functions and Arrow function
  - [ ] **1.2.2** Modules and Decorators (number repeated in PDF)
- [ ] **1.3** Angular Design Philosophy
  - [ ] **1.3.1** Component reusability
  - [ ] **1.3.2** Maintainable application structure
  - [ ] **1.3.3** Separation of concerns

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-1|Teaching note]].

## Chapter 2 — Understanding Components & Data Bindings (7 hours, PDF p. 54)

- [ ] **2.1** Angular CLI (Angular Command line Interface)
  - [ ] **2.1.1** `ng new`, `ng generate`, `ng build`, `ng serve`
  - [ ] **2.1.2** Project Structure
- [ ] **2.2** Components and Templates
  - [ ] **2.2.1** Creating Components and Components Lifecycle Hooks (`ngOnInit`, `ngOnChanges`, `ngOnDestroy`; PDF prints `ngOnlnit`)
  - [ ] **2.2.2** Template Syntax
- [ ] **2.3** Data Binding
  - [ ] **2.3.1** Interpolation
  - [ ] **2.3.2** Property Binding
  - [ ] **2.3.3** Event Binding
  - [ ] **2.3.4** Two-way Binding
- [ ] **2.4** Directives and Pipes
  - [ ] **2.4.1** Structural Directives
  - [ ] **2.4.2** Attribute Directives
  - [ ] **2.4.3** Built-in Pipes

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-2|Teaching note]].

## Chapter 3 — Angular Routing (7 hours, PDF pp. 54–55)

- [ ] **3.1** Introduction to Angular Router
  - [ ] **3.1.1** Concept of Client-side Routing
  - [ ] **3.1.2** Router Module and `router-outlet`
  - [ ] **3.1.3** Navigation using `routerLink`
- [ ] **3.2** Route Configuration
  - [ ] **3.2.1** Defining Routes and Path Mapping
  - [ ] **3.2.2** Default and Wildcard Routes
  - [ ] **3.2.3** Passing Parameters in Routes
- [ ] **3.3** Advanced Routing Concepts
  - [ ] **3.3.1** Child Routes
  - [ ] **3.3.2** Route Guards (`CanActivate`, `CanDeactivate`)
  - [ ] **3.3.3** Lazy Loading of Modules
- [ ] **3.4** Preloading Strategies
  - [ ] **3.4.1** Preload all modules
  - [ ] **3.4.2** Custom preloading strategy
  - [ ] **3.4.3** Error handling during navigation, handling 404 and Error Routes

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-3|Teaching note]]. `RouterModule` and lazy modules describe the traditional architecture; current standalone route configuration requires a separate explanation in the teaching note.

## Chapter 4 — Services and Dependency Injection (6 hours, PDF p. 55)

- [ ] **4.1** Introduction to Services
  - [ ] **4.1.1** Creating a Service
  - [ ] **4.1.2** Built in Services (HTTP Services, Routing Services, From Services — PDF spelling)
- [ ] **4.2** Dependency Injection
  - [ ] **4.2.1** Core concepts in Dependency Injection
  - [ ] **4.2.2** Need for DI in modern applications
  - [ ] **4.2.3** Benefits of DI
  - [ ] **4.2.4** Angular DI Framework
  - [ ] **4.2.5** Providing Dependencies
  - [ ] **4.2.6** Injection Tokens
  - [ ] **4.2.7** DI Decorators
- [ ] **4.3** Providers
  - [ ] **4.3.1** Types of Providers
  - [ ] **4.3.2** Using RESTful services with DI

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-4|Teaching note]].

## Chapter 5 — Angular Forms and Validation (6 hours, PDF p. 55)

- [ ] **5.1** Introduction to Angular Forms
  - [ ] **5.1.1** Data flow in forms
- [ ] **5.2** Template driven forms
  - [ ] **5.2.1** Form Controls
  - [ ] **5.2.2** Built-in Validators
  - [ ] **5.2.3** Custom Validation
- [ ] **5.3** Reactive forms
  - [ ] **5.3.1** FormGroup and FormControl
  - [ ] **5.3.2** Dynamic Forms
- [ ] **5.4** Handling input fields with forms
- [ ] **5.5** Use of `ngModel` & `ngGroup` (the PDF prints `ngGroup`; the teaching note must explain the Angular `ngModelGroup` terminology)
- [ ] **5.6** Angular Validating
  - [ ] **5.6.1** Validating forms with `ngModel` & `ngGroup` (PDF wording)
  - [ ] **5.6.2** Validating specific validation error
  - [ ] **5.6.3** Output error messages

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-5|Teaching note]].

## Official reference books (PDF p. 55)

1. Yakov Fain and Anton Moiseev, *Angular Development with TypeScript*.
2. Victor Hugo Garcia, *Getting Started with Angular*.
3. Shyam Seshadri, *Angular: Up and Running*.
4. Jeremy Wilken, *Angular in Action*.
5. Aristeidis Bampakos, *Learning Angular*, fourth edition, Packt Publishing.
6. Adam Freeman, *Pro Angular*.

## Navigation

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Overview|Overview]] · [[04-Labs/Semester-VI/CS-355-MJ-P/Lab-Overview|Practical]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Revision|Revision]] · [[11-Tracking/Semester-VI-Coverage-Matrix|Coverage audit]]
