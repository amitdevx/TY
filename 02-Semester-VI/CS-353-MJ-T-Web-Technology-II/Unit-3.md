---
title: "Introduction to React"
subject: "Web Technology-II"
subject_code: "CS-353-MJ-T"
semester: VI
unit: 3
hours: 10
type: unit-note
tags: [semester-vi, web-technology-ii, react]
content_status: in-progress
study_status: not-started
---

# Chapter 3 — Introduction to React

## Chapter overview

A web page that displays server data must change when a user clicks, a response arrives, or the URL changes. React lets you describe the interface as components whose output depends on **props** and **state**. It then coordinates rendering and DOM updates. This 10-hour chapter follows official 3.1–3.4 (SPPU PDF p. 57), beginning with one component and progressing to API data and client-side routing. The earlier React chapter is preserved as [[08-Resources/Web-Technology-II-Previous-React-Notes-Supplementary|unreviewed supplementary material]].

## Why do we need this chapter?

Without a UI model, code may directly query and rewrite DOM nodes after every event, making it hard to tell which state belongs to which screen. React's model is: current props/state → component output → browser view. An event updates state; React renders again and commits necessary DOM changes. A fetch is an external interaction and needs explicit loading, error and cleanup behavior. The backend in [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|Chapter 2]] supplies JSON; React presents it.

## Prerequisites, objectives and official checklist

Revise JavaScript functions, arrays, objects, promises, `fetch`, HTML forms, HTTP and ES modules. You should be able to trace a render, write JSX and a component, distinguish props/state, use `useState` and `useEffect` correctly, fetch the Chapter 2 API, and configure a basic route.

- [ ] 3.1 React Fundamentals: components/JSX; rendering flow and virtual DOM concept
- [ ] 3.2 State Management: props versus state; updating UI dynamically
- [ ] 3.3 React Hooks: `useState`; `useEffect` for lifecycle and API calls
- [ ] 3.4 Integration and Routing: fetching backend APIs; basic client-side routing

The code below targets React with a current Vite React project and React Router's **declarative** API (`react-router` package). React Router packages and imports differ across major versions; check the installed package, rather than mixing v6 `react-router-dom` instructions with v7 documentation.

## 3.1 React Fundamentals

### Components and JSX syntax

A **component** is a function that returns a description of UI. Its name begins with a capital letter so JSX distinguishes it from an HTML tag. The function receives **props**, an object of values supplied by its parent. It should calculate output without changing props or causing external side effects during render.

```jsx
function StudentCard({ student }) {
  return (
    <article>
      <h2>{student.name}</h2>
      <p>Marks: {student.marks}</p>
    </article>
  );
}

const student = { id: 1, name: 'Asha', marks: 91 };
// In a parent's return: <StudentCard student={student} />
```

JSX resembles HTML but is JavaScript syntax compiled by the build tool. `{student.name}` evaluates a JavaScript expression and becomes text. Use `className` for a CSS class, `htmlFor` on a label, and `onClick={handler}` for a click callback. Components return one enclosing element or a fragment (`<>...</>`). A list of components needs a stable `key`, such as `<StudentCard key={student.id} student={student} />`; keys help React associate list children between renders. An array index is poor when items can reorder, because state may attach to the wrong row.

React escapes text inserted through normal JSX expressions. Do not use `dangerouslySetInnerHTML` with untrusted API text. JSX values are not HTML strings: `'<b>Asha</b>'` in `{...}` displays as text rather than becoming a bold element. JavaScript conditions can choose markup:

```jsx
function Result({ students }) {
  if (students.length === 0) return <p>No students found.</p>;
  return <ul>{students.map(s => <li key={s.id}>{s.name}</li>)}</ul>;
}
```

This empty state is different from a network failure; a caller should represent those separately. A component tree forms naturally: `App` renders `StudentPage`, which renders `Result`, which renders list items. A child should receive needed data through props rather than reaching into its parent's local variable.

### Rendering flow and virtual DOM concept

A **render** is React calling components to calculate what UI should look like. A **commit** is React applying changes to the DOM. Finally the browser paints pixels. A state setter requests another render; it does not immediately mutate the DOM or the state value inside the current event handler.

