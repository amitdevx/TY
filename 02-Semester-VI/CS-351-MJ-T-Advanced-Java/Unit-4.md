---
title: "Servlets and JSP"
subject: "Advanced Java"
subject_code: "CS-351-MJ-T"
semester: VI
unit: 4
hours: 6
type: unit-note
tags: [semester-vi, advanced-java, servlet, jsp]
content_status: in-progress
study_status: not-started
---

# Chapter 4 — Servlets and JSP

## Chapter overview

A browser sends an HTTP request; a Java web server must decide which code handles it, read input, fetch data, and send a response. A **servlet** handles the request in Java. A **JSP** is a server-rendered page that the container translates into a servlet. This chapter follows the official 4.1–4.10 sequence (SPPU PDF p. 51).

The teaching stack is **Java 17, Jakarta Servlet 6.0, Jakarta Pages 3.1, Tomcat 10.1, and PostgreSQL with pgJDBC 42.7.15**. Imports therefore begin with `jakarta`, not `javax`. The older material is preserved, but unverified, in [[08-Resources/Advanced-Java-Previous-Servlet-JSP-Notes-Supplementary|this archive]].

## Why do we need this chapter?

HTTP does not remember a person automatically. Nor does an HTML form know how to query a database. Servlets give each request a controlled path through input reading, application decisions, database access, and response writing. Sessions connect multiple requests belonging to one visitor; JSP can display server data as HTML. The same request/response ideas reappear in Spring MVC in [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-5|Chapter 5]].

## Learning objectives and prerequisites

Revise Java inheritance, exceptions, SQL `SELECT`, JDBC `PreparedStatement` in [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-3|Chapter 3]], and the difference between HTTP request methods. By the end, explain the container lifecycle; trace a GET and POST; safely process form fields; query and render records; compare session mechanisms; and read a JSP's generated output.

## Official syllabus checklist

- [ ] 4.1 Introduction to Servlet and hierarchy of Servlet
- [ ] 4.2 Life cycle of servlet
- [ ] 4.3 Handling GET and POST request (HTTP)
- [ ] 4.4 Handling data from HTML to servlet
- [ ] 4.5 Retrieving data from database to servlet
- [ ] 4.6 Session tracking techniques: 4.6.1 user authorization, 4.6.2 URL rewriting, 4.6.3 hidden form fields, 4.6.4 cookies, 4.6.5 HttpSession
- [ ] 4.7 Introduction to JSP and its life cycle
- [ ] 4.8 Implicit objects
- [ ] 4.9 Scripting elements: 4.9.1 declarations, 4.9.2 expressions, 4.9.3 scriptlets, 4.9.4 comments
- [ ] 4.10 Mixing scriptlets and HTML

The PDF prints “Handing,” “Scriplets,” and “JMixing”; these headings use the standard spellings without changing the topics.

## 4.1 Introduction to Servlet and hierarchy of Servlet

A **servlet** is a Java component managed by a servlet container to handle requests and produce responses. Tomcat is such a container: it maps a URL to a servlet, creates/initializes it, calls it for requests, and eventually destroys it. The browser never runs the Java servlet class.

```text
jakarta.servlet.Servlet (interface)
        ↑ implemented by
jakarta.servlet.GenericServlet (abstract class)
        ↑ extended by
jakarta.servlet.http.HttpServlet (abstract class)
        ↑ extended by
StudentServlet (your class)
```

`Servlet` defines the lifecycle contract. `GenericServlet` supplies protocol-independent conveniences. `HttpServlet` implements HTTP dispatch: its `service` method chooses `doGet`, `doPost`, and other handlers based on the method. Your subclass normally overrides `doGet`/`doPost`, not `service`. A single servlet instance may handle concurrent requests, so request-specific values belong in local variables, not mutable instance fields.

