---
title: "Introduction to Software Testing"
subject: "Software Testing Tools"
subject_code: "CS-359-MJ-T"
semester: VI
unit: 1
hours: 4
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, software-testing, elective]
---

# Chapter 1 — Introduction to Software Testing

## Chapter overview and motivation

Imagine a student marks portal that correctly saves marks for most students but accepts 112 as a mark out of 100. Its interface may look polished and its code may compile, yet its result violates the rule the university needs. Testing asks what the system **should** do, supplies controlled inputs, observes what it **does** do, and compares the two. This chapter establishes the vocabulary and reasoning needed before designing formal cases in Chapter 3.

This is the official 4-hour Chapter 1 of elective CS-359-MJ-T (SPPU PDF p. 72). The paired lab will later turn these ideas into written and automated evidence. The examples below are illustrative; no test execution is claimed.

## Prerequisite revision and learning objectives

You should know what a program input, branch, exception and requirement are. If you have written code, distinguish your *intended* behavior from its *observed* behavior. After this chapter, you should be able to explain a test oracle, a tester's role, verification versus validation, an error-to-failure chain, and three ways to find a defect before release.

## Official syllabus checklist

- [ ] 1.1 Introduction to Software Testing
- [ ] 1.2 Applications of Software Testing
- [ ] 1.3 Tester and Role of tester
- [ ] 1.4 Testing lifecycle
- [ ] 1.5 Verification and Validation
- [ ] 1.6 Software Testing – Myths
- [ ] 1.7.1–1.7.4 Errors, bugs, defects, failures, error types, examples and impact
- [ ] 1.8.1–1.8.4 Requirements, reviews, static/dynamic detection and common bug types

These boxes track your study, not editorial completion.

## 1.1 Introduction to Software Testing

A **test** is a planned check of a software work product against an expectation. The work product may be a requirement, design, code module or running application. A running test needs a **test oracle**: a source of the expected result. For the marks portal, “marks must be an integer from 0 through 100” is an oracle for validation cases. Without an expected rule, seeing “saved successfully” tells us little.

Testing can reveal defects and provide evidence about quality, but a passing finite set of tests does not prove that every possible input is correct. To test efficiently, choose cases that expose different behavior: a normal value (74), lower boundary (0), upper boundary (100), just outside (101), missing value, non-number and a value with extra whitespace. Later chapters formalize test design and reporting.

Testing differs from **debugging**. Testing observes a mismatch; debugging locates and fixes its cause. After fixing, rerun the failing case as confirmation and related cases as regression checks. The person who detects a failure and the person who corrects it may be the same developer, but the activities are distinct.

> [!example] Small test oracle
> Requirement: “Only marks 0–100 are accepted.” Input 101 should be rejected without changing stored marks. If the UI shows an error but the database still saves 101, the visible message alone is not a passing test.

## 1.2 Applications of Software Testing

Testing is used throughout software work, not only before final release. A developer can test a single function; a team can test integration between the React client and Express API; a tester can exercise the complete student workflow; users can judge whether the workflow meets their needs. Non-functional checks investigate properties such as response time, accessibility, reliability and security. Which check matters depends on the risk: an incorrect fee calculation deserves more scrutiny than a minor spacing issue.

For a student management system, useful targets include mark validation, duplicate roll numbers, unauthorized result access, database failure handling and screen-reader labels. Different targets require different oracles and environments. A passing unit test of a validator does not establish that the API calls it or that a browser shows its message.

## 1.3 Tester and Role of tester

A tester studies requirements, identifies risks, designs cases, prepares data and environment, runs checks, records evidence, reports defects clearly, verifies fixes and communicates remaining risk. Independence can help expose assumptions a developer overlooks, but developers, testers and domain experts all contribute to quality. A tester should ask “What happens at the boundary?” and “What if this dependency is unavailable?” rather than merely clicking through the happy path.

A useful defect report says what was expected, what actually happened, the exact steps and data, environment/build, severity evidence and any screenshot or log that helps reproduce it. “App broken” is not enough for a developer to diagnose the cause.