```mermaid
flowchart LR
  A[Event or new props] --> B[Render: call components]
  B --> C[Compare output with prior tree]
  C --> D[Commit needed DOM changes]
  D --> E[Browser paints]
```

“Virtual DOM” is a common teaching term for React's in-memory element description. The useful mental model is **reconciliation**: React compares the previous and next render trees and preserves or replaces component/DOM identity according to element type, position and keys. It does not promise the mathematically smallest possible set of DOM operations or that every rerender touches the DOM. If output is unchanged, React may leave DOM nodes untouched. If a list key changes, React may recreate that item's component and lose local state. Rendering can occur without a browser commit, so do not perform a network request or other side effect during render.

**Trace:** `StudentCard` receives `{name:'Asha'}`. Parent later passes `{name:'Bela'}` at the same position with the same key/type. React calls the component again and changes its heading text. If parent changes the component type or key, React may replace the old component, resetting its local state. This distinction helps diagnose unexpected form resets.

## 3.2 State Management

### Props versus state

**Props** are read-only inputs to a component, supplied by a parent. **State** is data React remembers for a component instance between renders. A child must not mutate its props, and state should be changed through its setter. If two siblings need to coordinate a selected student, lift the shared state to their nearest common parent and pass values/callbacks down; avoid two independent copies that can disagree.

| Question | Props | State |
|---|---|---|
| Who owns the value? | Parent/caller | Component that declares it |
| Can this component assign to it? | No | Request a new value with setter |
| What can change the view? | New prop from parent | State update triggers render |

A state value is a **snapshot for one render**. Suppose a handler runs `setCount(count + 1); setCount(count + 1);` while `count` was 0: both calculations use the same snapshot, so the result is 1, not 2. To express two sequential increments, use `setCount(c => c + 1)` twice; React queues both updater functions and applies them in order. This is why prior-state updates use functional setters.

### Updating UI dynamically

```jsx
import { useState } from 'react';

export function ScoreCounter() {
  const [score, setScore] = useState(0);
  return (
    <section>
      <p>Score: {score}</p>
      <button onClick={() => setScore(s => s + 1)}>Add one</button>
      <button onClick={() => { setScore(s => s + 1); setScore(s => s + 1); }}>
        Add two
      </button>
    </section>
  );
}
```

Initial score is 0; clicking Add two once requests state 2 and React renders “Score: 2.” `score++` would mutate a local snapshot but would not ask React to render. For arrays/objects, create a new value: `setStudents(list => [...list, newStudent])` or `setStudents(list => list.filter(s => s.id !== removedId))`. Mutating the existing array in place can leave React unaware of a meaningful change and also corrupt prior render snapshots. Keep only necessary state: if `passedCount` can be calculated from `students` during render, do not store a second value that might become stale.

## 3.3 React Hooks

A **Hook** is a React function that lets a component use React features. Call Hooks at the top level of a component or custom Hook, in the same order on every render. Do not call `useState` inside an `if`, loop or event callback. This rule lets React associate each Hook call with its stored state.

### `useState` for state handling

`const [value, setValue] = useState(initial)` gives the current render's value and a setter. `initial` is used for initial state; a later prop change does not automatically reinitialize it. A state setter may batch updates, so logging `value` immediately after `setValue(...)` logs the old render's snapshot. If a value should always equal a prop, use the prop directly rather than copying it into state without a reason.

A useful small test is to click Add one, Add two, then Add one on `ScoreCounter`: expected scores are 1, 3, 4. Try replacing functional setters with `setScore(score + 1)` and predict why Add two then adds only one. This example isolates the state model before API calls make timing more complex.

### `useEffect` for lifecycle and API calls

An Effect synchronizes a component with an **external system**, such as a network connection, timer, subscription or request. It runs after React commits, not while the component function calculates JSX. The dependency array identifies reactive values it uses. With `[studentId]`, React runs setup on mount and when `studentId` changes; before the next setup or on unmount it runs cleanup. Without an array, setup follows every commit. With `[]`, it normally runs after mount, but development Strict Mode intentionally performs an extra setup/cleanup cycle to detect missing cleanup. Therefore do not promise an Effect runs exactly once in every environment.

