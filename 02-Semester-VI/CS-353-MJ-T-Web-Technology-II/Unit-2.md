---
title: "CRUD Operations and REST API"
subject: "Web Technology-II"
subject_code: "CS-353-MJ-T"
semester: VI
unit: 2
hours: 6
type: unit-note
tags: [semester-vi, web-technology-ii, express, rest-api]
content_status: in-progress
study_status: not-started
---

# Chapter 2 — CRUD Operations and REST API

## Chapter overview and motivation

A browser or mobile app needs a predictable way to create, read, change and delete data. An HTTP API names a resource with a URL and uses method, body and status to communicate the operation's outcome. **Express** maps requests to handlers; **PostgreSQL** stores the records; middleware performs shared request processing. This chapter follows official 2.1–2.4 (SPPU PDF pp. 56–57) and builds on the `pg` connection/pooling ideas in [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-1|Chapter 1]]. The old fragmentary note is preserved as [[08-Resources/Web-Technology-II-Previous-CRUD-REST-Notes-Supplementary|unreviewed supplementary material]].

## Prerequisites, objectives and official checklist

Revise JavaScript `async`/`await`, `try`/`catch`, SQL `SELECT`/`INSERT`/`UPDATE`/`DELETE`, and HTTP requests. You should be able to design resource routes, explain middleware order, implement four CRUD operations with parameterized SQL, validate page/filter inputs, return meaningful statuses, and document the API.

- [ ] 2.1 REST Architecture: principles/resource design; HTTP methods/status codes
- [ ] 2.2 Express Framework Structure: routing/middleware; MVC overview
- [ ] 2.3 CRUD Implementation: create/read/update/delete; pagination/filtering
- [ ] 2.4 API Documentation: Postman collections; Swagger/OpenAPI basics

## 2.1 REST Architecture

### REST principles and resource design

REST is an architectural style described by Roy Fielding. A **resource** is something with an identity, such as a student at `/api/students/42`; a collection is `/api/students`. A representation, often JSON, describes its state. The method states the intended operation. A uniform interface lets clients use known HTTP semantics rather than inventing a verb in every URL. REST also describes client-server separation, stateless requests, cacheability, layered systems and optional code-on-demand. Real APIs vary in how fully they implement these constraints; using JSON over HTTP alone does not prove an API meets every REST constraint.

**Statelessness** means each request carries enough information to understand it; the server need not retain application conversation state *for that request*. A server may still store database records. Chapter 4 teaches session-based workflows, which need server-held session state and thus are not a pure stateless REST design. Do not confuse “stateless” with “no database.”

```text
GET    /api/students          list resources
GET    /api/students/42       read one
POST   /api/students          create
PUT    /api/students/42       replace/update full representation
DELETE /api/students/42       delete
```

`/getStudents` can work as an HTTP endpoint but hides the method/resource distinction. Query parameters such as `?page=2&category=science` refine a collection read; a path parameter identifies a particular resource.

### HTTP methods and status codes

| Method | Typical use | Safe? | Idempotent? |
|---|---|---|---|
| GET | Read | Yes | Yes |
| POST | Create/action | No | Generally no |
| PUT | Replace representation at a known URI | No | Yes, if implemented as replacement |
| PATCH | Partial update | No | Depends on patch semantics |
| DELETE | Remove | No | Yes for resource state |

**Safe** means the client is not requesting a state change. **Idempotent** means repeating the same request has the same intended effect on server state; it does **not** require identical response codes. A second DELETE may return 404 while the resource remains absent. A PUT handler that appends records would not honor PUT's usual idempotent meaning.

Common statuses: 200 for a successful read/update with body; 201 for creation, ideally with a `Location` header; 204 for success with no body; 400 for malformed input; 404 for an absent resource; 409 for a constraint conflict; 500 for unexpected server failure. Authentication/authorization statuses 401/403 appear in [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5|Chapter 5]]. A handler should choose status based on the actual outcome, not always send 200.

## 2.2 Express Framework Structure

### Routing and middleware

Express is a Node web framework. It evaluates middleware and routes in registration order. `express.json()` parses a JSON request body; a handler reads `req.body`, `req.params` and `req.query`. A middleware either sends a response or calls `next()`; leaving both out can leave the request open. Error middleware has four parameters `(error, req, res, next)`. Express **5** forwards a rejected Promise from an async route handler to error handling automatically. This chapter uses Express 5 on Node 24; do not copy its async-error assumption into an Express 4 project without checking that version.