## 1.4 Testing lifecycle

The **Software Testing Life Cycle (STLC)** describes connected testing activities, not a rigid rule that testing starts only after coding. A practical flow is:

1. **Analyze requirements:** identify testable behavior, ambiguity and risks.
2. **Plan:** define scope, responsibilities, resources, environment, schedule and completion criteria.
3. **Design and implement tests:** derive conditions, cases, data and expected results; prepare scripts if automation is appropriate.
4. **Set up environment:** install the intended build, data, accounts and tools.
5. **Execute and compare:** record actual results and evidence, not merely a pass/fail assertion.
6. **Report and retest:** log defects, confirm fixes and run relevant regression cases.
7. **Close and summarize:** report coverage, unresolved defects and residual risks.

Activities may overlap and repeat. If a requirement changes midway, revise the cases and their expected results. Chapter 2 expands STLC; Chapters 3–4 show the resulting artifacts.

## 1.5 Verification and Validation

**Verification** checks whether a work product conforms to specified requirements or design. **Validation** checks whether the resulting system satisfies the users' real needs in its intended context. A review of “marks field must accept 0–100” against the specification is verification. Running the portal with faculty to see whether they can enter absent students and correct a mistaken entry is validation. A system can implement a flawed specification perfectly and still fail validation.

This distinction is about the question being asked, not a strict separation of people or tools. Static reviews often support verification; executing software can support both verification and validation. Avoid the oversimplification that “verification is always static, validation is always dynamic.”

## 1.6 Software Testing – Myths

- **“All tests passed, so there are no defects.”** Tests cover selected conditions; untested conditions and environment differences remain.
- **“Only testers own quality.”** Analysts, developers, operations staff and users affect requirements, implementation and deployment.
- **“Automation removes the need to think.”** A script can repeatedly assert the wrong expected result; people must design the oracle.
- **“More cases always mean better testing.”** Duplicate low-value cases can cost time without covering a new risk.
- **“A defect is always a coding typo.”** A misunderstood or ambiguous requirement can cause the wrong behavior even when code executes exactly as written.

These are practical cautions, not a claim that testing is futile. Testing reduces uncertainty when cases are well chosen and evidence is interpreted honestly.

## 1.7 Understanding Errors, Bugs and Defects

### 1.7.1 Error, bug, defect and failure

A human **error** (mistake) can introduce a **defect** into a requirement, design or code. “Bug” is a common informal name for a defect. A **failure** is an observed incorrect behavior when a defect is activated in execution. One defect can cause several failures; a defect may remain dormant until a particular input or environment occurs.

Trace an example: a developer assumes the maximum mark is 100 but writes `mark <= 1000` (error → code defect). An input of 112 is then accepted (failure). If no user enters above 100, the defect still exists even though no failure has yet been observed. The root cause may also be ambiguous requirement wording; do not assume the developer alone is at fault.

### 1.7.2 Syntax, logical and runtime errors

A **syntax error** breaks language grammar and is often caught by a compiler or parser before normal execution, such as a missing closing bracket. A **logical error** compiles but implements the wrong rule, such as `mark < 100` when 100 is allowed. A **runtime error** occurs during execution, such as a database connection exception. The categories describe symptoms or causes at different levels; a logic defect can also trigger a runtime exception for certain data. Tests should include expected error handling, not merely avoid exceptions.

### 1.7.3 Common application bugs

In a web form, a field may be validated only in JavaScript, while a direct API request bypasses the rule. In a desktop application, saving a file may appear successful while a full disk prevents persistence. A concurrent booking system may let two users reserve the final seat. For each example, state the input and observed failure before guessing the cause. An unauthorized result view is a serious defect even if it never crashes the program.

### 1.7.4 Impact on software quality

A defect can affect correctness, availability, security, usability, performance or trust. Severity depends on actual impact and context, not just how easy the defect is to reproduce. A typo in a rarely used label and an incorrect grade calculation should not receive equal attention. Prioritize by likely harm, exposure and business/academic importance; document uncertainty if the impact is not yet known.

