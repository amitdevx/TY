---
title: "Semester VI rebuild progress"
semester: VI
type: progress-record
tags: [semester-vi, tracking]
---

# Semester VI rebuild progress

This is an **editorial** record. It does not indicate that the student has studied or completed a chapter. The official [[11-Tracking/Semester-VI-Coverage-Matrix|coverage matrix]] tracks subsection locations; [[11-Tracking/Semester-VI-Audit|the audit]] records evidence and known problems.

| Phase | Work | Editorial status | Verification needed |
|---|---|---|---|
| 1 | Repository and official PDF audit | Structural audit recorded | Semantic chapter review |
| 2 | Dashboard, six existing subject syllabus files, reusable template | Core pass complete; electives pending | Final editorial review and links |
| 3 | Compiler Unit 1 and Unit 4 | Phase II independent derivation, FIRST/FOLLOW, LL(1), LR and precedence calculations recorded in verification ledger; teaching contrasts added | ASCII tree fixture and final teaching-quality review |
| 4 | Remaining Compiler chapters | Chapters 2–3 read against syllabus; Chapter 3 scanner executed; Chapter 5 IR examples independently evaluated and optimization conditions tightened | Real backend semantics and supplementary optimization archive remain untested |
| 5 | Web Technology-II theory | Units 1–5 and companion notes rebuilt; review pending | PostgreSQL/runtime builds, cross-file review and production limitations |
| 6 | Android chapters and practicals | Five theory chapters rebuilt; lab remapping begun | Java/XML SDK build and six assignment guides |
| 7 | Advanced Java theory | Units 1–5 and companion revision/questions/interview notes realigned; editorial review pending | Servlet/Spring builds, JDBC database run, final technical review |
| 8 | Design Framework theory | Units 1–5, overview and companion notes rebuilt; review pending | Angular build, API review and final editorial check |
| 9 | Agile and practical assignments | Agile 4–8 and CS-356 8–11 drafted; other labs pending | Official tasks, deliverables and runtime review |
| 10 | Elective alternatives | Software Testing Tools and four-chapter IoT theory drafts plus companions present | Independent chapter acceptance, hardware/tool execution and final editorial review |
| 11 | OJT | Official rubric and report list added | Coordinator interpretation of 120–160-hour printed range |
| 12 | Revision, questions, dashboards and links | Theory companions drafted; five stale heading anchors repaired; unsupported Semester VI exam predictions replaced with syllabus maps and practice guides; prior drafts archived as unverified | Full cross-file semantic consistency and practical companions |
| 13 | Independent validation | [[11-Tracking/Semester-VI-Verification-Ledger|Per-subsection Compiler ledger]] started; three reproducible Python fixtures added | Other subject ledgers, framework builds, full reference review and final audit |

## Changed files and checks

Update this table after each subject review. Do not mark a chapter complete based on file length or headings alone.

