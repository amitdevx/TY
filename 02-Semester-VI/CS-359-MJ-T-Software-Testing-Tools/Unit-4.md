---
title: "Writing Test Cases and Test Plan"
subject: "Software Testing Tools"
subject_code: "CS-359-MJ-T"
semester: VI
unit: 4
hours: 6
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, software-testing, elective]
---

# Chapter 4 — Writing Test Cases and Test Plan

## Chapter overview and motivation

A list of test cases is not yet a test plan. A plan explains what will be tested, why, by whom, where, with what resources, and when testing is enough for a decision. Executed cases then produce evidence that belongs in an incident report or a summary. This official 6-hour chapter (SPPU PDF pp. 73–74) builds a coherent example for a student mark portal. Every result below is marked **illustrative**; no real application run is claimed.

## Prerequisites, objectives and official checklist

Revise [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-3|test cases, traceability and defect reports]] plus the four test levels in [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-2|Chapter 2]]. You should be able to write a scoped plan, derive executable cases, distinguish an incident report from a summary, and state what remains untested.

- [ ] 4.1.1 Test Plan Template; 4.1.2 Create a Test Plan with resources
- [ ] 4.2.1 Test Case Template; 4.2.2 Writing Test Case
- [ ] 4.3.1 Test Incident Report; 4.3.2 Test Summary Report
- [ ] 4.4 Case Study

## 4.1 Write Test Plan for given Application with Resources required

### 4.1.1 Test Plan Template

A plan is a decision and communication document, not merely a title page. Use this reusable structure:

1. **Identity and version:** product, release/build, plan ID, author/reviewer and date.
2. **Objective and scope:** which features and quality risks are in scope; what is explicitly outside this test effort and why.
3. **Test basis:** requirement/acceptance-criterion IDs, design or policy documents and unresolved assumptions.
4. **Approach:** levels, techniques, test types, case priorities, manual/automation choices and regression strategy.
5. **Environment and data:** browser/OS/runtime/database, test accounts, seed/reset method and privacy handling.
6. **People, tools and schedule:** named roles, access/hardware/software required, milestones and dependencies.
7. **Entry/exit criteria:** conditions to start and evidence needed to stop or escalate.
8. **Defect workflow:** where to log, severity rationale, triage and retest owner.
9. **Deliverables and risks:** case sheet, run log, incident reports, summary; known blockers and contingency.

Adapt detail to project size. A small student exercise may fit on one page; a high-risk deployed system needs more. Never fill the “results” section before execution.

### 4.1.2 Create a Test Plan

**Illustrative plan TP-MARK-01:** The mark portal allows authorized faculty to enter an integer 0–100 for an existing student, displays the saved mark, and denies unauthorized modification. These are **example requirements** for learning, not claims about a real university system.

| Field | Worked plan value |
|---|---|
| Scope | API and browser flows for create/update/view, range validation and faculty authorization |
| Out of scope for this exercise | Full load, accessibility audit and production deployment; record these as residual risks |
| Basis | R-MARK-01 range/type; R-MARK-02 faculty-only write; R-MARK-03 persisted readback |
| Approach | Boundary/equivalence cases, one authorization negative case, API integration plus browser system checks |
| Environment | Disposable PostgreSQL database; test build identified by commit; current supported browser; faculty/student test accounts |
| Resources | One tester, developer for defect triage, test database, browser, API client and case sheet |
| Entry | Rules approved; test build deployable; seeded accounts and student records available |
| Exit | All three high-risk rules have executed cases; no unresolved critical data-integrity/access-control defect; failed/blocked cases reported |
| Deliverables | Case sheet, execution log, defect reports and summary |

The plan exposes assumptions. For instance, does a student have read access to their own mark? If R-MARK-02 only describes writes, do not invent a read rule. Ask the owner and update the basis. The plan's exit criterion is an illustrative team decision, not an SPPU examination rule.

A resource estimate follows from the work: if there are 12 cases at about 6 minutes each, raw execution is 72 minutes. Add environment setup, evidence collection, retest and reporting time; a 72-minute booking would be unrealistic. This estimate is not a fixed formula; state assumptions.

## 4.2 Write Test Case for given Application

### 4.2.1 Test Case Template

A case needs ID/title, requirement and priority, preconditions/test data, precise steps, expected result at each important observation, actual result/status when run, build/environment and defect link. A test step must be possible for another person to repeat. “Check it works” is not a step, and “successful” without a concrete output is not an oracle.

A simple template:

```text
Case ID/title:
Requirement and risk:
Preconditions and test data:
Steps:
Expected result:
Actual result: [leave blank until execution]
Status: Not run
Build/environment: [fill for a real run]
Evidence/defect link: [fill for a real run]
```

A case can be reused after changing its data, but record which variant ran. A case that combines invalid range, wrong role and network failure at once cannot isolate a cause if it fails.

### 4.2.2 Writing Test Case

Start from R-MARK-01, not from the form's existing code. The approved example rule says integer 0–100 inclusive. Identify partitions and boundaries. Then choose observations: UI/API response and database state. The following cases are **planned**:

| ID | Preconditions and action | Expected result | Risk/why |
|---|---|---|---|
| TC-01 | Faculty; student 42; submit 0 | Accepted; readback is 0 | Lower inclusive boundary |
| TC-02 | Same; submit 100 | Accepted; readback is 100 | Upper inclusive boundary |
| TC-03 | Same; submit 101 | Rejected; stored mark unchanged | Above range |
| TC-04 | Same; submit -1 | Rejected; stored mark unchanged | Below range |
| TC-05 | Same; submit 50.5 | Rejected if integer contract is enforced | Type/precision |
| TC-06 | Student account; submit 50 | Access denied; stored mark unchanged | Authorization |
| TC-07 | Faculty; submit 65, reload page | 65 persists and is displayed | End-to-end persistence |

