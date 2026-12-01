---
title: "Angular Routing"
subject: "Design Framework"
subject_code: "CS-352-MJ-T"
semester: VI
unit: 3
hours: 7
type: unit-note
tags: [semester-vi, angular, routing]
content_status: in-progress
study_status: not-started
---

# Chapter 3 — Angular Routing

## Chapter overview and motivation

A single-page application changes visible screens without requesting a new HTML document for every click. The **router** interprets the browser URL, selects a component tree, and puts its output in a `<router-outlet>`. A route is a rule mapping a URL path to a component or a lazy-loaded feature. If the app shows a student list at `/students` and a record at `/students/42`, the URL should remain shareable, support browser Back, and select the right view after refresh. Angular Router handles these concerns.

This chapter follows official 3.1–3.4 (SPPU PDF pp. 54–55). Examples use **standalone Angular**. The PDF's `RouterModule`, `forRoot`, `forChild`, and lazy *modules* are explained as traditional NgModule architecture; modern `provideRouter`, `loadComponent`, and lazy route files are shown alongside them. Guards improve navigation experience, but the server must enforce authorization. The old note is preserved, unreviewed, in [[08-Resources/Design-Framework-Previous-Routing-Notes-Supplementary|the archive]].

## Prerequisites and learning objectives

Revise Angular components, templates and services in [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-2|Chapter 2]] and [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-4|Chapter 4]]. You should be able to draw URL → route match → guard → component → outlet; configure default, parameter and wildcard routes; navigate with a link; construct child routes, guards and lazy loading; and distinguish a missing route from a failed navigation.

## Official syllabus checklist

- [ ] 3.1 Introduction to Angular Router: 3.1.1 client-side routing, 3.1.2 Router Module and `router-outlet`, 3.1.3 `routerLink`
- [ ] 3.2 Route Configuration: 3.2.1 routes/path mapping, 3.2.2 default/wildcard, 3.2.3 parameters
- [ ] 3.3 Advanced Routing Concepts: 3.3.1 child routes, 3.3.2 `CanActivate`/`CanDeactivate`, 3.3.3 lazy loading of modules
- [ ] 3.4 Preloading Strategies: 3.4.1 all modules, 3.4.2 custom strategy, 3.4.3 navigation errors, 404 and error routes

## 3.1 Introduction to Angular Router

### 3.1.1 Concept of client-side routing

When you click a traditional server link, the browser may request and load a new document. In Angular, the router can intercept an in-app link, update browser history and display another component while the loaded app remains running. A route still needs the server configured to return the Angular entry page for deep URLs such as `/students/42`; otherwise refresh may produce a server 404 before Angular starts. API requests remain real HTTP requests.

```mermaid
flowchart LR
  A[Browser URL /students/42] --> B[Angular route matching]
  B --> C[Guards and lazy loading]
  C --> D[StudentDetail component]
  D --> E[router-outlet renders view]
```

### 3.1.2 Router Module and `router-outlet`

`router-outlet` is a placeholder in a component template; matching route content renders there. For standalone apps, `provideRouter(routes)` registers the router in `app.config.ts`, and a standalone component imports `RouterOutlet`. In traditional NgModule apps, `RouterModule.forRoot(routes)` configures the root router, and feature modules may use `RouterModule.forChild(childRoutes)`. `forRoot` should not be repeated in child modules. The two arrangements serve the same URL-to-view purpose but have different bootstrap/configuration files.

A minimal standalone setup has `src/app/app.routes.ts`:

```typescript
import { Routes } from '@angular/router';
import { HomeComponent } from './home.component';
import { StudentComponent } from './student.component';

export const routes: Routes = [
  { path: '', redirectTo: 'home', pathMatch: 'full' },
  { path: 'home', component: HomeComponent },
  { path: 'students/:id', component: StudentComponent },
  { path: '**', loadComponent: () =>
      import('./not-found.component').then(m => m.NotFoundComponent) }
];
```

`src/app/app.config.ts`:

