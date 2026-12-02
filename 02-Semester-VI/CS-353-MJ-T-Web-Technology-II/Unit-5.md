---
title: "Authentication and Authorization"
subject: "Web Technology-II"
subject_code: "CS-353-MJ-T"
semester: VI
unit: 5
hours: 3
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, web-technology-ii, authentication]
---

# Chapter 5 — Authentication and Authorization

[[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Overview|Overview]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Syllabus|Syllabus]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Previous]] · [[04-Labs/Semester-VI/CS-356-MJ-P/Lab-Overview|CS-356 practical]]

## Chapter Overview

A login form by itself proves nothing: the server must verify a credential, issue a trustworthy proof of identity, and check permissions on every protected request. This three-hour SPPU chapter (PDF p. 57) covers bcrypt password hashing, JWTs and role-based route middleware. [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Chapter 4]] covers session/cookie login and the comparison with token authentication. The former React forms and deployment material is preserved as [[08-Resources/Web-Technology-II-Forms-and-Deployment-Supplementary|supplementary reading]].

## Why Do We Need This Chapter?

Imagine a student portal with `/me` and `/admin/reports`. If a browser merely sends `role=admin`, anyone can change that text. The server must first authenticate the user—establish **who** sent the request—and then authorize the action—decide **whether that identity may access the route**. A password is a secret used at login; it should not be sent on every later request or stored in plain text in a database.

## Learning Objectives and Prerequisite Revision

After this chapter, you should explain why salted adaptive hashes protect stored passwords, trace a JWT's generation/validation lifecycle, and implement middleware that returns 401 for missing/invalid credentials and 403 for an authenticated user without the required role. Revise HTTP request headers, Express routing/middleware, asynchronous JavaScript, JSON and server-side validation from [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|Chapter 2]] and [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Chapter 4]]. The code below uses **Node.js 24**, Express 5, `bcrypt` 6 and `jsonwebtoken` 9 with CommonJS, matching the other Web Technology-II chapters and the runtime checked below.

## Official Syllabus Checklist

- [ ] 5.1 Credential Security: bcrypt hashing, salting, verification
- [ ] 5.2 Token-Based Authentication: JWT structure, lifecycle, generation, validation
- [ ] 5.3 Access Control: role-based authorization, protected-route middleware

## 5.1 Credential Security

### Password hashing using bcrypt

A database breach should not reveal users' passwords. A cryptographic password **hash** converts a password into a stored verifier. Verification takes a new password attempt and checks it against that verifier; it does not decrypt the hash. General fast hashes such as plain SHA-256 are a poor direct password store because an attacker can try guesses extremely quickly. bcrypt deliberately makes guesses costly through a configurable work factor.

For a registration request, validate the password, call `bcrypt.hash(password, 12)` and store the returned encoded hash. The `12` is an example work factor; choose a value that meets the deployment's security and response-time requirements. The stored hash contains the algorithm/cost and salt information needed for verification. The asynchronous API avoids blocking the event loop with synchronous hashing. A bcrypt implementation uses only the first **72 bytes** of input, so reject longer UTF-8 passwords rather than silently treating different suffixes as equivalent. Bytes and characters differ for non-ASCII input.

### Salting and verification

A **salt** is a random value generated separately for each password. It ensures two users choosing the same password normally get different stored hashes and prevents a single precomputed table of guesses from working across all accounts. A salt is not a secret; it may be stored with the hash. In this library, `bcrypt.hash(password, cost)` generates a salt automatically. `bcrypt.compare(candidate, storedHash)` extracts the cost/salt from the stored hash and returns whether the candidate matches. Do not create a fresh salt for a candidate and compare the resulting hash strings; fresh salts intentionally change the result.

Suppose two accounts both use `pencil-forest-42`. Their salts differ, so their bcrypt hash strings differ. Login for either account uses that account's stored hash. A failed login should return a generic message without revealing whether the email or password was wrong. The API example below follows that rule.