For TC-03, the starting mark must be known, such as 50, otherwise “unchanged” is hard to check. Expected status codes should come from the product's API contract; the example rules above do not specify them, so do not invent “must return 400” as an official requirement. When the API contract later says 400 for invalid input, add that to the expected result.

**Worked full case TC-03:** Precondition: faculty logged in, student 42 exists, mark 50 stored. Step 1: send 101 through the mark form. Step 2: read the displayed message. Step 3: reload or query through the authorized read endpoint. Expected: form indicates rejection; stored/read mark remains 50; no success message. Actual and status remain blank/Not run until a real run. This separates the user-facing symptom from persistent state.

## 4.3 Prepare Test Report for Test Cases Executed

### 4.3.1 Test Incident Report

An **incident** is an event during testing that needs investigation. It may be a product defect, environment failure, unclear expected result or faulty test. Record evidence before assigning cause. A defect report is the common form when product behavior contradicts a confirmed requirement.

**Illustrative hypothetical incident IR-01:** During a *hypothetical* execution of TC-03 on test build B7, entering 101 displays “Saved” and readback shows 101. Expected from R-MARK-01: reject 101 and retain 50. Attach a sanitized request/response and data snapshot, name browser and database build, and mark TC-03 Fail. The triage team checks whether the rule is approved, reproduces the result, assigns a defect and later retests after a fix. This is an example of how to write a report; it is **not** an actual laboratory result.

A useful report avoids blame and guessed root causes. “The frontend missed validation” might be plausible, but direct API testing is needed before attributing the failure. Include a minimal reproduction rather than many unrelated actions.

### 4.3.2 Test Summary Report

A summary answers: what was tested, on which build/environment, with what results, and what risk remains? It is for a decision maker, so avoid a page of raw logs without interpretation. Use a template:

```text
Product/build and test window:
Scope and requirement coverage:
Cases planned/executed/pass/fail/blocked/not run:
High-severity unresolved defects and accepted deviations:
Environment limitations:
Exit criteria assessment:
Recommendation and remaining risk:
Evidence links and reviewer:
```

If six of seven cases ran, do not write “all tests passed” even if all six did. If one case was blocked by a broken test database, separate that from a product failure. Report the denominator and the reason. A test summary does not guarantee release quality; it exposes the evidence available for a release decision.

## 4.4 Case Study

The mark portal case links the artifacts in order:

```text
R-MARK-01 integer 0–100
    → test conditions: lower/upper boundary, invalid values
    → TC-01..TC-05 in plan TP-MARK-01
    → actual run log (only after execution)
    → incident/defect if observed result differs
    → retest same case + regression neighbors
    → summary with coverage and residual risk
```

**Reasoning exercise:** Suppose TC-01, TC-02, TC-04 and TC-05 passed; TC-03 failed; TC-06 was blocked because the student test account was unavailable; TC-07 was not run. These are **imaginary results for practice**. Counts: 7 planned, 5 executed (4 pass, 1 fail), 1 blocked, 1 not run. R-MARK-02 authorization remains unassessed because its case was blocked; R-MARK-03 persistence remains unassessed at the browser level because TC-07 was not run. The plan's exit criterion is **not met** because a data-integrity failure remains and high-risk rules lack execution evidence. The summary should say this plainly rather than reporting “80% pass” without context. If blocked is counted as attempted but not executed in a local convention, state the convention consistently.

A different scope may legitimately have different exit rules. The conclusion follows from this plan's stated criteria and the imagined evidence, not from a universal percentage.

## Common mistakes and examination preparation

- Writing expected and actual as the same phrase before execution.
- Choosing cases from implemented behavior rather than approved requirements.
- Saying 5/5 “passed” while two planned cases were never run.
- Treating a blocked case as a product failure.
- Omitting starting data, build version, environment or privacy handling.
- Claiming a test plan is merely a list of tools.

For a long answer, reproduce the plan sections, then show one complete case and the reporting chain. For a numerical/interpretation question, compute planned, executed, pass, fail, blocked and not-run counts explicitly and apply the plan's exit rule.

## Active recall and independent practice

1. Create a one-page plan for a library loan renewal feature; state what is outside scope and why.
2. Write three cases for a password reset expiry rule, including the exact boundary and observable effect.
3. A test case passes in the UI but the database update fails. Rewrite its expected result.
4. Given 10 planned, 6 passed, 2 failed, 1 blocked, 1 not run, compute executed and explain whether “60% passed” is informative.
5. Write an incident report for a test that cannot run because the database is unavailable; explain why it is not yet a product defect.

> [!question]- Check practice 4
> Eight cases executed with outcomes (6 pass, 2 fail); one blocked and one not run. Six passed of ten planned, but six of eight executed passed. Report both denominators, the failed risks, and the blocked/not-run reasons before judging exit criteria.

## Quick revision, mastery and references

A plan states scope, basis, approach, resources, environment, criteria and deliverables. A case states a particular setup, action and oracle. An incident records an unexpected observation and evidence; a summary reports aggregate outcomes and residual risk. Keep hypothetical examples separate from real submissions.

- [ ] I can write a plan with explicit resources and criteria.
- [ ] I can design a complete case with database and UI observations.
- [ ] I can interpret run counts without hiding blocked or unrun work.

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF pp. 73–74.
- [ISTQB CTFL syllabus v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf), test planning, reporting, risk and defect-management sections.

[[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-3|Previous chapter]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Overview|Overview]]
