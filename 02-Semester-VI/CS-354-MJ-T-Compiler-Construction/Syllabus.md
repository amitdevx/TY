---
title: "Compiler Construction — official syllabus"
subject: "Compiler Construction"
subject_code: "CS-354-MJ-T"
semester: VI
credits: 2
hours: 30
type: syllabus
content_status: syllabus-checked
study_status: not-started
tags: [semester-vi, compiler-construction, syllabus]
---

# CS-354-MJ-T — Compiler Construction syllabus

Source: SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF pp. 58–61. Major core, 2 theory hours/week, 2 credits, 15 internal + 35 university marks. Chapter hours: **6 + 4 + 5 + 12 + 3 = 30**. The source prints `CS- 354-MJ-T` with an extra space; the course scheme uses `CS-354-MJ-T`.

## Official course outcomes

- CO1: Describe compiler phases and structure.
- CO2: Build lexical analyzers using finite automata and regular expressions.
- CO3: Build parsers with context-free grammars and LL/LR methods.
- CO4: Design straightforward target code generators and understand runtime environments.
- CO5: Use code optimization strategies.
- CO6: Use CFGs to parse programming languages.

## Chapter 1 — Context-Free Grammars and Languages (6 hours, PDF pp. 58–59)

- [ ] **1.1** Context-Free Grammar (CFG)
  - [ ] **1.1.1** Basics of CFG
  - [ ] **1.1.2** Parse Tree
  - [ ] **1.1.3** Left-most Derivation (LMD) — definition and example
  - [ ] **1.1.4** Right-most Derivation (RMD) — definition and example
  - [ ] **1.1.5** Examples of CFG for simple expressions or statements
- [ ] **1.2** Ambiguous Grammar
  - [ ] **1.2.1** Definition/concept of ambiguity
  - [ ] **1.2.2** Examples of ambiguous grammar
  - [ ] **1.2.3** Effect of ambiguity on parsing
  - [ ] **1.2.4** Resolving ambiguity (briefly: precedence and associativity)

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1|Teaching note]].

## Chapter 2 — Introduction to Compiler (4 hours, PDF p. 59)

- [ ] **2.1** Definition of Compiler
- [ ] **2.2** Structure of Compiler
  - [ ] **2.2.1** Front End
  - [ ] **2.2.2** Back End
- [ ] **2.3** Phases of Compiler
  - [ ] **2.3.1** Lexical Analysis
  - [ ] **2.3.2** Syntax Analysis
  - [ ] **2.3.3** Semantic Analysis (idea only)
  - [ ] **2.3.4** Intermediate Code Generation (idea)
  - [ ] **2.3.5** Code Optimization (idea)
  - [ ] **2.3.6** Code Generation (idea)
- [ ] **2.4** Types of Compiler (One-pass, Multi-pass, Cross Compiler)
  - [ ] **2.4.1** Definition
  - [ ] **2.4.2** Advantages/disadvantages/features
  - [ ] **2.4.3** Examples

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2|Teaching note]].

## Chapter 3 — Lexical Analysis(Scanner) (5 hours, PDF p. 59)

- [ ] **3.1** Role of Lexical Analyzer
- [ ] **3.2** Tokens, Lexemes and Patterns
  - [ ] **3.2.1** Definitions and example
- [ ] **3.3** Finite Automata as Lexical Analyzer
  - [ ] **3.3.1** Role of FA in token recognition
  - [ ] **3.3.2** FA structure and working
  - [ ] **3.3.3** Identifier and number recognition using FA
  - [ ] **3.3.4** Lexical error detection
  - [ ] **3.3.5** Advantages of FA in lexical analysis

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3|Teaching note]].

## Chapter 4 — Syntax Analysis (Parser) (12 hours, PDF pp. 59–61)

- [ ] **4.1** Introduction to Parser
  - [ ] **4.1.1** Definition of Parser
  - [ ] **4.1.2** Types of Parsers
    - [ ] **4.1.2.1** Top-Down Parsers
    - [ ] **4.1.2.2** Bottom-Up Parsers