```typescript
import { ApplicationConfig } from '@angular/core';
import { provideRouter } from '@angular/router';
import { routes } from './app.routes';

export const appConfig: ApplicationConfig = {
  providers: [provideRouter(routes)]
};
```

The root standalone component imports `RouterOutlet` and places `<router-outlet />` in its template. The referenced components must exist; this snippet describes the route files, not a complete app archive. For a traditional module, the equivalent root configuration is `imports: [RouterModule.forRoot(routes)]` in an `@NgModule` and `RouterModule` exported to the components that use its directives. The syllabus's phrase “Router Module” refers to this module API; standalone Angular does not require an application NgModule.

### 3.1.3 Navigation using `routerLink`

In a standalone component, import `RouterLink` and `RouterOutlet` from `@angular/router`. A template can use `<a routerLink="/home">Home</a>` and `<a [routerLink]="['/students', studentId]">Student</a>`. The first link is fixed; the second constructs a path segment from `studentId`. Angular updates history and outlet content without a full document reload for internal navigation. `RouterLinkActive` can mark the active link; use its options when an exact match is desired. A normal external link can use ordinary `href`.

## 3.2 Route Configuration

### 3.2.1 Defining routes and path mapping

The router checks configured routes in order. `path: 'students/:id'` matches a segment such as `/students/42`; `:id` is a **route parameter**, not a wildcard for the entire URL. Route configuration can use `component` for an eagerly imported component or `loadComponent` for a lazy one. Prefer static routes before parameter routes when they could match the same shape: `students/new` before `students/:id` avoids interpreting `new` as an ID.

A route is a client-side view rule. It does not establish an API endpoint or protect server data. If a component requests `/api/students/42`, the server must check access independently.

### 3.2.2 Default and wildcard routes

`{ path: '', redirectTo: 'home', pathMatch: 'full' }` redirects only the empty path. Without `full`, the empty prefix can also match longer URLs and cause unwanted redirection. `{ path: '**', component: NotFoundComponent }` catches unmatched client-side paths and belongs last. A not-found *component* does not automatically set the HTTP status of an already served SPA document to 404; server-side rendering or server configuration must handle HTTP status separately when needed.

**Trace:** with routes `''`, `'home'`, `'students/:id'`, `'**'`, URL `/students/42` skips empty/full and home, matches the parameter route, and does not reach wildcard. URL `/unknown` reaches wildcard.

### 3.2.3 Passing parameters in routes

A list component links with `[routerLink]="['/students', student.id]"`. The detail component reads `ActivatedRoute.paramMap`. A snapshot is enough if the component is recreated for each navigation; a subscription or signal-based route input responds when Angular reuses the same instance for a changed `:id`.

```typescript
import { Component, inject, OnDestroy } from '@angular/core';
import { ActivatedRoute } from '@angular/router';
import { Subscription } from 'rxjs';

@Component({
  selector: 'app-student',
  standalone: true,
  template: '<p>Student ID: {{ id }}</p>'
})
export class StudentComponent implements OnDestroy {
  private route = inject(ActivatedRoute);
  private subscription: Subscription;
  id = '';

  constructor() {
    this.subscription = this.route.paramMap.subscribe(params => {
      this.id = params.get('id') ?? '';
    });
  }

  ngOnDestroy(): void { this.subscription.unsubscribe(); }
}
```

This component displays the ID for `/students/42`, then updates it for `/students/43`. It does not fetch a student. A route value is text: convert/validate before using it as a numeric database ID. Query parameters such as `?page=2` use `queryParamMap`, not `paramMap`. A `snapshot` read only reflects the value at that instant.

## 3.3 Advanced Routing Concepts

### 3.3.1 Child routes

A parent route can hold child routes, with the parent component's own `<router-outlet>` displaying the matched child. For a student administration area:

```typescript
const routes: Routes = [{
  path: 'students', component: StudentsShellComponent,
  children: [
    { path: '', redirectTo: 'list', pathMatch: 'full' },
    { path: 'list', component: StudentListComponent },
    { path: ':id', component: StudentDetailComponent }
  ]
}];
```

