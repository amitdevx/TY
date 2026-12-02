---
title: "Forms, Sessions and Cookies"
subject: "Web Technology-II"
subject_code: "CS-353-MJ-T"
semester: VI
unit: 4
hours: 7
type: unit-note
tags: [semester-vi, web-technology-ii, express, sessions, cookies]
content_status: in-progress
study_status: not-started
---

# Chapter 4 — Forms, Sessions and Cookies

## Chapter overview and motivation

HTTP requests do not carry a built-in memory of who sent a previous request. A login form supplies credentials once, but later requests need a way to identify the same visitor. **Sessions** keep application data on the server and send a session identifier in a browser cookie. Ordinary cookies can also remember non-sensitive preferences. This chapter follows official 4.1–4.4 (SPPU PDF p. 57), building from request/body parsing to a controlled login/logout flow. Chapter 5 goes deeper into bcrypt, JWT and role authorization. The earlier note is preserved as [[08-Resources/Web-Technology-II-Previous-Sessions-Forms-Notes-Supplementary|unreviewed supplementary material]].

## Prerequisites, objectives and official checklist

Revise Express middleware, POST status codes, JavaScript callbacks/Promises, password hashing from [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5|Chapter 5]], and the idea of a browser Cookie header. By the end, trace the session lifecycle, set/read/clear a cookie, validate form fields on the server, explain session regeneration and logout, and compare a session ID with a bearer token accurately.

- [ ] 4.1 Session Management: `express-session` configuration; storage and lifecycle
- [ ] 4.2 Cookies Handling: creating, reading, deleting; `Secure` and `HttpOnly` flags
- [ ] 4.3 Form Processing: server-side validation; login and logout workflow
- [ ] 4.4 Authentication Models: session-based versus token-based comparison

## 4.1 Session Management

A **session** is application state associated with a sequence of requests. `express-session` signs a cookie containing a session ID; session data such as `userId` stays in a server-side store. On a later request, the browser sends the cookie, middleware verifies its signature and loads the session from the store. A signed ID is not a password, and the browser must still protect it because anyone who obtains a valid session ID may impersonate the visitor until it expires or is revoked.

```mermaid
sequenceDiagram
  participant Browser
  participant Express
  participant Store
  Browser->>Express: POST /login with form + session cookie
  Express->>Express: validate form and verify password
  Express->>Store: regenerate ID; save userId
  Express-->>Browser: Set-Cookie with new session ID
  Browser->>Express: GET /profile with cookie
  Express->>Store: load session by ID
  Store-->>Express: userId
  Express-->>Browser: protected response
```

**Lifecycle:** an anonymous visit may create a session for a CSRF token; successful login regenerates its ID to resist fixation; protected requests use `req.session.userId`; inactivity/store expiration or logout ends it. The cookie's expiration and the store's record lifetime are related but separate. The default `MemoryStore` is for development/debugging only: it does not scale to multiple processes and is unsuitable for production. Use a compatible persistent/shared store (for example a PostgreSQL-backed store) and test its TTL behavior before deployment.

`secret` must be a strong unpredictable server value loaded from the environment. `resave: false` avoids writing an unchanged session on every response when supported by the store; `saveUninitialized: false` avoids saving a session that was never modified. `cookie: { httpOnly: true, secure: true, sameSite: 'lax', maxAge: ... }` is appropriate over HTTPS with a matching threat model. `secure: true` cookies will not work on ordinary local HTTP. Behind a trusted HTTPS proxy, configure Express `trust proxy` for your actual proxy hops; do not blindly trust arbitrary forwarded headers.

## 4.2 Cookies Handling

A cookie is a browser-held name/value that the browser sends to matching paths/domains according to cookie rules. It is not automatically trustworthy: a user can change an ordinary cookie. `HttpOnly` prevents JavaScript from *reading* it through `document.cookie`, but it does not stop all XSS harm or CSRF. `Secure` restricts sending to HTTPS (subject to browser localhost behavior). `SameSite` controls cross-site sending; `Lax` allows some top-level safe navigations, `Strict` is more restrictive, and `None` requires `Secure` in modern browsers. A cookie's `maxAge` limits its lifetime. Use HTTPS and avoid storing a role or secret in an unsigned client cookie.

