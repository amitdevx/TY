---
title: "Angular Forms and Validation"
subject: "Design Framework"
subject_code: "CS-352-MJ-T"
semester: VI
unit: 5
hours: 6
type: unit-note
tags: [semester-vi, angular, forms]
content_status: in-progress
study_status: not-started
---

# Chapter 5 — Angular Forms and Validation

## Chapter overview

A form is not just a collection of inputs. It must keep displayed values and application state in sync, report invalid input at the right time, and prevent an invalid submission. This chapter teaches the syllabus's template-driven and reactive approaches using **Angular 22 standalone components** and TypeScript 6.0. An older NgModule project imports `FormsModule` or `ReactiveFormsModule` in an NgModule instead of a component; the form concepts remain the same. Angular 22 requires a compatible Node/TypeScript combination; see the version reference below.

## Objectives and prerequisites

Revise components, property/event binding and TypeScript objects from Chapters 1–2. Afterward, trace form data flow, build both form styles, implement custom and dynamic validation, and explain each error message condition.

## Official syllabus checklist

- [ ] 5.1 forms and 5.1.1 data flow
- [ ] 5.2 template-driven forms; 5.2.1 controls; 5.2.2 built-in; 5.2.3 custom validation
- [ ] 5.3 reactive forms; 5.3.1 FormGroup/FormControl; 5.3.2 dynamic forms
- [ ] 5.4 handling input
- [ ] 5.5 printed `ngModel` & `ngGroup`
- [ ] 5.6 validating; 5.6.1 group; 5.6.2 specific errors; 5.6.3 messages

## 5.1 Introduction to Angular Forms

A form collects values, associates them with named controls, tracks state (`valid`, `dirty`, `touched`) and submits only acceptable data. **Template-driven** forms declare much of this in HTML via `FormsModule`; **reactive** forms build an explicit model in TypeScript via `ReactiveFormsModule`. Choose based on complexity: a short static form can be template-driven, while dynamic arrays and complex cross-field rules are often easier with reactive forms. Both require server-side validation for untrusted submissions.

### 5.1.1 Data flow in forms

For a text input, the DOM reports a user edit; Angular updates its control; validation recalculates; the component can read the value; a model update changes the displayed input. `[(ngModel)]` combines a property input (`[ngModel]`) and a change output (`(ngModelChange)`) in template-driven forms. Reactive forms instead bind `[formControl]` or `formControlName` to a TypeScript control. Neither approach means the database updates on every keystroke unless application code explicitly sends a request.

```mermaid
flowchart LR
  U[User input] --> C[Form control value] --> V[Validators and status] --> H[Submit handler]
  M[Component model update] --> C --> D[Displayed input]
```

## 5.2 Template driven forms

### 5.2.1 Form Controls

A control needs a `name` inside an `ngForm` so Angular can register it. Here is a complete standalone component for a small contact form; save as `contact-form.ts`, then render its selector from the app root. It uses `FormsModule`, not a standalone `ngModel` import:

```typescript
import {Component} from '@angular/core';
import {FormsModule, NgForm} from '@angular/forms';

@Component({
  selector: 'app-contact-form',
  imports: [FormsModule],
  template: `
    <form #form="ngForm" (ngSubmit)="submit(form)">
      <label for="name">Name</label>
      <input id="name" name="name" [(ngModel)]="name"
             required minlength="2" #nameControl="ngModel">
      @if (nameControl.invalid && (nameControl.touched || form.submitted)) {
        @if (nameControl.hasError('required')) {
          <p role="alert">Enter a name.</p>
        } @else if (nameControl.hasError('minlength')) {
          <p role="alert">Use at least two characters.</p>
        }
      }
      <button type="submit">Save</button>
    </form>
    <p>{{message}}</p>
  `
})
export class ContactForm {
  name = '';
  message = '';

  submit(form: NgForm): void {
    if (form.invalid || !this.name.trim()) {
      this.message = 'Correct the name before saving.';
      return;
    }
    this.message = 'Saved: ' + this.name.trim();
  }
}
```

Expected: blank or one-character input shows a specific error after touch/submit; `Asha` shows “Saved: Asha”. This is UI-only: it does not persist a record. The additional trim check rejects whitespace-only names, which `required` alone may not catch as intended.

### 5.2.2 Built-in Validators

HTML attributes `required`, `minlength`, `maxlength`, `pattern`, and `email` connect to Angular validation directives in template-driven forms. The control's `errors` map identifies which rule failed. `invalid` alone says only that some rule failed; use `hasError('required')` or `hasError('minlength')` for useful messages. Avoid showing errors before the user has interacted, except after submit.

### 5.2.3 Custom Validation

For a reusable template-driven custom rule, implement an Angular `Validator` directive, provide it through `NG_VALIDATORS`, and return a `ValidationErrors` object or `null`. Merely calling a method in `submit` can block submission, but it does not automatically add an Angular control error. A cross-field rule belongs at the group/form level. See the official validation guide for the directive registration pattern; no custom directive is claimed as executed here.

## 5.3 Reactive forms

### 5.3.1 FormGroup and FormControl

`FormControl` represents one value/status; `FormGroup` names a fixed set of controls. A component creates them before the template binds to them. Unlike two-way `ngModel`, TypeScript code explicitly calls `setValue` or `patchValue` to update the model. `setValue` requires the full group shape; `patchValue` can change a subset.