```mermaid
flowchart LR
  A[HTTP request] --> B[JSON parser]
  B --> C[Router matches method and path]
  C --> D[Handler validates and queries]
  D --> E[HTTP status and JSON response]
  D -->|rejected promise| F[Error middleware]
```

**Route order matters.** A `GET /students/search` route registered after `GET /students/:id` might have `search` interpreted as an ID. Validate params and place more specific paths first. `express.Router()` can group routes under `/api/students`; a one-file demonstration below keeps all logic visible for learning.

### MVC architectural overview

In an MVC-style API, the **model/data layer** queries PostgreSQL, the **controller** interprets a request and chooses a response, and the **view/representation** is JSON serialization. A route maps URL/method to a controller. Express does not enforce MVC folders; splitting files helps when the app grows. For example, `studentModel.findById(id)` could own SQL, `studentController.getOne` could choose 200/404, and `routes/students.js` could register `/:id`. The one-file example is intentionally small; its pieces can be extracted without changing the public URLs.

## 2.3 CRUD Implementation

### Setup and complete API

Use the disposable PostgreSQL database and `.env` approach from Chapter 1. Create or replace only the learning table in that database; do not run destructive SQL on real data. For this chapter's API create:

```sql
CREATE TABLE api_students (
  id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  name TEXT NOT NULL CHECK (length(trim(name)) BETWEEN 1 AND 80),
  category TEXT NOT NULL CHECK (length(trim(category)) BETWEEN 1 AND 40),
  marks INTEGER NOT NULL CHECK (marks BETWEEN 0 AND 100)
);
```

In a fresh Node 24 project run `npm init -y` and `npm install express@5 pg`. Save the following as `server.cjs`. Set `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` in an ignored `.env` as in Chapter 1. This is one complete teaching implementation; **it has been reviewed but not run against a PostgreSQL server here**.

