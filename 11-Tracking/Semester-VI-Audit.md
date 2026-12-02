---
title: "Semester VI repository and syllabus audit"
semester: VI
type: audit
content_status: in-progress
tags: [semester-vi, audit]
---

# Semester VI audit

Source: SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf* (86 PDF pages), especially the Semester VI scheme on PDF page 9 and course pages 50–86. The PDF's own printed page numbers are absent in the extracted text; references here are **PDF page indices**. The source file is outside this vault at `/home/amitdevx/Downloads/T.Y.B.Sc. (Computer Science)_02072026.pdf`. See the [[11-Tracking/Semester-VI-Coverage-Matrix|subsection coverage matrix]].

## Audit method and limits

- Inspected the contents and headings of 146 relevant Markdown, Canvas and Base files recursively across Semester VI subjects, labs, OJT, revision, examinations, templates, Canvas and tracking. Inspected all six existing subject syllabus files in full and the relevant official PDF course tables and chapter lists.
- Compared official section numbers and practical assignments with the existing unit and assignment files. The matrix records structural matches only. It does **not** certify explanation depth, code execution, mathematical correctness, reference reachability or student mastery.
- Reviewed the critical defect locations directly: Compiler Unit 1 and Unit 4, Web Technology-II Unit 5, the dashboard, the unit template and CS-356 lab overview. Other unit files require chapter-by-chapter semantic review.
- Git was dirty before editing: `.obsidian/graph.json` and `.obsidian/workspace.json`. Those user changes are outside this work.

## Official course scheme

| Category | Required courses or choice | Credits | Marks |
|---|---|---:|---:|
| Major core | CS-351, CS-352, CS-353, CS-354 theory; CS-355 and CS-356 practical | 12 | 300 |
| Major elective | Choose **one** pair: CS-357 + CS-358 (Android), CS-359 + CS-3510 (Software Testing Tools), or CS-3511 + CS-3512 (Internet of Things) | 4 | 100 |
| VSC | CS-371 Agile Process practical | 2 | 50 |
| OJT | CS-381 OJT | 4 | 100 |
| **Total** | | **22** | **550** |

Every 2-credit course is 50 marks (15 internal + 35 university/external). OJT is 100 marks (30 continuous + 70 external). The scheme prints 10 theory and 12 practical credits, and 10 theory plus 24 practical teaching hours per week. The PDF labels CS-358's own page “Sem – V” despite the Semester VI scheme and placement; treat that label as a source inconsistency, not a course move.

## Confirmed discrepancies

The table below records the **initial repository state**, before the changes tracked in [[11-Tracking/Semester-VI-Rebuild-Progress|the rebuild progress record]]. It remains as audit evidence; a listed problem may already have a draft correction. In particular, CS-359 and CS-3511 now have dedicated theory notes. Their paired practical courses remain for the later assignment phase. Chapter drafts still require the independent checks recorded below.

