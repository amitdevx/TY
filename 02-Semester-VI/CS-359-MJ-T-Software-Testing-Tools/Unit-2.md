---
title: "Software Testing Life Cycle & Types of Software Testing"
subject: "Software Testing Tools"
subject_code: "CS-359-MJ-T"
semester: VI
unit: 2
hours: 7
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, software-testing, elective]
---

# Chapter 2 — Software Testing Life Cycle & Types of Software Testing

## Chapter overview and motivation

Suppose a mark-calculation function passes its own unit tests, yet the web page sends a string and the database stores the wrong result. One successful level of testing cannot stand in for another. This chapter teaches how to choose a test **level** (where in the system), a **technique** (how cases are derived), an **objective** (what quality is checked), and an **execution method** (manual or automated). These axes overlap; treating them as one mutually exclusive list leads to weak plans.

This is the official 7-hour Chapter 2 of elective CS-359-MJ-T (SPPU PDF pp. 72–73). The PDF nests both unit testing and performance viewpoints under several headings. Those are preserved below, with the overlap explained rather than silently “corrected.”

## Prerequisites, objectives and official checklist

Revise [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-1|testing vocabulary]], functions/branches/loops, and the difference between a requirement and a test oracle. By the end, identify STLC artifacts, set up a controlled environment, design path/condition/loop cases, compare test levels and tool choices, and explain why manual/automated and white/black box are separate axes.

- [ ] 2.1 Software Testing Life Cycle (STLC)
- [ ] 2.2 Software Testing Environment
- [ ] 2.3.1 Manual Testing; 2.3.1.1 white box: path, condition, loop, unit, memory, performance
- [ ] 2.3.1.2 black box: functional unit/integration/system/acceptance; non-functional load/volume/usability
- [ ] 2.3.1.3 Grey Box Testing; 2.3.2 Automated Testing
- [ ] 2.4 Introduction to tools for manual and automated testing

## 2.1 Software Testing Life Cycle (STLC)

STLC is a set of connected activities that turns a risk or requirement into test evidence. A common sequence is requirement analysis → planning → test design/implementation → environment preparation → execution → defect reporting and retesting → completion report. In iterative development these activities overlap and repeat. A new story can be analyzed while the previous story is being executed.

Take requirement R1: “An entered mark must be an integer from 0 through 100.” During **analysis**, clarify whether blank means “absent,” whether whitespace is accepted, and what response the API should return. During **planning**, decide who tests the API and UI, on which build and database, and the exit criterion. During **design**, write cases for 0, 100, -1, 101, 50, decimal and missing values with expected results. During **environment setup**, create a disposable test database and a known account. During **execution**, save actual responses and database state. A mismatch becomes a defect report; after a fix, rerun the case and nearby boundaries. At **completion**, report what passed, what failed, what was not run and remaining risk.

| Activity | Useful output | Why it matters |
|---|---|---|
| Requirement analysis | Clarified rule and traceable test conditions | Without an oracle, a “pass” is unsupported |
| Planning | Scope, resources, schedule, risks, entry/exit criteria | Prevents an unbounded or unrepeatable effort |
| Design/implementation | Cases, data, expected results, scripts | Separates expected from observed behavior |
| Environment | Build/version, accounts, database snapshot, tool versions | Makes results reproducible |
| Execution/reporting | Actual results, evidence, defect links | Supports diagnosis and decisions |
| Completion | Coverage and residual-risk summary | Makes limitations visible |

**Entry criteria** say when an activity can start, such as a testable requirement and accessible build. **Exit criteria** say when an activity is considered sufficiently complete, such as all high-risk planned cases executed and critical defects resolved or explicitly accepted. An exit criterion is a decision rule, not proof of defect absence. Chapters 3–4 develop these artifacts further.

## 2.2 Software Testing Environment

An environment is the software, data, services, devices, network and configuration in which a test runs. A result depends on its environment. A test that passes with SQLite locally may fail with PostgreSQL because of SQL types or transaction behavior; a browser workflow may fail only on a narrow screen or a different locale.

For the mark portal, record application commit/build, Node version, database version and schema, test account role, browser/device, seed data and relevant feature flags. Use disposable or authorized test data; do not place real student data in screenshots or public bug reports. Keep a known starting state, for example a seeded student with no marks, so reruns do not accidentally pass because an earlier run changed the database. A test should clean up or use isolated records.

**Worked diagnosis:** A duplicate-roll-number test passes in a fresh database but fails on a reused database. Before changing application code, inspect the starting data. If the “new” roll number already exists, the test setup is wrong. If the app accepted two identical values under concurrent requests, the application or database constraint may be wrong. Separate environment failure from product failure using evidence.

## 2.3 Types of Software Testing

The PDF groups many terms under “types.” Use four questions to classify a check:

1. **Level:** unit/component, integration, system or acceptance?
2. **Knowledge/technique:** derive cases from code structure (white box), external behavior (black box), or partial internal knowledge (grey box)?
3. **Objective:** functional correctness, performance, usability, resource use, security, etc.?
4. **Execution:** performed by a human or by a repeatable script/tool?