`express-session` reads its own session cookie and does **not** require `cookie-parser`. To read an unrelated preference cookie through `req.cookies`, register `cookie-parser` before the route:

```javascript
const cookieParser = require('cookie-parser');
app.use(cookieParser());

// In a route handler after validating a preference value:
res.cookie('theme', 'dark', {
  httpOnly: true, secure: isHttps, sameSite: 'lax', path: '/', maxAge: 86400000
});
// On a later request: const theme = req.cookies?.theme;
// To remove it: res.clearCookie('theme', { path: '/', sameSite: 'lax', secure: isHttps });
```

This is a **handler fragment**, not a standalone program: `app`, `res`, `req` and `isHttps` come from an Express application and request. Treat `theme` as untrusted and allow only `light`/`dark` before using it. `res.clearCookie` must match relevant original cookie options (especially path/domain); it sends an expired cookie but cannot erase a different-path cookie. Signing a cookie detects tampering if the secret remains safe; it does **not** encrypt the value or make it confidential. `cookie-parser` can verify signed cookies into `req.signedCookies` when configured with a secret; it is not the session store.

## 4.3 Form Processing

A browser form sends fields under each input's `name`. `express.urlencoded({ extended: false })` parses a standard URL-encoded form into `req.body`; `express.json()` handles JSON API bodies. HTML `required`, `type=email` and `maxlength` help the user but can be bypassed, so the server checks type, length and allowed values. A password must be verified using a one-way password hash, not compared directly to a plaintext database field. Missing, malformed and wrong credentials should not leak whether an account exists.

### Complete local login/logout workflow

This example is a **local teaching demonstration**, not a finished production authentication service. It uses one demo user in memory so the session mechanism is visible; a real application would fetch the user's hash from a database and add rate limits, audit logging, a shared session store and deployment security headers. It includes a CSRF token for POST login/logout because browser cookies are sent automatically. Use Node.js 24, Express 5, `express-session` and bcrypt. The example was reviewed against the official APIs; execution status appears in the progress record.

In a fresh directory run `npm init -y` and `npm install express@5 express-session bcrypt`. Generate a long random `SESSION_SECRET` and choose your own `DEMO_PASSWORD`; set `DEMO_EMAIL` too. For local use, an ignored `.env` file can hold these and `node --env-file=.env session-demo.cjs` can load them. Never commit real secret values. Save the following as `session-demo.cjs`:

