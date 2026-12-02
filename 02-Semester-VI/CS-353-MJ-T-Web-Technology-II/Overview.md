---
title: "Web Technology-II — subject overview"
subject: "Web Technology-II"
subject_code: "CS-353-MJ-T"
semester: VI
credits: 2
hours: 30
internal_marks: 15
external_marks: 35
type: overview
content_status: in-progress
study_status: not-started
tags: [semester-vi, web-technology-ii, overview]
---

# CS-353-MJ-T — Web Technology-II

[[02-Semester-VI/Semester-VI-Dashboard|Semester VI]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Syllabus|Official syllabus]] · [[11-Tracking/Semester-VI-Coverage-Matrix|Coverage matrix]]

## Subject information and purpose

This is a major core theory course: **2 hours/week, 2 credits, 15 internal + 35 university marks** (SPPU PDF pp. 56–57). It connects a PostgreSQL database to a Node/Express REST API, then to a React frontend, and finally protects data with sessions, cookies, password hashing, JWTs and server-side authorization. It matters because a working user interface is only one part of a reliable web application: data access, HTTP design and identity checks determine what the app actually does and who may use it.

## Prerequisites and outcomes

Revise HTML, CSS, JavaScript/ES6, HTTP requests, Node server basics, relational SQL and CRUD. Your React/Next.js experience helps with components, but it does not establish mastery of connection pooling, REST constraints or authorization boundaries. The official outcomes are to implement secure PostgreSQL connectivity (CO1), design documented Express/MVC REST APIs (CO2), develop React components/hooks with backend integration (CO3), and analyze/implement sessions, cookies and JWT-based authentication/authorization (CO4). The course objectives also mention performance and security considerations.

## Chapter-wise learning roadmap

| Order | Official chapter | Hours | Independent result | Personal difficulty estimate* |
|---:|---|---:|---|---|
| 1 | [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-1|Database Connectivity]] | 4 | Connect and query safely with a pool | Medium |
| 2 | [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-2|CRUD Operations and REST API]] | 6 | Build CRUD endpoints with pagination and docs | Medium |
| 3 | [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-3|Introduction to React]] | 10 | Explain rendering, state, effects and API integration | Medium |
| 4 | [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-4|Forms, Sessions and Cookies]] | 7 | Trace login, session storage and cookie flags | Medium–high |
| 5 | [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5|Authentication and Authorization]] | 3 | Hash/verify credentials and enforce JWT roles | High |

*These are personal study estimates, not official weightage or question probabilities. Recommended order is 1 → 2 → 3 → 4 → 5. Review Chapter 2 middleware and Chapter 4 login flows immediately before Chapter 5.

## Practical mapping

[[04-Labs/Semester-VI/CS-356-MJ-P/Lab-Overview|CS-356-MJ-P]] combines Advanced Java and Web Technology-II. Official Web assignments are 6 (secure `pg` connectivity), 7 (Express CRUD/docs), 8 (React components/state), 9 (hooks/routing/API), 10 (forms/cookies/sessions/authentication), and 11 (JWT/bcrypt authorization). Guides 8–11 have been drafted but still require full practical verification; assignment work remains on hold while theory is completed.

## Revision, examination and progress

[[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Revision|Revision]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Important-Questions|Practice questions with answers]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Interview-Prep|Supplementary interview preparation]] · [[08-Resources/Web-Technology-II-Forms-and-Deployment-Supplementary|Supplementary React forms/deployment]]. No historical paper for this new syllabus has been verified, so generated questions are not labeled previous-year questions.

- [ ] I can distinguish pool, connection and query, and explain SQL parameterization.
- [ ] I can map resource operations to HTTP methods/status codes.
- [ ] I can explain props/state/effect and a React render after an API response.
- [ ] I can compare server sessions with bearer tokens.
- [ ] I can distinguish authentication from authorization and explain 401 versus 403.

The checkboxes record personal study, separate from [[11-Tracking/Semester-VI-Rebuild-Progress|editorial verification]].

## Verified references and navigation

- SPPU syllabus PDF pp. 56–57 (scope and assessment).
- [PostgreSQL documentation](https://www.postgresql.org/docs/), [Node.js documentation](https://nodejs.org/docs/latest/api/), [Express documentation](https://expressjs.com/), [React documentation](https://react.dev/) (technical references to be checked per chapter).
- [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Syllabus|Syllabus]] · [[02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-1|Start Chapter 1]].