`/students/list` shows the shell and list inside it. `/students/42` shows the shell and detail. If the shell lacks an outlet, the URL can match while the child has nowhere to display. Inside the shell, relative links such as `routerLink="list"` are resolved relative to that route; check the resulting URL, especially from a nested child.

### 3.3.2 Route guards (`CanActivate`, `CanDeactivate`)

A guard returns `true`, `false`, or a redirect result (such as a `UrlTree`); it may also return a Promise/Observable of such a result. `CanActivate` decides whether entering a route proceeds. `CanDeactivate` decides whether leaving the current component proceeds, useful for unsaved edits. A guard runs in the **browser**, so a user can bypass it; the API must enforce authorization.

```typescript
import { inject } from '@angular/core';
import { CanActivateFn, CanDeactivateFn, Router } from '@angular/router';
import { SessionService } from './session.service';
import { EditStudentComponent } from './edit-student.component';

export const signedInGuard: CanActivateFn = (_route, state) => {
  const session = inject(SessionService);
  const router = inject(Router);
  return session.isSignedIn()
    ? true
    : router.createUrlTree(['/login'], { queryParams: { returnUrl: state.url } });
};

export const unsavedGuard: CanDeactivateFn<EditStudentComponent> = component =>
  !component.hasUnsavedChanges || confirm('Discard unsaved edits?');
```

Apply `canActivate: [signedInGuard]` on a protected route and `canDeactivate: [unsavedGuard]` on an edit route. Returning a `UrlTree` from the first guard is preferable to calling `navigate` and returning false, because the router handles one redirect outcome. If the user cancels the dialog, `CanDeactivate` returns false and stays on the edit view. The shown `SessionService` and `EditStudentComponent` are application collaborators; their API must match the two members used here.

### 3.3.3 Lazy loading of modules

Lazy loading defers downloading a feature until a matching navigation. The **official NgModule pattern** is `{ path: 'admin', loadChildren: () => import('./admin/admin.module').then(m => m.AdminModule) }`; that module's routing uses `RouterModule.forChild(...)`. In a standalone app, lazy-load one component with `loadComponent` or a route array with `loadChildren: () => import('./admin/admin.routes').then(m => m.ADMIN_ROUTES)`. These dynamic imports create separate chunks in a production build. Lazy loading changes *when code downloads*, not whether an unauthorized person can fetch it; server authorization remains necessary.

**Trace:** initial `/home` navigation need not download the admin chunk. First `/admin` navigation loads its chunk, then matching/guards/outlet proceed according to router configuration. A failed chunk download is a navigation error and needs handling, unlike a route that never matched.

## 3.4 Preloading Strategies

Lazy routes can delay the first visit. Preloading downloads selected lazy code after initial navigation, trading bandwidth for lower later latency. It does not render the route or bypass API authorization.

### 3.4.1 Preload all modules

`PreloadAllModules` requests all lazy route code after the initial navigation; `NoPreloading` leaves it on demand. For standalone configuration:

```typescript
import { provideRouter, withPreloading, PreloadAllModules } from '@angular/router';
import { routes } from './app.routes';

export const routerProviders = [provideRouter(routes, withPreloading(PreloadAllModules))];
```

Add `routerProviders` to application providers, or put that `provideRouter(...)` call directly in `app.config.ts`. Traditional NgModule equivalent: `RouterModule.forRoot(routes, { preloadingStrategy: PreloadAllModules })`. For a large app or constrained connection, preloading everything can consume bandwidth without benefit.

### 3.4.2 Custom preloading strategy

Suppose only the student feature is likely to be opened soon. Mark its route `data: { preload: true }`, then preload only marked routes:

```typescript
import { Injectable } from '@angular/core';
import { PreloadingStrategy, Route } from '@angular/router';
import { Observable, of } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class SelectivePreloading implements PreloadingStrategy {
  preload(route: Route, load: () => Observable<unknown>): Observable<unknown> {
    return route.data?.['preload'] === true ? load() : of(null);
  }
}
```

