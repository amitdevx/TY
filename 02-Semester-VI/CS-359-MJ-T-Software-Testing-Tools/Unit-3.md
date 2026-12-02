---
title: "Introduction to Test case design"
subject: "Software Testing Tools"
subject_code: "CS-359-MJ-T"
semester: VI
unit: 3
hours: 7
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, software-testing, elective]
---

# Chapter 3 — Introduction to Test case design

## Chapter overview and motivation

A requirement such as “save student marks” does not tell a tester which inputs to try or what to record. Test case design turns the requirement into reproducible checks with an expected outcome. When a check fails, a defect report tells the team how to reproduce and assess the failure. This official 7-hour chapter (SPPU PDF p. 73) connects test design, defect management, entry/exit criteria, spreadsheet records and risk-based selection.

## Prerequisites, objectives and official checklist

Revise [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-1|error/defect/failure]] and [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-2|STLC and test levels]]. You should be able to derive cases from a new rule, prepare a useful defect report, create a reusable spreadsheet layout, and explain why traceability and repeatability matter.

- [ ] 3.1.1–3.1.3 Defect lifecycle, management, reports and prescribed tracking tools
- [ ] 3.2.1–3.2.4 Scenario, case, suite, script and good-case characteristics
- [ ] 3.3 Entry Criteria for Test Case Design; 3.4 Exit Criteria for Test Case Execution
- [ ] 3.5.1–3.5.3 Excel template, reuse, version control and documentation
- [ ] 3.6.1–3.6.4 Effective cases, risk, repeatability and traceability
- [ ] 3.7.1–3.7.2 Cases for simple programs and loops/control structures

## 3.1 Introduction to Defects

### 3.1.1 Defects, Defect Life Cycle, Defect Report

A **defect** is a flaw in a work product; a **failure** is incorrect observed behavior when a defect is activated. A defect report is a record that helps another person reproduce, investigate and decide on a fix. A typical workflow is **new → triaged → assigned → fixed → retested → closed**. Reopen when the retest fails. “Rejected,” “duplicate” or “deferred” can also be legitimate outcomes, depending on project policy. These are illustrative state names, not universal Bugzilla or Jira states.

A good report contains an ID, short factual title, requirement/test link, build and environment, exact starting state, steps/input, expected versus actual outcome, reproducibility, impact/severity evidence and attachments that do not leak private data. Separate **severity** (harm to the user or system) from **priority** (when the team chooses to address it). A severe rare flaw can be scheduled differently from a minor but highly visible problem; the rationale should be explicit.

> [!example] Illustrative defect report
> **Title:** Mark 101 is accepted by POST /students/42/marks. **Build:** test build 7; PostgreSQL test database. **Precondition:** authorized faculty account, student 42 exists with no mark. **Steps:** send JSON `{"mark":101}`; read the record back. **Expected:** validation error and no stored mark (requirement R-MARK-01). **Actual:** HTTP 201 and stored mark 101. **Impact:** invalid grade may appear in result export. **Evidence:** request/response with tokens removed, test row TC-MARK-04. No real student data is used.

The report describes observation, not an unsupported guess that a particular developer or function caused it.

### 3.1.2 Defect Management Process — stages, advantages, disadvantages

Management starts with capture and triage: check reproducibility, duplicates, impact and ownership. The assignee investigates and records a fix; a tester confirms the original case and related regression cases; then the team closes or reopens it. Reports give visibility and a history of decisions. A drawback is process overhead: duplicate, incomplete or stale tickets can obscure real risk. A tracker cannot replace conversation or a reproducible test. Keep statuses and required fields proportionate to the team.

### 3.1.3 Introduction of Defect Tracking Tool

The PDF lists open-source Bugzilla, MantisBT and Redmine, plus Jira and HP ALM as non-open-source examples. These products differ in workflows, licensing and current versions; do not assume all use identical status names or fields. For Bugzilla, the official guide describes bug fields and permitted transitions; record the build/version and expected/actual behavior before choosing a status. In the paired practical, use the configured Bugzilla installation and its local workflow. A spreadsheet can track simple cases, but a defect tracker helps connect discussion, attachments, owner and resolution history.

## 3.2 Basics of Test Case Design

### 3.2.1 Test case and test scenario

A **scenario** is a broad situation to check, such as “faculty enters marks.” A **test case** specifies a particular setup, input/action and expected result, such as “faculty enters 100 for student 42; API accepts and later reads 100.” One scenario may need several cases for normal, boundary, invalid and authorization behavior.

