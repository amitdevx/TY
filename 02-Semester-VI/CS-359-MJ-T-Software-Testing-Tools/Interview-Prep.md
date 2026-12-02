---
title: "Software Testing Tools — supplementary interview preparation"
subject: "Software Testing Tools"
subject_code: "CS-359-MJ-T"
semester: VI
type: interview-prep
content_status: in-progress
study_status: not-started
tags: [semester-vi, software-testing, elective, interview-prep]
---

# Software Testing Tools — supplementary interview preparation

These are short industry conversation prompts. The official syllabus and complete explanations remain in [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Overview|the subject chapters]].

## Test reasoning

**How would you test a feature with no written requirement?** Ask the product owner or domain expert for a testable rule and document unresolved assumptions. Explore current behavior to learn the system, but do not call that behavior the expected oracle automatically.

**Why can automation increase false confidence?** A script may assert a green banner while the database update fails, run against stale data, or skip important risks. Review assertions and the run environment along with pass counts.

**What is the difference between confirmation and regression testing?** Confirmation reruns the specific failing case after a fix. Regression checks related previously working behavior that the change might affect.

**How would you prioritize cases under time pressure?** Start with product risk: impact and likelihood, boundary/error paths, authorization and data integrity. Record what was deferred and why; do not claim full coverage.

## Tool selection

**When is a browser test worth its cost?** For critical user workflows and integration between template, scripts and backend. Keep pure business rules in faster unit tests where possible.

**How do you make a Selenium test less flaky?** Use stable locators, explicit waits for the relevant state, isolated test data and cleanup. Investigate whether intermittent failures are app or test problems; fixed sleeps alone are weak.

**How do you interpret a JMeter result responsibly?** State workload, environment, data, ramp-up, duration, p95 latency, throughput and error assertions. Confirm the load generator is not the limiting machine. A thread count by itself is not a user-capacity claim.

**How do Cucumber and FitNesse help communication?** They express concrete acceptance examples in a form domain experts can review. Step definitions or fixtures still need to connect the example to actual behavior.

## Supplementary topic: test pyramid

A practical test portfolio often contains many fast focused checks, fewer integration checks and a smaller number of expensive end-to-end browser checks. The exact mix depends on risk and architecture; it is a heuristic, not an official SPPU requirement or universal ratio.

[[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Revision|Quick revision]] · [[02-Semester-VI/CS-359-MJ-T-Software-Testing-Tools/Important-Questions|Practice questions]]