| Area | Evidence in working tree | Official evidence | Required work |
|---|---|---|---|
| Dashboard | States 24 credits and presents Android as if compulsory | Scheme p. 9: 22 credits, one of three elective pairs | Correct scheme, alternatives and OJT link |
| Advanced Java syllabus | Says 6 hours each and centers Hibernate in Chapter 5 | pp. 50–52: 4, 4, 6, 6, 10 hours; Chapter 5 Spring Boot and REST API | Replace syllabus, then realign units and supplementary ORM |
| Compiler Unit 1 | Both ambiguity diagrams have addition at root; claimed interpretations differ | CFG and ambiguity pp. 58–59 | Repair both trees and derivations |
| Compiler Unit 4 | 301 words; no algorithms or tables | Parser subsections across pp. 59–61, 12 hours | Rebuild as a teaching chapter |
| Compiler Unit 5 | Frontmatter and heading say 8 hours | p. 61: 3 hours | Correct duration and separate extra optimization material |
| Web Technology-II Unit 5 | 4,455 words on React forms and deployment, marked 7 hours | p. 57: Authentication and Authorization, 3 hours, sections 5.1–5.3 | Rebuild and preserve useful forms/deployment as supplementary |
| Android syllabus and units | Syllabus chart totals 90 hours and follows storage/networking curriculum | pp. 67–69: 3, 3, 7, 9, 8 hours, total 30 | Rebuild prescribed Java/XML units; retain modern material as supplementary |
| Agile | Theory-oriented five-unit structure; syllabus gives Assignment 4 two slots | pp. 82–84: eight practical assignments; Assignment 4 one slot | Correct mapping and all deliverables |
| CS-355 lab | Five assignment files; current titles 1–3 do not match official sequence | pp. 62–63: six assignments | Map by content and complete six official tasks |
| CS-356 lab | Seven assignment files; overview has literal `\\n` characters | pp. 65–66: eleven assignments, 8–11 absent | Complete assignments and normalize Markdown |
| CS-358 lab | Five files with mismatched titles and sequence | p. 71: six Java/XML Android assignments | Realign and add missing work |
| CS-371 lab | Three assignment files | pp. 82–84: eight assignments | Complete five remaining assignment guides |
| Electives | Initially no dedicated CS-359/CS-3510 or CS-3511/CS-3512 notes | pp. 72–80: two alternative pairs | Add accurate elective learning paths; theory drafts now present, practical guides later |
| OJT | Existing overview and tracker; details require alignment | pp. 85–86: 4–6 weeks, minimum 120–160 hours, 4 credits, assessment and report list | Verify and expand without inventing student work |
| Exam guidance | Initially “Definitely Going to Come”, “Expected PYQ” and similar claims in exam files | No verified 2026–27 papers supplied | Replace Semester VI exam pages with honest practice navigation; prior drafts now archived as unverified |
| Revision and navigation | Semester VI final revision calls CS-352 Computer Networks; some lab overview links target nonexistent generic pages | CS-352 is Design Framework, p. 53 | Reconcile after chapter work; fix broken links |

The PDF itself has inconsistencies: Advanced Java p. 52 omits the number before “Chapter” 5; Design Framework p. 54 repeats `1.2.2`; p. 55 prints `ngGroup`, which needs a terminology note; Android p. 68 prints `4.3.3` under 4.1 and p. 70 says Semester V; Agile p. 83 repeats Assignment 4 tasks and outputs under Assignment 5. Retain the printed wording in syllabus records and explain the inconsistencies beside it.

## Navigation audit

All inspected Canvas files parsed as JSON and their `file` targets existed. Eleven unresolved wikilink occurrences were found in the scanned set; eight are generic resource links in CS-355/CS-358 lab overviews, two point to `11-Tracking/Exam-Tasks` although the file is `Exam-Tasks.base`, and one points to a missing Semester V Web Technology file. Short links such as `[[Unit-1]]` have same-folder targets in subject notes and should be kept unless a specific resolution problem is demonstrated.

## Verification state

- [x] PDF text extracted and official course scheme checked.
- [x] Relevant file inventory and structural topic matrix created.
- [ ] All chapters semantically fact-checked.
- [ ] Technical documentation and reference links checked.
- [ ] Code examples executed in matching environments.
- [ ] Markdown, YAML, wikilinks, Canvas and calculations independently validated after changes.

**Current checkpoint:** The ten Semester VI exam pages now direct readers to official chapter notes and generated practice questions, with no claim of historical-paper status. Their previous contents remain in `08-Resources/CS-*-Previous-*-Unverified.md` with a warning. A targeted validation of 90 Semester VI theory and exam pages found no malformed YAML mappings, unclosed code fences, missing path-qualified wikilink targets or heading anchors, or missing local Markdown targets. This check does not verify short wikilinks, external URLs, Canvas references, code execution or all mathematical claims.
