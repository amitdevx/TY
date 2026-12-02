---
title: "Software Testing Tools — quick revision"
subject: "Software Testing Tools"
subject_code: "CS-359-MJ-T"
semester: VI
type: revision
content_status: in-progress
study_status: not-started
tags: [semester-vi, software-testing, elective, revision]
---

# Software Testing Tools — quick revision

Use this after the five teaching chapters. The course is one **elective alternative**, paired with CS-3510-MJ-P. No student study box is marked complete.

## Chapter 1 — Introduction to Software Testing

A test compares observed behavior with an independently stated expectation (**oracle**). A human error can introduce a defect/bug; executing the defect can cause an observable failure. Testing finds evidence of defects but finite passing tests do not prove absence of all defects. Verification checks conformance to specified work products; validation checks whether the system meets user needs. Static checks inspect requirements/design/code without executing the code under test; dynamic checks execute software. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-1|Full explanation]].

## Chapter 2 — STLC and types

STLC: analyze → plan → design → prepare environment → execute → report/retest → summarize; activities can overlap. Record build, data, accounts, OS/browser and tools so a result is reproducible. **Level** asks where (unit, integration, system, acceptance); **technique** asks how cases are derived (white/black/grey box); **objective** asks what property (functional, performance, usability); **execution** asks manual or automated. A unit test can be black or white box. For a loop, check zero, one, several and maximum permitted iterations. For a condition `A and B`, short-circuiting may skip B when A is false. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-2|Full explanation]].

## Chapter 3 — Test design and defects

Scenario = broad situation; case = specific setup, input and expected result; suite = group; script = execution steps/code. A case should be traceable, repeatable and observable. Keep expected and actual in separate fields. Typical defect flow is report → triage → assign → fix → retest → close/reopen, with local workflow variants. Link requirement → case → run → defect. A spreadsheet row needs ID, basis, preconditions, steps, expected, actual/status, build and defect link. Prioritize high-impact risks and state assumptions. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-3|Full explanation]].

## Chapter 4 — Plan and reports

A plan defines scope, basis, approach, resources, environment, entry/exit criteria, defect workflow and deliverables. An incident report gives a reproducible unexpected observation and evidence; a summary gives planned/executed/pass/fail/blocked/not-run counts plus unresolved risk. For 10 planned with 6 pass, 2 fail, 1 blocked and 1 not run: 8 executed with outcomes; 6/8 executed passed, while 6/10 planned passed. The denominators answer different questions. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-4|Full explanation]].

## Chapter 5 — Tools

FitNesse = wiki test tables plus fixtures. Cucumber = Gherkin scenario plus step definitions; `Given` context, `When` action, `Then` observable expectation. TestComplete and Selenium support GUI/browser functional checks; explicit assertions are required. JMeter uses thread groups, samplers, assertions and reports for a defined workload; LoadRunner/OpenText uses virtual-user scripts and scenarios. Thread count is not request rate or real human count. Tool output is evidence only if the workload and oracle are valid. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-5|Full explanation]].

## Rapid recall

1. What could make a passing test misleading?
2. Which evidence shows a mark did not persist?
3. Why can a unit test be black box?
4. What do you record when a case is blocked?
5. What component makes a FitNesse table executable?
6. Why does a green Selenium click sequence need an assertion?
7. What is missing from a load report that says only “20 threads”?

Common mistakes: treating manual/automatic and black/white box as one classification, inventing an oracle from code, marking “Pass” before running, equating a tool report with product correctness, and hiding unrun work from a summary.

[[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Overview|Overview]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Important-Questions|Practice questions]]
