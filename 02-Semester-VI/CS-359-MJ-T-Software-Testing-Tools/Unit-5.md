---
title: "Software Testing Tools"
subject: "Software Testing Tools"
subject_code: "CS-359-MJ-T"
semester: VI
unit: 5
hours: 6
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, software-testing, elective]
---

# Chapter 5 — Software Testing Tools

## Chapter overview and motivation

A tool can repeat a check or produce a report, but it cannot decide whether a requirement is correct. This chapter matches the official 6-hour tool list (SPPU PDF p. 74) to three different problems: acceptance behavior, browser functionality and workload performance. The paired practical later requires Cucumber/FitNesse, Selenium and JMeter. Examples here are teaching designs; the named tools have **not** been executed in this repository.

## Prerequisites, objectives and official checklist

Revise [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-2|test levels and types]], [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-3|test cases]] and [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-4|plans and reports]]. You should be able to choose a tool for an explicit test objective, explain its inputs/outputs and limits, design a Gherkin scenario, outline a Selenium browser check and interpret a JMeter workload without claiming more than it measures.

- [ ] 5.1 Definition, need, advantages and limitations of tools
- [ ] 5.2.1 FitNesse; 5.2.2 Cucumber
- [ ] 5.3.1 TestComplete; 5.3.2 Selenium
- [ ] 5.4.1 Apache JMeter; 5.4.2 LoadRunner

## 5.1 Software Testing Tools — definition, need, advantages and limitations

A testing tool supports an activity such as recording cases, executing actions, comparing results, tracking defects or measuring performance. It takes a test design, system under test and configuration as inputs; it produces observations or reports. The expected result still comes from a requirement or approved rule.

Automation helps when the same stable check must run after every change. It can reduce repetitive manual effort, enforce consistent steps and expose regressions quickly. Costs include setup, maintenance, environment failures and false confidence from weak assertions. A browser script that clicks “Save” and sees a green message may miss a failed database write. A load generator can produce many requests but may test the wrong workflow or overwhelm its own machine first.

**Selection question:** Do you need a stakeholder-readable acceptance rule, a browser interaction check, or a measured workload? Choose the tool after naming the objective and oracle. Comparing tool brand names without a test objective is not a test strategy.

## 5.2 Acceptance Testing Tools

Acceptance testing asks whether behavior satisfies a business or user rule. A good acceptance example is concrete enough for a domain expert to judge. The example rule used below is illustrative: an authorized faculty user can save a mark in the inclusive range 0–100, while 101 is rejected and does not replace a prior value. Confirm actual rules before applying this to a real system.

### 5.2.1 FitNesse

FitNesse is an acceptance-test wiki. A team writes tables on wiki pages; a test system and fixture code connect those tables to the application. A page can be run and show comparison results. The key relationship is **readable example table → fixture/adapter → system under test → actual result compared with expected cell**. The table alone is not executable until the matching fixture is configured.

A conceptual table for a pure mark rule might contain `mark` and expected `valid?` columns with rows 0/true, 100/true, 101/false. The fixture supplies a `valid?` function and types; without it, the table is merely a specification. Start small with the pure rule before connecting a database or browser. FitNesse is useful for tabular examples and collaboration, but fixture maintenance and wiki organization cost effort. Do not confuse a FitNesse wiki table with an Excel case sheet; the former can drive a fixture, while the latter is usually a record until an execution mechanism is added.

### 5.2.2 Cucumber

Cucumber executes **Gherkin** scenarios by matching their steps to implementation code called step definitions. `Given` establishes context, `When` describes an action, and `Then` states an observable outcome. A readable feature file is only the specification half; it will be undefined/pending until step definitions and a configured runner exist.

```gherkin
Feature: Mark entry
  Rule: Only marks from 0 through 100 are accepted

  Scenario: Reject a mark above the upper boundary
    Given faculty is authorized and student 42 has mark 50
    When faculty submits mark 101 for student 42
    Then the mark entry is rejected
    And student 42 still has mark 50
```

