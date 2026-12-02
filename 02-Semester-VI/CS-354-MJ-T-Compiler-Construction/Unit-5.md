---
title: "Code Generation and Optimization"
subject: "Compiler Construction"
subject_code: "CS-354-MJ-T"
semester: VI
unit: 5
hours: 3
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, compiler-construction, code-generation]
---

# Chapter 5 — Code Generation and Optimization

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Overview|Overview]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Syllabus|Syllabus]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4|Previous]]

## Chapter Overview

After parsing and meaning checks, a compiler still needs an executable representation. This three-hour chapter follows one arithmetic expression from tree to intermediate code to target-like instructions, then asks which calculations can safely be simplified. The official scope is SPPU PDF p. 61, sections 5.1–5.4.

## Why Do We Need This Chapter?

Suppose the source says `x = (a + b) * c`. A machine does not execute that sentence directly. It needs a sequence of instructions and places to keep partial results. The compiler also should avoid repeated work when it can prove a change preserves the program's observable behavior.

## Learning Objectives and Prerequisite Revision

You should be able to compile an expression in evaluation order, track where operand values live, write postfix/triples/quadruples/tree representations, and justify each official optimization. Revise [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1|expression trees]] and [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2|compiler phases]] first. In the examples below, `a`, `b`, `c` and `x` are variables; `t1`, `t2` are temporary values. The imaginary target has `LOAD`, `ADD`, `MUL` and `STORE` instructions and registers `R1`, `R2`—these instructions are teaching notation, not a real processor ISA.

## Official Syllabus Checklist

- [ ] 5.1 Compilation of expression
- [ ] 5.2 Operand and register descriptors with example
- [ ] 5.3 Postfix, triples, quadruples, expression trees
- [ ] 5.4 Optimizing transformations, compile-time evaluation, common subexpression elimination, dead code elimination, frequency reduction, strength reduction

## 5.1 Compilation of expression

An expression compiler must preserve the order and grouping required by the language. Parse `x = (a + b) * c` into a tree whose assignment root has multiplication on its right, with addition as multiplication's left child. A postorder walk evaluates children before their parent:

```text
 node:  t1 = a + b
* node:  t2 = t1 * c
= node:  x  = t2
```

One possible target-like translation is:

```text
LOAD R1, a       ; R1 now contains a
ADD  R1, b       ; R1 now contains a+b
MUL  R1, c       ; R1 now contains (a+b)*c
STORE x, R1      ; write final value to x
```

The input is a correctly parsed expression tree and the output is a sequence of target instructions. Actual code generation must additionally respect the target machine's instruction set, calling convention, data types and overflow semantics. For a harder example, `x = (a+b)*(c-d)`, evaluate each child into a register: `R1 ← a+b`, `R2 ← c-d`, then `R1 ← R1*R2`, then store. This order avoids overwriting either child before multiplication.

## 5.2 Concepts of operand descriptors and register descriptors with example

A compiler must know **where each current value is**. The syllabus says “operand descriptor”; compiler texts often call the variable-location record an *address descriptor*. Here an operand descriptor records locations holding the current value of a named operand (memory, a register, or both). A register descriptor records which operand value or values a register currently holds. These are compiler bookkeeping structures, not runtime objects visible to the source program.

| After instruction | Operand descriptor for `a` | Operand descriptor for `t1` | Register descriptor `R1` |
|---|---|---|---|
| Before `LOAD R1,a` | memory `a` | — | empty |
| After `LOAD R1,a` | memory `a`, `R1` | — | `a` |
| After `ADD R1,b` and defining `t1=a+b` | memory `a` | `R1` | `t1` |
| After `STORE t1,R1` | memory `a` | memory `t1`, `R1` | `t1` |

The `ADD` overwrites R1, so R1 no longer contains `a`; failing to update both descriptors could make a later use of `a` read the wrong value. If `t1` is only a temporary and will be used immediately, storing it to memory may be unnecessary. That choice depends on whether its register will be reused and whether another path needs the value.