**Trace:** `GET /college/students?id=2` → Tomcat finds `/students` mapping → calls `doGet(request,response)` → code reads `id` and writes a response → browser receives HTTP status, headers, and body. The context path `/college` belongs to the deployed web app; the servlet mapping is `/students`.

## 4.2 Life cycle of servlet

The container loads and instantiates a servlet, calls `init()` once for that instance, calls `service()` for each request (possibly concurrently), and calls `destroy()` before taking it out of service. It may instantiate at startup or upon first use; do not promise first-request initialization. `destroy()` is not a substitute for closing every short-lived JDBC resource after each request.

```mermaid
flowchart LR
  A[Container loads class and creates instance] --> B[init once]
  B --> C[service for each request]
  C --> C
  C --> D[destroy when taken out of service]
```

For an `HttpServlet`, inherited `service()` dispatches to HTTP handlers. Calling `super.init()` when overriding the no-argument `init()` is unnecessary; `GenericServlet` already supplies the relevant initialization behavior. A servlet can be unavailable during initialization failure. **Question:** If two browsers request the same servlet simultaneously, is `private String currentName` safe for their names? No: one shared instance can let requests overwrite each other. Use a local variable.

## 4.3 Handling GET and POST request (HTTP)

GET is suitable for retrieval: parameters may appear in the URL (`?id=2`), can be bookmarked, and should not cause a state change. POST commonly submits a form that creates or changes state; its body carries form parameters, but POST by itself provides **no encryption**. Use HTTPS for credentials. Both methods reach the server as HTTP requests; the servlet reads them through `HttpServletRequest` and sets status, headers and body through `HttpServletResponse`.

Save this complete example as `src/main/java/edu/example/StudentServlet.java` in a Tomcat 10.1 web application. The example stores no real data; it isolates request handling. The Maven WAR setup below is one reproducible option; the code was reviewed, **not compiled or run in this environment**.

```java
package edu.example;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.io.PrintWriter;

@WebServlet("/student")
public class StudentServlet extends HttpServlet {
    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        response.setContentType("text/plain;charset=UTF-8");
        response.getWriter().println("Use the form to POST a student name.");
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        request.setCharacterEncoding("UTF-8"); // before reading form parameters
        String name = request.getParameter("name");
        if (name == null || name.isBlank()) {
            response.sendError(HttpServletResponse.SC_BAD_REQUEST, "Name is required");
            return;
        }
        response.setContentType("text/plain;charset=UTF-8");
        try (PrintWriter out = response.getWriter()) {
            out.println("Received: " + name.strip());
        }
    }
}
```

`doPost` returns 400 for missing/blank input and 200 with plain text for valid input. `getParameter` parses an HTML form field; a JSON request body requires a different parser. Never call `sendRedirect`, `sendError`, and `getWriter` as if they are consecutive output steps: after committing a response, a later status/header change may fail or be ineffective.

## 4.4 Handling data from HTML to servlet

A form's `name` attribute is the key that `getParameter` reads. For example, `name="studentName"` is not read by `getParameter("name")`. The form `method` chooses the HTTP method. With an app deployed as `college.war`, save this page as `src/main/webapp/index.html`:

```html
<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Student form</title></head>
<body>
  <form action="student" method="post">
    <label for="studentName">Name</label>
    <input id="studentName" name="name" required maxlength="80">
    <button type="submit">Send</button>
  </form>
</body>
</html>
```

On submission, the browser sends `POST /college/student` with a URL-encoded field such as `name=Asha`. HTML `required` improves usability but is bypassable; the servlet still validates. The relative action works when this page is at the app root. If you move the page, check how the relative URL resolves. For repeated fields such as checkboxes with the same `name`, use `getParameterValues`. Reading user text and putting it directly into HTML is unsafe: escape it for the output context. The plain-text response above avoids HTML interpretation.

