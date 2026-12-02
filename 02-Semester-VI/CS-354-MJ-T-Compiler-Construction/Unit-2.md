---
title: "Introduction to Compiler"
subject: "Compiler Construction"
subject_code: "CS-354-MJ-T"
semester: VI
unit: 2
hours: 4
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, compiler-construction, compiler-phases]
---

# Chapter 2 — Introduction to Compiler

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Overview|Overview]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Syllabus|Syllabus]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1|Previous]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3|Next]]

## Chapter Overview and Motivation

A computer executes instructions from a target language, while programmers write in a source language. A compiler bridges that gap. It must recognize source structure, check meaning, choose a target representation and report errors clearly. This four-hour chapter maps the whole journey; later chapters zoom in on scanning, parsing and code generation.

## Learning Objectives and Prerequisites

You should be able to state a compiler's input/output, distinguish its front and back ends, trace the six named phases, and compare one-pass, multi-pass and cross compilers with a realistic example. Revise tokens, trees and data structures as needed; [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1|Chapter 1]] introduces grammar and trees.

## Official Syllabus Checklist

- [ ] 2.1 Definition of Compiler
- [ ] 2.2 Structure: front end and back end
- [ ] 2.3 Six phases: lexical, syntax, semantic (idea), IR (idea), optimization (idea), generation (idea)
- [ ] 2.4 One-pass, multi-pass and cross compiler: definition, advantages/disadvantages/features, examples

## 2.1 Definition of Compiler

A **compiler** translates a source program into a target program while preserving the source program's specified behavior. The target may be machine instructions, assembly, bytecode or another language. A successful translation does not guarantee the program does what its author intended; it means the generated program implements the semantics of the source under the language rules.

For example, a Java compiler can translate Java source to JVM bytecode. The JVM may then interpret or compile that bytecode during execution. Thus “compiler” and “interpreter” describe *translation and execution strategies*, not an exclusive classification of programming languages. A compiler may process functions incrementally rather than translating every line before any execution. The simple textbook contrast “entire program versus one statement” is too rigid.

## 2.2 Structure of Compiler

### 2.2.1 Front End

The **front end** reads a particular source language and produces an intermediate representation (IR), often after checking syntax and types. It understands source tokens, grammar and meaning; it need not know every detail of the final processor. A symbol table is a shared data structure that records identifiers and their types/scopes; diagnostics are produced as errors are found.

### 2.2.2 Back End

The **back end** consumes IR and produces a target representation. It chooses target instructions and registers and may perform target-specific optimization. The front/back boundary varies across compilers: some optimizations happen on IR between them. It is a conceptual separation, not a claim that every compiler has exactly two physical modules.

```mermaid
flowchart LR
    SRC[Source program] --> LEX[Lexical analysis]
    LEX --> PAR[Syntax analysis]
    PAR --> SEM[Semantic analysis]
    SEM --> IR[Intermediate representation]
    IR --> OPT[Optimization]
    OPT --> GEN[Code generation]
    GEN --> TARGET[Target program]
```

The arrows carry a changed representation: characters, tokens, tree, checked tree, IR, optimized IR, then target code. The symbol table and error reporting serve multiple stages; they are not extra linear phases in this diagram.

## 2.3 Phases of Compiler

### 2.3.1 Lexical Analysis

A **lexeme** is the actual character sequence and a **token** is its category. For `result = x + 2`, scanning can produce `ID(result) ASSIGN ID(x) PLUS INTEGER(2)`. Whitespace is normally not a token, although it can separate lexemes. The lexer may distinguish keywords from identifiers and report malformed lexemes. [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3|Chapter 3]] develops finite-automaton recognition.

### 2.3.2 Syntax Analysis

Parsing checks whether the token order fits the grammar and builds structure. `ID + INTEGER` may be an expression; `ID + * INTEGER` is a syntax error. For `x + 2 * y`, the tree must place `*` under `+` if multiplication binds more tightly. [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4|Chapter 4]] constructs LL and LR parsers.

### 2.3.3 Semantic Analysis (idea only)

A syntactically valid program can still be meaningless: `x` might be undeclared or an operation might combine incompatible types. Semantic analysis uses declarations, scope and type rules to annotate or reject the tree. The syllabus asks only for the idea at this stage; a full type-checker algorithm is supplementary.

### 2.3.4 Intermediate Code Generation (idea)

IR expresses operations in a form that is easier to analyze than source text and less tied to a target than machine code. For `z = x + 2 * y`, three-address-style IR can be `t1 = 2 * y; t2 = x + t1; z = t2`. The temporary names are compiler-created. The ordering follows the expression tree.