```javascript
const express = require('express');
const { Pool } = require('pg');

for (const key of ['DB_HOST', 'DB_NAME', 'DB_USER', 'DB_PASSWORD']) {
  if (!process.env[key]) throw new Error(`Missing ${key}`);
}
const pool = new Pool({
  host: process.env.DB_HOST,
  port: Number(process.env.DB_PORT || 5432),
  database: process.env.DB_NAME,
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  max: 5,
  connectionTimeoutMillis: 2000
});
const app = express();
app.use(express.json({ limit: '16kb' }));

function positiveId(raw) {
  if (typeof raw !== 'string' || !/^[1-9]\d*$/.test(raw)) return null;
  const id = Number(raw);
  return Number.isSafeInteger(id) ? id : null;
}
function pageNumber(raw, defaultValue, maximum) {
  if (raw === undefined) return defaultValue;
  if (typeof raw !== 'string' || !/^[1-9]\d*$/.test(raw)) return null;
  const value = Number(raw);
  return Number.isSafeInteger(value) && value <= maximum ? value : null;
}
function validStudent(value) {
  return value !== null && typeof value === 'object' && !Array.isArray(value)
    && typeof value.name === 'string' && value.name.trim().length >= 1
    && value.name.trim().length <= 80
    && typeof value.category === 'string'
    && value.category.trim().length >= 1
    && value.category.trim().length <= 40
    && Number.isInteger(value.marks) && value.marks >= 0 && value.marks <= 100;
}

// Read a filtered page. Both the list and total use the same WHERE condition.
app.get('/api/students', async (req, res) => {
  const page = pageNumber(req.query.page, 1, 100000);
  const limit = pageNumber(req.query.limit, 10, 100);
  if (page === null || limit === null) {
    return res.status(400).json({ error: 'Invalid page or limit' });
  }
  if (req.query.category !== undefined &&
      (typeof req.query.category !== 'string' ||
       req.query.category.trim().length === 0 ||
       req.query.category.length > 40)) {
    return res.status(400).json({ error: 'Invalid category' });
  }
  const category = req.query.category ?? null;
  const offset = (page - 1) * limit;
  const where = category === null ? '' : ' WHERE category = $1';
  const filters = category === null ? [] : [category];
  const rows = await pool.query(
    `SELECT id, name, category, marks FROM api_students${where}
     ORDER BY id LIMIT $${filters.length + 1} OFFSET $${filters.length + 2}`,
    [...filters, limit, offset]
  );
  const count = await pool.query(
    `SELECT COUNT(*)::integer AS total FROM api_students${where}`, filters);
  res.json({ page, limit, total: count.rows[0].total, data: rows.rows });
});

app.get('/api/students/:id', async (req, res) => {
  const id = positiveId(req.params.id);
  if (id === null) return res.status(400).json({ error: 'Invalid id' });
  const result = await pool.query(
    'SELECT id, name, category, marks FROM api_students WHERE id = $1', [id]);
  if (result.rows.length === 0) return res.status(404).json({ error: 'Not found' });
  res.json(result.rows[0]);
});

app.post('/api/students', async (req, res) => {
  if (!validStudent(req.body)) {
    return res.status(400).json({ error: 'Name, category and marks (0-100) required' });
  }
  const { name, category, marks } = req.body;
  const result = await pool.query(
    'INSERT INTO api_students (name, category, marks) VALUES ($1, $2, $3) '
      + 'RETURNING id, name, category, marks',
    [name.trim(), category.trim(), marks]
  );
  const created = result.rows[0];
  res.location(`/api/students/${created.id}`).status(201).json(created);
});

app.put('/api/students/:id', async (req, res) => {
  const id = positiveId(req.params.id);
  if (id === null || !validStudent(req.body)) {
    return res.status(400).json({ error: 'Invalid id or student representation' });
  }
  const { name, category, marks } = req.body;
  const result = await pool.query(
    'UPDATE api_students SET name=$1, category=$2, marks=$3 WHERE id=$4 '
      + 'RETURNING id, name, category, marks',
    [name.trim(), category.trim(), marks, id]
  );
  if (result.rows.length === 0) return res.status(404).json({ error: 'Not found' });
  res.json(result.rows[0]);
});

app.delete('/api/students/:id', async (req, res) => {
  const id = positiveId(req.params.id);
  if (id === null) return res.status(400).json({ error: 'Invalid id' });
  const result = await pool.query('DELETE FROM api_students WHERE id=$1', [id]);
  if (result.rowCount === 0) return res.status(404).json({ error: 'Not found' });
  res.status(204).end();
});

app.use((req, res) => res.status(404).json({ error: 'Route not found' }));
app.use((error, req, res, next) => {
  console.error(error); // server logs only; do not send SQL details to clients
  if (res.headersSent) return next(error);
  res.status(500).json({ error: 'Internal server error' });
});
const server = app.listen(3000, () => console.log('API on port 3000'));
process.on('SIGINT', () => server.close(() => {
  pool.end().finally(() => process.exit());
}));
```

The `WHERE` string is chosen from two **fixed literals**; external category text remains a bound value. `LIMIT` and `OFFSET` are bound and range-checked. The total uses the same filter as the rows. For page=2, limit=10, offset is 10. Very large pages are capped here, but offset pagination can still become slow and unstable when rows are inserted between requests; keyset pagination is a supplementary alternative. A count and list are separate queries, so concurrent writes can make their snapshots differ; use a suitable transaction/snapshot if exact consistency is required.

Run `node --env-file=.env server.cjs` after creating the table. Use a REST client or `curl` to send:

```bash
curl -i -H 'Content-Type: application/json' -d '{"name":"Asha","category":"science","marks":91}' http://localhost:3000/api/students
curl -i 'http://localhost:3000/api/students?page=1&limit=10&category=science'
curl -i http://localhost:3000/api/students/1
curl -i -X PUT -H 'Content-Type: application/json' -d '{"name":"Asha","category":"science","marks":95}' http://localhost:3000/api/students/1
curl -i -X DELETE http://localhost:3000/api/students/1
```

With an empty starting table, expect 201 with `Location: /api/students/1`, then 200 with one filtered record, 200 for ID 1, 200 for update, and 204 for delete. A later GET of ID 1 gives 404. `marks: 0` is valid, `marks: 101` or missing name gives 400, and `page=-1` gives 400. These are **expected outcomes**, not recorded database tests. A production app needs migrations, authentication, authorization and deployment configuration beyond this six-hour chapter.

### Why the implementation works

