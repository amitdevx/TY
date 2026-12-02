---
title: "Web Technology-II — quick revision"
subject: "Web Technology-II"
subject_code: "CS-353-MJ-T"
semester: VI
type: revision
content_status: in-progress
study_status: not-started
tags: [semester-vi, web-technology-ii, revision]
---

# Web Technology-II — quick revision

This condenses the **official five chapters** from SPPU PDF pp. 56–57. Read the linked chapter explanations before using it as a recall sheet. Chapter hours are 4, 6, 10, 7 and 3; no question-frequency claim follows from those durations.

## Chapter 1 — Database Connectivity

`pg` connects Node.js to PostgreSQL. A **pool** reuses database connections, avoiding a new connection for every request. A **parameterized query** keeps SQL structure separate from user values, for example `SELECT * FROM students WHERE id = $1` with `[id]` passed as parameters. Do not interpolate user text into SQL. Put database credentials in the server environment and keep them out of source control. Pooling improves resource management, but it does not replace input validation or SQL parameterization. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-1|full explanation]].

## Chapter 2 — CRUD Operations and REST API

| Operation | Common HTTP method | Typical successful response |
|---|---|---|
| Create | POST | 201 Created (often with resource location/body) |
| Read | GET | 200 OK |
| Update entire resource | PUT | 200 OK or 204 No Content |
| Delete | DELETE | 204 No Content or 200 OK |

REST models resources with URLs and uses HTTP methods/status codes consistently. Express **routing** matches method/path; **middleware** runs in request order and either responds or calls `next()`. Express 5 also forwards rejected async handlers to error middleware. An MVC-style arrangement separates data access, request control and representation. Pagination limits returned rows; a filtered page's total must use the **same filter**. Postman collections record runnable examples; OpenAPI documents paths, methods, inputs and responses. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|full explanation]].

## Chapter 3 — Introduction to React

A **component** returns UI from props and state. **JSX** describes the UI shape; React's update has trigger → render → commit, then browser paint. A render need not change the DOM. **Props** come from a parent; **state** belongs to a component instance and changes through a setter such as `setCount`. State is a snapshot in each render; use `setCount(c => c + 1)` when the next value depends on the previous one. `useEffect` synchronizes with an external system, such as an API request; dependencies determine when the effect reruns, and cleanup can cancel/ignore stale work. Fetching an API needs distinct loading, empty, success and error states, and `fetch` needs an HTTP status check. Basic client-side routing switches views based on URL, but the server must still handle direct requests appropriately. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3|full explanation]].

## Chapter 4 — Forms, Sessions and Cookies

A server session stores login state on the server and sends the browser an opaque session identifier, usually in a cookie. The cookie is not the whole session. `express-session` needs a suitable store outside a single-process demo; its default memory store is not a production store. `HttpOnly` limits JavaScript access to a cookie; `Secure` restricts its transport to HTTPS; `SameSite` controls some cross-site sending behavior. Server-side form validation remains necessary even if React validates the form. On login, **regenerate the session ID before storing user identity**, then save before redirect. Logout destroys server state and clears the matching cookie. Cookie-based state changes need a CSRF defense. A token approach instead asks the client to send a signed bearer token, which the server verifies on each request. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|full explanation]].

## Chapter 5 — Authentication and Authorization

**Authentication** establishes identity; **authorization** checks permission. `bcrypt.hash(password, cost)` stores an adaptive salted verifier; `bcrypt.compare(candidate, storedHash)` verifies without decryption. Different salts yield different hashes for equal passwords. The bcrypt implementation used in [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5|Chapter 5]] processes only the first 72 UTF-8 bytes, so enforce a byte limit rather than silently truncating.

A signed JWT is `base64url(header).base64url(payload).base64url(signature)`. Payload encoding is readable, not confidential. A server signs a short-lived token after password verification; a protected route verifies the signature, expected algorithm, issuer, audience and expiry, then checks a server-assigned role. Missing/invalid authentication returns **401**; a valid identity denied a role returns **403**. Signed roles can become stale until expiry or server-side revocation/account checks. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5#5.3 Access Control|full middleware example]].

## Rapid recall and common mistakes

1. Why is `$1` with a parameter array safer than SQL string concatenation?
2. What happens if Express middleware neither responds nor calls `next()`?
3. Which React value changes through a state setter: props or state?
4. What does a session cookie hold versus a server session store?
5. Why is `jwt.decode` insufficient for authentication?
6. Why does hiding an admin UI control fail to protect an API route?

Avoid treating a verified password as permanent authorization, a JWT signature as encryption, or client-side validation as a substitute for server checks. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Important-Questions|Practice questions and answers]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Overview|Overview]].