## 1.8 Techniques for Identification of Errors & Bugs

### 1.8.1 Requirement analysis and ambiguity detection

Before writing cases, ask whether the rule can yield one expected result. “Students may edit marks shortly after entry” is ambiguous: who may edit, for how long, and is there an audit trail? Rewrite as a testable question, then get the responsible stakeholder's answer. Do not invent a deadline in a test case and call it official. A requirement-to-test link makes later change review possible.

### 1.8.2 Code walkthrough and reviews

In a **walkthrough**, an author explains code or design step by step while peers question assumptions and paths. A review can catch missing server validation or a wrong boundary before any program runs. For `if (mark > 100) reject`, ask about negative values, decimals, null and text. Record findings, decide who will fix them, and recheck the revision. A review is evidence of inspection, not proof of runtime behavior.

### 1.8.3 Static versus dynamic testing

**Static testing** examines a work product without executing the code under test: requirement review, code review or static analysis. **Dynamic testing** runs software with inputs and observes outputs or effects. Static review can see that an error branch is absent; dynamic testing can show that an actual request incorrectly saves data. Both are useful and complementary. A compiler syntax check is static analysis; a browser submission is dynamic.

| Situation | Useful first check | Why |
|---|---|---|
| “Maximum mark” not defined | Requirement review | There is no reliable oracle yet |
| Handler lacks authorization call | Code walkthrough | Detect a structural omission early |
| API may save invalid input | Dynamic request plus database check | Confirm externally visible behavior and persistence |

### 1.8.4 Web and desktop bug types

Web risks include broken links, browser-specific rendering, stale client state, missing server-side validation, authorization gaps and network failure handling. Desktop risks include installation problems, file permission errors, platform differences, file corruption and resource exhaustion. These are examples for choosing tests, not a guarantee that all apps share every risk.

## Solved reasoning and examination preparation

**Problem:** The rule says “marks from 0 to 100 inclusive.” A validator uses `mark > 0 && mark < 100`. Identify the defect and design a minimal revealing set.

**Reasoning:** The strict comparisons reject both valid boundaries. Test 0 and 100 to expose the two failures; test 50 to show a normal allowed value still works; test -1 and 101 to confirm outside rejection. If marks must be integers, add 0.5 and text input, because the comparison alone may accept them after coercion. The final expected result depends on whether the system converts types before validation. A good answer states the requirement, cases, expected outcomes and observed evidence separately.

For a long answer, define testing and oracle, distinguish error/defect/failure with a causal example, explain static and dynamic detection, then show why passing tests reduce risk without proving defect absence.

## Independent practice and active recall

1. Define a test oracle for a roll number that must be unique, and state how to observe the database effect.
2. A login form shows “invalid password” for a nonexistent account. Is this a failure? What requirement or risk must be clarified?
3. Classify a missing bracket, an off-by-one boundary and an unhandled database exception. Explain why classifications can overlap.
4. Draft three questions to remove ambiguity from “recently edited marks can be corrected.”
5. A test report says “passed” but omits build version and input data. Explain why another tester cannot reliably reproduce it.

> [!question]- Check practice 1
> Query or otherwise inspect existing roll numbers first, submit a duplicate, expect rejection, then verify that no second record was committed. The uniqueness rule is the oracle; the persisted data is part of the observation.

## Quick revision, mastery and references

Testing compares observed behavior with an explicit expectation. An error can create a defect; an executed defect can cause a failure. Verification checks conformance to specified work products; validation checks user needs. Static checks inspect, dynamic checks execute. Analyze requirements before building cases; preserve evidence and traceability.

- [ ] I can explain the error → defect → failure chain with a new example.
- [ ] I can design boundary cases from a written rule and identify a missing oracle.
- [ ] I can distinguish review, execution, verification and validation without absolute claims.

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF p. 72.
- [ISTQB Certified Tester Foundation Level syllabus v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf), especially fundamentals, test process and static testing. This is a technical reference, not a replacement for the SPPU scope.

[[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Overview|Overview]]