```jsx
import { useEffect, useState } from 'react';

function Clock() {
  const [seconds, setSeconds] = useState(0);
  useEffect(() => {
    const timer = setInterval(() => setSeconds(s => s + 1), 1000);
    return () => clearInterval(timer);
  }, []);
  return <p>Elapsed: {seconds}</p>;
}
```

The setup starts one timer; cleanup clears it before remount/unmount. Without cleanup, leaving and returning to the component could accumulate timers. The updater form uses the latest state, so `seconds` need not be an Effect dependency. An event-specific action such as “submit this form” belongs in the event handler, not an Effect watching a flag, because the event directly supplies its cause.

For a fetch Effect, check `response.ok` before JSON parsing: `fetch` resolves its Promise for HTTP 404/500 responses. Abort or ignore stale responses when a parameter changes, or an older request can overwrite a newer screen. React's docs allow ignoring stale results even if the network request itself cannot be undone. Do not leave `error` from a previous request visible after starting a new one.

## 3.4 Integration and Routing

### Fetching backend APIs

The following complete component reads the Chapter 2 list route. It handles loading, HTTP errors, empty results, pagination and stale requests. Put it in `src/StudentList.jsx` of a Vite React project. The API URL `/api/students` assumes the frontend is served from the same origin as the Express API or a Vite development proxy is configured. The code was **reviewed against React documentation but not compiled or browser-run here**.

```jsx
import { useEffect, useState } from 'react';

export default function StudentList() {
  const [page, setPage] = useState(1);
  const [students, setStudents] = useState([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const controller = new AbortController();
    async function load() {
      setLoading(true);
      setError('');
      try {
        const response = await fetch(`/api/students?page=${page}&limit=10`, {
          signal: controller.signal
        });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const body = await response.json();
        if (!Array.isArray(body.data) || !Number.isInteger(body.total)) {
          throw new Error('Unexpected API response');
        }
        if (!controller.signal.aborted) {
          setStudents(body.data);
          setTotal(body.total);
        }
      } catch (cause) {
        if (!controller.signal.aborted) {
          setError('Could not load students. Try again later.');
          setStudents([]);
          setTotal(0);
        }
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    }
    load();
    return () => controller.abort();
  }, [page]);

  return (
    <section>
      <h1>Students</h1>
      {loading ? <p>Loading...</p> : error ? <p role="alert">{error}</p> :
        students.length === 0 ? <p>No students on this page.</p> :
        <ul>{students.map(s => <li key={s.id}>{s.name}: {s.marks}</li>)}</ul>}
      <button disabled={loading || !!error || page === 1}
              onClick={() => setPage(p => p - 1)}>Previous</button>
      <span> Page {page} </span>
      <button disabled={loading || !!error || page * 10 >= total}
              onClick={() => setPage(p => p + 1)}>Next</button>
    </section>
  );
}
```

**Execution flow:** Mount → loading appears → fetch starts → on HTTP 200, parse JSON → verify top-level shape → show list/empty state → click Next → `page` changes → old Effect cleanup aborts old request → new request begins. On 404/500 or network failure, show a controlled error. This example validates only the top-level response shape; a production boundary should validate each record too. Empty page 2 can occur if rows were deleted between requests; a more polished UI could move back to page 1 or previous valid page.

For local setup, use Node 24, `npm create vite@latest student-ui -- --template react`, `cd student-ui`, `npm install`, and `npm run dev`. Vite's `index.html` is at the project root and React typically mounts via `createRoot` from `react-dom/client`; older `ReactDOM.render` setup is obsolete. Configure a Vite proxy for `/api` to Express port 3000 or serve both behind one origin; otherwise a fetch to the Vite server may return its HTML fallback instead of JSON, causing the shape check to fail. In `src/App.jsx`, import and render `<StudentList />`. A build with `npm run build` is a useful check after installing dependencies. These steps are instructions, not a claim that this environment ran the app.

### Basic client-side routing

React itself does not prescribe a router. React Router's declarative mode maps a browser path to a component without a full document navigation. Install `react-router` (current declarative documentation), import `BrowserRouter`, `Routes`, `Route`, `Link` and `useParams` from that package. Do not assume the old `react-router-dom` install path is identical across versions.