The example separates context, action and externally observable result. A step implementation would set up a disposable test account/student, invoke the UI or API, then assert the response and readback. Do not hardcode production credentials or depend on real student 42. If the “Then” step merely prints a message without an assertion, Cucumber may run but the test does not check the rule. Avoid writing steps that expose irrelevant UI details when the rule is about business behavior. For a reusable scenario outline, vary 0, 100 and 101 with explicit expected outcomes, but keep invalid and valid behavior understandable.

**Comparison:** FitNesse emphasizes tables/wiki fixtures; Cucumber emphasizes executable natural-language scenarios/step definitions. Both can serve acceptance conversations. Neither automatically creates correct expectations or eliminates the need to maintain adapters.

## 5.3 Functional Testing Tools

Functional testing checks what the application does in response to an input/action. For a mark portal, a browser test might navigate to a student, enter 100, save, reload and verify 100 persists. A pure unit test is faster for the range rule; a browser test is useful for wiring and user-visible behavior.

### 5.3.1 TestComplete

TestComplete is a commercial functional GUI test tool in the official list. Its vendor documentation covers web and desktop testing, recorded actions, object recognition and scripted checks. A sensible workflow is to identify a stable target element, perform actions, assert the visible result and inspect the test log. Recording clicks is a starting point; a recorded script may be brittle if it relies on screen coordinates or transient layout. Convert important expectations into explicit checks, use stable test data and report build/browser details.

For the mark portal, the test would locate the mark input by a stable identifier, enter 100, save, reload and verify the displayed value. A red/green log without the expected rule and data setup is weak evidence. We have not installed or run TestComplete, so this note does not claim a tested vendor-specific script. Licensing and platform support must be verified for the particular installation before a lab exercise.

### 5.3.2 Selenium

Selenium WebDriver controls a real browser through its browser driver. It is useful when you need a user-facing functional workflow across supported browsers. It does **not** provide the requirement oracle by itself: your test code must assert text, state or another observable outcome.

For a local test page with a mark form, a complete Selenium test would: install a compatible Selenium binding and browser, start the driver, navigate to the isolated app URL, wait for the input to be interactable, enter a mark, submit, wait for the result and assert the expected value, then close the driver in a `finally` block. Prefer stable IDs or semantic locators, explicit waits for asynchronous UI updates and fresh data per run. A fixed `sleep(5)` can be both slow and flaky.

**Worked reasoning:** If clicking Save shows “Success” but reloading shows 50 instead of newly entered 100, a test that asserts only the success message passes incorrectly. Add readback after reload. If the frontend runs in a different browser environment from the lab machine, record browser/version and driver setup; do not generalize one run to all browsers.

Selenium Manager in current Selenium can manage browser drivers for supported setups, but the actual browser and environment still need to be available. The paired practical will require a runnable script and test evidence; this theory note intentionally explains the architecture first.

## 5.4 Performance Testing Tools

Performance tests require a workload model and measurable limits. Define the request mix, concurrent/arrival behavior, dataset size, duration and acceptable latency/error rate before running. Report percentiles (for example p95), throughput and error counts together. An average alone can hide slow users. A load generator may itself become the bottleneck; monitor both generator and system.

### 5.4.1 Apache JMeter

JMeter's test plan contains a **Thread Group** (virtual threads and ramp-up), **samplers** (such as HTTP requests), optional controllers/timers/configuration, **assertions** and **listeners/reporting**. A thread is a simulated execution flow, not necessarily one unique real person or one request. If 20 threads ramp up over 40 seconds, JMeter starts roughly one thread every 2 seconds under a simple schedule; each can send several requests depending on loop count and timers. Thus “20 users” does not imply “20 requests.”

For a read-only results endpoint, define a test-only URL, 20 threads, 40-second ramp-up, 5-minute duration, representative authenticated data, an HTTP sampler, a response assertion and a result report. Warm-up or caching policy must be stated. First debug a small plan in the GUI, then run load from the CLI as Apache recommends. An example command for an **existing** `marks-load.jmx` is:

