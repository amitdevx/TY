---
title: "Database Connectivity"
subject: "Web Technology-II"
subject_code: "CS-353-MJ-T"
semester: VI
unit: 1
hours: 4
type: unit-note
tags: [semester-vi, web-technology-ii, postgresql, nodejs]
content_status: in-progress
study_status: not-started
---

# Chapter 1 — Database Connectivity

## Chapter overview and motivation

A Node.js server needs persistent data. PostgreSQL stores rows and enforces constraints; the `pg` library lets Node send SQL and receive results. A web server handles several requests at once, so it must reuse a bounded number of connections and treat external values as **data**, never SQL text. This chapter follows official 1.1–1.2 (SPPU PDF p. 56). It uses Node.js 24, PostgreSQL and CommonJS JavaScript, consistent with [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|the REST chapter]]. Password hashing and login are taught in [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5|Chapter 5]], not in a SQL password comparison.

## Prerequisites and learning objectives

Revise SQL tables, primary keys, `SELECT ... WHERE`, JavaScript `async`/`await`, objects and arrays. You should be able to set up a disposable PostgreSQL database, trace a `pg` query, distinguish `Client` from `Pool`, explain why a connection must be released, parameterize a query, and predict errors for missing configuration or invalid input.

## Official syllabus checklist

- [ ] 1.1 PostgreSQL Integration: installing PostgreSQL and the `pg` module; establishing a database connection
- [ ] 1.2 Performance and Security: connection pooling; parameterized queries; environment variable configuration; SQL injection prevention techniques

## 1.1 PostgreSQL Integration

PostgreSQL is a relational database system. A table has named columns and rows; a primary key identifies a row. The server process listens for connections and executes SQL. `pg` (node-postgres) is a Node library that speaks PostgreSQL's protocol; it is **not** the database itself. Node receives a result object whose `rows` array contains row objects. A query result is separate from the connection that produced it.

### Installing PostgreSQL and `pg`