```jsx
import { BrowserRouter, Link, Route, Routes, useParams } from 'react-router';
import StudentList from './StudentList';

function StudentDetail() {
  const { id } = useParams();
  return <h1>Student ID: {id}</h1>;
}
function NotFound() { return <p>Page not found.</p>; }

export function AppRoutes() {
  return (
    <BrowserRouter>
      <nav><Link to="/students">Students</Link></nav>
      <Routes>
        <Route path="/students" element={<StudentList />} />
        <Route path="/students/:id" element={<StudentDetail />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </BrowserRouter>
  );
}
```

`/students/42` renders “Student ID: 42”; `useParams` returns a **string**, so validate/convert before a numeric API lookup. `Link` changes client-side navigation and browser history. A direct refresh of `/students/42` needs server fallback to the app entry document. Client routes do not authorize access to `/api/students/42`; the Express server must enforce any protected operation. The detail component above intentionally isolates routing and does not fetch a record; combine its ID with a guarded fetch Effect as an independent exercise.

## Solved problems and examination preparation

**Problem 1:** A list renders `[{id:1,name:'Asha'}, {id:2,name:'Bela'}]` using array index as key. It reorders to Bela, Asha. Why might an editable input show the wrong person's draft? React associates child state by position/index. Stable `id` keys preserve each student's identity across reordering.

**Problem 2:** A user selects student 1, then quickly student 2. Request 2 finishes first, request 1 later. Without cleanup, the old response can overwrite the detail for student 2. Abort or ignore the previous request in the Effect cleanup keyed by `id`; only the current request updates state. This is a race, not a rendering bug.

For a 10-hour chapter answer, show a component and JSX, describe trigger → render → commit, explain props and state with one snapshot example, then trace a `useEffect` API request through loading/success/error/cleanup. Include a route with `:id` and a `Link` where asked. Avoid claiming “virtual DOM always makes React faster”; performance depends on work, rendering, DOM and network behavior.

## Common mistakes and independent practice

- Mutating a prop or state array directly bypasses the intended state update model.
- Calling a Hook in an `if` changes call order between renders.
- Assuming `setCount` changes the current handler's `count` snapshot leads to stale calculations.
- `fetch` resolving does not mean HTTP success; check `response.ok`.
- `useEffect(..., [])` is not a universal “exactly once” guarantee in development Strict Mode.
- A React Router view check is not server authorization.
- A key should identify the same item across list reorders.

**Practice:** (1) Predict the result of two `setCount(count + 1)` calls and two updater calls. (2) Write a `StudentCard` and `Result` for three records, then reorder them; choose keys. (3) Extend `StudentDetail` to fetch `/api/students/:id`, with 400/404/network error states and abort cleanup. (4) Draw the render/commit flow after a page change. (5) Explain why a server must handle deep-link refresh and protected API access separately.

> [!question]- Check your reasoning
> (1) From 0, the two snapshot setters produce 1; two functional updaters produce 2. (3) A string route ID needs validation; a 404 must be shown as “not found,” not an endlessly loading screen. (5) Browser routing decides a view, while the server serves the initial document and authorizes data access.

## Quick revision and mastery checklist

Component + props/state → JSX. Render calculates UI; commit updates DOM; browser paints. Keys preserve list identity. Props belong to parent; state is a render snapshot owned by the component. `useState` queues updates; functional updater uses prior queued value. `useEffect` synchronizes with outside systems and cleans up. `fetch` needs status check and stale-response handling. React Router maps URL paths to components; it is separate from API security.

- [ ] I can explain rendering without the false “always minimal DOM” promise.
- [ ] I can solve a stale-state and stale-response example.
- [ ] I can implement loading, empty, error and success as distinct UI states.
- [ ] I can read a route parameter and explain its type and security limits.

## References and navigation

- SPPU, *T.Y.B.Sc. (Computer Science), NEP CBCS 2026–27*, PDF p. 57.
- [React render and commit](https://react.dev/learn/render-and-commit), [state snapshots](https://react.dev/learn/state-as-a-snapshot), [Effects](https://react.dev/learn/synchronizing-with-effects), and [useState](https://react.dev/reference/react/useState).
- [Vite setup](https://vite.dev/guide/) and [React Router declarative installation](https://reactrouter.com/start/declarative/installation).

[[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|Previous chapter]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Next chapter]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Revision|Revision]]
