---
title: "Web Technology-II — practice questions and model answers"
subject: "Web Technology-II"
subject_code: "CS-353-MJ-T"
semester: VI
type: practice-questions
content_status: in-progress
study_status: not-started
tags: [semester-vi, web-technology-ii, practice-questions]
---

# Web Technology-II — practice questions and model answers

These are generated from the SPPU syllabus PDF pp. 56–57. They are **practice questions**, not verified previous-year questions or predictions. Suggested short/medium/long answer labels help pace revision; the source does not specify question-level marks here. Work through the linked chapter before reading each answer.

## Chapter 1 — Database Connectivity

**Short definition: What is a connection pool?** A pool maintains reusable PostgreSQL client connections for requests. It avoids creating a new connection for every query and imposes a limit on concurrent database connections. It does not prevent SQL injection by itself. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-1|Chapter 1]].

**Conceptual/security question: Why use parameterized queries?** SQL text and values travel separately to the database driver, so a value such as `' OR 1=1 --` is treated as data rather than SQL syntax. Example with `pg`: `pool.query('SELECT * FROM students WHERE id = $1', [id])`. A table or column name cannot be substituted with `$1`; dynamic identifiers need an allowlist or safe identifier handling. Environment variables keep credentials out of committed code, but must still be protected in deployment. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-1|Chapter 1]].

**Program-style question: Sketch a secure lookup.** Create one `Pool` configured from server environment variables. In a route, validate that `req.params.id` has the expected ID form, then `await pool.query('SELECT id, name FROM students WHERE id = $1', [id])`; return 404 for no row and 200 with the row when found. Handle connection errors without exposing credentials. The exact executable setup belongs in [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-1|Chapter 1]] and the CS-356 practical; this is a code outline, not a tested complete program.

## Chapter 2 — CRUD Operations and REST API

**Difference-between: PUT versus POST.** POST usually creates under a collection, such as `POST /students`, with the server assigning the new URI; a successful creation commonly returns 201. PUT targets a known resource URI such as `PUT /students/42` and replaces its representation according to that API's contract; it is defined as idempotent, so repeating the same request has the same intended resource effect. POST is not generally idempotent. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|Chapter 2]].

**Long answer: Design CRUD endpoints for students.** `POST /students` validates and creates a record (201); `GET /students/:id` returns one or 404; `GET /students?page=2&limit=10` returns a bounded page; `PUT /students/:id` validates a replacement and returns 200/204 or 404; `DELETE /students/:id` returns 204 or 404 by the API's chosen contract. Route handlers use parameterized model queries, centralized error handling and consistent status codes. A Postman collection should include sample requests/responses; an OpenAPI document should state parameters, schemas and status codes. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|Chapter 2]].

**Viva: What must Express middleware do after it runs?** It must end the request/response or call `next()` to pass control; otherwise the request waits. Auth middleware ends with 401 on failure and calls `next()` after a verified identity. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|Chapter 2]].

**Problem-solving: Why must a paginated filtered list use the same filter for its count?** Suppose five science students exist among 50 total students. Returning five `science` rows while saying `total: 50` makes the client offer pages that contain no science students. Both the list query and `COUNT(*)` query must use the same `WHERE category = $1` value. Validate page/limit before computing the offset. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2#2.3 CRUD Implementation|Chapter 2 example]].

## Chapter 3 — Introduction to React

**Short definition: Props versus state.** Props are inputs passed into a component by its parent; state is retained by the component and updated through a setter. Changing state schedules a render; the component's UI is recalculated from current props and state. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3|Chapter 3]].

**Conceptual explanation: What happens after `setCount(count + 1)`?** React schedules an update, calls the component with new state, compares the resulting UI with the previous result and commits needed browser changes. The old `count` variable inside the current render does not mutate immediately. When multiple updates depend on the previous value, use functional form `setCount(c => c + 1)`. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3|Chapter 3]].

