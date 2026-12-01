---
title: "CS-371 Assignment 4 — Agile estimation and sprint planning"
subject_code: "CS-371-VSC-P"
semester: VI
assignment: 4
slots: 1
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, agile, practical]
---

# Assignment 4 — Agile Estimation and Sprint Planning

**Official allocation: one slot** (SPPU PDF p. 83). Aim: turn a prioritized backlog into a feasible Sprint 1 goal, estimated stories, tasks, responsibility and capacity document. Read [[02-Semester-VI/CS-371-VSC-P-Agile-Processes/Unit-2|planning theory]]. Use a team board and Planning Poker cards or a shared digital equivalent. No real team work is claimed below.

## Procedure and illustrative worked example

Use a **student task board** project. Select stories with acceptance criteria, such as ST-1 “student can add a task,” ST-2 “student can mark a task done,” ST-3 “student can filter done tasks.” Have each team member estimate independently; reveal cards together; discuss the largest disagreement; re-estimate after clarifying scope. Story points compare relative complexity/uncertainty, not fixed hours.

| Story | First cards (example) | Clarification | Agreed points |
|---|---|---|---:|
| ST-1 Add task | 2, 3, 5 | Save to local storage, reject blank title | 3 |
| ST-2 Mark done | 2, 2, 3 | Update list and persisted state | 2 |
| ST-3 Filter done | 1, 2, 2 | Client-side filter only | 2 |

**Sprint goal:** “A student can create and complete a task and see its saved status.” Select ST-1 and ST-2 (5 points); keep ST-3 in the product backlog if capacity is tight. Split ST-1 into UI input, validation, storage and tests; ST-2 into toggle, persistence and tests. Record an owner/collaborators and dependencies for each task.

**Capacity example:** Three developers each have 12 available hours this sprint, total 36 person-hours. Reserve 6 hours for review/testing and 6 for meetings/uncertainty, leaving 24 task hours. This is an *illustrative* capacity calculation, not a conversion of 5 story points into 24 hours. If no prior velocity exists, call the selection a forecast, not a proven commitment. The Scrum Guide treats Sprint Goal, selected items and delivery plan together as the Sprint Backlog.

## Deliverables and blank template

Submit the story-point estimate table with discussion notes, Sprint 1 goal, selected stories with acceptance criteria, task/owner board, and capacity/forecast explanation. Template: `Team members: ___; dates: ___; available hours: ___; reserved overhead: ___; selected story IDs: ___; goal: ___; risks: ___`. Do not present the worked example as your actual result.

## Test, viva and references

Check each selected story fits the goal and can be verified; check total available hours arithmetic and that tasks have owners. **Q:** Are points hours? **A:** No, they are a relative estimate. **Q:** Who owns the Sprint Backlog? **A:** Developers plan the work and adapt it during the sprint. [Scrum Guide](https://scrumguides.org/scrum-guide.html) · [[02-Semester-VI/CS-371-VSC-P-Agile-Processes/Syllabus|Official syllabus]].