Start with the test basis: a written requirement, acceptance criterion or domain rule. If “maximum mark” is not specified, ask for it before writing an expected result. The oracle must be independent of the implementation; copying the code's condition into the expected column can reproduce the same bug in the test.

### 3.2.2 Importance of test case design in STLC

Design makes coverage visible and execution repeatable. A requirement-to-case mapping shows whether each rule has at least one check and highlights high-risk gaps. It also makes changes manageable: when a rule changes, find and update the affected cases. A case can be designed before code exists, which exposes ambiguity early.

### 3.2.3 Test case, test suite and test script

A **test case** is one specified check with expected result. A **test suite** groups cases for a purpose, such as “mark-entry regression.” A **test script/procedure** gives ordered execution steps, manually or as executable code. The same case can be implemented by a script or performed manually. Do not equate “suite” with a single case or a script with the expected behavior itself.

### 3.2.4 Characteristics of a good test case

A good case is traceable to a rule/risk, has an unambiguous expected result, can be run from a stated starting state, isolates a meaningful behavior, and records observable evidence. Use stable IDs and concise names. It should be maintainable: avoid hardcoded student IDs that conflict with another run unless the test data setup creates them. One case may check multiple related assertions, but unrelated expectations make failures hard to diagnose.

## 3.3 Entry Criteria for Test Case Design

Entry criteria are conditions required to begin designing reliable cases. For mark entry, the rule must identify allowed types/range, roles and what happens on invalid input; the tester needs access to relevant requirements and a contact who can clarify ambiguity. A runnable build is **not** required to design cases. If the input rule is still unresolved, document an assumption as pending instead of presenting it as an official expected outcome.

## 3.4 Exit Criteria for Test Case Execution

Execution exit criteria decide whether a test effort is sufficiently complete for a particular decision. An example for a class exercise: all planned high-risk cases executed on the named build; no unresolved critical result-integrity defects; failed and blocked cases listed; evidence and summary reviewed. This is an illustrative policy, not SPPU's official assessment rule. “All cases passed” is sometimes an unrealistic criterion if low-priority known defects are accepted, while “we ran enough tests” is too vague to audit. Distinguish **design exit** (cases reviewed and traceable) from **execution exit** (cases run and outcomes recorded).

## 3.5 Designing Test Cases Using Excel

### 3.5.1 Structure of a test case template in Excel

The official practical uses Excel as a structured record. A useful row layout is:

| Case ID | Requirement ID | Scenario | Preconditions/test data | Steps | Expected result | Actual result | Status | Build/environment | Defect ID |
|---|---|---|---|---|---|---|---|---|---|
| TC-MARK-01 | R-MARK-01 | Lower boundary | Faculty; student 42 no mark | Enter 0; save; reload | 0 saved and shown | Blank until run | Not run | Blank until run | — |
| TC-MARK-02 | R-MARK-01 | Below range | Same setup | Enter -1; save; reload | Rejected; no record changed | Blank until run | Not run | Blank until run | — |

The rows are **illustrative plans**, not executed results. Keep expected and actual in separate columns. If a tester fills “Pass” before running the case, the sheet becomes misleading. A spreadsheet is a container; its quality depends on the cases and evidence.

### 3.5.2 Creating reusable templates

Keep field names, status values and ID conventions consistent. Put instructions and allowed statuses in a small legend. Data validation can restrict Status to Not run, Pass, Fail, Blocked and Not applicable; it cannot prove the selected status is true. A reusable template should include a place for environment/build and the requirement link so the same case can be rerun after a fix. Avoid a separate sheet per tiny case when a filterable table is enough.

### 3.5.3 Version control and documentation standards

Name the file and sheet clearly, for example `MarkPortal-TestCases-v1.xlsx`. Store it in the repository or approved document system with a revision note and review owner; avoid competing “final-final” copies. Protect real credentials and personal data. For a spreadsheet stored in Git, binary diffs are weak; a parallel CSV export or review notes may help, but follow the course's Excel requirement for submissions. Record when the rule or case changed and why.

## 3.6 Features of Effective Testing Methods

### 3.6.1 Characteristics of good test cases

The characteristics from 3.2.4 become a review checklist: clear objective, independent oracle, repeatable setup, observable expected result, traceable requirement and sensible maintenance cost. A case saying “check marks work” fails this review because no input or expected behavior is stated.