## 5.2 Token-Based Authentication

### JWT structure

A commonly used **signed** JWT has three base64url-encoded parts separated by dots: `header.payload.signature`. The header identifies the algorithm and token type; the payload contains claims such as subject (`sub`), issuer (`iss`), audience (`aud`) and expiration (`exp`); the signature is computed over the encoded header and payload with a key. Encoding is **not encryption**: anyone holding the token can decode its payload. Never put a password or other secret in it. A valid signature proves the token was produced by a party with the signing key and was not altered; it does not by itself prove the user still exists or still has the same role.

### Lifecycle, generation and validation

1. The client submits email/password over HTTPS. The server looks up the stored hash and uses bcrypt to verify the candidate.
2. On success the server signs a short-lived token with a subject and server-controlled role. In this example, `jsonwebtoken.sign` sets issuer, audience, algorithm `HS256` and 15-minute expiry.
3. The client sends `Authorization: Bearer <token>` to a protected route. The middleware verifies the signature and required algorithm, issuer, audience and expiration **before** using claims. Merely decoding a JWT is not verification.
4. A bad or expired token produces 401. The client obtains a new token through an approved login/refresh flow. A JWT does not automatically become invalid at logout; explicit revocation, shorter lifetime or server-side session state is needed if immediate invalidation is required.

A stolen bearer token can be used until it expires or is revoked. Protect its transport and storage, keep lifetimes limited and never log the full token. An `HS256` secret must be random and kept out of source control; asymmetric algorithms use different key-handling rules. Do not let an untrusted JWT header pick an unexpected verification algorithm.

## 5.3 Access Control

### Role-based authorization and protected-route middleware

A role is a server-assigned label such as `student` or `admin`. **Authentication middleware** first verifies the token and attaches a trusted identity to the request. **Authorization middleware** then checks whether that identity's role is allowed. A missing/invalid token is 401 Unauthorized (the HTTP name is historical; it means authentication is required); a valid token with insufficient role is 403 Forbidden. Hiding an admin button in React does not enforce authorization, because an attacker can call the route directly. A real application must also validate that the account and role remain current; a signed token can carry a stale role until expiry.

### Complete Express example (executed in an isolated check)

Create an empty directory and run `npm init -y` and `npm install express@5 bcrypt@6 jsonwebtoken@9`. Save the code as `server.cjs`. Generate a random signing key with `openssl rand -base64 48`, set it as `JWT_SECRET_B64` in the server environment and run `node server.cjs`. Do not commit the key. The example stores users **in memory** so it can be read in one sitting; restarting the process erases them, and it is not a production account store. It assigns `student` regardless of any `role` field supplied by a client.