Each route validates input before SQL. `POST` sends a full new row, `GET` returns JSON, `PUT` updates the existing row (it does not create a missing one in this teaching API), and `DELETE` removes it. Parameter arrays separate values from SQL syntax. The handler checks `rowCount`/rows to distinguish a missing ID. Express 5 delivers thrown/rejected async errors to the last error middleware, which logs on the server and sends a generic 500 response. On shutdown, `server.close` stops new requests before ending the pool.

## 2.4 API Documentation

A client needs the method, path, request body, response shape and error statuses. **Postman collections** save request examples and can group them for repeatable manual checks. Create a collection named `Student API`, set an environment variable `baseUrl` to `http://localhost:3000`, and add POST/GET/PUT/DELETE requests using `{{baseUrl}}`. Add example JSON and describe 400/404 cases. A saved request is documentation and a test aid; it is not proof the current server passed until executed.

**OpenAPI** is a machine-readable description of HTTP APIs; Swagger names common tools around it. A minimal fragment for the list route is:

```yaml
openapi: 3.1.0
info:
  title: Student API
  version: 1.0.0
paths:
  /api/students:
    get:
      summary: List students
      parameters:
        - in: query
          name: page
          schema: { type: integer, minimum: 1 }
        - in: query
          name: category
          schema: { type: string }
      responses:
        '200':
          description: Page of students
        '400':
          description: Invalid query parameter
    post:
      summary: Create a student
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [name, category, marks]
              properties:
                name: { type: string }
                category: { type: string }
                marks: { type: integer, minimum: 0, maximum: 100 }
      responses:
        '201':
          description: Created
        '400':
          description: Invalid input
```

A real published specification should also define response schemas, the ID path, PUT/DELETE operations and any security scheme. OpenAPI does not implement or secure an API by itself. Check that documented statuses match actual handlers.

## Common mistakes, exam answer and independent practice

- A filtered `data` array with an unfiltered `total` misleads pagination.
- `parseInt('2abc')` yields 2; strict validation should reject such input.
- A 204 response must not include a JSON body.
- Do not send raw database errors or stack traces to clients.
- Middleware must respond or advance; async Express 5 errors reach error middleware, but this differs from older versions.
- `PUT` is not automatically idempotent if the handler appends or increments on each call.

For a long answer, draw request → parser → route/controller → model/SQL → response, state the resource URL/method/status choices, then trace one creation and one filtered list with placeholders. Explain why the count query must use the same filter.

**Practice:** (1) Add `GET /api/students?minMarks=80`; show the new SQL placeholders for combined category/minMarks filters and matching count. (2) Design a PATCH for marks that changes only that field; say whether it is idempotent. (3) Add a 409 response for a unique-name constraint and describe how to distinguish that database error from other failures. (4) Expand the OpenAPI fragment with `/api/students/{id}` and 404.

> [!question]- Check your reasoning
> (1) Bind both filters in both queries; do not concatenate external text into SQL. (2) Setting marks to a fixed value is idempotent; adding 5 marks is not. (3) Do not turn every database error into 409; inspect the specific constraint violation. (4) Path parameter must be declared as required.

## Quick revision, references and navigation

REST names resources; HTTP method and status convey action/result. Express middleware executes in order. MVC separates request handling from data access. CRUD maps to POST/GET/PUT/DELETE here. Validate query/path/body values; parameterize SQL values; page totals must match filters. Postman saves request collections; OpenAPI describes paths and responses.

- [ ] I can implement all four operations and predict success/error statuses.
- [ ] I can explain why the filtered total is correct.
- [ ] I can write a route, middleware and basic OpenAPI operation.

- SPPU, *T.Y.B.Sc. (Computer Science), NEP CBCS 2026–27*, PDF pp. 56–57.
- [Express routing](https://expressjs.com/guide/routing/), [middleware](https://expressjs.com/en/guide/using-middleware.html), and [Express 5 error handling](https://expressjs.com/en/5x/guide/error-handling/).
- [node-postgres parameterized queries](https://node-postgres.com/features/queries).
- [OpenAPI 3.1 specification](https://spec.openapis.org/oas/v3.1.1.html) and [Postman collections](https://learning.postman.com/latest-v-12/docs/use/use-collections/overview).

[[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-1|Previous chapter]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3|Next chapter]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Revision|Revision]]