A unit test can be black box or white box. A load test is non-functional and usually automated, but performance can also be examined in code review or a small manual measurement. These axes explain the PDF's overlapping placement without changing its syllabus.

### 2.3.1 Manual Testing

A person executes the steps, observes behavior and records evidence. Manual exploration is useful when the expected behavior requires human judgment (such as clarity of an error message), when a feature is changing rapidly, or when an unusual scenario has not yet been scripted. “Manual” does not mean informal: a manual case should still identify setup, input, expected and actual result.

#### 2.3.1.1 White Box Testing

White-box tests use knowledge of internal control flow or data flow. Consider this complete Python 3 function:

```python
def fee_band(mark: int, scholarship: bool) -> str:
    if not isinstance(mark, int) or isinstance(mark, bool):
        raise ValueError("mark must be an integer")
    if mark < 0 or mark > 100:
        raise ValueError("mark outside 0..100")
    if mark >= 80 and scholarship:
        return "waived"
    if mark >= 80:
        return "reduced"
    return "standard"
```

**Path testing:** Draw the decisions in execution order: type valid? range valid? `mark >= 80 and scholarship`? `mark >= 80`? Choose cases for distinct meaningful paths: text → type exception; -1 → range exception; (90, True) → waived; (90, False) → reduced; (70, True) → standard. (70, False) reaches the same final return but exercises a different condition value. Full path coverage may be impossible with loops or many branches, so state which paths you selected and why.

**Conditional testing:** A compound condition has parts A = `mark >= 80` and B = `scholarship`. To show each influences the outcome, compare (90, True) with (90, False), then (79, True) with (80, True). B is evaluated only when A is true because Python short-circuits `and`; do not claim the two parts were both evaluated in every test. This small example also shows why a single “happy path” is weak.

**Loop testing:** The function has no loop, so inventing loop cases for it would be meaningless. Instead, consider `sum(marks)` implemented by a `for` loop. Test zero iterations (`[]`), one (`[5]`), several (`[5, 7, 8]`), and a large allowed length. If the specification limits count to 100, test 100 and 101. Track initialization, repeated update and termination; an off-by-one error often appears at a boundary.

**Unit testing:** Test one small unit, such as `fee_band`, in isolation from a database/UI. White-box knowledge can guide branch coverage, but a unit test may also be designed entirely from the function contract. Unit testing is a *level*, not inherently a white-box technique.

**Memory viewpoint:** For code that stores all uploaded marks in a list, inspect whether memory grows with input size and whether resources are released after use. Measure under controlled input sizes instead of asserting “no memory leak” after a single short run. In Python, allocation behavior and garbage collection complicate interpreting one sample.

**Performance viewpoint:** Time the operation over representative input sizes and report distribution, environment and measurement method. A faster result in one local run does not prove performance under concurrent users. Later load/volume tests address larger system behavior. These two viewpoints appear under white-box manual testing in the PDF but commonly require measurement tools to be trustworthy.

> [!warning] Coverage misconception
> 100% statement or branch coverage does not prove the correct requirement was implemented. The function above could have excellent branch coverage while using the wrong threshold if the test oracle repeats the code's mistaken threshold.

#### 2.3.1.2 Black Box Testing

Black-box cases use an external specification or expected user behavior, without needing the implementation's branches. For “mark 0–100 inclusive,” use valid and invalid partitions: valid integers 0–100, below range, above range, non-integer and missing input. Boundaries -1, 0, 100 and 101 are particularly revealing. A black-box tester can find a missed server validation even without reading the handler.

**Functional testing** checks what the system does:

| Level in the PDF | Test object | Mark-portal example |
|---|---|---|
| Unit | One function/component | A mark validator accepts 0 and rejects 101 |
| Integration | Connected parts | API handler writes a valid mark through PostgreSQL and returns it |
| System | Whole application | Faculty enters, saves and later views a mark in the browser |
| Acceptance | User/business need | Faculty confirms the grade workflow meets the approved policy |

**Incremental integration** combines parts gradually, testing each new interface; top-down may use stubs for lower components, bottom-up may use drivers for upper callers. **Non-incremental integration** combines many parts at once (“big bang”), making a failure harder to localize. Neither approach changes the requirement oracle. The PDF places “unit” inside functional black-box testing as well as white-box testing; both are possible because level and technique differ.

**Non-functional testing** checks how the system behaves:

- **Load testing:** observe response and error behavior under an expected user workload, such as 200 simultaneous mark lookups. Define acceptable limits before running.
- **Volume testing:** exercise a large amount of data, such as one million stored results, to expose query, storage or pagination problems. Volume and concurrent load are related but different variables.
- **Usability testing:** observe whether representative faculty can complete a task and understand errors without unintended help. One tester's personal preference is weaker evidence than observing target users against a task.