## 5.3 Intermediate code for expressions

### 5.3.1 Postfix notations

Postfix places an operator after its operands: `(a+b)*c` becomes `a b + c *`. A stack evaluator pushes `a`, pushes `b`, pops both for `+` and pushes their sum, then pushes `c`, pops two values for `*`, and leaves the answer. Parentheses disappear because operand order is explicit. To convert infix with an operator stack, output operands immediately; push `(`; on `)` pop until `(`; for a left-associative operator pop operators of **greater or equal** precedence before pushing it. For right-associative exponentiation, pop only strictly greater precedence. Check `a+b*c`: `a b c * +`.

### 5.3.2 Triples

A triple is `(operator, argument1, argument2)`. A row number identifies the result instead of a named temporary. For `x=(a+b)*c`:

| Row | Operator | Argument 1 | Argument 2 | Meaning |
|---:|---|---|---|---|
| 0 | `+` | `a` | `b` | `(0)=a+b` |
| 1 | `*` | `(0)` | `c` | `(1)=(0)*c` |
| 2 | `=` | `x` | `(1)` | assign result to `x` |

The assignment row's argument convention is stated explicitly: destination first, source second. Moving row 0 would require fixing references to `(0)`.

### 5.3.3 Quadruples

A quadruple is `(operator, argument1, argument2, result)`. The same expression becomes:

| Row | Operator | Argument 1 | Argument 2 | Result |
|---:|---|---|---|---|
| 0 | `+` | `a` | `b` | `t1` |
| 1 | `*` | `t1` | `c` | `t2` |
| 2 | `=` | `t2` | — | `x` |

Named results make dependencies clear if instructions are rearranged. Do not confuse a triple's row number with a source-level array index.

### 5.3.4 Expression trees

An expression tree represents grouping. For `(a+b)*c`, root `*` has left child `+` with leaves `a`,`b`, and right leaf `c`:

```text
       *
      / \
     +   c
    / \
   a   b
```

The tree is not the same as `a+(b*c)`, whose root would be `+`. A postorder traversal yields `a b + c *`; generating one temporary per internal node yields the quadruples above. Parentheses affect tree shape but need not appear as nodes.

## 5.4 Code Optimization

### 5.4.1 Optimizing transformations

An optimization changes code while preserving its observable behavior under the language's rules. The compiler needs evidence about values, side effects, control flow, types and overflow; visual similarity is insufficient. The following transformations are prescribed by the syllabus.

### 5.4.2 Compile time evaluation

If operands are known constants and the operation is safe to evaluate at compile time, replace `t = 6 * 7` with `t = 42`. This is often called *constant folding*. Do not fold an operation whose runtime behavior can differ under language rules, such as a division by zero or an operation with relevant overflow or exceptions.

### 5.4.3 Elimination of common sub expressions

In `t1=a+b; t2=a+b; x=t1*t2`, the second addition is redundant if neither `a` nor `b` changes between the two instructions and the expression has no side effects. Replace `t2=a+b` by `t2=t1` (or use `t1` directly). If an intervening instruction assigns `a`, reuse is wrong. A *common subexpression* is therefore not just textually identical—it must compute the same value at that program point.

### 5.4.4 Dead code elimination

If `t=10` is overwritten by `t=20` before any read of `t`, and the first assignment has no observable side effect, remove `t=10`. For a live output variable, a seemingly unused assignment may still matter outside the current block. Dataflow or liveness analysis helps establish that its value cannot be used.

### 5.4.5 Frequency reduction

Reduce how often an invariant computation runs. If a loop repeatedly uses `rate * 60` and `rate` does not change during the loop, a compiler may calculate a private temporary once and reuse it. This is also called loop-invariant code motion. The source operation must be safe to execute on every path to the loop, or the compiler must guard the hoisted computation so it runs only when the loop would run. Even if multiplication cannot throw, moving `k = rate * 60` before a zero-iteration loop is wrong when `k` is visible afterward: the original loop would not have assigned `k`. Check both the computation and the *assignment's observable effects*.