```javascript
const express = require('express');
const bcrypt = require('bcrypt');
const jwt = require('jsonwebtoken');
const { randomUUID } = require('node:crypto');

const key = Buffer.from(process.env.JWT_SECRET_B64 || '', 'base64');
if (key.length < 32) throw new Error('Set a random JWT_SECRET_B64 (at least 32 decoded bytes)');
const app = express();
app.use(express.json({ limit: '16kb' }));
const users = new Map(); // email -> { id, email, hash, role }; demo only

function validEmail(value) {
  return typeof value === 'string' && value.length <= 254 &&
    /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
}
function validPassword(value) {
  return typeof value === 'string' && value.length >= 8 &&
    Buffer.byteLength(value, 'utf8') <= 72;
}

app.post('/register', async (req, res) => {
  const { email, password } = req.body || {};
  if (!validEmail(email) || !validPassword(password)) {
    return res.status(400).json({ error: 'Invalid email or password length' });
  }
  const normalized = email.trim().toLowerCase();
  if (users.has(normalized)) return res.status(409).json({ error: 'Account already exists' });
  const hash = await bcrypt.hash(password, 12);
  const user = { id: randomUUID(), email: normalized, hash, role: 'student' };
  users.set(normalized, user);
  return res.status(201).json({ id: user.id, email: user.email, role: user.role });
});

app.post('/login', async (req, res) => {
  const { email, password } = req.body || {};
  const user = validEmail(email) ? users.get(email.trim().toLowerCase()) : undefined;
  const matches = user && typeof password === 'string' &&
    Buffer.byteLength(password, 'utf8') <= 72 &&
    await bcrypt.compare(password, user.hash);
  if (!matches) return res.status(401).json({ error: 'Invalid credentials' });
  const token = jwt.sign({ role: user.role }, key, {
    algorithm: 'HS256', subject: user.id,
    issuer: 'semester-vi-demo', audience: 'semester-vi-api', expiresIn: '15m'
  });
  return res.json({ accessToken: token, tokenType: 'Bearer', expiresInSeconds: 900 });
});

function requireAuth(req, res, next) {
  const match = /^Bearer (\S+)$/.exec(req.get('Authorization') || '');
  if (!match) return res.status(401).json({ error: 'Authentication required' });
  try {
    const claims = jwt.verify(match[1], key, {
      algorithms: ['HS256'], issuer: 'semester-vi-demo', audience: 'semester-vi-api'
    });
    if (typeof claims !== 'object' || typeof claims.sub !== 'string' ||
        typeof claims.exp !== 'number' ||
        !['student', 'admin'].includes(claims.role)) {
      return res.status(401).json({ error: 'Invalid token claims' });
    }
    req.user = { id: claims.sub, role: claims.role };
    return next();
  } catch (error) {
    return res.status(401).json({ error: 'Invalid or expired token' });
  }
}
function requireRole(role) {
  return (req, res, next) => req.user.role === role
    ? next() : res.status(403).json({ error: 'Forbidden' });
}

app.get('/me', requireAuth, (req, res) => res.json(req.user));
app.get('/admin/reports', requireAuth, requireRole('admin'),
  (req, res) => res.json({ report: 'admin-only example' }));
app.use((error, req, res, next) => {
  console.error(error);
  res.status(500).json({ error: 'Internal server error' });
});
app.listen(3000, () => console.log('Listening on http://localhost:3000'));
```

The execution flow is `register → hash stored → login → compare → sign → Bearer request → verify → role check → route`. Registration returned 201 with `role: "student"`; login returned a token; `/me` with that token returned the subject and role; `/admin/reports` with the same student token returned 403. Missing, altered and expired tokens returned 401. A client-supplied `role: "admin"` at registration still resulted in `student`. The extracted code passed **16 isolated HTTP and claim assertions** on 2026-12-02 with Node 24.22.3, Express 5.3.0, bcrypt 6.0.0 and jsonwebtoken 9.0.3. These included invalid input, bad password, missing/altered/expired token and denied role. A persistent database was not tested. The reproducible fixture is [[11-Tracking/verification/web_auth.cjs|here]].

### Limits of the teaching example

The in-memory map is not durable or safe for multiple processes. There is also a **check-then-insert race** even within one process. Suppose requests A and B register the same email at nearly the same time. A calls `users.has` and sees no account, then yields while `bcrypt.hash` runs. B also sees no account and starts hashing. Both resume and call `users.set`, so **both can return 201**, while the later write replaces the earlier account. An isolated concurrent test reproduced those two 201 responses. The first response's ID and password may no longer identify the stored account. A second `users.has` check after hashing still does not provide a cross-process or database guarantee.

A production PostgreSQL design must enforce uniqueness **at the database write**, for example with a normalized email column declared `email TEXT NOT NULL UNIQUE`. Use a parameterized `INSERT` and catch PostgreSQL SQLSTATE `23505` (`unique_violation`) for that email constraint, returning the registration policy's duplicate-account response (409 in this teaching API). Handle other database errors separately rather than calling every failure a duplicate. The precise response policy should also consider account enumeration risk. This database pattern is illustrative here; it was checked against PostgreSQL documentation but **not run against PostgreSQL**. The in-memory example remains intentionally simple so the bcrypt/JWT/middleware flow is visible.