**Program-style question: Fetch a student list with `useEffect`.** Keep `students`, `loading` and `error` state. In an effect tied to the API URL, start a fetch, parse a successful response, set students; on failure set error; in `finally` clear loading. Use an `AbortController` or ignore flag in cleanup so a stale request does not update the wrong view. The server remains responsible for authorization of the API, even if routing hides the page. This is a design answer; use [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3|Chapter 3]] for the full example.

**Conceptual problem: What happens after two `setCount(count + 1)` calls in one click?** Both calls use the current render's `count` snapshot, so starting at 0 they request 1 twice. The result is 1. Two `setCount(c => c + 1)` calls apply sequential updater functions, giving 2. React then renders the new UI and commits needed DOM changes. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3#3.2 State Management|Chapter 3]].

## Chapter 4 — Forms, Sessions and Cookies

**Diagram/lifecycle: Explain session login.** The browser submits credentials over HTTPS → server validates input and verifies password → server creates a session in its store → browser receives an opaque session-ID cookie → future requests send that cookie → server loads the session → logout destroys the session and clears the cookie. A cookie flag `HttpOnly` limits JavaScript access; `Secure` limits transmission to HTTPS; `SameSite` helps control cross-site sending. These flags do not replace server authorization. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Chapter 4]].

**Difference-between: Sessions versus JWT bearer tokens.** In the stated session model, the server retrieves mutable login state using an opaque cookie identifier, so logout can invalidate the stored session. In a signed-JWT model, the server verifies a bearer token's signature and claims without necessarily looking up session state; the token can remain valid until expiry unless revocation/account checks are added. Cookies and JWTs are different concepts: a JWT can itself be transported in a cookie, and a session ID can be sent in a header. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Chapter 4]].

**Viva: Why validate forms on the server?** Any client can bypass browser or React validation and send an HTTP request directly. The server must validate expected types, lengths and formats before storing or using data, and must still parameterize SQL. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Chapter 4]].

**Trace question: When should `req.session.regenerate` occur during login?** Verify credentials, regenerate the anonymous session ID, then assign authenticated `userId` to the **new** session and save it before redirecting. Assigning userId before regeneration loses that assignment when Express creates the new session. On logout, destroy the server record and clear the matching browser cookie. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4#4.3 Form Processing|Chapter 4]].

## Chapter 5 — Authentication and Authorization

**Short definitions: Authentication versus authorization.** Authentication answers “which account is this?”; authorization answers “may this account perform this action?” A successful password check does not grant every role. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5#5.3 Access Control|Chapter 5]].

**Conceptual explanation: Why do bcrypt hashes differ for equal passwords?** Each registration uses a random salt, so the same password can produce different encoded hashes. `bcrypt.compare` reads the salt and cost from the stored hash to verify a candidate. The hash is not decrypted, and bcrypt's first-72-byte limit must be handled. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5#5.1 Credential Security|Chapter 5]].

**Long answer: Describe a signed JWT and its validation.** The three parts are base64url header, payload and signature. Payload claims are readable; a signature detects changes. After credential verification, the server signs `sub`, server-assigned `role`, issuer, audience and a short expiry. Middleware requires `Authorization: Bearer ...`, verifies signature with the expected algorithm/key, issuer, audience and expiry, checks claim shape, then checks role. Missing/invalid token gets 401; valid user without the required role gets 403. A role may become stale unless the server consults current account state or revokes tokens. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5#5.2 Token-Based Authentication|Chapter 5]].

**Program/viva: What responses should `/admin/reports` produce?** No token: 401. Token with modified `role` payload and original signature: 401. Correctly signed student token: 403. Correctly signed current admin token: access only if a trusted account/role source assigned admin and all middleware checks pass. The [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5#5.3 Access Control|teaching implementation]] intentionally registers only students; it demonstrates the denied path and does not pretend a client can self-assign admin.

## Navigation

[[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Overview|Overview]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Revision|Revision]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Interview-Prep|Supplementary interview preparation]]