### 5.4.6 Strength reduction

Replace an expensive repeated operation with a cheaper one when semantics allow it. For an index sequence `address = base + i*4` as `i` increases by one each iteration, maintain `address` by adding 4 after each iteration instead of multiplying each time. With `base=100` and `i=0,1,2`, the original addresses are `100,104,108`; initializing a private pointer to `100` and adding 4 **between** iterations produces the same sequence. An extra increment before the first use would incorrectly start at `104`. Check overflow, pointer rules and whether `base` changes; these conditions depend on the language and target. Whether this is faster on a real processor is target dependent; mathematical equivalence alone is not a performance measurement.

## Solved Examples and Problem-Solving

For `x=(a+b)*(a+b)`, unoptimized quadruples are `t1=a+b; t2=a+b; t3=t1*t2; x=t3`. If `a` and `b` are stable, remove the second addition and use `t3=t1*t1`. The computed result is unchanged because both original additions had the same operands and no intervening writes. A counterexample is `t1=a+b; a=0; t2=a+b`: `t2=t1` would be incorrect. For independent practice, write postfix, triples and quadruples for `y=(p-q)*r+s`, then identify any common subexpression. Answer check: postfix `p q - r * s +`; no repeated subexpression occurs.

> [!question]- Check the independent representation problem
> A postorder tree has root `+`; its left child is `*`, whose left child is `-` with leaves `p,q` and whose right child is `r`; the root's right child is `s`. Postfix is `p q - r * s +`. Triples, using destination-first assignment as in 5.3.2: `(0) (-,p,q)`, `(1) (*,(0),r)`, `(2) (+,(1),s)`, `(3) (=,y,(2))`. Quadruples, using result as destination: `(-,p,q,t1)`, `(*,t1,r,t2)`, `(+,t2,s,t3)`, `(=,t3,—,y)`. There is no identical repeated computation to eliminate.

## Practical Application and Common Mistakes

A compiler backend and an optimizing build tool use these ideas, but this course does not require a full backend implementation. Common errors: reversing operands for subtraction in postfix evaluation; using the triple assignment convention without stating it; keeping a stale register descriptor after overwriting a register; eliminating a computation with side effects; and moving a potentially failing operation outside a loop without checking whether the loop runs.

## Examination Preparation and Active Recall

Practice producing all four intermediate representations from one expression, then justify each optimization by naming the exact condition that makes it safe. Explain the distinction between an operand-location descriptor and a register descriptor. No previous-year paper or mark probability has been verified for this syllabus.

1. Why must R1 stop listing `a` after `ADD R1,b`?
2. What changes in a triple if its producing row is moved?
3. Give a case where an apparent common subexpression cannot be reused.
4. Why can moving a calculation out of a loop change behavior when the loop executes zero times?

## Quick Revision and Mastery Checklist

Tree gives grouping; postfix gives evaluation order; triples refer to results by row; quadruples name results. Descriptors track current locations. Optimization needs a correctness argument, not just fewer instructions.

- [ ] I can translate a new expression through tree, postfix, triples and quadruples.
- [ ] I can update descriptors after each target instruction.
- [ ] I can justify or reject all five named optimization examples with a counterexample when unsafe.

## References and Navigation

- SPPU syllabus PDF, p. 61.
- Aho, Sethi and Ullman, *Compilers: Principles, Techniques, and Tools* (official reference).
- [LLVM loop terminology and code-motion safety](https://llvm.org/docs/LoopTerminology.html) (technical cross-check for zero-iteration loops and guarded hoisting).
- [[08-Resources/Compiler-Construction-Extended-Optimization|Supplementary extended optimization]] — preserved from the previous draft; accuracy review pending.

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4|Previous chapter]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Revision|Revision]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Important-Questions|Practice questions]]
