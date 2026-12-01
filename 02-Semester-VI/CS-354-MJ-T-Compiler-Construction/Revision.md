---
title: "Compiler Construction — quick revision"
subject: "Compiler Construction"
subject_code: "CS-354-MJ-T"
semester: VI
type: revision
content_status: in-progress
study_status: not-started
tags: [semester-vi, compiler-construction, revision]
---

# Compiler Construction — quick revision

This is a retrieval aid after studying the chapters. SPPU syllabus PDF pp. 58–61 prescribes **6, 4, 5, 12, 3 hours**; teaching time is not a verified question-frequency estimate. No previous-year paper for the 2026–27 syllabus has been verified here.

## Chapter 1 — Context-Free Grammars and Languages

A CFG is $G=(V,T,P,S)$: disjoint non-terminals $V$ and terminals $T$, productions $A\to\alpha$, and start symbol $S$. A derivation replaces a non-terminal; **LMD** always replaces the leftmost and **RMD** the rightmost. The parse tree's root is $S$, internal nodes are non-terminals, and leaves yield the input. A grammar is ambiguous if one string has two distinct parse trees (equivalently two LMDs). For `E→E+E|E*E|id`, `id+id*id` can have `*` at the root or `+` at the root. Separate `E`, `T`, `F` levels to enforce `*` before `+`. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1#1.5 Ambiguous Grammar|worked trees]].

## Chapter 2 — Introduction to Compiler

```text
characters → tokens → parse tree → semantically checked tree → IR → optimized IR → target code
```

The front end understands source language and produces checked IR; the back end maps IR to a target. A one-pass compiler makes one main traversal; a multi-pass compiler revisits a representation; a cross compiler runs on one host and targets another. Pass count and cross-targeting are independent. A symbol table supports identifier/type/scope information; diagnostics can arise at several stages. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2#2.3 Phases of Compiler|phase example]].

## Chapter 3 — Lexical Analysis(Scanner)

| Term | Meaning | Example |
|---|---|---|
| Pattern | Rule for allowed lexemes | `[A-Za-z_][A-Za-z0-9_]*` |
| Lexeme | Exact source substring | `sum2` |
| Token | Category and optional attribute | `ID(sum2)` |

For this example pattern, identifier DFA: start `q0`, accept `qI`; letter/underscore sends `q0→qI`; letter/digit/underscore loops at `qI`; other input ends the token at the last accepting state. Unsigned integer `[0-9]+` has a digit transition into an accepting state and a digit loop. A bad character is lexical only under a stated alphabet; `id + * id` has a syntax problem. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3#3.3 Finite Automata as Lexical Analyzer|DFA tables and scanner]].

## Chapter 4 — Syntax Analysis (Parser)

**Top-down** builds from start symbol to tokens; **bottom-up** reduces valid handles back to the start. Direct left recursion `A→Aα|β` becomes `A→βA'`, `A'→αA'|ε` when the alternatives satisfy the transformation conditions. Common prefix `A→αβ₁|αβ₂` becomes `A→αA'`, `A'→β₁|β₂`. Factoring postpones a choice; it does not necessarily remove ambiguity. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.2 Top-Down Parsers|worked transformations]].

FIRST$(\alpha)$ lists starting terminals and includes $\varepsilon$ if $\alpha$ is nullable. FOLLOW$(A)$ lists terminals immediately after $A$; `$` belongs to FOLLOW of the start symbol, and $\varepsilon$ never belongs to any FOLLOW set. For `A→α`, put it in `M[A,a]` for $a\in\mathrm{FIRST}(\alpha)\setminus\{\varepsilon\}$; if $\alpha$ is nullable, also in `M[A,b]` for $b\in\mathrm{FOLLOW}(A)$. An LL(1) table must have at most one production per cell. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.4 FIRST and FOLLOW|sets]] and [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.5 Predictive Parser (LL(1) Parser)|table and trace]].

Shift-reduce actions are shift, reduce, accept, error. A reduce by `A→β` pops $|\beta|$ symbol-state pairs and uses GOTO on the exposed state. LR(0) items mark a dot in each production; closure expands a non-terminal after the dot; goto advances the dot. **SLR** uses FOLLOW for completed-item reductions. **CLR/LR(1)** uses per-item lookahead. **LALR** merges CLR states with the same LR(0) core and rechecks conflicts. A shift/reduce or reduce/reduce collision is a table conflict. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.8 LR Parsers|full item sets, tables and trace]]. Operator precedence parsing uses terminal relations in a restricted grammar; see [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.9 Operator Precedence Parser|explanation]].

## Chapter 5 — Code Generation and Optimization

For `(a+b)*c`, tree root is `*` with `+` as left child; postfix is `a b + c *`; three-address form is `t1=a+b; t2=t1*c`. A **triple** refers to a result by row number; a **quadruple** names the result in a fourth field. Operand/location descriptors say where a value is; register descriptors say what a register holds. Update both when a register is overwritten. Compile-time evaluation folds safe constants; common subexpression elimination reuses a stable calculation; dead code elimination removes unobservable work; frequency reduction moves safe invariant work out of repeated paths; strength reduction replaces repeated expensive operations with cheaper equivalent ones where target semantics allow. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5|complete examples]].

## Rapid recall and common mistakes

1. What proves ambiguity? Two **different trees for the same string**.
2. When do you continue through symbols while calculating FIRST of a sequence? Only while each preceding symbol is nullable.
3. Where does `$` start? FOLLOW of the start symbol.
4. What does an empty LL(1) cell mean? Syntax error for that top/lookahead pair.
5. What is popped on an LR reduction? One symbol-state pair per right-hand-side symbol.
6. Can two visually identical additions always share a result? No; operands and side effects must be unchanged.

Do not call a chapter “likely on the exam” without papers. Do not use the old Unit 5 supplementary DAG material as a substitute for the official operand/register descriptor subsection. [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Important-Questions|Practice questions and answers]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Overview|Overview]].
