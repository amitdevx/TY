---
title: "Compiler Construction — extended optimization"
subject_code: "CS-354-MJ-T"
semester: VI
type: supplementary-note
content_status: unreviewed
study_status: not-started
tags: [semester-vi, compiler-construction, supplementary]
---

# Compiler Construction — extended optimization (supplementary)

> [!warning] Scope and verification
> Preserved from the previous Unit 5 draft. Basic blocks, flow graphs, DAG construction, extended loop and peephole optimizations are beyond the specifically enumerated three-hour Chapter 5 topics in the SPPU PDF p. 61. The examples below have not completed a technical accuracy review. Study the official [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5|Chapter 5]] first.

## Basic Blocks and Flow Graphs

### 5.2.1 What is a Basic Block?

A ==basic block== is a maximal sequence of consecutive three-address instructions such that:
- Control enters only at the beginning (first instruction)
- Control leaves only at the end (last instruction)
- No jumps into or out of the middle

Basic blocks are the fundamental unit for local optimization.

### 5.2.2 Algorithm to Partition 3AC into Basic Blocks

**Step 1: Identify leaders.** A leader is the first instruction of a basic block. The following are leaders:
- The first instruction of the program
- Any instruction that is the target of a conditional or unconditional jump
- Any instruction that immediately follows a conditional or unconditional jump

**Step 2: Form basic blocks.** Each leader starts a new basic block. A basic block consists of the leader and all instructions up to (but not including) the next leader.

**Example:** Partition the following 3AC for computing `sum = 1 + 2 + ... + 100`:

```
(1)  i = 1
(2)  s = 0
(3)  t1 = i <= 100      <- L1 (target of jump from (7))
(4)  if t1 = false goto L2
(5)  s = s + i
(6)  i = i + 1
(7)  goto L1            <- (3) is target
(8)  ...                <- L2 (target of jump from (4))
```

Leaders: (1) - first instruction, (3) - target of goto L1, (8) - target of goto L2, and (5) follows conditional jump.

| Basic Block | Instructions |
|-------------|-------------|
| B1 | (1), (2) |
| B2 | (3), (4) |
| B3 | (5), (6), (7) |
| B4 | (8), ... |

### 5.2.3 Flow Graph

A ==flow graph== (control flow graph) is a directed graph where:
- Each node is a basic block
- Directed edges represent possible control flow transfers

```mermaid
graph TD
    Entry --> B1
    B1 --> B2
    B2 -->|"t1 = true"| B3
    B2 -->|"t1 = false"| B4
    B3 --> B2
    B4 --> Exit

    style B1 fill:#f0f0f0
    style B2 fill:#f0f0f0
    style B3 fill:#f0f0f0
    style B4 fill:#f0f0f0
```

---

## Directed Acyclic Graph (DAG) for Basic Blocks

### 5.3.1 What is a DAG?

A ==Directed Acyclic Graph (DAG)== is a data structure used to represent the computations in a basic block. It:
- Has leaf nodes for variables and constants (inputs)
- Has interior nodes for operations
- Shares nodes for common subexpressions (CSE detection)
- Has labels on nodes representing the variables that hold that value

### 5.3.2 DAG Construction Algorithm

For each instruction `a = b op c` (or `a = op b`):
1. If node for `b` does not exist, create a leaf for `b`
2. If node for `c` does not exist, create a leaf for `c`
3. If a node `n` with operation `op` and children for `b` and `c` already exists, set `n` as the node for `a` (CSE detected)
4. Otherwise, create a new internal node with `op`, children `b` and `c`
5. Remove `a` from the label of any previous node; add `a` as a label to node `n`

**Worked Example:** Build a DAG for:

```
t1 = a + b
t2 = a + b    (CSE - same as t1)
t3 = t1 * t2
a  = t3
```

```mermaid
graph TD
    N1["+ (t1, t2)"] --> La[a]
    N1 --> Lb[b]
    N2["* (t3, a)"] --> N1
    N2 --> N1
```

The key observation is that `a + b` is computed only once. The node for `+` is shared by both `t1` and `t2`. This is ==Common Sub-expression Elimination (CSE)==.

**Worked Example:** DAG for `a + a * (b - c) + (b - c) * d`

```
t1 = b - c
t2 = a * t1
t3 = a + t2
t4 = b - c     (= t1, CSE)
t5 = t4 * d    (= t1 * d)
t6 = t3 + t5
```

In the DAG, the node for `b - c` is shared between t1 and t4.

```mermaid
graph TD
    Sub["- (t1, t4)"] --> Nb[b]
    Sub --> Nc[c]
    Mul1["* (t2)"] --> Na[a]
    Mul1 --> Sub
    Add1["+ (t3)"] --> Na
    Add1 --> Mul1
    Mul2["* (t5)"] --> Sub
    Mul2 --> Nd[d]
    Add2["+ (t6)"] --> Add1
    Add2 --> Mul2
```

---

## Extended Optimization Topics

### 5.4.1 Classification of Optimizations

```mermaid
graph LR
    A[Code Optimization] --> B[Machine-Independent]
    A --> C[Machine-Dependent]
    B --> D[Local Optimization<br/>Within a basic block]
    B --> E[Global Optimization<br/>Across basic blocks]
    E --> F[Intra-procedural]
    E --> G[Inter-procedural]
    C --> H[Register<br/>Allocation]
    C --> I[Instruction<br/>Selection]
    C --> J[Peephole<br/>Optimization]
```