| Area | Files changed | Evidence checked | Remaining risk |
|---|---|---|---|
| Audit | `11-Tracking/Semester-VI-Audit.md`, `11-Tracking/Semester-VI-Coverage-Matrix.md`, this record | PDF pp. 9, 50–86; structural scan of 146 files | Topic matches do not establish teaching quality |
| Core scheme and syllabus | Dashboard; six `Syllabus.md` files; `09-Templates/Unit-Template.md` | Official numbered-subsection multisets matched for CS-351/352/353/354/357 (47/72/17/103/54 entries respectively); Agile eight assignments checked against pp. 82–84 | Syllabus transcriptions and reference details need a second human-style read; elective syllabi not yet created |
| Compiler | `Overview.md`, `Unit-1.md`–`Unit-5.md`, `Revision.md`, `Important-Questions.md`, `Interview-Prep.md`; prior optimization preserved in `08-Resources` | Unit 3 scanner executed; Unit 4 Python parser: five cases; independent LR item generation: seven LR(0) and ten CLR states, no generated conflicts; operator-precedence FIRSTVT/LASTVT and relation table independently generated with no conflicts; 103/103 official numbered subsection headings present | Full LR/LL table-entry/derivation review and supplementary optimization fact-check remain |
| Web Technology-II theory | `Overview.md`, Units 1–5, `Revision.md`, `Important-Questions.md`, `Interview-Prep.md`; old database/REST/React/session/interview/forms/deployment notes archived unreviewed in `08-Resources` | Authentication example executed against Node 24, Express 5, bcrypt 6, jsonwebtoken 9; 14 HTTP assertions passed; Unit 2 and Unit 4 server snippets passed `node --check`; official pg/Express/React/React Router/OpenAPI/session docs checked | PostgreSQL not run; Unit 2/4 HTTP flows and React browser build untested; final editorial/link review pending |
| Android theory | `Overview.md`, `Unit-1.md`–`Unit-5.md`, `Revision.md`, `Important-Questions.md`, `Interview-Prep.md`; old chapters archived in `08-Resources` | Official 3/3/7/9/8-hour mapping and numbered topics checked; Android developer docs consulted; Markdown fence and `git diff --check` pass | Java/XML examples not built or run; depth and references require independent review |
| Android lab | `CS-358-MJ-P/Lab-Overview.md`; old five assignments archived in `08-Resources` | PDF pp. 70–71 confirms six two-slot assignments and Java/XML/API 26 | Six assignment guides and viva still require remapping |
| CS-356 overview | `04-Labs/Semester-VI/CS-356-MJ-P/Lab-Overview.md` | Compared assignment titles/slots to PDF pp. 65–66 | Existing guides 1–7 require review |
| Advanced Java theory | `Overview.md`, Units 1–5, `Revision.md`, `Important-Questions.md`, `Interview-Prep.md`; former JDBC/threading/Servlet/ORM notes archived unreviewed in `08-Resources` | Unit 2 three examples compiled for Java 17 and run; Unit 3 two examples compiled but database not run; official 1.1–5.7 headings checked; Servlet 6.0/Pages 3.1/Tomcat 10.1 API docs checked; invented exam pattern removed | Maven unavailable; Servlet/Spring examples unbuilt; JDBC database behavior untested; editorial and source review pending |
| Design Framework theory | `Overview.md`, Units 1–5, `Revision.md`, `Important-Questions.md`, `Interview-Prep.md`; former notes archived unreviewed in `08-Resources` | Official 1.1–5.6 headings compared; Angular official components, bindings, lifecycle, route guards, preloading, DI, HTTP and form docs checked; `ngModelGroup` confirmed; companion notes reconciled with chapter sequence | Angular examples not compiled; final editorial and link review remain |
| Software Testing Tools elective | `Overview.md`, `Syllabus.md`, Units 1–5, `Revision.md`, `Important-Questions.md`, `Interview-Prep.md` | PDF pp. 72–76 read; official 4/7/7/6/6-hour scheme and six practical titles transcribed; ISTQB CTFL v4.0.1 and official tool docs consulted; Chapter 2 Python example ran five passing unit tests | Named tool workflows unexecuted; independent chapter, syllabus transcription and editorial review remain |
| IoT elective | `Overview.md`, `Syllabus.md`, Units 1–4, `Revision.md`, `Important-Questions.md`, `Interview-Prep.md` | PDF pp. 77–80 read; four official chapters and 8/8/7/7 hours transcribed; Cisco, Raspberry Pi, IETF, MQTT, NIST and other primary documentation consulted | Raspberry Pi hardware/code not executed; network/operator availability unverified; independent technical/editorial review remains |
| CS-356 practical | Guides 8–11 and lab overview | PDF assignment text/slots; extracted A11 code passed nine local HTTP checks | A8–A10 not executed; existing 1–7 and viva still need review |
| Agile practical | Overview, lab map, guides 4–8 and syllabus links | PDF confirms eight assignments and A4 one slot; extracted A6 code passed six Python unit tests | Guides 1–3, five supporting theory units, viva and supplementary claims need review |
| OJT | `OJT-Overview.md`, `Progress-Tracker.md` | PDF pp. 85–86 rubric, eligible organizations and required report contents | Printed “minimum 120–160 hours” needs coordinator interpretation; no placement facts entered |
| Theory-wide navigation and claims | Compiler `Revision.md` and `Important-Questions.md`; Android `Important-Questions.md`; Agile `Important-Questions.md`; audit and this record | Local validation of all 80 Semester VI Markdown files: YAML mappings, balanced fences, path-qualified wikilink targets and heading anchors, and local Markdown targets; 0 remaining issues in those checks. CS-371 15 + 35 marks confirmed on PDF p. 81 | Short wikilinks, external URLs, Canvas embeds and mathematical/code correctness need separate verification; Agile model answers remain to be written during its practical course phase |
| Semester VI exam navigation | Ten `07-Exams/Semester-VI` pages, `07-Exams/Exams-Dashboard.md`; ten prior pages preserved as `08-Resources/CS-*-Previous-*-Unverified.md` with warnings | Removed unverified PYQ labels/probability percentages and outdated five-unit maps; confirmed Semester VI teaching/mark scheme against PDF pp. 9, 50–84; YAML, fence, path-qualified link and heading-anchor validation passed for 90 theory/exam pages | Legacy archives are intentionally unreviewed; no historical paper verified; subject question banks need further semantic review |
| Compiler Phase II checkpoint | `Unit-1.md`, `Unit-4.md`, `Unit-5.md`, verification ledger and three scripts in `11-Tracking/verification/` | Grammar checker parsed note tables and matched 13 LL(1) cells, 7 LR(0)/10 CLR/7 LALR states, LR ACTION/GOTO and 14 precedence relations; Chapter 1 derivations checked; 5 transformations bounded-compared; scanner ran 3 accepted and 1 rejected case; IR matched 343 integer inputs | Bounded language comparison is not a proof; no operator-precedence parser run, no target ISA or overflow/floating-point validation; Stanford index direct open failed |
