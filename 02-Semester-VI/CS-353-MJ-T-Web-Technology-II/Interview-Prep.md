---
title: "Web Technology-II interview preparation"
subject: "Web Technology-II"
subject_code: "CS-353-MJ-T"
semester: VI
type: interview-prep
content_status: in-progress
study_status: not-started
tags: [semester-vi, web-technology-ii, interview]
---

# Web Technology-II — supplementary interview preparation

These questions extend the [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Syllabus|official syllabus]] into practical design choices. Use the [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Important-Questions|academic question bank]] for exam practice. The earlier large interview page remains as [[08-Resources/Web-Technology-II-Previous-Interview-Prep-Supplementary|unreviewed archived material]].

## PostgreSQL and Node

**When should an Express route use `pool.query` versus `pool.connect`?** Use `pool.query` for one independent statement; it checks out and releases a client. Use `pool.connect` for a transaction that must run all statements on the same client, and release it in `finally`. Pool size is per app process, so plan against the database's total connection budget. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-1|Chapter 1]].

**Can `$1` parameterize a column name?** No. PostgreSQL placeholders bind values. For user-selectable ordering, map a small allowlist such as `name`/`marks` to trusted SQL fragments; bind separate filter values. Do not interpolate arbitrary input into SQL syntax.

## Express and REST

**What makes an HTTP method idempotent?** Repeating the same request has the same intended effect on server state. A second DELETE may return 404 and still leave the resource absent. A PUT handler that increments a counter on every call is not idempotent merely because it uses the PUT method. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|Chapter 2]].

**Why can `GET /students?page=2` return a misleading total?** If the list uses `WHERE category = $1` but the count does not, `total` describes a different population. Use the same filter in both queries; be aware separate queries can still see different snapshots during concurrent writes.

**What changed about async errors in Express 5?** Rejected Promises from async route handlers reach error middleware automatically. Ensure error middleware logs useful server details but sends generic client responses, and check `res.headersSent` before trying to send another response. Version-specific behavior matters.

## React and routing

**What are render and commit?** Render calls components to calculate output; commit applies necessary DOM changes. The browser then paints. A rerender can produce no DOM change. Keys help React preserve child identity when lists reorder; an index key can attach local state to the wrong item. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3|Chapter 3]].

**Why do two `setCount(count + 1)` calls add only one?** Both expressions use the same render's snapshot. Functional updater calls `setCount(c => c + 1)` compose from queued state. A state setter schedules another render; it does not mutate the current handler's `count` variable.

**Why might an Effect fetch twice in development?** React Strict Mode performs an extra setup/cleanup cycle to reveal missing cleanup. Abort or ignore stale responses rather than suppressing the check. Check `response.ok`; fetch Promise resolution does not itself mean a 2xx response.

**Does hiding an admin route protect an API?** No. Browser code and URLs can be modified. The server must authenticate and authorize every protected request. A browser router also needs server fallback for direct deep-link refresh.

## Sessions, cookies and tokens

**How does session regeneration prevent fixation?** After password verification, replace the anonymous session ID, then assign identity to the new session and save. If identity is assigned before regeneration, it may be lost; if the ID is never changed, an attacker-known old ID can become authenticated. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Chapter 4]].

**What do `HttpOnly`, `Secure`, and `SameSite` do?** They limit JavaScript reading of a cookie, restrict transport to HTTPS, and control cross-site sending respectively. They do not make client-stored values trusted, stop every XSS effect, or eliminate all CSRF cases. A signed cookie detects alteration but is not encrypted.

**Are JWTs always stateless and sessions unscalable?** No. JWT deployments may consult account status/roles or a revocation list. Server sessions can use a shared store across processes. Evaluate revocation, key rotation, browser transport and CSRF/XSS risk for the actual design. A JWT payload is readable despite its signature. See [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5|Chapter 5]].

## Beyond the syllabus

Caching, monitoring, API versioning, rate limiting, deployment and advanced React forms are useful later. The [[08-Resources/Web-Technology-II-Forms-and-Deployment-Supplementary|earlier forms/deployment note]] is preserved but unreviewed; verify its APIs against current official documentation before using code from it. These topics do not replace the five prescribed chapters.

[[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Overview|Overview]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Revision|Quick revision]]