To build a standalone WAR, create this `pom.xml` at project root. Maven is a build tool, not part of the official syllabus. Install Java 17, Maven 3.9+, and Tomcat 10.1; place these files at the paths shown. `jakarta.servlet-api` is supplied by Tomcat at runtime.

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
  <modelVersion>4.0.0</modelVersion>
  <groupId>edu.example</groupId><artifactId>college</artifactId><version>1.0</version>
  <packaging>war</packaging>
  <properties>
    <maven.compiler.release>17</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <dependencies>
    <dependency>
      <groupId>jakarta.servlet</groupId><artifactId>jakarta.servlet-api</artifactId>
      <version>6.0.0</version><scope>provided</scope>
    </dependency>
  </dependencies>
  <build><plugins>
    <plugin>
      <groupId>org.apache.maven.plugins</groupId><artifactId>maven-compiler-plugin</artifactId>
      <version>3.14.1</version>
    </plugin>
    <plugin>
      <groupId>org.apache.maven.plugins</groupId><artifactId>maven-war-plugin</artifactId>
      <version>3.4.0</version>
    </plugin>
  </plugins></build>
</project>
```

Run `mvn package`, copy `target/college-1.0.war` to Tomcat's `webapps/college.war`, start Tomcat, visit `/college/`, and submit `Asha`. Expected text: `Received: Asha`. Try an empty POST with `curl -i -d 'name=' http://localhost:8080/college/student`; expected status is 400. This is an **expected result**, not a recorded execution.

## 4.5 Retrieving data from database to servlet

The servlet can read SQL rows just as a console program can. The important boundary is that user input becomes a **bound value**, never SQL text. Reuse a restricted database account and a `students(id INTEGER PRIMARY KEY, name TEXT NOT NULL)` table. Set `DB_URL`, `DB_USER`, `DB_PASSWORD` for a disposable PostgreSQL database and add `org.postgresql:postgresql:42.7.15` to the WAR's dependencies (runtime scope is sufficient). The following handler illustrates retrieval inside a servlet; add the imports shown to a new `StudentLookupServlet.java`:

```java
package edu.example;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import java.io.IOException;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

@WebServlet("/lookup")
public class StudentLookupServlet extends HttpServlet {
    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        int id;
        try {
            id = Integer.parseInt(request.getParameter("id"));
            if (id <= 0) throw new NumberFormatException();
        } catch (NumberFormatException ex) {
            response.sendError(400, "A positive integer id is required");
            return;
        }
        String url = System.getenv("DB_URL");
        String user = System.getenv("DB_USER");
        String password = System.getenv("DB_PASSWORD");
        if (url == null || user == null || password == null) {
            response.sendError(503, "Database unavailable");
            return;
        }
        String sql = "SELECT name FROM students WHERE id = ?";
        try (Connection conn = DriverManager.getConnection(url, user, password);
             PreparedStatement ps = conn.prepareStatement(sql)) {
            ps.setInt(1, id);
            try (ResultSet rows = ps.executeQuery()) {
                if (!rows.next()) {
                    response.sendError(404, "Student not found");
                    return;
                }
                response.setContentType("text/plain;charset=UTF-8");
                response.getWriter().println(rows.getString("name"));
            }
        } catch (SQLException ex) {
            getServletContext().log("Student lookup failed", ex);
            if (!response.isCommitted()) response.sendError(500, "Database error");
        }
    }
}
```

For a table with `(2, 'Bela')`, `GET /college/lookup?id=2` should return `Bela`; `id=abc` gives 400; an absent id gives 404. The query uses `?`, so an input cannot alter its SQL structure. Connections are closed by try-with-resources. A production app normally obtains connections from a `DataSource` pool, but that is supplementary to 4.5. **This program has not been database-tested or servlet-compiled here.**

## 4.6 Session tracking techniques

HTTP requests are independent. A server can associate later requests with the same visitor through a session identifier. Keep separate the **identity proof** (login), the **session mechanism** (how later requests find state), and **authorization** (whether the identified user may perform an action). A session ID must be treated as a secret; use HTTPS and appropriate cookie attributes for real applications. Client-controlled fields and cookies are never proof of a role.