> [!note] When to Optimize
> Optimizations can be applied at multiple stages: at the IR level (machine-independent) and at the target code level (machine-dependent). Machine-independent optimizations offer the best portability.

### 5.4.2 Local Optimizations (Within a Basic Block)

#### Constant Folding

==Constant folding== evaluates constant expressions at compile time rather than at run time.

```
Before:           After:
t1 = 2 * 3        t1 = 6
t2 = t1 + 4       t2 = 10
```

#### Constant Propagation

If a variable is assigned a constant value, replace all subsequent uses of that variable with the constant value.

```
Before:           After:
x = 5             x = 5
y = x + 3         y = 5 + 3   → y = 8 (combined with folding)
```

#### Common Subexpression Elimination (CSE)

==CSE== detects expressions that have already been computed and whose operands have not changed, and replaces subsequent computations with the previously computed value.

```
Before:                    After:
t1 = a + b                 t1 = a + b
t2 = a + b                 t2 = t1        (t2 = t1, same computation)
t3 = t1 * t2               t3 = t1 * t1
```

Using a DAG automatically detects CSEs.

#### Dead Code Elimination

==Dead code== is code that computes values that are never subsequently used. It can be safely removed.

```
Before:           After:
x = 5             x = 5
y = x + 1         y = x + 1
x = 10            x = 10    (x = 5 is dead because x is redefined before use)
                  (y = x + 1 might be dead if y is never used)
```

#### Algebraic Simplification

Apply mathematical identities to simplify expressions.

```
x = x + 0     →  (eliminate - identity for addition)
x = x * 1     →  (eliminate - identity for multiplication)
x = x * 0     →  x = 0
x = x ^ 2     →  x = x * x  (avoid pow() call)
x = 2 * y     →  x = y + y  (strength reduction)
```

### 5.4.3 Loop Optimization

Loops are the most important target for optimization because a small improvement inside a loop that executes 10,000 times yields a 10,000x return.

#### Loop Invariant Code Motion (Frequency Reduction)

==Loop invariant code== is code inside a loop whose result does not change from one iteration to the next. It can be moved to the pre-header (a block just before the loop entry).

```c
// Before optimization
for (int i = 0; i < n; i++) {
    int limit = max_size * scale;   // loop invariant - same every iteration
    a[i] = a[i] + limit;
}

// After optimization (code hoisted out of loop)
int limit = max_size * scale;       // moved to pre-header
for (int i = 0; i < n; i++) {
    a[i] = a[i] + limit;
}
```

**Conditions for code motion:** An expression `e` is loop invariant if all its operands are:
- Constants, or
- Variables with only one reaching definition, which is itself outside the loop

#### Strength Reduction

==Strength reduction== replaces an expensive operation with a cheaper equivalent operation. The classic example is replacing multiplication inside a loop with repeated addition.

```c
// Before: multiplication each iteration
for (int i = 0; i < n; i++) {
    int val = i * 4;   // multiplication
    a[val] = 0;
}

// After: addition each iteration (cheaper)
int val = 0;
for (int i = 0; i < n; i++) {
    a[val] = 0;
    val = val + 4;     // addition replaces multiplication
}
```

| Before | After (Strength Reduction) |
|--------|--------------------------|
| `x = y ^ 2` | `x = y * y` |
| `x = i * constant` | `x = x + constant` (in loop) |
| `x = 2 * y` | `x = y + y` |
| `x = y / 2` | `x = y >> 1` (right shift, for powers of 2) |

#### Induction Variable Elimination

An ==induction variable== is a variable whose value changes by a fixed amount each time the loop body executes. After strength reduction, derived induction variables may become usable directly, allowing the original induction variable to be eliminated if it is only used in the loop test.

```
Before strength reduction:
  i: 0, 1, 2, 3, ...     (basic induction variable)
  val = i * 4: 0, 4, 8, 12, ...  (derived)

After strength reduction:
  val: 0, 4, 8, 12, ...
  i: only used in test (i < n)

If we can express the test in terms of val (val < n*4),
we can eliminate i entirely.
```

### 5.4.4 Peephole Optimization

==Peephole optimization== is a local, machine-dependent optimization. It examines a small sliding window (the "peephole") of generated target code and replaces inefficient instruction sequences with better ones.

**Common peephole optimizations:**

1. **Redundant load/store elimination:**
```asm
STORE R0, x       ; Store R0 into x
LOAD  R0, x       ; Immediately load x back into R0 (redundant!)
; After: STORE R0, x   (remove the LOAD)
```

2. **Unreachable code elimination:**
```
goto L
x = 1             ; Never reached - remove this
L: ...
```

3. **Flow of control optimization (jump-to-jump):**
```
Before:           After:
goto L1           goto L2
...
L1: goto L2
```

4. **Algebraic simplifications:**
```
x = x + 0  →  remove
x = x * 1  →  remove
```

5. **Use of machine idioms:**
```
x = x + 1  →  INC x   (single increment instruction, faster)
x = x - 1  →  DEC x
```

---