### 5.3.2 Dynamic Forms

A form whose number of course preferences changes at runtime needs an array of controls. `FormArray` supports insertion/removal and aggregates child validity. This complete standalone component keeps one required preference and lets the user add more:

```typescript
import {Component} from '@angular/core';
import {FormArray, FormControl, ReactiveFormsModule, Validators} from '@angular/forms';

@Component({
  selector: 'app-preferences',
  imports: [ReactiveFormsModule],
  template: `
    <form (ngSubmit)="save()">
      <div [formArray]="courses">
        @for (control of courses.controls; track control; let i = $index) {
          <label [for]="'course-' + i">Course {{i + 1}}</label>
          <input [id]="'course-' + i" [formControlName]="i">
          @if (control.hasError('required') && (control.touched || submitted)) {
            <p role="alert">Enter course {{i + 1}}.</p>
          }
          <button type="button" (click)="remove(i)"
                  [disabled]="courses.length === 1">Remove</button>
        }
      </div>
      <button type="button" (click)="add()">Add course</button>
      <button type="submit">Save</button>
    </form>
    <p>{{message}}</p>
  `
})
export class Preferences {
  courses = new FormArray<FormControl<string>>([
    new FormControl('', {nonNullable: true, validators: [Validators.required]})
  ]);
  submitted = false;
  message = '';

  add(): void {
    this.courses.push(new FormControl('', {
      nonNullable: true, validators: [Validators.required]
    }));
  }
  remove(index: number): void {
    if (this.courses.length > 1) this.courses.removeAt(index);
  }
  save(): void {
    this.submitted = true;
    this.courses.markAllAsTouched();
    if (this.courses.invalid ||
        this.courses.value.some(value => !value?.trim())) {
      this.message = 'Fill every course before saving.';
      return;
    }
    this.message = 'Saved: ' + this.courses.value.join(', ');
  }
}
```

Press Add twice to get three controls; remove the second to retain two. Empty or whitespace-only values cannot be submitted. Expected output for “Java” and “Angular” is “Saved: Java, Angular”. This code is reviewed, **not executed**; it also only updates a message, not a database. For a dynamic form with field metadata and different control types, create controls from that metadata rather than hard-code a FormArray of strings.

## 5.4 Handling input fields with forms

Associate a visible `label` with each input's `id`. Use an appropriate HTML input type and read typed values through the form model. In both styles, validation is not sanitization and does not grant authorization. Trim and normalize where the domain requires it, and let the server enforce the same business rules. Disable or guard repeated submissions while an asynchronous save is in flight; this chapter's local demos complete synchronously.

## 5.5 Use of `ngModel` & `ngGroup` (PDF wording)

The syllabus prints **`ngGroup`**, but Angular's documented directive is **`ngModelGroup`**. Do not write `ngGroup` in a modern Angular template as though it were a supported grouping directive. Inside an `ngForm`:

```html
<div ngModelGroup="address" #address="ngModelGroup">
  <input name="city" ngModel required>
  <input name="pin" ngModel required>
</div>
<p *ngIf="address.invalid && address.touched">Complete the address.</p>
```

This fragment uses traditional `*ngIf` (and therefore needs `NgIf`/CommonModule available) and shows the group concept; it is not a standalone complete component. The form value has nested shape `{address: {city: ..., pin: ...}}`. Modern templates may use `@if` instead. `ngModelGroup` groups template-driven controls; reactive `FormGroup` is a different model.

## 5.6 Angular Validating

### 5.6.1 Validating forms with `ngModel` & `ngGroup` (PDF wording)

Read `NgForm.valid` for the whole form, `NgModel.valid` for a control, or `NgModelGroup.valid` for a group. The printed `ngGroup` in this label corresponds to `ngModelGroup` in Angular. A group may be invalid because one child is invalid; to explain the problem, inspect child errors.

### 5.6.2 Validating specific validation error

A validator returns `null` for valid input or an error map such as `{required: true}`. `hasError('required')` checks one failure, while `errors?.['minlength']` can supply details for a length message. For cross-field validation, place the validator on the group and display its group-level error near both fields.

### 5.6.3 Output error messages

A useful message says what to change (“Use at least two characters”), appears near the relevant field after touch or submit, and remains visible until corrected. Avoid a transient toast for a form error. The code examples show `role="alert"` so assistive technology can announce errors; complex forms should also manage focus appropriately.

## Practice and mastery

Explain the diagram's two directions of data flow. Add an email field to the template-driven example with a specific invalid-email message. Add a maximum of three courses to the reactive example and explain where the rule is checked. Draw the nested value of `ngModelGroup="address"`. You have mastered the chapter when you can choose a form style and predict value/status changes after add, remove, touch and submit.

## References and navigation

[Angular version compatibility](https://angular.dev/reference/versions) · [Template-driven forms](https://angular.dev/guide/forms/template-driven-forms) · [Reactive forms](https://angular.dev/guide/forms/reactive-forms) · [Validation](https://angular.dev/guide/forms/form-validation) · [NgModelGroup](https://angular.dev/api/forms/NgModelGroup). [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Unit-4|Previous]] · [[02-Semester-VI/CS-352-MJ-T-Design-Framework/Syllabus|Official syllabus]] · [[08-Resources/Design-Framework-Previous-Forms-Notes-Supplementary|Earlier notes (unreviewed)]]