### 4.6.1 User Authorization

Authentication checks *who* a user is; authorization checks *what that user may do*. After a legitimate login, a servlet might store a server-side user ID and role in `HttpSession`. On each protected request, get the existing session with `getSession(false)`; if absent, send 401 or redirect to login; then inspect the server-side role and send 403 if it lacks permission. Do not create a new session while merely checking access. Do not accept `?role=admin` or a hidden `role` field as authority. Real login also requires safe password verification; the following checks assume authentication has already succeeded:

```java
var session = request.getSession(false);
if (session == null || session.getAttribute("userId") == null) {
    response.sendError(401, "Sign in required");
    return;
}
if (!"admin".equals(session.getAttribute("role"))) {
    response.sendError(403, "Admin role required");
    return;
}
```

These statements belong **inside a servlet handler** with `request` and `response` parameters; they are not a complete login implementation. After successful login, use `request.changeSessionId()` to reduce session fixation risk, then store the authenticated identity. Logout calls `session.invalidate()`. State-changing requests also need CSRF protection in a real application; session login alone does not supply it.

### 4.6.2 URL rewriting

When a browser does not accept session cookies, the container can place a session ID in links, often as `;jsessionid=...`. Use `response.encodeURL` for an ordinary link and `encodeRedirectURL` for redirects; do not construct the ID yourself. A URL can leak through browser history, logs, screenshots, or shared links, so cookie-based tracking over HTTPS is preferable. URL rewriting only continues the session if *every relevant link* is encoded.

```java
String next = response.encodeURL(request.getContextPath() + "/cart");
// Put next into a link only after HTML-attribute escaping.
```

### 4.6.3 Hidden form fields

`<input type="hidden" name="step" value="2">` sends `step=2` with that form submission. It is useful for a non-sensitive workflow marker, but the user can edit it. It does not travel automatically with links or unrelated forms, and it cannot safely assert user identity or privileges. Validate the value on the server.

### 4.6.4 Cookies

A cookie is a browser-held name/value sent back to matching server paths/domains. A servlet can set `Cookie theme = new Cookie("theme", "dark"); theme.setPath(request.getContextPath().isEmpty() ? "/" : request.getContextPath()); theme.setMaxAge(3600); response.addCookie(theme);`. On the next request, `request.getCookies()` may be `null`; find by name. Set `HttpOnly`, `Secure` (under HTTPS), and suitable `SameSite` policy for a session cookie. Do not place passwords or trusted roles in client-modifiable cookies. To delete a cookie, send the same name/path/domain with maximum age zero. Browser cookie limits vary; do not rely on an exact universal size.

### 4.6.5 HttpSession

`request.getSession()` returns an existing session or creates one. `getSession(false)` returns only an existing session, possibly `null`. `setAttribute("cartCount", 2)` stores server-side state; `getAttribute` reads it; `invalidate()` ends it. `setMaxInactiveInterval(1800)` sets the timeout in **seconds**. A session ID is usually transported in a cookie, so HttpSession is not automatically cookie-free. The state belongs to one web application, and deployment/scaling may require shared storage or affinity; these are design choices, not an API guarantee.

| Technique | Where state/value travels | Main limitation |
|---|---|---|
| Hidden field | A submitted form body | User-editable; only that form |
| Cookie | Browser request header | User-editable unless server verifies signed data; browser may reject |
| URL rewriting | Link/URL | Visible and leak-prone; must encode links |
| HttpSession | Server-side state found through ID | ID still travels via cookie or rewritten URL; expires |

## 4.7 Introduction to JSP, life cycle of JSP

Writing lots of HTML in `PrintWriter.println` is awkward. A JSP lets a page contain mostly HTML with server-side expressions and actions. The JSP container **translates** the page into Java servlet source, **compiles** it, initializes the generated servlet, services requests, and later destroys it. Translation/compilation can happen at deployment or on first request and may repeat if the JSP changes. The JSP declaration `jspInit()` and `jspDestroy()` hooks correspond to initialization and cleanup; per-request output is generated in the container's service method.