Install a maintained PostgreSQL release using the [official downloads page](https://www.postgresql.org/download/) for your platform. Also install Node.js 24. Start the database service according to your platform's instructions. As a PostgreSQL administrator, create a disposable local learning role and database; choose a new password yourself and do not put it in this vault:

```sql
CREATE ROLE ty_student LOGIN PASSWORD 'replace-with-a-local-password';
CREATE DATABASE ty_demo OWNER ty_student;
```

Then connect as `ty_student` to `ty_demo` and create a small table:

```sql
CREATE TABLE students (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  marks INTEGER NOT NULL CHECK (marks BETWEEN 0 AND 100)
);
INSERT INTO students (id, name, marks)
VALUES (1, 'Asha', 91), (2, 'Bela', 73), (3, 'Chinmay', 82);
```

The owner can create this table in its own database under typical PostgreSQL defaults. If your installation uses a different schema/privilege policy, grant only the required schema/table privileges; `GRANT ALL ON DATABASE` alone does **not** necessarily grant table creation in every schema. These SQL commands are setup for a disposable learning database and were **not executed here**.

In a fresh project directory run `npm init -y` and `npm install pg`. Keep credentials outside source code. With Node.js 24, save an ignored `.env` file locally and run with `node --env-file=.env app.cjs`; a process manager can set real environment variables instead. Example `.env` (replace values locally):

```dotenv
DB_HOST=127.0.0.1
DB_PORT=5432
DB_NAME=ty_demo
DB_USER=ty_student
DB_PASSWORD=replace-with-your-local-password
```

Add `.env` and `node_modules/` to `.gitignore`. A `.env.example` may list *variable names* and harmless placeholders for other learners. Environment variables keep secrets out of checked-in source only when you also protect deployment settings and logs; they do not encrypt a password by themselves.

### Establishing a connection

A single `Client` is suitable for a short script. Save `check.cjs`:

```javascript
const { Client } = require('pg');

const required = ['DB_HOST', 'DB_NAME', 'DB_USER', 'DB_PASSWORD'];
for (const name of required) {
  if (!process.env[name]) throw new Error(`Missing ${name}`);
}

async function main() {
  const client = new Client({
    host: process.env.DB_HOST,
    port: Number(process.env.DB_PORT || 5432),
    database: process.env.DB_NAME,
    user: process.env.DB_USER,
    password: process.env.DB_PASSWORD
  });
  try {
    await client.connect();
    const result = await client.query('SELECT id, name FROM students ORDER BY id');
    console.log(result.rows);
  } finally {
    await client.end();
  }
}

main().catch(error => {
  console.error('Database check failed:', error.message);
  process.exitCode = 1;
});
```

Run `node --env-file=.env check.cjs`. With the three setup rows, expected output is an array ordered Asha, Bela, Chinmay. Wrong password, stopped database, missing table, or absent variables produce a failure. `try/finally` closes a connected client even when the query fails; if connection itself fails, `end()` may also reject, which is acceptable for this simple diagnostic script. The example was reviewed against node-postgres docs but **not database-tested here**.

## 1.2 Performance and Security

Opening a new network/database connection for every HTTP request costs time and consumes PostgreSQL connection slots. A **pool** holds a bounded set of clients and lends one for a query. It may open connections on demand; do not assume all `max` clients exist or remain idle at startup. A pool is not a cache of query results.

### Connection pooling

For a single independent SQL operation, `pool.query(sql, values)` obtains a client and returns it automatically. For a multi-statement transaction, use `pool.connect()`, send all statements on the **same client**, and call `release()` in `finally`. If you leak a checked-out client, repeated requests can exhaust the pool. `pool.end()` drains it at shutdown, not after every request.

```mermaid
sequenceDiagram
  participant Handler
  participant Pool
  participant Database
  Handler->>Pool: query(sql, values)
  Pool->>Database: use an available connection
  Database-->>Pool: rows or error
  Pool-->>Handler: result or error; connection reusable
```

Create one pool for the application, not one per HTTP request. A small default cap is a starting point; choose `max` with the database's total connection budget and number of app processes in mind. A transaction is supplementary to official 1.2 but illustrates why manual checkout exists: `BEGIN` and `COMMIT` on separate pool clients would not form one transaction.

### Parameterized queries and SQL injection

Suppose a user asks for a student named `Asha' OR true --`. If code builds `"SELECT ... WHERE name = '" + input + "'"`, the input can change SQL syntax. In PostgreSQL/`pg`, `$1`, `$2`, ... are placeholders for **values**:

```javascript
const result = await pool.query(
  'SELECT id, name, marks FROM students WHERE name = $1',
  [inputName]
);
```

For `Asha`, the matching row returns. For `Asha' OR true --`, the database searches for that literal name and ordinarily returns no row; it does not turn `OR true` into query logic. This is the central SQL injection defense for values. It does not validate whether a name is allowed, and placeholders cannot stand for **identifiers** such as table/column names. For a user-selected sort column, use a fixed allowlist mapping input to trusted SQL fragments. Least-privilege database roles and non-revealing API errors limit damage; neither replaces parameterization. An ORM is safe only when its query construction safely binds external values.

### A complete pooled lookup

Save `lookup.cjs` next to `check.cjs`. This version checks configuration and input before querying and shuts down its pool after the one-shot lookup. A long-running Express server would keep the same pool until process shutdown.

```javascript
const { Pool } = require('pg');

const required = ['DB_HOST', 'DB_NAME', 'DB_USER', 'DB_PASSWORD'];
for (const name of required) {
  if (!process.env[name]) throw new Error(`Missing ${name}`);
}

const id = Number(process.argv[2]);
if (!Number.isSafeInteger(id) || id < 1) {
  console.error('Usage: node --env-file=.env lookup.cjs <positive-id>');
  process.exit(2);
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

async function main() {
  try {
    const result = await pool.query(
      'SELECT id, name, marks FROM students WHERE id = $1', [id]);
    if (result.rows.length === 0) {
      console.log('Student not found');
    } else {
      console.log(result.rows[0]);
    }
  } finally {
    await pool.end();
  }
}

main().catch(error => {
  console.error('Lookup failed:', error.message);
  process.exitCode = 1;
});
```

`lookup.cjs 2` should print Bela's record. ID 99 prints “Student not found”; `abc` exits with usage text before a database query. `Number('')` becomes 0 and is rejected. The query uses `[id]` as the sole bound parameter. For a server, do not show raw database errors to users; this command-line example prints an error message for local diagnosis. These outcomes are **expected**, not recorded executions.

## Common mistakes and examination preparation

- Comparing a supplied password to a stored plain-text password in SQL is not credential security. Chapter 5 uses bcrypt verification.
- `pool.query` is good for one statement; a transaction needs one checked-out client and `release()` in `finally`.
- `$1` binds a value, not a column/table identifier.
- `process.env.DB_PORT` is text; convert/validate it before using it as a port.
- A pool cap is **per app process**. Ten processes with cap 10 can request up to 100 DB connections.
- Never publish real `.env` values or log secrets. A leaked secret needs rotation, not merely deleting a Git line.

For an exam answer, draw Node → `pg` pool → PostgreSQL, show `$1` and a value array, explain how that prevents value input from changing SQL syntax, and trace how a query is returned to the pool. Distinguish configuration secrecy from input safety.

## Independent practice and quick revision

1. Modify `lookup.cjs` to search a minimum mark (0–100). Validate the boundary and use `$1`; predict output for 80 and 101.
2. Add a user-selected ordering option `name` or `marks` using an allowlist; explain why `ORDER BY $1` cannot select a column.
3. Draw what happens to the sixth request if five pool clients are checked out and none is released. Include the role of `connectionTimeoutMillis`.
4. Explain why `GRANT ALL ON DATABASE` does not by itself guarantee privileges on every table.

> [!question]- Check your reasoning
> (1) 101 is rejected before SQL. (2) Map the two allowed inputs to literal trusted column names. (3) The request waits for a client; with a 2-second checkout timeout it can fail rather than wait indefinitely. (4) PostgreSQL has separate privileges for databases, schemas and tables.

**Recall:** `Client` = one connection; `Pool` = bounded reusable clients; `pool.query` = automatic checkout/release for a query; transaction = one checked-out client; `$n` = bound *value*; environment variables = external configuration, not encryption.

- [ ] I can explain query input and result objects.
- [ ] I can predict pool exhaustion and show correct release.
- [ ] I can stop SQL injection through values and handle dynamic identifiers safely.

## References and navigation

- SPPU, *T.Y.B.Sc. (Computer Science), NEP CBCS 2026–27*, PDF p. 56.
- [PostgreSQL downloads](https://www.postgresql.org/download/) and [privileges](https://www.postgresql.org/docs/current/ddl-priv.html).
- [node-postgres queries](https://node-postgres.com/features/queries), [pooling](https://node-postgres.com/features/pooling), and [transactions](https://node-postgres.com/features/transactions).
- [Node.js environment variables](https://nodejs.org/api/environment_variables.html).

[[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|Next chapter]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Overview|Overview]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Revision|Revision]]
