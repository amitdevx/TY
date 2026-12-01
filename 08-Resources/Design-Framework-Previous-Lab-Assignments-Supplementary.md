# Earlier Design Framework lab assignments — unreviewed archive

Preserved before remapping the six official 2026 SPPU assignments. Old numbering and NgModule code may not match the current Angular standalone setup.


## Earlier Assignment 1


[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 1: Components and Data Binding

## 1. Problem Statement / Aim
To understand the creation of Angular components and demonstrate the four types of data binding: Interpolation, Property Binding, Event Binding, and Two-Way Data Binding.

## 2. Theory & Concept

### Components
A component controls a patch of screen called a view. It consists of:
- A TypeScript class defining behavior.
- An HTML template defining the UI.
- CSS for styling the UI.
The `@Component` decorator identifies the class as a component.

### Data Binding
Data binding connects the application's logic (TypeScript) with the UI (HTML).
1. **Interpolation `{{ }}`**: Embeds dynamic string values into the HTML.
2. **Property Binding `[property]`**: Sets values for properties of HTML elements or directives.
3. **Event Binding `(event)`**: Listens to specific UI events (clicks, key presses) and executes class methods.
4. **Two-Way Binding `[(ngModel)]`**: Combines property and event binding. It requires the `FormsModule`.

## 3. Fully Solved TypeScript/HTML Code

### **Step 1: Update `app.module.ts`**
To use Two-way binding, import `FormsModule`.
```typescript
import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';
import { FormsModule } from '@angular/forms'; // <-- Import this

import { AppComponent } from './app.component';
import { ProfileComponent } from './profile/profile.component';

@NgModule({
  declarations: [
    AppComponent,
    ProfileComponent
  ],
  imports: [
    BrowserModule,
    FormsModule // <-- Add to imports
  ],
  providers: [],
  bootstrap: [AppComponent]
})
export class AppModule { }
```

### **Step 2: Component TypeScript (`profile.component.ts`)**
```typescript
import { Component } from '@angular/core';

@Component({
  selector: 'app-profile',
  templateUrl: './profile.component.html',
  styleUrls: ['./profile.component.css']
})
export class ProfileComponent {
  // Interpolation & Property Binding
  userName: string = 'John Doe';
  userRole: string = 'Developer';
  profileImage: string = 'https://via.placeholder.com/150';
  isDisabled: boolean = false;

  // Event Binding
  clickCount: number = 0;

  onButtonClick() {
    this.clickCount++;
  }

  toggleDisable() {
    this.isDisabled = !this.isDisabled;
  }
}
```

### **Step 3: Component Template (`profile.component.html`)**
```html
<div class="profile-card">
  <!-- Interpolation -->
  <h2>User Profile: {{ userName }}</h2>
  <p>Role: {{ userRole }}</p>

  <!-- Property Binding -->
  <img [src]="profileImage" alt="Profile" />
  <br>

  <!-- Event Binding -->
  <button [disabled]="isDisabled" (click)="onButtonClick()">
    Click Me
  </button>
  <p>Button clicked: {{ clickCount }} times</p>

  <button (click)="toggleDisable()">Toggle Button State</button>

  <hr>

  <!-- Two-Way Data Binding -->
  <h3>Edit Profile (Two-Way Binding)</h3>
  <label>Name: </label>
  <input type="text" [(ngModel)]="userName" />

  <br><br>

  <label>Role: </label>
  <input type="text" [(ngModel)]="userRole" />
</div>
```

## 4. Expected Output
- A web page showing a user profile card with an image.
- Text displays "User Profile: John Doe".
- Clicking the "Click Me" button increments the click counter below it.
- Clicking the "Toggle Button State" dynamically disables/enables the first button.
- Typing inside the "Name" or "Role" input boxes immediately updates the text at the top of the page in real-time.

## Earlier Assignment 2


[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 2: Directives and Pipes

## 1. Problem Statement / Aim
To effectively use Angular's built-in structural directives (`*ngIf`, `*ngFor`, `[ngSwitch]`), attribute directives (`[ngClass]`, `[ngStyle]`), and Built-in Pipes to format data dynamically in the template.

## 2. Theory & Concept

### Directives
Directives are classes that add additional behavior to elements in your Angular applications.
- **Structural Directives**: Alter the DOM layout.
  - `*ngIf`: Conditionally includes/excludes a DOM element.
  - `*ngFor`: Renders a list of items.
  - `[ngSwitch]`: Conditionally swaps DOM structure based on a value.
- **Attribute Directives**: Change the appearance or behavior.
  - `[ngClass]`: Dynamically adds/removes CSS classes.
  - `[ngStyle]`: Dynamically sets inline styles.

### Pipes
Pipes are simple functions to use in template expressions to accept an input value and return a transformed value (e.g., date formatting, casing, currency).
- Syntax: `{{ value | pipeName: argument }}`

## 3. Fully Solved TypeScript/HTML Code

### **Component TypeScript (`inventory.component.ts`)**
```typescript
import { Component } from '@angular/core';

@Component({
  selector: 'app-inventory',
  templateUrl: './inventory.component.html',
  styleUrls: ['./inventory.component.css']
})
export class InventoryComponent {
  isVisible: boolean = true;
  viewMode: string = 'list'; // can be 'list' or 'grid'

  products = [
    { name: 'Laptop', category: 'Electronics', price: 1200, dateAdded: new Date('2023-01-15'), stock: 5 },
    { name: 'Desk Chair', category: 'Furniture', price: 150, dateAdded: new Date('2023-03-22'), stock: 0 },
    { name: 'Headphones', category: 'Electronics', price: 80, dateAdded: new Date('2023-06-10'), stock: 15 }
  ];

  toggleVisibility() {
    this.isVisible = !this.isVisible;
  }

  setViewMode(mode: string) {
    this.viewMode = mode;
  }
}
```

### **Component Template (`inventory.component.html`)**
```html
<div class="inventory-container">
  <h2>Inventory Management</h2>

  <button (click)="toggleVisibility()">
    {{ isVisible ? 'Hide' : 'Show' }} Inventory
  </button>

  <button (click)="setViewMode('list')">List View</button>
  <button (click)="setViewMode('grid')">Grid View</button>

  <!-- Structural Directive: *ngIf -->
  <div *ngIf="isVisible; else hiddenMsg" class="inventory-box">

    <!-- Structural Directive: [ngSwitch] -->
    <div [ngSwitch]="viewMode">
      <h3 *ngSwitchCase="'list'">Displaying in List Format</h3>
      <h3 *ngSwitchCase="'grid'">Displaying in Grid Format</h3>
      <h3 *ngSwitchDefault>Unknown View Mode</h3>
    </div>

    <table border="1" cellpadding="10" *ngIf="viewMode === 'list'">
      <thead>
        <tr>
          <th>Name</th>
          <th>Category</th>
          <th>Price</th>
          <th>Date Added</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <!-- Structural Directive: *ngFor -->
        <tr *ngFor="let product of products">
          <!-- Pipes: uppercase, lowercase -->
          <td>{{ product.name | uppercase }}</td>
          <td>{{ product.category | lowercase }}</td>

          <!-- Pipes: currency -->
          <td>{{ product.price | currency:'USD' }}</td>

          <!-- Pipes: date -->
          <td>{{ product.dateAdded | date:'mediumDate' }}</td>

          <!-- Attribute Directives: [ngStyle] and [ngClass] -->
          <td
            [ngStyle]="{ 'color': product.stock > 0 ? 'green' : 'red' }"
            [ngClass]="{ 'out-of-stock': product.stock === 0 }">
            {{ product.stock > 0 ? 'In Stock (' + product.stock + ')' : 'Out of Stock' }}
          </td>
        </tr>
      </tbody>
    </table>

    <div *ngIf="viewMode === 'grid'">
       <p><i>Grid View HTML Implementation goes here...</i></p>
    </div>
  </div>

  <ng-template #hiddenMsg>
    <p>The inventory is currently hidden.</p>
  </ng-template>
</div>
```

## 4. Expected Output
- A table displaying products.
- Button toggles the table visibility (showing a fallback message using `<ng-template #hiddenMsg>`).
- Values are formatted using pipes (e.g., "$1,200.00", "Jan 15, 2023").
- Items with 0 stock are rendered in red text automatically via `[ngStyle]`.

## Earlier Assignment 3


[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 3: Component Communication & Lifecycle Hooks

## 1. Problem Statement / Aim
To build a Parent-Child component relationship, pass data from Parent to Child using `@Input`, emit events from Child to Parent using `@Output`, and trace the Angular component lifecycle hooks.

## 2. Theory & Concept

### Component Communication
Angular applications are trees of components. Frequently, these components need to share data.
- **`@Input()`**: Allows a parent component to bind data to a child component.
- **`@Output()`**: Allows a child component to emit custom events (via `EventEmitter`) to notify the parent of an action.

### Lifecycle Hooks
Angular manages the lifecycle of components. We can hook into specific moments using interfaces:
- `ngOnInit()`: Called once after the first `ngOnChanges()`. Best for initialization logic.
- `ngOnChanges()`: Called whenever data-bound input properties (`@Input`) change.
- `ngOnDestroy()`: Called just before Angular destroys the component. Best for cleanup (unsubscribing observables).

## 3. Fully Solved TypeScript/HTML Code

### **Child Component (`child.component.ts`)**
```typescript
import { Component, Input, Output, EventEmitter, OnInit, OnChanges, SimpleChanges, OnDestroy } from '@angular/core';

@Component({
  selector: 'app-child',
  template: `
    <div style="border: 1px solid blue; padding: 10px; margin-top: 10px;">
      <h3>Child Component</h3>
      <p>Received Message: {{ parentMessage }}</p>
      <button (click)="sendMessageToParent()">Send Reply to Parent</button>
    </div>
  `
})
export class ChildComponent implements OnInit, OnChanges, OnDestroy {
  @Input() parentMessage: string = '';
  @Output() childEvent = new EventEmitter<string>();

  ngOnChanges(changes: SimpleChanges) {
    console.log('ngOnChanges triggered!', changes);
  }

  ngOnInit() {
    console.log('ngOnInit triggered! Component initialized.');
  }

  ngOnDestroy() {
    console.log('ngOnDestroy triggered! Component destroyed.');
  }

  sendMessageToParent() {
    this.childEvent.emit('Hello Parent, I received your data!');
  }
}
```

### **Parent Component (`parent.component.ts`)**
```typescript
import { Component } from '@angular/core';

@Component({
  selector: 'app-parent',
  template: `
    <div style="border: 2px solid green; padding: 20px;">
      <h2>Parent Component</h2>
      <input type="text" [(ngModel)]="messageToSend" placeholder="Type message for child">
      <br><br>

      <p style="color: red;">Message from Child: {{ replyFromChild }}</p>

      <button (click)="toggleChild()">Toggle Child Component</button>

      <!-- Passing data via [parentMessage] and listening via (childEvent) -->
      <app-child
        *ngIf="showChild"
        [parentMessage]="messageToSend"
        (childEvent)="receiveMessage($event)">
      </app-child>
    </div>
  `
})
export class ParentComponent {
  messageToSend: string = 'Welcome Child!';
  replyFromChild: string = 'No reply yet.';
  showChild: boolean = true;

  receiveMessage(msg: string) {
    this.replyFromChild = msg;
  }

  toggleChild() {
    this.showChild = !this.showChild;
  }
}
```

## 4. Expected Output
- The Parent component shows an input box. As you type, the `ngOnChanges` hook logs to the console, and the text instantly updates inside the Child component's border.
- Clicking the "Send Reply to Parent" button in the child updates the parent's UI to display the reply.
- Clicking "Toggle Child Component" destroys the child (logging `ngOnDestroy`) and hides it, or re-creates it (logging `ngOnInit`).

## Earlier Assignment 4


[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 4: Angular Forms (Reactive Forms)

## 1. Problem Statement / Aim
To implement a "User Registration" form utilizing Angular Reactive Forms, incorporating built-in validators, custom validation logic, and dynamic error message display.

## 2. Theory & Concept

### Reactive Forms
Reactive forms use a model-driven approach. You define the form model (the structure and validators) explicitly in the TypeScript class.
- **`FormControl`**: Tracks the value and validation status of a single form element.
- **`FormGroup`**: Tracks the value and validity state of a group of `FormControl` instances.
- **`FormBuilder`**: A service that provides syntactic sugar for creating form control groups easily.
- **`Validators`**: Built-in functions like `required`, `minLength`, `email`.

### Why Reactive over Template-Driven?
Reactive forms are more scalable, reusable, and testable. The logic resides in the component class, making complex validation (like cross-field validation) much easier to implement.

## 3. Fully Solved TypeScript/HTML Code

### **Step 1: Import Module (`app.module.ts`)**
```typescript
import { ReactiveFormsModule } from '@angular/forms'; // <-- Import this

@NgModule({
  // ...
  imports: [
    // ...
    ReactiveFormsModule
  ]
})
export class AppModule { }
```

### **Step 2: Component TypeScript (`register.component.ts`)**
```typescript
import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';

@Component({
  selector: 'app-register',
  templateUrl: './register.component.html',
  styleUrls: ['./register.component.css']
})
export class RegisterComponent implements OnInit {
  registerForm!: FormGroup;
  submitted = false;

  constructor(private fb: FormBuilder) { }

  ngOnInit(): void {
    // Initialize the form
    this.registerForm = this.fb.group({
      username: ['', [Validators.required, Validators.minLength(4)]],
      email: ['', [Validators.required, Validators.email]],
      password: ['', [Validators.required, Validators.minLength(6)]]
    });
  }

  // Convenience getter for easy access to form fields in HTML
  get f() { return this.registerForm.controls; }

  onSubmit() {
    this.submitted = true;

    // Stop here if form is invalid
    if (this.registerForm.invalid) {
      return;
    }

    // Display form values on success
    alert('SUCCESS!! :-)\n\n' + JSON.stringify(this.registerForm.value, null, 4));
  }
}
```

### **Step 3: Component Template (`register.component.html`)**
```html
<div class="form-container">
  <h2>User Registration</h2>

  <form [formGroup]="registerForm" (ngSubmit)="onSubmit()">

    <!-- Username Field -->
    <div class="form-group">
      <label>Username</label>
      <input type="text" formControlName="username" />

      <div *ngIf="submitted || f['username'].touched" class="error-text">
        <small *ngIf="f['username'].errors?.['required']">Username is required.</small>
        <small *ngIf="f['username'].errors?.['minlength']">Username must be at least 4 characters.</small>
      </div>
    </div>

    <!-- Email Field -->
    <div class="form-group">
      <label>Email</label>
      <input type="email" formControlName="email" />

      <div *ngIf="submitted || f['email'].touched" class="error-text">
        <small *ngIf="f['email'].errors?.['required']">Email is required.</small>
        <small *ngIf="f['email'].errors?.['email']">Must be a valid email address.</small>
      </div>
    </div>

    <!-- Password Field -->
    <div class="form-group">
      <label>Password</label>
      <input type="password" formControlName="password" />

      <div *ngIf="submitted || f['password'].touched" class="error-text">
        <small *ngIf="f['password'].errors?.['required']">Password is required.</small>
        <small *ngIf="f['password'].errors?.['minlength']">Password must be at least 6 characters.</small>
      </div>
    </div>

    <button type="submit" [disabled]="registerForm.invalid">Register</button>
  </form>
</div>
```

### **CSS Snippet (`register.component.css`)**
```css
.error-text { color: red; margin-top: 5px; }
input.ng-invalid.ng-touched { border-left: 5px solid red; }
input.ng-valid.ng-touched { border-left: 5px solid green; }
```

## 4. Expected Output
- A registration form with Username, Email, and Password.
- When the user clicks into an input and leaves it blank, a red border and error message appear.
- The "Register" button is disabled until all inputs are valid.
- On valid submission, an alert box displays the JSON data of the form.

## Earlier Assignment 5


[[00-Dashboard/Home|Home]] | [[04-Labs/Labs-Dashboard|Labs]] | [[Lab-Overview|Overview]]

# Assignment 5: Services, Dependency Injection, and Routing

## 1. Problem Statement / Aim
To implement a multi-page Angular application. You will create an Injectable Service to fetch mock data, implement Dependency Injection, and use the Angular Router to navigate between a "Home" component and a "Details" component.

## 2. Theory & Concept

### Services and Dependency Injection (DI)
- **Services**: Classes with a specific, well-defined purpose. They are used to share data, business logic, or functions across multiple components.
- **Dependency Injection**: Angular's mechanism for providing a component with the services it needs without the component having to instantiate them. The `@Injectable()` decorator is used to mark a service.

### Routing
Angular Router enables navigation from one view to the next as users perform application tasks.
- `RouterModule.forRoot(routes)`: Configures the router at the application's root level.
- `routerLink`: A directive to bind a clickable HTML element to a route.
- `<router-outlet>`: A placeholder directive that tells the router where to insert the matched component.

## 3. Fully Solved TypeScript/HTML Code

### **Step 1: The Service (`data.service.ts`)**
Generate using `ng generate service data`.
```typescript
import { Injectable } from '@angular/core';

@Injectable({
  providedIn: 'root' // Service is a singleton accessible everywhere
})
export class DataService {
  private users = [
    { id: 1, name: 'Alice', role: 'Admin' },
    { id: 2, name: 'Bob', role: 'Editor' },
    { id: 3, name: 'Charlie', role: 'Subscriber' }
  ];

  constructor() { }

  getUsers() {
    return this.users;
  }

  getUserById(id: number) {
    return this.users.find(user => user.id === id);
  }
}
```

### **Step 2: Home Component (`home.component.ts` & `.html`)**
```typescript
import { Component, OnInit } from '@angular/core';
import { DataService } from '../data.service';

@Component({
  selector: 'app-home',
  template: `
    <h2>User List</h2>
    <ul>
      <li *ngFor="let user of users">
        {{ user.name }}
        <button [routerLink]="['/user', user.id]">View Details</button>
      </li>
    </ul>
  `
})
export class HomeComponent implements OnInit {
  users: any[] = [];
  // Injecting the service
  constructor(private dataService: DataService) { }

  ngOnInit(): void {
    this.users = this.dataService.getUsers();
  }
}
```

### **Step 3: Details Component (`details.component.ts` & `.html`)**
```typescript
import { Component, OnInit } from '@angular/core';
import { ActivatedRoute } from '@angular/router';
import { DataService } from '../data.service';

@Component({
  selector: 'app-details',
  template: `
    <h2>User Details</h2>
    <div *ngIf="user; else notFound">
      <p><strong>ID:</strong> {{ user.id }}</p>
      <p><strong>Name:</strong> {{ user.name }}</p>
      <p><strong>Role:</strong> {{ user.role }}</p>
      <a routerLink="/home">Back to List</a>
    </div>
    <ng-template #notFound><p>User not found.</p></ng-template>
  `
})
export class DetailsComponent implements OnInit {
  user: any;

  // Injecting ActivatedRoute to read URL parameters
  constructor(private route: ActivatedRoute, private dataService: DataService) { }

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    this.user = this.dataService.getUserById(id);
  }
}
```

### **Step 4: App Routing Module (`app-routing.module.ts`)**
```typescript
import { NgModule } from '@angular/core';
import { RouterModule, Routes } from '@angular/router';
import { HomeComponent } from './home/home.component';
import { DetailsComponent } from './details/details.component';

const routes: Routes = [
  { path: 'home', component: HomeComponent },
  { path: 'user/:id', component: DetailsComponent },
  { path: '', redirectTo: '/home', pathMatch: 'full' }
];

@NgModule({
  imports: [RouterModule.forRoot(routes)],
  exports: [RouterModule]
})
export class AppRoutingModule { }
```

### **Step 5: App Component Template (`app.component.html`)**
```html
<header style="background: #eee; padding: 10px;">
  <h1>My Angular App</h1>
  <nav>
    <a routerLink="/home">Home</a>
  </nav>
</header>

<main style="padding: 20px;">
  <!-- Components will be rendered here dynamically -->
  <router-outlet></router-outlet>
</main>
```

## 4. Expected Output
- The initial load redirects to `/home` showing a list of 3 users.
- Clicking "View Details" on Alice navigates to `/user/1`.
- The `DetailsComponent` extracts `1` from the URL, fetches the user from `DataService`, and displays the name and role.
- Clicking "Back to List" uses routerLink to return to the `HomeComponent`.