### 2.3.5 Code Optimization (idea)

Optimization seeks an equivalent program with some improved property, such as fewer repeated calculations. `t1 = 2 * 3; z = x + t1` can become `z = x + 6` if the language's numeric rules make that transformation safe. Some optimizations change instruction count without improving speed on a particular target, so performance is a separate measurement. [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5|Chapter 5]] covers the prescribed transformations.

### 2.3.6 Code Generation (idea)

Code generation chooses target operations and locations for values. On an *illustrative* accumulator machine, `t1 = 2 * y` might use `LOAD y; MUL 2; STORE t1`. This is teaching notation rather than a verified instruction sequence for a real processor. The target program must preserve the meaning of the checked source.

### One expression through the phases

Assume `x` and `y` are declared integers and the language gives `*` higher precedence than `+`. Input `z = x + 2 * y` scans to `ID ASSIGN ID PLUS INT STAR ID`. Parsing groups it as `z = x + (2 * y)`. Semantic analysis checks the declarations and integer operations. IR may be `t1 = 2 * y; t2 = x + t1; z = t2`. If no safe simplification applies, optimization can leave it unchanged. The back end maps those operations to its actual target. The point of each phase is clear even when the optimizer has nothing to change.

## 2.4 Types of Compiler (One-pass, Multi-pass, Cross Compiler)

### 2.4.1 Definitions and examples

A **pass** is a traversal of a source or intermediate representation. A one-pass compiler performs its main analysis/translation in one traversal, often generating output as it reads. A multi-pass compiler revisits source or IR for different analyses and transformations. A **cross compiler** runs on one host platform but emits code for another target platform; this is an independent axis, so a cross compiler can also be multi-pass. A generic example is a compiler running on an x86 development computer and producing ARM machine code for an embedded board.

### 2.4.2 Advantages, disadvantages and features

| Type | Useful when | Main limitation |
|---|---|---|
| One-pass | Fast or low-memory translation of a language designed for it | Information needed later may be unavailable when code is emitted; forward references and global optimization can be harder |
| Multi-pass | Type checks and optimizations benefit from a complete earlier representation | More traversals and intermediate storage may be needed |
| Cross compiler | Building for a device that cannot compile itself | Target architecture, ABI and libraries must match the device even though compilation happens elsewhere |

The number of passes does not by itself prove code quality or compilation speed. A compiler may use several passes over IR even if it scans source only once. “Cross” describes host versus target, not a particular count of passes.

### 2.4.3 Examples

A compiler running on an x86 laptop that translates a simple language directly into x86 code in one traversal is a one-pass native compiler under the stated design. If it creates IR and revisits the IR for optimization, it is multi-pass even when it read the original source only once. If the resulting code targets ARM while the compiler runs on x86, it is also a cross compiler. Thus pass count and host/target relationship answer separate questions.

## Solved Examples and Independent Practice

**Worked classification:** A program running on a laptop reads C source, constructs IR, revisits IR for optimization and emits code for an ARM device. It is **cross** because host and target differ, and **multi-pass** because IR is revisited. The classifications do not conflict.

1. For `a = b + c * d`, write the token categories, a parenthesized parse, three-address IR and one possible syntax error. Check: `a = b + (c*d)`; `t1=c*d; t2=b+t1; a=t2`.
2. A compiler runs and targets the same architecture but makes three IR traversals. Classify it and explain why “cross” does not apply.
3. Give a source program that is lexically and syntactically valid but fails a declaration/type check.

## Common Mistakes, Examination Preparation and Quick Revision

Do not identify a language itself as “compiled” or “interpreted” without specifying its implementation. Do not equate an optimization with a guaranteed faster runtime. Do not assume source and target machines match. In an exam answer, draw the six-phase flow and explain the input/output of each stage using one small expression. The official section 2.4 asks specifically for the three named compiler types; JIT and decompilers are supplementary topics.

## Mastery Checklist and References

- [ ] I can trace a new expression through all six phases without conflating tokens, tree and IR.
- [ ] I can classify a compiler by pass count and host/target independently.
- [ ] I can explain why a parser cannot catch an undeclared identifier by grammar alone.

Sources: SPPU syllabus PDF p. 59; Aho, Sethi and Ullman, *Compilers: Principles, Techniques, and Tools*; [Cornell CS 4120 compiler course notes](https://courses.cs.cornell.edu/courses/cs4120/2026sp/index.html).

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1|Previous]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3|Next]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Revision|Revision]]