Do not call a system “fast” without a measured requirement, workload and environment. A test of 200 concurrent users on a laptop does not predict the university production system automatically.

#### 2.3.1.3 Grey Box Testing

Grey-box design uses partial internal knowledge while still testing an external behavior. A tester may know that results are cached for five minutes, without seeing the exact code, and design a sequence that updates a mark and checks whether the displayed value goes stale. The expected result comes from the requirement; internal knowledge guides where a failure might hide. “Grey box” is a description of knowledge available, not a separate test level.

### 2.3.2 Automated Testing

An automated check runs scripted inputs and assertions repeatedly. It is valuable for stable, deterministic rules, regression and many combinations, but it requires setup and maintenance. A poor script can produce false confidence if it asserts only that an HTTP request returned 200 while the database saved the wrong mark.

Here is a complete executable Python 3 `unittest` example for the `fee_band` function above. Save both blocks in `test_fee_band.py` and run `python3 -m unittest -v test_fee_band.py`. No third-party dependency is required.

```python
import unittest

def fee_band(mark: int, scholarship: bool) -> str:
    if not isinstance(mark, int) or isinstance(mark, bool):
        raise ValueError("mark must be an integer")
    if mark < 0 or mark > 100:
        raise ValueError("mark outside 0..100")
    if mark >= 80 and scholarship:
        return "waived"
    if mark >= 80:
        return "reduced"
    return "standard"

class FeeBandTests(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(fee_band(79, True), "standard")

    def test_reduced(self):
        self.assertEqual(fee_band(80, False), "reduced")

    def test_waived(self):
        self.assertEqual(fee_band(80, True), "waived")

    def test_invalid_boundary(self):
        with self.assertRaises(ValueError):
            fee_band(101, False)

    def test_bool_is_not_a_mark(self):
        with self.assertRaises(ValueError):
            fee_band(True, False)

if __name__ == "__main__":
    unittest.main()
```

The script compares actual returns and exceptions with explicit expectations. An error causes the test runner to report a failure/error and a nonzero exit status. These cases cover important decisions but do not prove all inputs or the UI/database integration. Add 0, -1 and 100 when checking the full boundary contract.

## 2.4 Introduction to tools (manual and automated testing)

A spreadsheet can organize manual cases and outcomes; an issue tracker records defects. Acceptance tools such as Cucumber or FitNesse express examples that stakeholders can read. Selenium drives browser interactions; Apache JMeter generates and measures request workload. Tools make execution and reporting repeatable but do not decide the correct expected result for you. Chapter 5 compares the prescribed named tools in detail; the paired lab will later use Bugzilla, an acceptance tool, Selenium and JMeter.

Choose based on the test target and cost. Use `unittest` for a pure Python rule, an API test for server behavior, Selenium for a browser workflow, and JMeter for a defined load scenario. Do not use a slow browser test to replace every fast unit test or a JMeter response-time chart to claim logical correctness.

## Solved selection problem

A faculty user reports that a valid mark appears saved but disappears after refresh. First define the expected persistence rule. A unit test of the validator checks input acceptance but cannot establish persistence. An integration test posts the mark through the API and reads it back from a test database. A system test saves through the browser and refreshes. If the bug appears only after several app instances are running, record deployment topology and look for cache or session differences. Use black-box observations first, then code or log knowledge to narrow the cause. Retest after the fix and check an adjacent case, such as updating an existing mark.

For an exam answer, identify each axis (level, technique, objective, execution), define it, then classify a concrete case. Avoid saying “manual testing is black box” or “unit testing is always white box.”

## Independent practice, mistakes and quick revision

1. Design 0-, 1-, 2- and many-iteration cases for a function that totals a list of positive marks. Include an invalid item and expected behavior.
2. For a login feature, name one unit, integration, system and acceptance check with a test oracle.
3. A JMeter run of 500 users reports 0 errors but one request takes 12 seconds. What requirement and metric are needed before calling this pass/fail?
4. A test script checks only `response.status == 200` after mark submission. Explain the missing assertion and how to fix it.
5. Classify a test that uses knowledge of a cache but observes an API response only.

> [!question]- Check practice 5
> It is grey-box by knowledge, likely integration or system level depending on what is included, and may be manual or automated. These labels answer different questions.

STLC connects a requirement to repeatable evidence. An environment is part of that evidence. White-box design follows structure; black-box design follows external rules; grey-box design uses partial internal knowledge. Unit/integration/system/acceptance describe levels. Functional and non-functional describe objectives. Manual and automated describe execution.

- [ ] I can derive condition and boundary cases without confusing them.
- [ ] I can explain incremental versus non-incremental integration.
- [ ] I can choose a tool because of a test objective, not its popularity.

## References and navigation

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF pp. 72–73.
- [ISTQB CTFL syllabus v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf), especially test process, levels, types and techniques.
- [Python `unittest` documentation](https://docs.python.org/3/library/unittest.html).

[[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-1|Previous chapter]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Overview|Overview]]
