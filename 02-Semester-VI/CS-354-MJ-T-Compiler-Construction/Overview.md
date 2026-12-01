---
title: "Compiler Construction — subject overview"
subject: "Compiler Construction"
subject_code: "CS-354-MJ-T"
semester: VI
credits: 2
hours: 30
internal_marks: 15
external_marks: 35
type: overview
content_status: in-progress
study_status: not-started
tags: [semester-vi, compiler-construction, overview]
---

# CS-354-MJ-T — Compiler Construction

[[02-Semester-VI/Semester-VI-Dashboard|Semester VI]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Syllabus|Official syllabus]] · [[11-Tracking/Semester-VI-Coverage-Matrix|Coverage matrix]]

## Subject information

This is a **major core theory** course: 2 teaching hours/week, 2 credits, 15 internal + 35 university marks. The official chapters total 30 hours. Source: SPPU *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF pp. 58–61. It has no separately named Compiler Construction practical in the Semester VI scheme; CS-355 and CS-356 cover other theory subjects. Small parser exercises in these notes are for independent learning.

## What this subject is about and why it matters

A compiler translates a program while preserving the language's rules. The work starts with **grammar** (which strings have legal structure), continues through scanning and parsing, and ends with an intermediate representation, target instructions and safe optimizations. This explains what Java, C and other language tools do between source code and executable behavior. Software project experience helps with examples, but FIRST/FOLLOW and LR tables require their own mathematical practice.

## Prerequisites

Revise regular expressions and finite automata, context-free grammars, stacks, trees, graphs and basic algorithms. The course also names symbol tables and elementary machine instructions. [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1|Chapter 1]] starts CFGs from their formal definition; [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2|Chapter 2]] introduces compiler representations.

## Official objectives and outcomes

The PDF objectives are to understand lexical/syntax/semantic analysis, compiler stages, runtime environments and intermediate code, symbol tables and error handling, and practical compiler components. Its outcomes are to describe compiler phases (CO1), build lexical analyzers (CO2), build CFG-based LL/LR parsers (CO3), understand simple target code generation and runtime environments (CO4), apply optimization (CO5), and use CFGs to parse languages (CO6). Some objective language is broader than the detailed chapter list; the [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Syllabus|numbered syllabus]] determines required section scope.

## Chapter-wise learning roadmap

| Order | Official chapter | Hours | What you should be able to do | Personal difficulty estimate* |
|---:|---|---:|---|---|
| 1 | [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1|Context-Free Grammars and Languages]] | 6 | Derive strings and distinguish two parse trees | Medium |
| 2 | [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2|Introduction to Compiler]] | 4 | Trace a small program through phases | Low–medium |
| 3 | [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3|Lexical Analysis(Scanner)]] | 5 | Trace and build identifier/number DFAs | Medium |
| 4 | [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4|Syntax Analysis (Parser)]] | 12 | Construct FIRST/FOLLOW, LL(1), SLR and CLR tables and traces | High |
| 5 | [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5|Code Generation and Optimization]] | 3 | Produce intermediate forms and justify transformations | Medium |

*Difficulty is a planning estimate for this student, not an official SPPU weight or examination prediction. Chapter 4 takes the most teaching time, which warrants extra practice but does not establish its exam frequency.

## Recommended preparation order

Study 1 → 2 → 3 → 4 → 5. Before Chapter 4, be comfortable with CFG derivations, nullable productions, stacks and DFAs. After each solved table, compute a fresh grammar without looking at the worked answer. For Chapter 5, trace one expression through tree, postfix, triples and quadruples.

## Revision, questions and progress

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Revision|Revision]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Important-Questions|Practice questions]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Interview-Prep|Supplementary interview preparation]] · [[07-Exams/Semester-VI/CS-354-PYQ|Generated question collection; historical-paper status pending verification]]

- [ ] I can explain the compiler pipeline without notes.
- [ ] I can draw and verify two genuinely different ambiguity trees.
- [ ] I can calculate FIRST/FOLLOW and construct an LL(1) table for a new grammar.
- [ ] I can construct LR item states, ACTION/GOTO and a complete stack trace.
- [ ] I can justify optimization with a preservation argument.

These boxes are for the student's own progress; editorial verification is tracked separately in [[11-Tracking/Semester-VI-Rebuild-Progress|the rebuild record]].

## References

- SPPU syllabus PDF pp. 58–61 (official scope and books).
- Aho, Sethi and Ullman, *Compilers: Principles, Techniques, and Tools* (official reference).
- [Cornell CS 4120 parsing notes](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes.html?id=topdown) and [LR notes](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes.html?id=lr) (technical teaching support).

## Navigation

[[02-Semester-VI/Semester-VI-Dashboard|Dashboard]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Syllabus|Syllabus]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1|Start Chapter 1]]
