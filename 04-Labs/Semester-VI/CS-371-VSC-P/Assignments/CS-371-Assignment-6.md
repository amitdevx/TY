---
title: "CS-371 Assignment 6 — testing and quality"
subject_code: "CS-371-VSC-P"
semester: VI
assignment: 6
slots: 2
type: practical
content_status: in-progress
study_status: not-started
tags: [semester-vi, agile, testing, practical]
---

# Assignment 6 — Testing and Quality Practices in Agile

**Official allocation: two slots** (SPPU PDF p. 83). The tasks are to develop **at least six unit or API tests from acceptance criteria**, document and map tests to stories, optionally set up CI, and conduct a maintainability-focused code review. Read [[02-Semester-VI/CS-371-VSC-P-Agile-Processes/Unit-4|quality theory]]. Use the actual team project when doing the lab; the student task board below is illustrative.

## Aim and acceptance-to-test mapping

A test turns an acceptance criterion into a repeatable check. Write the criterion first, then choose input and expected output. For a simple task-board model:

| Test | Story | Acceptance criterion | Expected result |
|---|---|---|---|
| T1 | ST-1 | Add nonblank task | New ID/title, incomplete |
| T2 | ST-1 | Reject blank title | ValueError |
| T3 | ST-1 | Ignore outer spaces | Trimmed title |
| T4 | ST-2 | Mark existing task done | Done becomes true |
| T5 | ST-2 | Unknown ID cannot be completed | KeyError |
| T6 | ST-3 | Filter completed tasks | Only done tasks |

## Complete illustrative implementation

Save as `task_board.py`:

```python
class TaskBoard:
    def __init__(self):
        self.tasks = {}
        self.next_id = 1

    def add(self, title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("title is required")
        task = {"id": self.next_id, "title": title.strip(), "done": False}
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task.copy()

    def complete(self, task_id):
        if task_id not in self.tasks:
            raise KeyError(task_id)
        self.tasks[task_id]["done"] = True
        return self.tasks[task_id].copy()

    def completed(self):
        return [task.copy() for task in self.tasks.values() if task["done"]]
```

Save as `test_task_board.py`:

```python
import unittest
from task_board import TaskBoard

class TaskBoardTests(unittest.TestCase):
    def setUp(self):
        self.board = TaskBoard()

    def test_t1_add_nonblank(self):
        self.assertEqual(
            self.board.add("Review notes"),
            {"id": 1, "title": "Review notes", "done": False})

    def test_t2_reject_blank(self):
        with self.assertRaises(ValueError):
            self.board.add("   ")

    def test_t3_trim_title(self):
        self.assertEqual(self.board.add("  Revise  ")["title"], "Revise")

    def test_t4_complete_existing(self):
        task = self.board.add("Revise")
        self.assertTrue(self.board.complete(task["id"])["done"])

    def test_t5_reject_unknown_id(self):
        with self.assertRaises(KeyError):
            self.board.complete(99)

    def test_t6_filter_completed(self):
        first = self.board.add("A")
        self.board.add("B")
        self.board.complete(first["id"])
        self.assertEqual([t["title"] for t in self.board.completed()], ["A"])

if __name__ == "__main__":
    unittest.main()
```

Run `python3 -m unittest -v test_task_board.py`. The code extracted from this note **passed all six tests** with the local Python interpreter. The example isolates core behavior; a web UI project would also need integration/acceptance tests. A green test suite does not prove that every requirement is covered.

## Code review and optional CI

Review checklist: Does code implement the acceptance criteria? Are invalid inputs handled? Are IDs stable? Are returned objects copies rather than mutable internal references? Are names clear, tests independent and failures understandable? Record reviewer, finding, action and resolution in the actual repository. Optional CI can run the same command on each pull request; the syllabus says **“if applicable,”** so do not invent a CI artifact for a project without one.

## Deliverables, troubleshooting and viva

Submit test-case documentation with story mapping, code and test output/commit link from the **actual** project, a code review record, and CI workflow only if used. If import fails, run the command from the directory containing both files. If a test fails, inspect whether the implementation or criterion is wrong before changing assertions. **Q:** What is a regression test? **A:** A repeatable check protecting previously correct behavior. **Q:** Does six tests guarantee quality? **A:** No; the official minimum is a count, while coverage and assertions determine value. [Python unittest](https://docs.python.org/3/library/unittest.html) · [GitHub CI](https://docs.github.com/en/actions/get-started/continuous-integration) · [[02-Semester-VI/CS-371-VSC-P-Agile-Processes/Syllabus|Syllabus]].