- [ ] **4.2** Top-Down Parsers
  - [ ] **4.2.1** Backtracking: method and problems
  - [ ] **4.2.2** Drawbacks of top-down parsing with backtracking
  - [ ] **4.2.3** Left Recursion
    - [ ] **4.2.3.1** Direct Left Recursion
    - [ ] **4.2.3.2** Indirect Left Recursion
    - [ ] **4.2.3.3** Examples
  - [ ] **4.2.4** Left Factoring
    - [ ] **4.2.4.1** Need for Left Factoring
    - [ ] **4.2.4.2** Examples
- [ ] **4.3** Recursive Descent Parsing
  - [ ] **4.3.1** Definition
  - [ ] **4.3.2** Implementation using recursive procedures
  - [ ] **4.3.3** Examples
- [ ] **4.4** FIRST and FOLLOW
  - [ ] **4.4.1** Definition of FIRST set
  - [ ] **4.4.2** Definition of FOLLOW set
  - [ ] **4.4.3** Rules to find FIRST and FOLLOW
  - [ ] **4.4.4** Examples
- [ ] **4.5** Predictive Parser (LL(1) Parser)
  - [ ] **4.5.1** Definition
  - [ ] **4.5.2** Model
  - [ ] **4.5.3** Implementation
  - [ ] **4.5.4** Examples
- [ ] **4.6** Bottom-Up Parsers
  - [ ] **4.6.1** Definition
  - [ ] **4.6.2** Examples of bottom-up parser implementation
  - [ ] **4.6.3** Types of Bottom-Up Parsers
    - [ ] **4.6.3.1** Shift-Reduce Parsing
    - [ ] **4.6.3.2** LR Parsers (SLR, CLR, LALR)
    - [ ] **4.6.3.3** Operator Precedence Parsing
- [ ] **4.7** Shift-Reduce Parsing
  - [ ] **4.7.1** Stack implementation
  - [ ] **4.7.2** Operations
    - [ ] **4.7.2.1** Shift
    - [ ] **4.7.2.2** Reduce
    - [ ] **4.7.2.3** Accept
    - [ ] **4.7.2.4** Error
  - [ ] **4.7.3** Examples
- [ ] **4.8** LR Parsers
  - [ ] **4.8.1** Components: stack, input buffer, ACTION and GOTO tables
  - [ ] **4.8.2** Types of LR Parsers
    - [ ] **4.8.2.1** SLR(1)
    - [ ] **4.8.2.2** Canonical LR (CLR)
    - [ ] **4.8.2.3** LALR
  - [ ] **4.8.3** Differentiation between LR parsers, examples
- [ ] **4.9** Operator Precedence Parser
  - [ ] **4.9.1** Definition
  - [ ] **4.9.2** Operator precedence and associativity and example

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4|Teaching note]].

## Chapter 5 — Code Generation and Optimization (3 hours, PDF p. 61)

- [ ] **5.1** Compilation of expression
- [ ] **5.2** Concepts of operand descriptors and register descriptors with example
- [ ] **5.3** Intermediate code for expressions
  - [ ] **5.3.1** Postfix notations
  - [ ] **5.3.2** Triples
  - [ ] **5.3.3** Quadruples
  - [ ] **5.3.4** Expression trees
- [ ] **5.4** Code Optimization
  - [ ] **5.4.1** Optimizing transformations
  - [ ] **5.4.2** Compile time evaluation
  - [ ] **5.4.3** Elimination of common sub expressions
  - [ ] **5.4.4** Dead code elimination
  - [ ] **5.4.5** Frequency reduction
  - [ ] **5.4.6** Strength reduction

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5|Teaching note]]. Basic blocks, flow graphs, DAGs and register allocation depth beyond the listed descriptors are supplementary.

## Official reference books (PDF p. 61)

1. Alfred V. Aho, Ravi Sethi and Jeffrey D. Ullman, *Compilers: Principles, Techniques, and Tools*.
2. Andrew Appel and Jens Palsberg, *Modern Compiler Implementation*.
3. Steven S. Muchnick, *Advanced Compiler Design and Implementation*.
4. Alfred V. Aho and Jeffrey D. Ullman, *Principles of Compiler Design*, Narosa Publication House.

## Navigation

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Overview|Overview]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Revision|Revision]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Important-Questions|Practice questions]] · [[11-Tracking/Semester-VI-Coverage-Matrix|Coverage audit]]