```bash
jmeter -n -t marks-load.jmx -l marks-results.jtl -e -o marks-report
```

This command is not a full test plan; the JMX file and local JMeter installation must exist. `marks-results.jtl` holds samples and `marks-report` is generated reporting output. Do not run load against a production or third-party endpoint without authorization. If p95 latency exceeds the stated limit, investigate response size, database queries, caching, network and generator capacity before assigning one cause.

### 5.4.2 LoadRunner

The PDF names LoadRunner. Current OpenText documentation calls the product family **Professional Performance Engineering**; the legacy name remains common. It uses virtual-user scripts to emulate user activity, a controller/scenario to schedule load, load generators to produce traffic, and analysis/reports to interpret results. This is a commercial performance platform; exact features and licensing depend on edition and version. The conceptual design task is the same as JMeter: model realistic actions and data, define concurrency/ramp-up, collect latency/throughput/error metrics, then compare with an explicit criterion.

**Comparison:** JMeter is an Apache open-source tool with test plans built from thread groups and samplers. LoadRunner is a vendor platform with Vuser scripts and scenario management. Neither tool makes 500 simulated users equivalent to 500 human users automatically. Both need correlation of dynamic tokens, representative data and a safe environment. The paired lab specifically prescribes JMeter, while LoadRunner remains theory scope.

## Tool-choice worked example

A team has three questions:

1. “Does entering 101 preserve the previous mark?” Use a stakeholder-readable acceptance example (Cucumber or FitNesse) and assert readback, possibly through an API step.
2. “Can faculty complete the workflow in the browser?” Use Selenium or TestComplete and assert the visible result after reload.
3. “Does the results endpoint meet p95 under the approved workload?” Use JMeter or LoadRunner with a defined environment, data volume, request mix, duration and metric limit.

Running all three with one browser script would be slow and would still not provide a controlled load test. The tests share a requirement link but gather different evidence.

## Common mistakes, practice and quick revision

- A Gherkin scenario without step definitions is a readable specification, not an executed test.
- A Selenium action without an assertion is browser automation, not a useful check.
- A JMeter response count without status assertions can include error pages.
- Thread count is not the same as human users or requests per second.
- A tool report cannot repair an ambiguous requirement.
- A passing local test does not establish production performance or cross-browser correctness.

**Practice:** (1) Rewrite the Gherkin scenario for an accepted upper boundary. (2) Design a Selenium assertion that catches a save message followed by lost data. (3) Explain why adding 100 JMeter threads may not double throughput. (4) Describe the fixture needed to make a FitNesse table executable. (5) Compare the minimum evidence needed for a functional and a performance report.

- [ ] I can choose a named syllabus tool for a concrete objective and state its limit.
- [ ] I can trace Gherkin step → step definition → application assertion.
- [ ] I can interpret thread group, sampler, assertion and report separately.

## References and navigation

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF p. 74.
- [FitNesse User Guide](https://fitnesse.org/FitNesse/UserGuide/FitNesseWiki.html); [Cucumber Gherkin reference](https://cucumber.io/docs/gherkin/reference/).
- [SmartBear TestComplete functional testing docs](https://support.smartbear.com/testcomplete/docs/testing-approaches/functional-testing/index.html); [Selenium WebDriver getting started](https://www.selenium.dev/documentation/webdriver/getting_started/first_script/).
- [Apache JMeter getting started](https://jmeter.apache.org/usermanual/get-started), [test plan elements](https://jmeter.apache.org/usermanual/test_plan.html); [OpenText Professional Performance Engineering help](https://admhelp.microfocus.com/lr/en/26.1/help/WebHelp/Content/WelcomeContent/c_Welcome.htm).

[[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Unit-4|Previous chapter]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Syllabus|Official syllabus]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Overview|Overview]]
