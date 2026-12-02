---
title: "Software Testing Tools — practice questions with model answers"
subject: "Software Testing Tools"
subject_code: "CS-359-MJ-T"
semester: VI
type: important-questions
content_status: in-progress
study_status: not-started
tags: [semester-vi, software-testing, elective, practice-questions]
---

# Software Testing Tools — practice questions and model answers

These are **generated practice questions**, grouped by answer type. Suggested short/long labels help you practice; they are not an official SPPU paper pattern. No previous-year paper for the 2026–27 syllabus was verified.

## Chapter 1 — Introduction to Software Testing

**Short definition: Define test oracle.** An oracle is the source of expected behavior used to decide whether an observed result matches the requirement. For “marks 0–100 inclusive,” 101 must be rejected without changing stored data. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-1#1.1 Introduction to Software Testing|1.1]].

**Difference: Error, defect/bug and failure.** A person makes an error, which may create a defect in a requirement/design/code. When activated, the defect may cause a failure visible to a user or test. Writing `mark <= 1000` is a code defect; accepting 112 is a failure. A defect can exist without an observed failure. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-1#1.7 Understanding Errors, Bugs and Defects|1.7]].

**Long answer: Verification and validation.** Verification checks conformance to specified requirements or design; validation checks whether the delivered behavior satisfies real user needs. Reviewing a range rule against the written specification is verification. Asking faculty to use the portal and assess whether it supports absent students is validation. Execution can support both; do not equate verification only with static checks. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-1#1.5 Verification and Validation|1.5]].

## Chapter 2 — STLC and types

**Diagram answer: Show STLC.** Requirement analysis → planning → case design/implementation → environment setup → execution → defect reporting/retest → completion summary. Each stage has an artifact: clarified rule, plan, cases, environment record, run evidence, incident and summary. The flow may repeat after a requirement change. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-2#2.1 Software Testing Life Cycle (STLC)|2.1]].

**Difference: White box, black box and grey box.** White-box design uses internal structure, such as branches. Black-box design derives cases from externally specified behavior, such as input boundaries. Grey-box design uses partial internal knowledge, such as knowing there is a cache, to target externally observable behavior. These are not test levels. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-2#2.3 Types of Software Testing|2.3]].

**Solved problem: Select loop cases.** For a function that sums up to 100 marks, check empty input (zero iterations and expected empty behavior), one item, several items and exactly 100 items; test 101 items to verify rejection if the maximum is 100. Add invalid item and overflow/precision concerns if the contract requires them. State expected results before execution. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-2#2.3 Types of Software Testing|2.3]].

## Chapter 3 — Test case design

**Short definitions: Scenario, case, suite, script.** Scenario describes a broad situation; case supplies specific setup, input and oracle; suite groups cases; script/procedure implements steps manually or automatically. “Faculty saves a mark” is a scenario; “save 100 then reload and observe 100” is a case. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-3#3.2 Basics of Test Case Design|3.2]].

**Long answer: Good defect report.** Record a factual title, requirement/test ID, build/environment, starting state, exact steps/data, expected and actual behavior, reproducibility and sanitized evidence. State user impact separately from guessed cause. Triage checks whether it is duplicate or a product defect; then assign, fix, retest and close or reopen. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-3#3.1 Introduction to Defects|3.1]].

**Viva: Why track cases in Excel?** A consistent row layout makes planned inputs, expected results, actual results, status, environment and defect links reviewable. Excel does not execute the cases or make an expected result correct. Use stable IDs and version history; do not fill “Pass” before a run. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-3#3.5 Designing Test Cases Using Excel|3.5]].

## Chapter 4 — Plan, cases and reports

**Long answer: Essential test-plan contents.** Identify product/build and scope, basis/requirements, risk priorities and approach, environment/data, people/tools/schedule, entry/exit criteria, defect process and deliverables. Explain an out-of-scope risk rather than silently omitting it. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-4#4.1 Write Test Plan for given Application with Resources required|4.1]].

**Solved interpretation: 7 planned; 4 pass, 1 fail, 1 blocked, 1 not run.** Five cases executed with outcomes; four of five executed passed and four of seven planned passed. The failed case needs investigation; blocked and not-run cases leave coverage gaps. Whether to exit depends on the plan's criteria and the affected risk, not only a percentage. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-4#4.3 Prepare Test Report for Test Cases Executed|4.3]].

**Difference: Incident versus summary report.** An incident captures one unexpected event with reproduction and evidence. A summary aggregates the run, coverage, defects, environment limits and residual risk for a decision. An incident may turn out to be a test-environment problem rather than a product defect. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-4#4.3 Prepare Test Report for Test Cases Executed|4.3]].

## Chapter 5 — Tools

**Conceptual: FitNesse versus Cucumber.** FitNesse expresses acceptance examples as wiki tables connected through fixtures to the system. Cucumber expresses scenarios in Gherkin and connects steps to code definitions. Both need implementation and correct assertions before they are executable evidence. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-5#5.2 Acceptance Testing Tools|5.2]].

**Program/design: Selenium test for mark save.** Set up a test account and known student; start browser driver; navigate; locate stable input; enter 100; save; wait for response; reload; assert displayed 100; close driver even on failure. The exact locators and URL depend on the application, so this is a design rather than fabricated runnable code. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-5#5.3 Functional Testing Tools|5.3]].

**Numerical interpretation: 20 JMeter threads and 40-second ramp-up.** Under a simple even schedule, about one thread starts every two seconds. This does **not** say requests occur at 0.5 per second: each thread may loop and send several requests, and timers/response times affect rate. Define workload, duration, assertions and p95/error criteria before judging performance. [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-5#5.4 Performance Testing Tools|5.4]].

## Independent practice

1. Create boundary and invalid cases for a 1–20 character student name, explicitly stating the whitespace rule.
2. Draw a requirement → case → result → defect chain for an authorization failure.
3. Explain how a test can have 100% branch coverage yet implement the wrong grade threshold.
4. State which tool you would choose for acceptance wording, browser interaction and p95 workload evidence, with one limitation of each.

[[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Revision|Quick revision]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Overview|Overview]]