```text
student.jsp → translation to servlet source → Java compilation → class loading/init
                                             → request service → HTML response
```

A servlet can do logic and place a result in a request attribute, then forward to a JSP under `WEB-INF` for display. `request.setAttribute("student", name); request.getRequestDispatcher("/WEB-INF/student.jsp").forward(request,response);` keeps the same request. A redirect creates a *new* browser request and loses request attributes. Keep database work out of the JSP when using this design.

## 4.8 Implicit objects

A JSP page automatically receives these names in its scripting context. Their type/scope matters: `request` represents one request, `session` one visitor session, and `application` the whole web app. The `exception` object exists only on an error page declared with `isErrorPage="true"`; `session` may be unavailable if the page directive sets `session="false"`.

| Name | Type / use |
|---|---|
| `request` | `HttpServletRequest`; input and request attributes |
| `response` | `HttpServletResponse`; status and headers |
| `out` | `JspWriter`; writes the page body |
| `session` | `HttpSession`; per-visitor state when enabled |
| `application` | `ServletContext`; application-wide information |
| `config` | `ServletConfig`; generated servlet configuration |
| `pageContext` | `PageContext`; access to scoped attributes and JSP services |
| `page` | Current generated servlet instance (`this`) |
| `exception` | `Throwable`, only for a JSP error page |

Example: `<%= request.getParameter("name") %>` prints the raw parameter; if it contains HTML, this can create an injection problem. Validate and encode untrusted output. A JSP implicit object is provided by the container; it is not a global Java variable in an arbitrary class.

## 4.9 Scripting elements

The syllabus prescribes older JSP scripting syntax. Know it for exams and legacy code; modern JSP applications generally prefer expression language and tags for presentation. An expression does **not** automatically HTML-escape its output. The examples below use trusted constants or demonstrate syntax, not a safe way to render arbitrary user input.

### 4.9.1 Declarations

`<%! int count = 0; %>` declares a field in the generated servlet, not a request-local variable. Since one servlet instance can serve concurrent requests, a mutable declaration field can race. A method declaration is also possible: `<%! String label() { return "Student"; } %>`. Use declarations sparingly.

### 4.9.2 Expressions

`<%= 2 + 3 %>` evaluates and writes `5` into the response. It is conceptually like writing the value to `out`. There is no semicolon inside the expression delimiter: `<%= 2 + 3; %>` is invalid. Rendering a raw name parameter here can cause HTML injection.

### 4.9.3 Scriptlets

`<% String heading = "Students"; %>` is a Java statement block executed when serving a request. The variable is local to the generated service method and can be used later in the same JSP translation unit. Unlike declarations, this local variable is not shared between simultaneous requests.

### 4.9.4 Comments

`<%-- JSP comment --%>` is removed during JSP translation and is not in the HTML response. `<!-- HTML comment -->` normally reaches the browser and can be viewed in page source. `//` and `/* ... */` are Java comments only inside Java scripting code.

## 4.10 Mixing scriptlets and HTML

The container combines literal HTML with generated Java output statements. Java control blocks may open in one scriptlet and close in another; HTML between them is emitted only along the selected control path:

```jsp
<%@ page contentType="text/html;charset=UTF-8" pageEncoding="UTF-8" %>
<% boolean hasStudents = true; %>
<!doctype html>
<html lang="en"><body>
<% if (hasStudents) { %>
  <p>Student list is available.</p>
<% } else { %>
  <p>No students yet.</p>
<% } %>
<p>Two plus three is <%= 2 + 3 %>.</p>
</body></html>
```