Configure `provideRouter(routes, withPreloading(SelectivePreloading))`. For a route without `preload: true`, `of(null)` skips its background load. A custom strategy can inspect connection/device state, but keep such policies testable and avoid assuming all visitors have the same bandwidth.

### 3.4.3 Error handling during navigation, 404 and error routes

There are two different failures. An **unmatched URL** reaches the wildcard route and displays a not-found view. A **navigation error** occurs when a matched route's lazy import or resolver fails; the wildcard does not automatically catch it. Angular offers `withNavigationErrorHandler` to record or redirect failed navigations:

```typescript
import { inject } from '@angular/core';
import { provideRouter, RedirectCommand, Router, withNavigationErrorHandler } from '@angular/router';
import { routes } from './app.routes';

export const routerProviders = [provideRouter(routes,
  withNavigationErrorHandler(error => {
    console.error('Navigation failed', error.error);
    return new RedirectCommand(inject(Router).parseUrl('/error'));
  })
)];
```

For an actual deployment, make sure `/error` exists and does not repeat the same failing lazy import. If a resolver fails because the API returns 404 for one student, decide whether to render a student-not-found page, redirect, or show a recoverable error; do not treat every network failure as an unknown path. A guard that rejects access is a third case: show login/forbidden as appropriate. The example above was checked against current Angular API documentation but **not compiled or run here**.

## Common mistakes, exam answer and independent practice

- Putting `**` before specific routes catches valid URLs.
- Omitting the child outlet prevents nested views from appearing.
- Reading `snapshot.paramMap` once misses later parameter changes if the same component is reused.
- Treating an Angular guard as server security exposes protected API data.
- Calling `RouterModule.forRoot` in every lazy NgModule duplicates root configuration.
- Assuming wildcard handles rejected lazy imports confuses matching with execution errors.

For a long answer, draw URL matching → guard → lazy code/load → outlet rendering and compare default/wildcard/parameter routes. Include one `CanActivate` and one `CanDeactivate` use case, then explain preloading and its bandwidth tradeoff.

**Practice:** (1) Configure `/courses`, `/courses/:id`, `/courses/new`, and a wildcard. Explain route order. (2) Add child routes `/account/profile` and `/account/security`; draw both outlets. (3) Write a guard that returns a `UrlTree` for signed-out users, and say what must still be checked server-side. (4) Mark only `/courses` for selective preloading; predict whether visiting `/home` downloads `/admin`.

> [!question]- Check your answer
> (1) Put `courses/new` before `courses/:id` so `new` is not read as an ID. (2) The root outlet hosts the account shell; the shell outlet hosts profile/security. (3) The server must authenticate and authorize every protected API request. (4) Not through this strategy; an unmarked admin route stays lazy.

## Quick revision and references

`routerLink` changes in-app navigation; `router-outlet` displays a match; `ActivatedRoute.paramMap` reads route parameters. `CanActivate` enters, `CanDeactivate` leaves; both are UX checks. `loadChildren`/`loadComponent` defer code. `PreloadAllModules` downloads lazy code after first navigation; a custom strategy selects. Wildcard = unmatched path; navigation error = matched route fails while loading/resolving.

- [ ] I can build and trace a route table with no accidental shadowing.
- [ ] I can explain both traditional NgModule and standalone registration.
- [ ] I can distinguish guards, 404 routes and navigation errors.

- SPPU, *T.Y.B.Sc. (Computer Science), NEP CBCS 2026–27*, PDF pp. 54–55.
- [Angular route guards](https://angular.dev/guide/routing/route-guards).
- [Angular preloading and custom route behavior](https://angular.dev/guide/routing/customizing-route-behavior).
- [Angular navigation error handler API](https://angular.dev/api/router/withNavigationErrorHandler).

[[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-2|Previous chapter]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-4|Next chapter]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Revision|Revision]]
