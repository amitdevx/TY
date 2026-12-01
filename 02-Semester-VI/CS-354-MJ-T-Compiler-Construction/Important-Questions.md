---
title: "Compiler Construction — practice questions and model answers"
subject: "Compiler Construction"
subject_code: "CS-354-MJ-T"
semester: VI
type: practice-questions
content_status: in-progress
study_status: not-started
tags: [semester-vi, compiler-construction, practice-questions]
---

# Compiler Construction — practice questions and model answers

These are **generated practice questions**, not verified previous-year questions or predictions. Suggested short/medium/long categories are study aids; the SPPU PDF pp. 58–61 gives chapter scope and a 15 + 35 assessment split, but no question-level mark pattern in the material reviewed. For method details, follow the linked teaching headings.

## Chapter 1 — Context-Free Grammars and Languages

**Short definition (suggested 2 marks): Define ambiguity.** A CFG is ambiguous if at least one string in its language has two distinct parse trees. Two distinct leftmost derivations or rightmost derivations for that string give equivalent evidence. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1#1.5 Ambiguous Grammar|Chapter 1]].

**Diagram and derivation (suggested 5 marks): Show two interpretations of `id+id*id` for `E→E+E|E*E|id`.** First choose `E→E*E` at the root and `E→E+E` on the left, giving `(id+id)*id`. LMD: `E⇒E*E⇒E+E*E⇒id+E*E⇒id+id*E⇒id+id*id`. Second choose `E→E+E` at the root and `E→E*E` on the right, giving `id+(id*id)`. LMD: `E⇒E+E⇒id+E⇒id+E*E⇒id+id*E⇒id+id*id`. Same yield, different root operator: ambiguity proven. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1#1.5 Ambiguous Grammar|both trees]].

**Conceptual explanation (suggested 5 marks): Resolve the expression ambiguity.** Use `E→E+T|T`, `T→T*F|F`, `F→(E)|id`. `T` must finish a multiplication before `E` can combine terms by addition. Left recursion gives left associativity for the repeated `+` and `*` at their own levels. This grammar derives `id+(id*id)`, not `(id+id)*id` without parentheses. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1#1.6 Resolving Ambiguity|Chapter 1]].

## Chapter 2 — Introduction to Compiler

**Difference-between (suggested 3 marks): One-pass, multi-pass and cross compiler.** One-pass means one principal traversal of input/representation; multi-pass means further traversals for checks or transformations; cross means the compiler's host and generated-code target differ. Cross is independent of pass count. For example, an x86-host compiler emitting ARM code after several IR optimization traversals is both cross and multi-pass. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2#2.4 Types of Compiler (One-pass, Multi-pass, Cross Compiler)|Chapter 2]].

**Diagram-based long answer (suggested 5 marks): Trace `z=x+2*y` through six phases.** Lexer: `ID(z) ASSIGN ID(x) PLUS INT(2) STAR ID(y)`. Parser: assignment whose right child is `x+(2*y)`. Semantic analyzer: verify names are declared and operations are type-correct. IR: `t1=2*y; t2=x+t1; z=t2`. Optimizer: may leave that IR unchanged if no safe simplification is available. Generator: choose target instructions/registers corresponding to those operations. Explain that the target sequence depends on the machine; do not invent a specific real ISA. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2#2.3 Phases of Compiler|phase flow]].

## Chapter 3 — Lexical Analysis(Scanner)

**Short definitions (suggested 3 marks): Token, lexeme, pattern.** `ID` is a token category; `sum2` is one exact lexeme; `[A-Za-z_][A-Za-z0-9_]*` is a pattern that admits it under the stated example language. `if` can match that pattern but be returned as a keyword by priority. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3#3.2 Tokens, Lexemes and Patterns|Chapter 3]].

**Diagram-based question (suggested 5 marks): Give an identifier DFA and trace `a7;`.** States: start `q0`, accepting `qI`, dead `qD`. From `q0`, letter/underscore→`qI`, others→`qD`; from `qI`, letter/digit/underscore→`qI`, others→`qD`; dead loops. Trace `q0 --a--> qI --7--> qI`; `;` does not belong to the identifier and remains for the next token. Emit `ID(a7)`, then `SEMICOLON`. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3#3.3 Finite Automata as Lexical Analyzer|DFA table]].

**Program/viva (suggested 5 marks): What should a scanner do with `12abc` and `a@b` under the note's rules?** The first yields `INT(12)` and `ID(abc)` because both are legal lexemes; a parser may later reject their adjacency. `a@b` gives `ID(a)`, then a lexical error at `@` because that character has no token rule in the stated alphabet. The [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3#Worked Scanner Implementation|scanner]] demonstrates this.

## Chapter 4 — Syntax Analysis (Parser)

**Short definition (suggested 2 marks): FIRST versus FOLLOW.** FIRST$(\alpha)$ contains terminals that can start strings derived from $\alpha$ and possibly $\varepsilon$ if $\alpha$ is nullable. FOLLOW$(A)$ contains terminals that can occur immediately after non-terminal $A$, including `$` for the start symbol; never $\varepsilon$. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.4 FIRST and FOLLOW|rules]].

