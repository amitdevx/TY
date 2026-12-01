---
title: "CS-356 Assignment 10 — forms, cookies, sessions and authentication"
subject_code: "CS-356-MJ-P"
semester: VI
assignment: 10
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, express, session, practical]
---

# Assignment 10 — Forms, Cookies, Sessions and Authentication in Express.js

**Official scope:** create/understand forms, cookies and sessions; understand Express authentication. One slot (SPPU PDF p. 66). This learning example uses a single seeded account and a server-side session. No real student account is created.

## Aim, prerequisites and design

Submit a login form, verify a password, issue a session cookie, protect a route, and log out. Revise HTTP POST, cookie headers, password hashing and [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5|Authentication chapter]]. A **cookie** is browser-stored data sent with later requests. With `express-session`, the cookie holds a signed session **identifier**; account data stays in server-side session storage. The signature is not encryption. Authentication identifies a user; route middleware then decides whether a session is present.

## Software and setup

Use Node.js 22+ and npm. In a new directory, run `npm init -y` and `npm install express@5 express-session@1 bcrypt@6`. Supply `SESSION_SECRET` (at least 32 random bytes of entropy) and `DEMO_PASSWORD` through your shell or local untracked environment; do not commit them. For local HTTP, leave `NODE_ENV` unset or `development`. Save this complete CommonJS file as `server.cjs`.

## Complete implementation

```javascript
const express = require('express');
const session = require('express-session');
const bcrypt = require('bcrypt');

async function main() {
  const secret = process.env.SESSION_SECRET;
  const demoPassword = process.env.DEMO_PASSWORD;
  if (!secret || Buffer.byteLength(secret) < 32 || !demoPassword) {
    throw new Error('Set SESSION_SECRET (32+ bytes) and DEMO_PASSWORD');
  }
  const demoHash = await bcrypt.hash(demoPassword, 12);
  const app = express();
  app.disable('x-powered-by');
  app.use(express.urlencoded({extended: false, limit: '4kb'}));
  app.use(session({
    name: 'ty.sid',
    secret,
    resave: false,
    saveUninitialized: false,
    cookie: {
      httpOnly: true,
      sameSite: 'lax',
      secure: process.env.NODE_ENV === 'production',
      maxAge: 15 * 60 * 1000
    }
  }));

  app.get('/', (req, res) => {
    res.type('html').send(`<!doctype html>
      <html lang="en"><meta charset="utf-8"><title>Login</title>
      <form method="post" action="/login">
        <label>Username <input name="username" required></label>
        <label>Password <input name="password"
          type="password" required></label>
        <button type="submit">Sign in</button>
      </form></html>`);
  });

  app.post('/login', async (req, res, next) => {
    try {
      const {username, password} = req.body || {};
      if (typeof username !== 'string' ||
          typeof password !== 'string' ||
          password.length > 256) return res.sendStatus(400);
      const valid = username === 'student' &&
        await bcrypt.compare(password, demoHash);
      if (!valid) return res.status(401).send('Invalid credentials');
      req.session.regenerate(error => {
        if (error) return next(error);
        req.session.userId = 'student';
        req.session.save(error => {
          if (error) return next(error);
          res.redirect(303, '/private');
        });
      });
    } catch (error) { next(error); }
  });

  function requireSession(req, res, next) {
    if (!req.session.userId) return res.sendStatus(401);
    next();
  }
  app.get('/private', requireSession, (req, res) => {
    res.type('text').send('Welcome, student');
  });
  app.post('/logout', requireSession, (req, res, next) => {
    req.session.destroy(error => {
      if (error) return next(error);
      res.clearCookie('ty.sid');
      res.redirect(303, '/');
    });
  });
  app.use((error, req, res, next) => {
    console.error(error);
    res.sendStatus(500);
  });
  app.listen(3000, () => console.log('http://localhost:3000'));
}
main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
```

**Execution flow:** GET `/` presents an HTML form. POST `/login` parses fields, compares the supplied password to a bcrypt hash, regenerates the session identifier and stores only `userId` server-side. The browser receives a signed, HttpOnly cookie. GET `/private` checks session state. POST `/logout` destroys it and clears the cookie.

## Inputs, expected output and test cases

Open the root in a browser. Submitting `student` and the configured password should redirect to `/private` and show “Welcome, student”. Wrong password should return 401. A fresh browser without the cookie should receive 401 at `/private`. Calling POST `/logout` after login should invalidate the session; a later private GET should be 401. These are **expected**, not measured results; the example has not been executed here.

## Troubleshooting and limitations

If login appears successful but the cookie is not retained, check that local HTTP uses `NODE_ENV=development`; Secure cookies require HTTPS. Behind a production reverse proxy, configure trusted proxy settings deliberately. Express-session's default MemoryStore is for development only; use a durable server-side store for real accounts. This demo has no registration, rate limiting or CSRF protection. SameSite=Lax helps but is not a complete CSRF defense; a deployed form needs CSRF controls and HTTPS. Never use a plaintext password as session data.

## Viva, conclusion and references

**Q:** Does the browser cookie contain the user record? **A:** No, only a signed session identifier in this setup. **Q:** Why regenerate on login? **A:** It reduces session fixation risk. **Q:** What distinguishes a session from a JWT? **A:** Here the server stores revocable session state; a JWT carries signed claims and needs a separate revocation strategy. [Express session](https://expressjs.com/en/resources/middleware/session/) · [Express middleware](https://expressjs.com/en/guide/using-middleware/) · [[04-Labs/Semester-VI/CS-356-MJ-P/Lab-Overview|Lab map]].