With `hasStudents=true`, the first paragraph and `Two plus three is 5.` appear; the other paragraph does not. Trace braces as Java code, then trace literal HTML in each branch. An unmatched brace may produce a translation/compilation error. This syntax is prescribed, but embedding complex Java logic in a page is difficult to test; a servlet/controller plus a view is easier to maintain.

## Solved example and examination preparation

**Prompt:** A form sends a student's name by POST and a servlet forwards to a JSP. Trace the data. **Answer:** Browser serializes the field under its `name`; Tomcat dispatches POST to `doPost`; servlet calls `request.setCharacterEncoding` before `getParameter`, validates the value, sets a request attribute, and forwards; the JSP reads the same request attribute and renders an escaped value. A redirect would create a new request, so the attribute would not survive. The servlet and JSP must use compatible Jakarta APIs under Tomcat 10.1.

For a six-mark lifecycle answer, draw the container → `init` → repeated `service` → `destroy` flow and explain one instance can serve concurrent requests. For a session answer, explain that authorization must read server-trusted identity/role, then compare cookies, URL rewriting, hidden fields, and HttpSession without claiming any client-side value is proof of identity.

## Common mistakes and independent practice

- `javax.servlet` imports do not match the Jakarta Servlet 6.0 API of Tomcat 10.1.
- `getParameter` can return `null`; unchecked `parseInt` can fail. Validate before SQL and output.
- `sendRedirect` and `forward` differ: the former starts a new request; the latter keeps current request attributes.
- `HttpSession` stores state server-side but its identifier still reaches the browser.
- A JSP declaration field is shared across requests; a scriptlet local variable is not.
- Neither GET nor POST implies encryption; use HTTPS.

**Practice:** (1) Draw the Servlet hierarchy and explain where `doPost` is defined. (2) Extend the `StudentServlet` with a numeric `marks` field restricted to 0–100; predict the HTTP status for `marks=abc`. (3) Trace a cookie-disabled client through two links, one encoded with `encodeURL` and one plain. (4) Write a JSP with a three-item loop using prescribed scriptlet syntax; trace its generated HTML and identify which values need output encoding. (5) Explain why `role=admin` in a hidden field must not grant access.

> [!question]- Check your reasoning
> (2) Bad numeric input should be rejected with 400 before storage. (3) The plain link may lose the session association because it does not carry the rewritten ID. (5) The client controls form fields; authorization must use server-trusted identity and policy.

## Quick revision and mastery checklist

`Servlet` → `GenericServlet` → `HttpServlet` → custom class. `init` once, `service` per request, `destroy` on retirement. GET retrieves, POST commonly submits changes; both need validation. `PreparedStatement` binds SQL data. Authorization uses server-trusted state. JSP is translated into a servlet; declaration = member, scriptlet = request code, expression = output, JSP comment = not sent.

- [ ] I can trace an HTTP request through servlet and JSP.
- [ ] I can distinguish request attribute, cookie, and HttpSession state.
- [ ] I can explain all nine JSP implicit objects and the conditional `exception` object.
- [ ] I can modify the examples and predict valid/invalid outcomes independently.

## References

- SPPU, *T.Y.B.Sc. (Computer Science), NEP CBCS 2026–27*, official syllabus PDF p. 51.
- [Jakarta Servlet 6.0 specification](https://jakarta.ee/specifications/servlet/6.0/jakarta-servlet-spec-6.0.html).
- [Jakarta Server Pages 3.1 specification](https://jakarta.ee/specifications/pages/3.1/).
- [Apache Tomcat 10.1 migration guide](https://tomcat.apache.org/migration-10.1.html).
- [Jakarta Servlet HttpSession API](https://jakarta.ee/specifications/servlet/6.0/apidocs/jakarta.servlet/jakarta/servlet/http/HttpSession.html).

## Navigation

[[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Overview|Overview]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Syllabus|Syllabus]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-3|Previous chapter]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Unit-5|Next chapter]] · [[02-Semester-VI/CS-351-MJ-T-Advanced-Java/Revision|Revision]]