### 3.6.2 Risk-based testing approach

Time is limited, so choose deeper testing where a defect is more likely or more harmful. For the portal, unauthorized result access and wrong grade calculations have high impact; a minor icon spacing issue has lower impact. Estimate likelihood and impact separately, with evidence where available. An illustrative scoring grid might use 1–3 for each and multiply; scores guide discussion rather than provide objective probabilities. High-risk areas get more boundary, negative, integration and regression cases. Do not label a question “high probability in the university exam” based on this product-risk method.

### 3.6.3 Importance of repeatability and traceability

**Repeatability** means another person can reproduce the check with stated data and environment. **Traceability** connects requirement → condition → case → result → defect. Example: R-MARK-01 → “reject above 100” → TC-MARK-04 → failed on build 7 → BUG-12 → passed on build 8. This chain makes gaps and change impact visible; it does not by itself prove the test was correct. Keep the actual evidence with the run, not only a status cell.

### 3.6.4 Advantages of structured test case design

Structure prevents omitted setup or oracle, supports peer review, enables consistent execution and makes a report understandable. The cost is maintenance when requirements change. Remove redundant cases or update stale expected results deliberately, rather than accumulating rows that no longer describe the product.

## 3.7 Designing and documenting test cases for programs

### 3.7.1 Simple programs

Consider a pure function `classify(mark)` with the approved rule: integer 0–100; return “pass” for 40–100, “fail” for 0–39; reject other inputs. Derive equivalence classes and boundaries before running anything:

| Case | Input | Expected | Reason |
|---|---:|---|---|
| TC-S1 | 20 | fail | Representative valid lower class |
| TC-S2 | 40 | pass | First passing boundary |
| TC-S3 | 39 | fail | Just below threshold |
| TC-S4 | 100 | pass | Maximum valid value |
| TC-S5 | 101 | error | Above allowed range |
| TC-S6 | -1 | error | Below allowed range |
| TC-S7 | `"40"` | error | Wrong type if the contract forbids coercion |

Do not assert `"40"` is invalid unless the contract says no conversion. A UI may legitimately parse text before calling the function; test its contract separately. The cases above are planned, not executed.

### 3.7.2 Programs using loops and control structures

Suppose `average(marks)` accepts 1–100 integer marks and returns their arithmetic mean; empty input raises an error. The loop's key states are zero iterations (empty error), one iteration ([50] → 50), several ([20, 40, 60] → 40) and maximum length (100 items). For branch coverage, add an invalid item if the function rejects it. For a boundary off-by-one bug, compare a list of 100 with 101 items. State rounding policy if average can be fractional: [1, 2] → 1.5 unless a different rule is approved. A test of [50] alone would miss both the empty-list defect and a wrong divisor in the multi-item case.

## Solved review, independent practice and quick revision

**Review problem:** A row says “Enter mark 101; expected error; actual Pass.” Identify two problems. First, “actual Pass” is a status, not the observed response or stored result. Second, the requirement ID/build are missing, so the oracle and run cannot be audited. A better row records actual HTTP/UI output and database state, then derives Pass/Fail by comparison with the expected result.

**Practice:** (1) Draft a reproducible report for a duplicate roll number. (2) Write cases for a 1–20 character student name, stating whether spaces count and whether blank is allowed. (3) Design loop cases for a function that finds the maximum of a nonempty list. (4) Draw a requirement-to-defect chain for an authorization failure. (5) Explain why a case can be “Blocked” without being a product failure.

A scenario is broad; a case is specific; a suite groups cases; a script executes steps. Expected and actual results must remain separate. A defect lifecycle is a team workflow, not a universal fixed list of states. Entry/exit criteria need a specific activity and decision. Risk guides effort; traceability and repeatability make evidence usable.

- [ ] I can turn an ambiguous requirement into questions before assigning expected results.
- [ ] I can produce a test row and defect report another student could reproduce.
- [ ] I can design cases for a loop's zero, one, several and boundary iterations.

## References and navigation

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF p. 73.
- [ISTQB CTFL syllabus v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf), traceability, risk and defect-report sections.
- [Bugzilla guide: understanding a bug](https://bugzilla.readthedocs.io/en/latest/using/understanding.html) and [editing/lifecycle](https://bugzilla.readthedocs.io/en/latest/using/editing.html). Local installation fields may vary.

[[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-2|Previous chapter]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Overview|Overview]]
