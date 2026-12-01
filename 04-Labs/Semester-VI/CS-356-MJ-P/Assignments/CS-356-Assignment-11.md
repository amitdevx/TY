---
title: "CS-356 Assignment 11 — JWT, bcrypt and authorization"
subject_code: "CS-356-MJ-P"
semester: VI
assignment: 11
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, jwt, bcrypt, practical]
---

# Assignment 11 — Authentication and Authorization using JWT and bcrypt

**Official scope:** understand authentication/authorization using JWT and bcrypt. One slot (SPPU PDF p. 66). This illustrative API stores accounts in memory; it is not a completed submission or production account system.

## Aim, learning objectives and prerequisites

Register a student with a salted bcrypt password hash, verify credentials, issue a short-lived signed JSON Web Token, validate that token on a protected route, and restrict a route by role. Revise [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5|the full teaching chapter]] before coding. A hash protects stored passwords; it is not reversible encryption. A JWT contains encoded, **not encrypted**, claims; its signature detects tampering. Authentication asks *who*; authorization asks *what may they do*.

## Environment, setup and design

Use Node.js 22+ and `npm install express@5 bcrypt@6 jsonwebtoken@9` in a new npm project. Set random `JWT_SECRET` (at least 32 bytes of entropy) and `ADMIN_PASSWORD` outside source control. The server owns roles: registration always creates `student`; only a seeded account is `admin`. The endpoint table is:

| Method/path | Purpose | Expected authorization |
|---|---|---|
| POST /register | Create student | Public |
| POST /login | Verify and sign token | Public |
| GET /me | Read own identity | Valid Bearer token |
| GET /admin | Administrative resource | Valid token with admin role |

## Complete implementation — server.cjs

```javascript
const express = require('express');
const bcrypt = require('bcrypt');
const jwt = require('jsonwebtoken');

const secret = process.env.JWT_SECRET;
const adminPassword = process.env.ADMIN_PASSWORD;
if (!secret || Buffer.byteLength(secret) < 32 || !adminPassword) {
  throw new Error('Set random JWT_SECRET (32+ bytes) and ADMIN_PASSWORD');
}
const app = express();
app.disable('x-powered-by');
app.use(express.json({limit: '4kb'}));
const users = new Map();
const issuer = 'cs356-lab';
const audience = 'cs356-students';

function validPassword(value) {
  return typeof value === 'string' &&
    value.length >= 8 &&
    Buffer.byteLength(value, 'utf8') <= 72;
}
function validName(value) {
  return typeof value === 'string' &&
    /^[A-Za-z0-9_]{3,32}$/.test(value);
}
function auth(req, res, next) {
  const match = /^Bearer (\S+)$/.exec(req.get('authorization') || '');
  if (!match) return res.sendStatus(401);
  try {
    const claims = jwt.verify(match[1], secret, {
      algorithms: ['HS256'], issuer, audience
    });
    if (typeof claims.sub !== 'string') return res.sendStatus(401);
    const user = users.get(claims.sub);
    if (!user) return res.sendStatus(401);
    req.user = {name: claims.sub, role: user.role};
    next();
  } catch {
    res.sendStatus(401);
  }
}
function requireRole(role) {
  return (req, res, next) => {
    if (req.user.role !== role) return res.sendStatus(403);
    next();
  };
}
app.post('/register', async (req, res, next) => {
  try {
    const {name, password} = req.body || {};
    if (!validName(name) || !validPassword(password)) {
      return res.status(400).json({error: 'Invalid name or password'});
    }
    if (users.has(name)) return res.sendStatus(409);
    users.set(name, {
      hash: await bcrypt.hash(password, 12),
      role: 'student'
    });
    res.status(201).json({name, role: 'student'});
  } catch (error) { next(error); }
});
app.post('/login', async (req, res, next) => {
  try {
    const {name, password} = req.body || {};
    if (!validName(name) || typeof password !== 'string') {
      return res.sendStatus(400);
    }
    const user = users.get(name);
    if (!user || !(await bcrypt.compare(password, user.hash))) {
      return res.sendStatus(401);
    }
    const token = jwt.sign({}, secret, {
      algorithm: 'HS256', subject: name, issuer, audience,
      expiresIn: '15m'
    });
    res.json({token, tokenType: 'Bearer', expiresInSeconds: 900});
  } catch (error) { next(error); }
});
app.get('/me', auth, (req, res) => res.json(req.user));
app.get('/admin', auth, requireRole('admin'),
  (req, res) => res.json({message: 'Admin access granted'}));
app.use((error, req, res, next) => {
  console.error(error);
  res.sendStatus(500);
});

async function start() {
  users.set('admin', {
    hash: await bcrypt.hash(adminPassword, 12),
    role: 'admin'
  });
  app.listen(3000, () => console.log('http://localhost:3000'));
}
start().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
```

The token is signed with issuer, audience, subject and 15-minute expiry. The middleware checks signature/algorithm/issuer/audience/expiry and then looks up the current user. The role comes from server state, so a role change takes effect without waiting for token expiry. The map vanishes on restart; replace it with a durable database for real use. The simple `users.has` + `users.set` sequence is acceptable for this single-process demo but needs a unique database constraint in a concurrent deployment.

## Execution and test cases

Run `node server.cjs`, then send JSON with an API client. Register `{"name":"asha","password":"longPass123","role":"admin"}`: response must still say `student`. Log in as asha, copy the returned token, and call `GET /me` with `Authorization: Bearer <token>`: expected 200 and student identity. Call `GET /admin` with that token: expected 403. A missing or altered token should produce 401. Log in as `admin` with the configured admin password and call `/admin`: expected 200. The extracted code passed **nine local HTTP status/role assertions** with Node 24, Express 5, bcrypt 6 and jsonwebtoken 9; expiry and Node 22 were not exercised. The source was run in a temporary test directory, not as a submitted lab project.

## Troubleshooting, security limits and viva

If every protected call is 401, check header format, shared signing secret and system time. Bcrypt's 72-byte input limit is enforced at registration; do not silently accept longer passwords. A production service also needs HTTPS, durable users, rate limits, credential reset, audit logging and a revocation plan. Do not store tokens in a browser without considering script access and CSRF tradeoffs.

**Q:** What is in a JWT? **A:** Header, claims payload and signature; payload is readable. **Q:** Why salt? **A:** It prevents identical passwords from automatically producing identical hashes and frustrates precomputed attacks; bcrypt generates/stores salt in its hash string. **Q:** Why 401 versus 403? **A:** 401 means authentication is absent/invalid; 403 means an authenticated caller lacks this permission. [JWT RFC 7519](https://www.rfc-editor.org/rfc/rfc7519) · [bcrypt project](https://github.com/kelektiv/node.bcrypt.js) · [jsonwebtoken](https://github.com/auth0/node-jsonwebtoken) · [[04-Labs/Semester-VI/CS-356-MJ-P/Lab-Overview|Lab map]].
