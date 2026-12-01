---
title: "Database Programming"
subject: "Advanced Java"
subject_code: "CS-351-MJ-T"
semester: VI
unit: 3
hours: 6
type: unit-note
tags: [semester-vi, advanced-java, jdbc]
content_status: in-progress
study_status: not-started
---

# Chapter 3 — Database Programming

## Chapter overview

Java collections disappear when the process ends. A database stores structured records and lets several applications query them. **JDBC** is Java's standard API for sending SQL through a database driver and reading results. This chapter follows the official 3.1–3.5 and uses Java 17-compatible code with PostgreSQL and pgJDBC 42.7.15 for concrete examples. Transactions and pooling are useful supplementary topics preserved in [[08-Resources/Advanced-Java-Previous-JDBC-Notes-Supplementary|the old note]], whose code has not been reverified.

## Prerequisites, objectives and official checklist

Revise SQL `CREATE TABLE`, `SELECT`, `WHERE`, primary keys, Java exceptions and try-with-resources. You should be able to trace app → JDBC API → driver → database, bind values safely, distinguish query/update methods, move a ResultSet cursor and explain driver-dependent updatability.

- [ ] 3.1 Introduction to Java Database Connectivity
- [ ] 3.2 The design of JDBC
- [ ] 3.3 Types of drivers
- [ ] 3.4 Executing SQL statements and query execution
- [ ] 3.5 Scrollable and updatable ResultSet

## 3.1 Introduction to Java Database Connectivity

Suppose a Java program needs a student's marks. Constructing SQL as `"... WHERE name='" + input + "'"` mixes data with SQL syntax and can change the query if input contains quotes. JDBC offers `PreparedStatement` placeholders: the program supplies SQL and bound values separately. It also supplies Connection, Statement and ResultSet interfaces so the same Java program shape works with different relational systems, although SQL dialect and driver features still differ.

JDBC is an **API**, not a database and not an ORM. It does not automatically map every row into a Student object. The driver translates JDBC calls into the database protocol.

## 3.2 The design of JDBC

```mermaid
flowchart LR
  A[Java application] --> B[java.sql API]
  B --> C[JDBC driver]
  C --> D[(PostgreSQL)]
  D --> C --> B --> A
```

`DriverManager.getConnection` obtains a Connection using a JDBC URL and credentials. A Connection creates a PreparedStatement. `executeQuery` returns a ResultSet; `executeUpdate` returns an affected-row count for INSERT/UPDATE/DELETE. SQLException reports database/driver failures. `DataSource` is another standard way to obtain connections, often used with a pool.

The driver JAR must be on the runtime classpath. Modern pgJDBC registers via Java's service provider mechanism; `Class.forName("org.postgresql.Driver")` is normally unnecessary. Close ResultSet, Statement and Connection in reverse ownership order using try-with-resources. A ResultSet cursor starts *before* the first row; `next()` moves it onto a row.

## 3.3 Types of drivers

| Type | Translation path | Teaching context |
|---|---|---|
| 1 | JDBC → ODBC bridge → database | Historical; built-in bridge removed from modern JDKs |
| 2 | JDBC → native client library → database | Requires platform-specific native code |
| 3 | JDBC → middleware protocol → database | Needs a middleware server |
| 4 | JDBC → database protocol directly | pgJDBC is a Type 4 pure-Java driver |

Driver type describes the connection architecture, not whether SQL is parameterized or secure. A Type 4 driver can still execute unsafe concatenated SQL if application code creates it.

## 3.4 Executing SQL statements, query execution

Create a *disposable* PostgreSQL database and a restricted user for the exercise. Run this setup SQL with a database administration tool; do not run it against important data:

```sql
CREATE TABLE students (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  marks INTEGER NOT NULL CHECK (marks BETWEEN 0 AND 100)
);
INSERT INTO students (id, name, marks)
VALUES (1, 'Asha', 91), (2, 'Bela', 73), (3, 'Chinmay', 82);
```

Download pgJDBC **42.7.15** from its official download page or declare `org.postgresql:postgresql:42.7.15` in a Maven project. Set `DB_URL` (e.g. `jdbc:postgresql://localhost:5432/college`), `DB_USER`, and `DB_PASSWORD` as environment variables. Do not put credentials in this vault or in source. Save the following as `JdbcStudents.java`:

```java
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

public class JdbcStudents {
    public static void main(String[] args) {
        String url = System.getenv("DB_URL");
        String user = System.getenv("DB_USER");
        String password = System.getenv("DB_PASSWORD");
        if (url == null || user == null || password == null) {
            System.err.println("Set DB_URL, DB_USER and DB_PASSWORD");
            return;
        }
        if (args.length != 1) {
            System.err.println("Usage: JdbcStudents <minimum-marks>");
            return;
        }
        int minimum;
        try {
            minimum = Integer.parseInt(args[0]);
            if (minimum < 0 || minimum > 100)
                throw new NumberFormatException();
        } catch (NumberFormatException error) {
            System.err.println("Minimum marks must be 0..100");
            return;
        }
        String sql = "SELECT id, name, marks FROM students " +
                     "WHERE marks >= ? ORDER BY id";
        try (Connection connection =
                 DriverManager.getConnection(url, user, password);
             PreparedStatement statement =
                 connection.prepareStatement(sql)) {
            statement.setInt(1, minimum);
            try (ResultSet rows = statement.executeQuery()) {
                while (rows.next()) {
                    System.out.printf("%d %s %d%n",
                        rows.getInt("id"),
                        rows.getString("name"),
                        rows.getInt("marks"));
                }
            }
        } catch (SQLException error) {
            System.err.println("Database query failed; SQLState=" +
                error.getSQLState());
        }
    }
}
```