```javascript
const express = require('express');
const session = require('express-session');
const bcrypt = require('bcrypt');
const { randomBytes, timingSafeEqual } = require('node:crypto');

const secret = process.env.SESSION_SECRET;
const email = process.env.DEMO_EMAIL;
const password = process.env.DEMO_PASSWORD;
if (!secret || secret.length < 32 || !email || !password) {
  throw new Error('Set SESSION_SECRET (32+ characters), DEMO_EMAIL and DEMO_PASSWORD');
}

const app = express();
app.use(express.urlencoded({ extended: false, limit: '8kb' }));
app.use(session({
  name: 'ty.sid',
  secret,
  resave: false,
  saveUninitialized: false,
  cookie: {
    httpOnly: true,
    secure: false, // local HTTP demo only; use true with HTTPS in production
    sameSite: 'lax',
    maxAge: 30 * 60 * 1000,
    path: '/'
  }
}));

const token = () => randomBytes(32).toString('hex');
function validToken(received, expected) {
  if (typeof received !== 'string' || typeof expected !== 'string' ||
      !/^[a-f0-9]{64}$/.test(received) || !/^[a-f0-9]{64}$/.test(expected)) {
    return false;
  }
  return timingSafeEqual(Buffer.from(received, 'hex'), Buffer.from(expected, 'hex'));
}
const regenerate = req => new Promise((resolve, reject) =>
  req.session.regenerate(error => error ? reject(error) : resolve()));
const save = req => new Promise((resolve, reject) =>
  req.session.save(error => error ? reject(error) : resolve()));
const destroy = req => new Promise((resolve, reject) =>
  req.session.destroy(error => error ? reject(error) : resolve()));

async function start() {
  const demoHash = await bcrypt.hash(password, 12);
  app.get('/login', (req, res) => {
    req.session.csrfToken = token();
    res.type('html').send(`<!doctype html><html lang="en"><body>
      <form action="/login" method="post">
        <input name="csrf" type="hidden" value="${req.session.csrfToken}">
        <label>Email <input name="email" type="email" required></label>
        <label>Password <input name="password" type="password" required></label>
        <button type="submit">Sign in</button>
      </form></body></html>`);
  });

  app.post('/login', async (req, res) => {
    const body = req.body ?? {};
    if (!validToken(body.csrf, req.session.csrfToken)) {
      return res.status(403).send('Invalid form token');
    }
    if (typeof body.email !== 'string' || body.email.length > 254 ||
        typeof body.password !== 'string' || body.password.length === 0 ||
        body.password.length > 1024) {
      return res.status(400).send('Invalid form');
    }
    const matches = body.email === email && await bcrypt.compare(body.password, demoHash);
    if (!matches) return res.status(401).send('Invalid credentials');

    await regenerate(req); // discard the anonymous ID before assigning identity
    req.session.userId = 'demo-user';
    req.session.csrfToken = token();
    await save(req); // persist before sending a redirect
    res.redirect(303, '/profile');
  });

  app.get('/profile', (req, res) => {
    if (req.session.userId !== 'demo-user') return res.status(401).send('Sign in');
    res.type('html').send(`<!doctype html><html lang="en"><body>
      <p>Signed in as demo user.</p>
      <form action="/logout" method="post">
        <input name="csrf" type="hidden" value="${req.session.csrfToken}">
        <button type="submit">Sign out</button>
      </form></body></html>`);
  });

  app.post('/logout', async (req, res) => {
    if (req.session.userId !== 'demo-user') return res.status(401).send('Sign in');
    if (!validToken(req.body?.csrf, req.session.csrfToken)) {
      return res.status(403).send('Invalid form token');
    }
    await destroy(req);
    res.clearCookie('ty.sid', { path: '/', sameSite: 'lax', httpOnly: true });
    res.redirect(303, '/login');
  });

  app.use((error, req, res, next) => {
    console.error(error); // server-side diagnostics, never expose the stack
    if (res.headersSent) return next(error);
    res.status(500).send('Server error');
  });
  app.listen(3000, () => console.log('Local demo: http://localhost:3000/login'));
}
start().catch(error => { console.error(error); process.exitCode = 1; });
```

**Trace:** GET `/login` creates an anonymous session containing a random CSRF token. Browser receives `ty.sid`; the hidden form value matches the server's token. POST validates the token and fields, verifies bcrypt hash, then calls `regenerate`. Only **after** regeneration does it store `userId`, create a new CSRF token and save the new session. The 303 response makes the browser GET `/profile`, which displays only if the new cookie identifies the saved session. POST `/logout` validates the current token, destroys server state, clears the cookie and redirects. A copied old session cookie should not gain the authenticated user ID.

**Expected tests:** correct credentials and form token reach profile; wrong password returns 401; no CSRF token returns 403; direct `/profile` before login returns 401; logout returns to login and old session cannot reopen profile. The demo runs on local HTTP with `secure:false` for learning only. Behind HTTPS in a real deployment, use `secure:true`, configure trusted proxy settings if necessary, set an appropriate same-site policy, and use a shared store. `HttpOnly` does not replace CSRF or output encoding. Do not display passwords or session IDs in logs.

## 4.4 Authentication Models