**Transformation (suggested 5 marks): Remove direct and indirect left recursion.** Direct: `E→E+T|T` becomes `E→T E'`, `E'→+T E'|ε`. Indirect: `A→B a|c`, `B→A b|d`; substitute `B` into `A` to get `A→A b a|d a|c`; eliminate direct recursion as `A→d a A'|c A'`, `A'→b a A'|ε`. This preserves the generated strings while changing tree shape. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.2 Top-Down Parsers|worked method]].

**Mathematical problem (suggested 5 marks): Compute FIRST/FOLLOW and LL(1) table for `E→T E'`, `E'→+T E'|ε`, `T→F T'`, `T'→*F T'|ε`, `F→(E)|id`.** FIRST: `E,T,F={id,(}`, `E'={+,ε}`, `T'={*,ε}`. FOLLOW: `E,E'={$, )}`, `T,T'={+, $, )}`, `F={*, +, $, )}`. The nonempty table cells are `M[E,id]=M[E,(]=E→T E'`; `M[E',+]=E'→+T E'`; `M[E',)]=M[E',$]=E'→ε`; `M[T,id]=M[T,(]=T→F T'`; `M[T',*]=T'→*F T'`; `M[T',+]=M[T',)]=M[T',$]=T'→ε`; `M[F,id]=F→id`; `M[F,(]=F→(E)`. Each cell has one rule, so this grammar is LL(1). The [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.5 Predictive Parser (LL(1) Parser)|17-step trace]] accepts `id+id*id`.

**Long LR construction (suggested 10 marks): Build SLR for `S→CC`, `C→cC|d` and parse `cdd`.** Augment with `S'→S` and number `1:S→CC`, `2:C→cC`, `3:C→d`. LR(0) item sets are:

```text
I0: S'→·S; S→·CC; C→·cC; C→·d
I1: S'→S·
I2: S→C·C; C→·cC; C→·d
I3: C→c·C; C→·cC; C→·d
I4: C→d·
I5: S→CC·
I6: C→cC·
```

Transitions: I0 on `S,C,c,d`→I1,I2,I3,I4; I2 on `C,c,d`→I5,I3,I4; I3 on `C,c,d`→I6,I3,I4. FOLLOW$(S)=\{\$\}$, FOLLOW$(C)=\{c,d,\$\}$. ACTION/GOTO:

| State | `c` | `d` | `$` | `S` | `C` |
|---:|---|---|---|---:|---:|
| 0 | s3 | s4 | — | 1 | 2 |
| 1 | — | — | accept | — | — |
| 2 | s3 | s4 | — | — | 5 |
| 3 | s3 | s4 | — | — | 6 |
| 4 | r3 | r3 | r3 | — | — |
| 5 | — | — | r1 | — | — |
| 6 | r2 | r2 | r2 | — | — |

Trace: `0` shift `c`→`0 c 3`; shift `d`→`0 c 3 d 4`; r3/GOTO(3,C)=6→`0 c 3 C 6`; r2/GOTO(0,C)=2→`0 C 2`; shift `d`→`0 C 2 d 4`; r3/GOTO(2,C)=5→`0 C 2 C 5`; r1/GOTO(0,S)=1→`0 S 1`; accept on `$`. The [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.8 LR Parsers|chapter]] explains closure/goto and compares CLR and LALR.

**Difference-between/viva (suggested 3 marks): SLR, CLR, LALR.** SLR builds LR(0) states and reduces on FOLLOW of the left-hand side. CLR builds LR(1) states and reduces on the completed item's lookahead. LALR merges CLR states with the same LR(0) core, unions lookaheads and checks conflicts again. A collision in an ACTION cell is a shift/reduce or reduce/reduce conflict, not a parse instruction. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4#4.8.3 Differentiation and Conflict Interpretation|comparison]].

## Chapter 5 — Code Generation and Optimization

**Mathematical representation (suggested 5 marks): Show tree, postfix, triple and quadruple for `(a+b)*c`.** Tree has `*` root, left `+` with leaves `a,b`, right `c`. Postfix: `a b + c *`. Triple rows: `0:(+,a,b)`, `1:(*,(0),c)`. Quadruples: `0:(+,a,b,t1)`, `1:(*,t1,c,t2)`. An assignment to `x` can be a third row under a stated convention. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5#5.3 Intermediate code for expressions|all representations]].

**Conceptual explanation (suggested 5 marks): Give a safe and unsafe common-subexpression elimination.** Safe: `t1=a+b; t2=a+b` with no intervening change to `a` or `b` and no side effects may reuse `t1`. Unsafe: `t1=a+b; a=0; t2=a+b` may produce a different value; replacing `t2` by `t1` changes behavior. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5#5.4 Code Optimization|optimization conditions]].

**Viva (suggested 2 marks): Why update a register descriptor after `ADD R1,b`?** `R1` now holds the sum, so it must no longer be recorded as holding the old value of `a`. An operand descriptor for `a` can still list its memory location. See [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5#5.2 Concepts of operand descriptors and register descriptors with example|descriptor trace]].

## Navigation

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Overview|Overview]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Revision|Revision]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Interview-Prep|Supplementary interview preparation]]