A real service additionally needs rate limiting and abuse controls, account-state checks on protected requests, a plan for token revocation and key rotation, and HTTPS. The demo's email check is deliberately minimal. These are implementation requirements for a real system, not extra official 5.1–5.3 syllabus subsections.

## Solved reasoning example

A request to `/admin/reports` sends a correctly signed token with `role: student`. `requireAuth` accepts its signature and claims, so authentication succeeds. `requireRole('admin')` compares the trusted role with `admin`, finds a mismatch and returns 403. Changing the payload text from `student` to `admin` breaks the signature, so the modified token gets 401 instead. This illustrates why authentication and authorization must both occur on the server.

## Common Mistakes and Independent Practice

Do not call a password hash encryption, confuse a salt with a secret key, trust a decoded but unverified JWT, put passwords in JWT payloads, or accept a client-provided role at registration. Do not use 403 for a missing token or 401 for a valid user denied a role without explaining the distinction. Practice:

1. Draw the five-step login/token/protected-route lifecycle and label where bcrypt and JWT verification happen.
2. Explain why two equal passwords can have different stored hashes and still verify correctly.
3. Predict the responses for missing Bearer header, altered signature, valid student token on `/me`, and valid student token on `/admin/reports`.
4. Add a server-side account lookup in `requireAuth` so a revoked or deleted user's token is rejected. Explain why reading only a signed role may be stale.
5. Two users submit the same email while bcrypt hashes asynchronously. Draw the interleaving around `users.has`, `await bcrypt.hash` and `users.set`. Explain why the database must enforce uniqueness.

> [!question]- Check the concurrent-registration problem
> A checks the map (absent), yields at `await`; B checks the map (absent), yields; A completes and stores its account; B completes and overwrites it. Both handlers may send 201. A normalized `UNIQUE NOT NULL` database column lets at most one insert succeed; handle that constraint's `23505` error as a duplicate while treating unrelated errors separately.

## Examination Preparation, Quick Revision and Mastery Checklist

For a short answer, distinguish authentication from authorization and explain bcrypt's salt and cost. For a long answer, draw the JWT parts and lifecycle, then show middleware order and the 401/403 cases. These are syllabus-grounded practice suggestions, not exam predictions. Hash the password at registration; compare it at login; sign only server-controlled claims; verify signature, algorithm, issuer, audience and expiry; check role on the protected route.

- [ ] I can explain bcrypt hashing, salting and verification without saying “decrypt”.
- [ ] I can decode a JWT's structure and state why decoding alone cannot authenticate it.
- [ ] I can implement and test both authentication and role authorization middleware.
- [ ] I can name the example's storage and revocation limits.

## References and navigation

- SPPU syllabus PDF p. 57 (official scope).
- [bcrypt maintainer README](https://github.com/kelektiv/node.bcrypt.js/) (API and 72-byte limit); [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) (work factor and password storage guidance).
- [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html) (JWT format); [`jsonwebtoken` maintainer README](https://github.com/auth0/node-jsonwebtoken/blob/master/README.md) (`sign`, `verify` and validation options); [Express middleware guide](https://expressjs.com/en/guide/using-middleware/) (middleware order).
- [PostgreSQL unique constraints](https://www.postgresql.org/docs/current/ddl-constraints.html#DDL-CONSTRAINTS-UNIQUE) and [SQLSTATE `23505`](https://www.postgresql.org/docs/current/errcodes-appendix.html) (production account uniqueness and duplicate handling).

[[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Previous]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Revision|Revision]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Important-Questions|Practice questions]] · [[08-Resources/Web-Technology-II-Forms-and-Deployment-Supplementary|Supplementary forms and deployment]]