A **session-based** flow stores the authenticated identity in server session data; the browser holds an opaque ID cookie. A **token-based** flow may send a signed JWT bearer token with each request; the server validates its signature, issuer/audience/expiry and current authorization policy. A JWT can still depend on server state for revocation or current roles, so “tokens are always fully stateless” is false. A session can also be backed by a shared store across server instances, so “sessions cannot scale” is false. The differences are design tradeoffs.

| Question | Server session | Signed bearer token |
|---|---|---|
| What does client send? | Opaque session ID, commonly a cookie | Token, commonly in Authorization header or cookie |
| Where is main identity state? | Server store | Token claims plus any server checks |
| Simple revocation? | Delete/invalidate stored session | Requires expiry/revocation strategy |
| Main browser risk | Stolen session ID; cookie-triggered CSRF | Stolen token; if cookie-carried, CSRF also applies |
| Scaling consideration | Shared/replicated session store | Key management and revocation consistency |

Neither method is inherently immune to XSS or CSRF. An HttpOnly cookie reduces direct script access to the token/ID, but injected script can still make same-origin requests. Storing a bearer token in JavaScript-accessible storage exposes it to script execution. The actual transport and controls matter more than the label “session” or “JWT.” Chapter 5 gives JWT structure and role checks.

## Common mistakes, examination preparation and practice

- Assigning `req.session.userId` **before** `regenerate` loses the assignment when the new empty session replaces the old one.
- A signed cookie is integrity-protected, not encrypted or automatically authorized.
- `cookie-parser` is optional for custom cookie parsing; `express-session` does not need it for its own cookie.
- Clearing the wrong cookie name/path leaves the browser's real cookie intact; destroying the server record is still essential.
- A browser form's `required` attribute is not server validation.
- SameSite helps reduce CSRF but does not cover every same-site or application-specific threat; use an explicit anti-CSRF design for state changes.
- `MemoryStore` is not a production session store.

For a long answer, draw the browser-cookie → Express middleware → store flow, show the regeneration point during login and destruction point during logout, then compare sessions and JWTs by transport, revocation and browser threats. Do not claim `HttpOnly` prevents all XSS or that JWT automatically solves scaling.

**Practice:** (1) Predict what happens if userId is set before `regenerate`. (2) Explain why a copied hidden `role=admin` value cannot authorize an action. (3) Add a form field `theme` and validate it against `light`/`dark` before setting a cookie. (4) Describe how a browser request using a stolen session ID differs from one using an expired JWT. (5) Explain which values are inside the `ty.sid` cookie and which stay in the session store.

> [!question]- Check your reasoning
> (1) The new session has no userId unless it is set again. (2) The browser controls hidden fields. (5) The browser cookie carries a signed session identifier; `userId` and CSRF token stay in server session data, although the CSRF token is also sent to the legitimate page as a hidden value.

## Quick revision, references and navigation

`express-session` stores data server-side and sends a signed ID cookie. `regenerate` before assigning authenticated identity; save before redirect; destroy on logout. `res.cookie` sets a browser value; `req.cookies` needs `cookie-parser` for ordinary cookies; `res.clearCookie` needs matching attributes. `HttpOnly` limits script reading, `Secure` limits transport, `SameSite` affects cross-site sending. Validate all form data on the server. Sessions and JWTs have different state/revocation choices, not a universal winner.

- [ ] I can trace login, protected request and logout without losing session state.
- [ ] I can explain what cookie attributes protect and what they do not.
- [ ] I can compare sessions and tokens without absolute claims.

- SPPU, *T.Y.B.Sc. (Computer Science), NEP CBCS 2026–27*, PDF p. 57.
- [Express session middleware](https://expressjs.com/en/resources/middleware/session/), [cookie parser](https://expressjs.com/en/resources/middleware/cookie-parser/), and [clearCookie](https://expressjs.com/en/5x/api/response/).
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet).

[[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3|Previous chapter]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5|Next chapter]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Revision|Revision]]