Compile with `javac --release 17 JdbcStudents.java`; run with the driver JAR in the classpath, for example `java -cp '.:postgresql-42.7.15.jar' JdbcStudents 80` on Linux. With the sample rows and argument 80, expected lines are `1 Asha 91` and `3 Chinmay 82`. If no rows qualify, output is empty, not an exception. If credentials/driver/server are wrong, the catch reports an SQLState, not a password. **This source was compiled for Java 17 on JDK 25; no database run occurred**, because no PostgreSQL exercise server was configured here.

Why does this resist SQL injection? The `?` stands for a value; `setInt(1, minimum)` supplies a typed integer separately from SQL syntax. Identifiers such as table names cannot generally be bound this way and must be selected from a trusted allowlist if dynamic.

`Statement` is suitable for fixed SQL with no untrusted values. `PreparedStatement` binds values and can be reused. `CallableStatement` calls stored procedures/functions when the database supports the chosen call syntax. “Prepared is always faster” is not a guarantee; driver, server, caching and query shape determine performance. `executeQuery` is for row-producing SELECT; `executeUpdate` reports affected rows for DML. Always check the result: an UPDATE count of 0 means no matching row.

## 3.5 Scrollable and updatable ResultSet

A default ResultSet is `TYPE_FORWARD_ONLY` and `CONCUR_READ_ONLY`. A **scrollable** result can move with `first()`, `last()`, `absolute(n)`, `relative(n)`, `beforeFirst()` and `previous()`. `TYPE_SCROLL_INSENSITIVE` generally does not reflect external changes while open; `TYPE_SCROLL_SENSITIVE` may reflect them, but actual support is driver-dependent. An **updatable** result permits calls such as `updateString` followed by `updateRow`. The first call changes the row buffer; the second applies it to the database. Cursor positions in `absolute(n)` are 1-based; `absolute(0)` moves before the first row.

Before relying on a combination, ask `DatabaseMetaData.supportsResultSetType` and `supportsResultSetConcurrency`, then inspect the actual `ResultSet.getType()` and `getConcurrency()` because a driver may downgrade a request. The following demonstration assumes the `students` table above, a single-table query including its primary key, and a driver that supports this mode:

```java
import java.sql.*;

public class ScrollUpdateDemo {
    public static void main(String[] args) throws SQLException {
        String url = System.getenv("DB_URL");
        String user = System.getenv("DB_USER");
        String password = System.getenv("DB_PASSWORD");
        if (url == null || user == null || password == null)
            throw new IllegalArgumentException("Set DB_URL, DB_USER, DB_PASSWORD");
        try (Connection connection =
                 DriverManager.getConnection(url, user, password)) {
            DatabaseMetaData meta = connection.getMetaData();
            int type = ResultSet.TYPE_SCROLL_INSENSITIVE;
            int mode = ResultSet.CONCUR_UPDATABLE;
            if (!meta.supportsResultSetType(type) ||
                !meta.supportsResultSetConcurrency(type, mode)) {
                System.out.println("Driver does not support requested mode");
                return;
            }
            try (Statement statement = connection.createStatement(type, mode);
                 ResultSet rows = statement.executeQuery(
                     "SELECT id, name, marks FROM students")) {
                if (rows.getType() != type || rows.getConcurrency() != mode)
                    throw new SQLException("Requested ResultSet mode was downgraded");
                if (rows.first()) {
                    System.out.println("First row ID: " + rows.getInt("id"));
                    rows.updateString("name", "Updated name");
                    rows.updateRow();
                    rows.beforeFirst();
                    while (rows.next())
                        System.out.println(rows.getInt("id") + " " +
                            rows.getString("name"));
                }
            }
        }
    }
}
```

This update changes whichever row the driver returns **first** because the query has no ORDER BY; use it only on disposable data. For a real update, use a parameterized `UPDATE ... WHERE id = ?` with a chosen ID and check the count. The example teaches cursor/update mechanics rather than an application workflow. It compiled as Java 17 source but was **not connected to PostgreSQL**. If a driver rejects the requested mode or the query, document the limitation instead of asserting that scroll/update always works. pgJDBC's cursor streaming mode for large result sets requires a forward-only ResultSet and thus cannot be assumed to combine with backward scrolling.

## Common mistakes, practice, revision and references

Do not leave credentials in code, forget `next()`, read column 0 (JDBC indexes start at 1), concatenate user input into SQL, or assume driver support for scroll/update. Practice: change the prepared query to a marks range with two placeholders; predict output for 75–90 (Chinmay only). Write a safe update by ID and explain why 0 affected rows differs from an exception. The essential flow is Connection → PreparedStatement → bind → execute → ResultSet → close. [JDBC ResultSet API](https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/ResultSet.html) · [Oracle JDBC tutorial](https://docs.oracle.com/javase/tutorial/jdbc/basics/retrieving.html) · [pgJDBC download](https://jdbc.postgresql.org/download/) · [pgJDBC query guide](https://jdbc.postgresql.org/documentation/query/) · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Syllabus|Syllabus]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-4|Next: Servlets and JSP]].
