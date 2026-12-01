---
title: "CS-356 Assignment 8 — React components, JSX and state"
subject_code: "CS-356-MJ-P"
semester: VI
assignment: 8
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, react, practical]
---

# Assignment 8 — React components, JSX implementation and state management

**Official scope:** components/JSX syntax, implementing JSX, and managing dynamic UI with React state. One slot (SPPU PDF p. 65). This is an **illustrative exercise**, not a claim of completed lab work.

## Aim, objectives and prerequisites

Build a student attendance counter from reusable components. Explain why a state update changes rendered output while directly mutating a variable does not. Revise JavaScript functions, arrays and event handlers; read [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3|React teaching chapter]]. Required: Node compatible with the installed Vite template, npm, browser and editor.

## Setup and design

Run `npm create vite@latest cs356-a8 -- --template react`, enter the directory, run `npm install`, then replace `src/App.jsx` with the code below. The generated `src/main.jsx` mounts App into the root; keep it. Run `npm run dev` and open the printed local URL. Record the installed dependency versions from the generated lockfile if submitting.

Data flow: `App` owns the list of students (state) → maps each student to a `StudentRow` with props → a click calls a callback → `App` creates a new array → React renders rows again. Props are input to a child; the child must not mutate them.

## Complete implementation — src/App.jsx

```jsx
import {useState} from 'react';

const initial = [
  {id: 1, name: 'Asha', present: false},
  {id: 2, name: 'Bela', present: false},
];

function StudentRow({student, onToggle}) {
  return (
    <li>
      <span>{student.name}: {student.present ? 'Present' : 'Absent'}</span>{' '}
      <button type="button" onClick={() => onToggle(student.id)}>
        Mark {student.present ? 'absent' : 'present'}
      </button>
    </li>
  );
}

export default function App() {
  const [students, setStudents] = useState(initial);
  const presentCount = students.filter(s => s.present).length;

  function toggle(id) {
    setStudents(current => current.map(student =>
      student.id === id
        ? {...student, present: !student.present}
        : student
    ));
  }

  return (
    <main>
      <h1>Attendance</h1>
      <p>Present: {presentCount} / {students.length}</p>
      <ul>
        {students.map(student =>
          <StudentRow key={student.id}
            student={student} onToggle={toggle} />
        )}
      </ul>
    </main>
  );
}
```

`useState` stores state between renders. `setStudents(current => ...)` uses the latest state, so rapid clicks do not rely on a stale captured array. `map` makes a new array and the spread makes a new object for the changed row. The stable `key` helps React match rows across renders.

## Expected output, test cases and troubleshooting

Initially the screen says `Present: 0 / 2`, both students Absent. Click Asha → 1/2 and Asha Present. Click Asha again → 0/2. Click both → 2/2. These are **expected** outcomes; this example has not been executed here. If the page is blank, inspect the browser console for JSX syntax errors and confirm `src/main.jsx` imports `./App.jsx`. If clicks appear ineffective, confirm you call the state setter rather than mutate `students` directly.

## Viva, conclusion and references

**Q:** Why use JSX braces? **A:** They embed JavaScript expressions in markup, such as `{presentCount}`. **Q:** Why a key? **A:** It identifies sibling list items for reconciliation. **Q:** Is `presentCount` separate state? **A:** No; it is derived from `students` every render, avoiding synchronization bugs. The exercise demonstrates component composition, JSX and state. [React state](https://react.dev/reference/react/useState) · [Vite setup](https://vite.dev/guide/) · [[04-Labs/Semester-VI/CS-356-MJ-P/Lab-Overview|Lab map]].
