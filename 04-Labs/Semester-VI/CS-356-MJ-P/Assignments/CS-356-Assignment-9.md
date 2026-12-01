---
title: "CS-356 Assignment 9 — hooks, routing and API"
subject_code: "CS-356-MJ-P"
semester: VI
assignment: 9
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, react, routing, practical]
---

# Assignment 9 — React Hooks and client-side routing with API integration

**Official scope:** `useState`, `useEffect`, API integration with client-side routing and a multi-page React Router application. One slot (SPPU PDF pp. 65–66). This is an illustrative exercise, not a completed submission.

## Aim, prerequisites and setup

Build a home page and a user directory. The directory loads public JSON from an HTTP API; clicking a user opens a route with that user's ID. Revise [[04-Labs/Semester-VI/CS-356-MJ-P/Assignments/CS-356-Assignment-8|Assignment 8]], React state and HTTP status codes. Use the Vite React setup from Assignment 8 in a new project and run `npm install react-router`. The following uses React Router's documented **declarative mode**; import routing APIs from `react-router`.

## Design and implementation

`BrowserRouter` observes the browser URL, `Routes` selects a page, and `Link` changes the URL without a full document reload. `useEffect` starts a fetch after render. `AbortController` stops the request on unmount; loading, error and empty states are distinct. Replace `src/main.jsx` and `src/App.jsx`.

`src/main.jsx`:

```jsx
import React from 'react';
import {createRoot} from 'react-dom/client';
import {BrowserRouter} from 'react-router';
import App from './App.jsx';

createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <BrowserRouter><App /></BrowserRouter>
  </React.StrictMode>
);
```

`src/App.jsx`:

```jsx
import {useEffect, useState} from 'react';
import {Link, Route, Routes, useParams} from 'react-router';

const API = 'https://jsonplaceholder.typicode.com/users';

function Users() {
  const [users, setUsers] = useState([]);
  const [status, setStatus] = useState('loading');
  const [error, setError] = useState('');

  useEffect(() => {
    const controller = new AbortController();
    async function load() {
      try {
        setStatus('loading');
        const response = await fetch(API, {signal: controller.signal});
        if (!response.ok) throw new Error('HTTP ' + response.status);
        const data = await response.json();
        if (!Array.isArray(data)) throw new Error('Unexpected API response');
        setUsers(data);
        setStatus('ready');
      } catch (cause) {
        if (cause.name !== 'AbortError') {
          setError(cause.message);
          setStatus('error');
        }
      }
    }
    load();
    return () => controller.abort();
  }, []);

  if (status === 'loading') return <p>Loading users…</p>;
  if (status === 'error') return <p role="alert">Load failed: {error}</p>;
  if (users.length === 0) return <p>No users found.</p>;
  return <ul>{users.map(user =>
    <li key={user.id}>
      <Link to={'/users/' + user.id}>{user.name}</Link>
    </li>
  )}</ul>;
}

function UserDetail() {
  const {id} = useParams();
  const [user, setUser] = useState(null);
  const [status, setStatus] = useState('loading');

  useEffect(() => {
    const controller = new AbortController();
    async function load() {
      try {
        setStatus('loading');
        const response = await fetch(API + '/' + encodeURIComponent(id),
          {signal: controller.signal});
        if (response.status === 404) {
          setStatus('missing');
          return;
        }
        if (!response.ok) throw new Error('HTTP ' + response.status);
        const data = await response.json();
        if (!data || typeof data.name !== 'string') {
          throw new Error('Unexpected API response');
        }
        setUser(data);
        setStatus('ready');
      } catch (cause) {
        if (cause.name !== 'AbortError') setStatus('error');
      }
    }
    load();
    return () => controller.abort();
  }, [id]);

  if (status === 'loading') return <p>Loading user…</p>;
  if (status === 'missing') return <p>User not found.</p>;
  if (status === 'error') return <p role="alert">Could not load user.</p>;
  return <article><h2>{user.name}</h2><p>{user.email}</p></article>;
}

export default function App() {
  return (
    <main>
      <nav><Link to="/">Home</Link> · <Link to="/users">Users</Link></nav>
      <Routes>
        <Route path="/" element={<h1>Student directory demo</h1>} />
        <Route path="/users" element={<Users />} />
        <Route path="/users/:id" element={<UserDetail />} />
        <Route path="*" element={<p>Page not found.</p>} />
      </Routes>
    </main>
  );
}
```

The `id` dependency causes a new detail fetch when the route changes. This API is a public placeholder, **not real student data**. Do not place credentials in a browser bundle. React Strict Mode may run a development effect setup/cleanup cycle twice; aborting the stale request prevents it from overwriting current state.

## Execution, expected output and tests

Run `npm run dev` and open the printed URL. Home shows a title; Users first shows loading, then names if the API is reachable. Clicking the first user should show “Leanne Graham” with an email based on the API response observed during preparation; live data could change. `/users/999` should show “User not found”, and an unknown route should show “Page not found”. Test offline mode to see an error instead of a blank page. This implementation has **not been run** in this repository; only the API response format was inspected.

## Troubleshooting, viva and conclusion

If links reload the whole document, use React Router `Link`, not a plain anchor. If a detail page is blank, check the route parameter and network response. **Q:** Why `useEffect`? **A:** Fetch synchronizes the component with an external system after render. **Q:** Why abort? **A:** To stop stale requests after navigation/unmount. **Q:** What is client-side routing? **A:** URL changes select UI within the SPA without downloading a new HTML document for each route. [React effect](https://react.dev/reference/react/useEffect) · [React Router setup](https://reactrouter.com/start/declarative/installation) · [Routing](https://reactrouter.com/start/declarative/routing) · [[04-Labs/Semester-VI/CS-356-MJ-P/Lab-Overview|Lab map]].
