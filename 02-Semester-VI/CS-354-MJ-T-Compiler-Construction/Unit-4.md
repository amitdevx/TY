---
title: "Syntax Analysis (Parser)"
subject: "Compiler Construction"
subject_code: "CS-354-MJ-T"
semester: VI
unit: 4
hours: 12
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, compiler-construction, parsing]
---

# Chapter 4 — Syntax Analysis (Parser)

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Overview|Overview]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Syllabus|Syllabus]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3|Previous]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5|Next]]

## Chapter Overview

A lexer can turn `total + 3` into tokens, but it cannot decide whether those tokens form a valid expression. A **parser** checks token order against a context-free grammar, reports syntax errors, and builds a structural representation. This chapter constructs parsers in both directions: from the grammar's start symbol down to tokens, and from tokens up to the start symbol.

## Why Do We Need This Chapter?

The token sequence `id + * id` contains individually valid tokens, yet no expression grammar should accept it. Parsing supplies the missing structural check. The structure also decides whether `id + id * id` means `(id + id) * id` or `id + (id * id)`. Revisit [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1|Chapter 1]] for grammars, derivations and ambiguity, and [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3|Chapter 3]] for tokens.

## Learning Objectives

After this chapter you should be able to remove left recursion and common prefixes; compute FIRST and FOLLOW; build and use an LL(1) table; trace shift-reduce parsing; construct LR(0) and LR(1) item sets, SLR/CLR/LALR tables, and explain operator precedence decisions.

## Prerequisite Revision

A production $A\to\alpha$ replaces non-terminal $A$ by a sequence $\alpha$. $\varepsilon$ means an empty sequence; `$` marks the end of input, not a grammar token. A leftmost derivation always expands the leftmost non-terminal; bottom-up parsing reconstructs a rightmost derivation in reverse. A **nullable** symbol can derive $\varepsilon$.

## Official Syllabus Checklist

- [ ] 4.1 Parser definition and top-down/bottom-up types
- [ ] 4.2 Backtracking, direct/indirect left recursion, left factoring
- [ ] 4.3 Recursive descent definition, procedures and examples
- [ ] 4.4 FIRST and FOLLOW definitions, rules and examples
- [ ] 4.5 Predictive LL(1) model, table, implementation and examples
- [ ] 4.6 Bottom-up definition, examples and types
- [ ] 4.7 Shift-reduce stack, four actions and traces
- [ ] 4.8 LR components, SLR(1), CLR, LALR, comparison and examples
- [ ] 4.9 Operator precedence, associativity and example

## 4.1 Introduction to Parser

### 4.1.1 Definition of Parser

Input is a token stream and a grammar. Output is a parse tree or a syntax error; many practical parsers construct a more compact abstract syntax tree. The parser does not prove that names are declared or types match: those are later semantic checks.

### 4.1.2 Types of Parsers

The two broad types differ by the direction in which they construct the derivation. Both must obey the same grammar.

#### 4.1.2.1 Top-Down Parsers

Top-down parsing starts at the grammar's start symbol and predicts productions until the leaves match the input. For `S → a S b | ε`, it chooses a rule for `S`, then checks the predicted terminals. Section 4.2 explains how backtracking or lookahead makes that choice.

#### 4.1.2.2 Bottom-Up Parsers

Bottom-up parsing starts with input tokens and combines recognized right-hand sides into non-terminals. For the same grammar, it recognizes a completed `a S b` handle before reducing it to `S`. Sections 4.6–4.8 show how a stack and parser states choose valid reductions.

## 4.2 Top-Down Parsers

### 4.2.1 Backtracking: Method and Problems

Consider `S → a b | a c` with input `a c`. A naive parser chooses `a b`, consumes `a`, discovers `c` instead of `b`, restores the input position, and tries `a c`. Backtracking therefore needs a saved input position and a way to undo partial parse-tree work. It may revisit the same prefix repeatedly. With one lookahead token, both alternatives start with `a`; the parser cannot choose yet. Left factoring below postpones that choice.

### 4.2.2 Drawbacks of Top-Down Parsing with Backtracking

Backtracking complicates error reporting and can cause excessive repeated work; left recursion can cause nontermination before any input is consumed. Predictive parsing removes guessing when the grammar is LL(1). A grammar with a table conflict cannot simply be declared LL(1): it may need a transformation, more lookahead or another parser family.

### 4.2.3 Left Recursion

#### 4.2.3.1 Direct Left Recursion

Direct left recursion is visible in `A → A α | β`. A recursive procedure for `A` calls itself before reading a token. When $\beta$ alternatives do not begin with $A$, transform it to `A → β A'` and `A' → α A' | ε`. For example:

```text
E  → E + T | T              original
E  → T E'                   transformed
E' → + T E' | ε
```

The transformed grammar recognizes a `T` followed by zero or more `+ T` groups. For `id + id`, `E ⇒ T E' ⇒ id E' ⇒ id + T E' ⇒ id + id E' ⇒ id + id`. The language is preserved, but the parse-tree shape changes; a compiler can build a left-associative expression tree while looping over the `+ T` groups.

#### 4.2.3.2 Indirect Left Recursion

Indirect left recursion crosses non-terminals. For `A → B a | c` and `B → A b | d`, substituting `B` into the first rule reveals a direct cycle. The general algorithm orders non-terminals $A_1,\ldots,A_n$; for each $A_i$, substitute every leading $A_j$ with $j<i$, then remove direct left recursion in $A_i$. Check that every recursive call consumes input before it can recur.

#### 4.2.3.3 Examples

Carry out that substitution: `A → A b a | d a | c`. Now eliminate direct recursion: `A → d a A' | c A'` and `A' → b a A' | ε`. Keep `B → A b | d`, with the **transformed** `A`; expanding `B` through `A` begins with `d` or `c`, so the indirect left-recursive cycle is gone. For example, original `A ⇒ B a ⇒ A b a ⇒ c b a`, while transformed `A ⇒ c A' ⇒ c b a A' ⇒ c b a`. The derivation checks that one nontrivial string remains accepted.

The general ordered algorithm can make this exact substitution by ordering `B` before `A`. Its ordering is a bookkeeping choice, not part of the language. As another exercise, take `A→B c|d` and `B→A e|f`. Replacing `B` in `A` gives `A→A e c|f c|d`; eliminating the direct recursion gives `A→f c A'|d A'`, `A'→e c A'|ε`. The original derivation `A⇒B c⇒A e c⇒d e c` and the new `A⇒d A'⇒d e c A'⇒d e c` both produce `dec`. A single accepted string checks this example but does not, by itself, prove language equivalence; the transformation rule accounts for all repetitions of `ec`.

### 4.2.4 Left Factoring

#### 4.2.4.1 Need for Left Factoring

In `S → a b | a c`, the parser sees `a` but cannot choose the branch with one token of lookahead. Left factoring delays the decision until the differing token is visible. The general rule is `A → α β₁ | α β₂` becomes `A → α A'`, `A' → β₁ | β₂`; it does not remove ambiguity or left recursion by itself.

#### 4.2.4.2 Examples

Factor the shared `a`: `S → a X`, `X → b | c`. For input `ac`, choose `S → a X`, consume `a`, then choose `X → c`; for `ab`, choose `X → b`. Both grammars derive exactly `ab` and `ac`. Practice: factor `S → if E then S else S | if E then S`; the dangling-else ambiguity remains and needs a separate rule.

If one alternative is exactly the shared prefix, the remainder is empty. For `A→a b|a c|a`, factor to `A→a X`, `X→b|c|ε`. This grammar accepts `a`, `ab` and `ac` and rejects `ad`. Omitting `X→ε` silently loses the valid string `a`.

## 4.3 Recursive Descent Parsing

### 4.3.1 Definition

Write one procedure per non-terminal. Each procedure checks the next token and calls other procedures in the order of a selected production. A **predictive** recursive-descent parser chooses with lookahead and does not backtrack; a general recursive-descent parser may backtrack.

### 4.3.2 Implementation Using Recursive Procedures

Here is an executable Python 3 example for the factored grammar `S → a X`, `X → b | c`. It accepts token lists such as `['a', 'c']`; no installation is needed.

```python
def parse(tokens):
    position = 0

    def take(expected):
        nonlocal position
        actual = tokens[position] if position < len(tokens) else '$'
        if actual != expected:
            raise SyntaxError(f"expected {expected}, found {actual} at {position}")
        position += 1

    def X():
        actual = tokens[position] if position < len(tokens) else '$'
        if actual == 'b':
            take('b')
        elif actual == 'c':
            take('c')
        else:
            raise SyntaxError(f"expected b or c, found {actual}")

    def S():
        take('a')
        X()

    S()
    if position != len(tokens):
        raise SyntaxError(f"unexpected extra token {tokens[position]}")
    return True

print(parse(['a', 'c']))  # True
```

`S()` consumes `a`; `X()` reads one lookahead and consumes `b` or `c`; the final check rejects a valid prefix followed by junk. The code was executed with `['a','b']` and `['a','c']` accepted, and `['a']`, `['a','d']`, `['a','b','c']` rejected (five checks, 2026-12-01). Try a new token list yourself before looking at its result.

### 4.3.3 Example

For `a c`, call sequence is `S → take(a) → X → take(c) → end`; for `a d`, failure occurs inside `X` at position 1. Compare this with the backtracking version: factoring makes the decision at exactly the point where the alternatives differ.

## 4.4 FIRST and FOLLOW

### 4.4.1 FIRST Set

$\operatorname{FIRST}(\alpha)$ contains terminals that may begin a string derived from sequence $\alpha$; it also contains $\varepsilon$ if $\alpha$ can become empty. For a terminal $a$, FIRST$(a)=\{a\}$. FIRST$(\varepsilon)=\{\varepsilon\}$.

### 4.4.2 FOLLOW Set

$\operatorname{FOLLOW}(A)$ contains terminals that can immediately follow non-terminal $A$ in some sentential form. Put `$` in FOLLOW of the start symbol. $\varepsilon$ is **never** a FOLLOW member.

### 4.4.3 Rules

FIRST and FOLLOW are computed as least fixed points: start with known terminals and keep adding consequences of productions until no set changes. Neither rule permits deleting an already established terminal.

**FIRST rule:** Examine a right-hand side left to right. Add FIRST of each symbol except $\varepsilon$; continue only if that symbol is nullable; add $\varepsilon$ only if every symbol is nullable. Repeatedly union the results into the left-hand side until no set changes.

**FOLLOW rule:** For every occurrence $A\to\alpha B\beta$, add FIRST$(\beta)\setminus\{\varepsilon\}$ to FOLLOW$(B)$. If $\beta$ is empty or nullable, add FOLLOW$(A)$ to FOLLOW$(B)$. Repeat to a fixed point.

### 4.4.4 Examples

Use this LL(1) expression grammar (the apostrophe is part of a non-terminal name):

```text
E  → T E'
E' → + T E' | ε
T  → F T'
T' → * F T' | ε
F  → ( E ) | id
```

Start with `F`: FIRST$(F)=\{(,id\}$. Then FIRST$(T')=\{*,\varepsilon\}$ and FIRST$(E')=\{+,\varepsilon\}$. Since `F` is not nullable, FIRST$(T)=\{(,id\}$; since `T` is not nullable, FIRST$(E)=\{(,id\}$. This also checks the sequence rule: FIRST$(T E')$ is FIRST$(T)$, not FIRST$(T)\cup\{+\}$.

1. Start: FOLLOW$(E)=\{\$\}$; `F → ( E )` adds `)` to FOLLOW$(E)$, giving `$`, `)`.
2. `E → T E'`: FOLLOW$(T)$ gets `+` from FIRST$(E')$; since `E'` is nullable it also gets FOLLOW$(E)=\{\$,)\}$. FOLLOW$(E')$ gets FOLLOW$(E)$.
3. `T → F T'`: FOLLOW$(F)$ gets `*` from FIRST$(T')$; since `T'` is nullable it also gets FOLLOW$(T)=\{+,\$, )\}$. FOLLOW$(T')$ gets FOLLOW$(T)$.
4. `E' → + T E'` and `T' → * F T'` propagate the same FOLLOW sets to `T` and `F`; a second pass adds nothing.

| Non-terminal | FIRST | FOLLOW |
|---|---|---|
| `E` | `id`, `(` | `$`, `)` |
| `E'` | `+`, `ε` | `$`, `)` |
| `T` | `id`, `(` | `+`, `$`, `)` |
| `T'` | `*`, `ε` | `+`, `$`, `)` |
| `F` | `id`, `(` | `*`, `+`, `$`, `)` |

Check the nullable case separately with `A → B C`, `B → ε | b`, `C → ε | c`: FIRST$(A)=\{b,c,\varepsilon\}$, because `c` can start when `B` vanishes, and the whole sequence can vanish. Practice: compute FOLLOW$(B)$ and FOLLOW$(C)$ when `A` is the start symbol. Answer: FOLLOW$(B)=\{c,\$\}$ and FOLLOW$(C)=\{\$\}$.

## 4.5 Predictive Parser (LL(1) Parser)

### 4.5.1 Definition

`LL(1)` means scan input **L**eft to right, construct a **L**eftmost derivation, and choose each production using **1** lookahead token. A table $M[A,a]$ selects a production for non-terminal $A$ and lookahead $a$.

### 4.5.2 Model

The predictive parser has an input buffer ending in `$`, a stack initially `$ E` (top on the right), and the table. At each step it compares stack top with lookahead. Empty cells mean syntax error; two productions in one cell mean an LL(1) conflict. This separation matters: the table is constructed from the grammar, while the stack represents this particular input's progress.

### 4.5.3 Implementation

For every $A\to\alpha$, place it in $M[A,a]$ for each $a\in\operatorname{FIRST}(\alpha)\setminus\{\varepsilon\}$. If $\varepsilon\in\operatorname{FIRST}(\alpha)$, place it in every $M[A,b]$ for $b\in\operatorname{FOLLOW}(A)$. For the expression grammar above, this yields every nonempty cell below; `—` means error.

| Stack non-terminal | `id` | `+` | `*` | `(` | `)` | `$` |
|---|---|---|---|---|---|---|
| `E` | `E→T E'` | — | — | `E→T E'` | — | — |
| `E'` | — | `E'→+ T E'` | — | — | `E'→ε` | `E'→ε` |
| `T` | `T→F T'` | — | — | `T→F T'` | — | — |
| `T'` | — | `T'→ε` | `T'→* F T'` | — | `T'→ε` | `T'→ε` |
| `F` | `F→id` | — | — | `F→( E )` | — | — |

For example, `M[T',+]` is the epsilon production because `T'` is nullable and `+ ∈ FOLLOW(T')`; `M[T',*]` comes from FIRST(`* F T'`). Every cell contains at most one production, so **this grammar** is LL(1). That does not prove all expression grammars are LL(1).

The table-driven implementation inspects stack top $X$ and lookahead $a$. If both are `$`, accept. If $X$ is a terminal, require $X=a$ and consume it. If $X$ is a non-terminal, fetch $M[X,a]$; on a production $X\to Y_1\ldots Y_n$, pop $X$ and push $Y_n,\ldots,Y_1$ (push nothing for $\varepsilon$). An empty or multiply filled cell is an error. A list can hold the stack and an index can point into the token input. This algorithm uses the table constructed above; the next subsection traces its execution.

**Supplementary contrast — a genuine LL(1) conflict.** For `S→a b|a c`, FIRST of each right-hand side is `{a}`, so both productions must be entered in `M[S,a]`. A single lookahead `a` cannot distinguish them. The grammar is simple and unambiguous, yet this *grammar* is not LL(1). Factoring it to `S→a X`, `X→b|c` preserves `ab` and `ac`; now `M[S,a]` has one choice, while `M[X,b]` and `M[X,c]` differ. A table conflict is a precise diagnosis, not permission to choose whichever production seems plausible.

### 4.5.4 Examples

Trace `id + id * id $`; stack top is at the **right**:

| Step | Stack before action | Remaining input | Action |
|---:|---|---|---|
| 1 | `$ E` | `id + id * id $` | `E→T E'` |
| 2 | `$ E' T` | `id + id * id $` | `T→F T'` |
| 3 | `$ E' T' F` | `id + id * id $` | `F→id` |
| 4 | `$ E' T' id` | `id + id * id $` | match `id` |
| 5 | `$ E' T'` | `+ id * id $` | `T'→ε` |
| 6 | `$ E'` | `+ id * id $` | `E'→+ T E'` |
| 7 | `$ E' T +` | `+ id * id $` | match `+` |
| 8 | `$ E' T` | `id * id $` | `T→F T'` |
| 9 | `$ E' T' F` | `id * id $` | `F→id` |
| 10 | `$ E' T' id` | `id * id $` | match `id` |
| 11 | `$ E' T'` | `* id $` | `T'→* F T'` |
| 12 | `$ E' T' F *` | `* id $` | match `*` |
| 13 | `$ E' T' F` | `id $` | `F→id` |
| 14 | `$ E' T' id` | `id $` | match `id` |
| 15 | `$ E' T'` | `$` | `T'→ε` |
| 16 | `$ E'` | `$` | `E'→ε` |
| 17 | `$` | `$` | accept |

At `+`, the parser finishes `T'`; at `*`, it stays inside `T'`. That is how the grammar enforces multiplication precedence. An input `id + * id` fails at `M[T,*]`.

## 4.6 Bottom-Up Parsers

### 4.6.1 Definition

A bottom-up parser repeatedly recognizes a **handle**: a substring matching the right-hand side of a production at the correct point in a reverse rightmost derivation. Reducing any matching substring at any time is unsafe; a parser must know which reduction is valid in the current state.

### 4.6.2 Examples of Bottom-Up Parser Implementation

With `S→C C`, `C→c C | d`, the input `c d d` reduces the first `d` to `C`, then `c C` to `C`, the second `d` to `C`, and finally `C C` to `S`. Read the complete stack and state traces in 4.7.3 and 4.8.2.1. The grammar is small enough to show every item and table entry, so its reductions can be checked rather than guessed.

### 4.6.3 Types

#### 4.6.3.1 Shift-Reduce Parsing

Shift-reduce describes the stack operations: read a token onto the stack, or replace a valid handle by a non-terminal. Section 4.7 shows the complete trace.

#### 4.6.3.2 LR Parsers (SLR, CLR, LALR)

LR parsers select shifts and reductions with item states and ACTION/GOTO tables. SLR, CLR and LALR differ primarily in how they derive and combine reduction lookaheads; section 4.8 constructs all three for one grammar.

#### 4.6.3.3 Operator Precedence Parsing

Operator precedence parsers use relations among terminals to find handles in a restricted grammar. Section 4.9 explains the relation symbols and their limitations. These three headings identify related bottom-up approaches, not mutually exclusive operations.

## 4.7 Shift-Reduce Parsing

### 4.7.1 Stack

The stack stores a recognized input prefix, often interleaved with parser states. In a stateful LR parser it alternates state, grammar symbol, state so a reduction can expose the earlier state for GOTO.

### 4.7.2 Operations

Each input/state combination selects one of four outcomes. A shift/reduce conflict means one ACTION cell asks for both operations; a reduce/reduce conflict offers two productions. Conflicts require grammar or precedence analysis, not an arbitrary choice.

#### 4.7.2.1 Shift

Move the next input token onto the stack and advance the input pointer. In LR parsing, also push the state named by the ACTION entry.

#### 4.7.2.2 Reduce

Replace a valid handle by its production's left-hand side. Pop the right-hand side's grammar symbols and associated states; consult GOTO from the newly exposed state and push the left-hand side with that state.

#### 4.7.2.3 Accept

The augmented start production is complete and the lookahead is end of input. A valid prefix alone cannot be accepted while extra tokens remain.

#### 4.7.2.4 Error

No action is defined for the state and lookahead. Report the unexpected token and location; do not silently discard it in a recognition example.

### 4.7.3 Complete Stack Trace

For `S→C C`, `C→c C | d`, this high-level handle trace shows `c d d`:

| Stack | Remaining input | Action |
|---|---|---|
| `$` | `c d d $` | shift `c` |
| `$ c` | `d d $` | shift `d` |
| `$ c d` | `d $` | reduce `C→d` |
| `$ c C` | `d $` | reduce `C→c C` |
| `$ C` | `d $` | shift `d` |
| `$ C d` | `$` | reduce `C→d` |
| `$ C C` | `$` | reduce `S→C C` |
| `$ S` | `$` | accept |

The LR state trace below explains **why** these are the chosen reductions.

## 4.8 LR Parsers

### 4.8.1 Components and LR(0) Item Construction

An LR parser reads left to right and reconstructs a rightmost derivation in reverse. It has an input buffer, a stack of grammar symbols and states, an ACTION table for terminals (`shift s`, `reduce r`, `accept`, error), and a GOTO table for non-terminals after reduction. An **item** marks progress through a production: `C→c·C` means `c` has been recognized and `C` is next. `closure(I)` adds `B→·γ` whenever an item in $I$ has a dot before non-terminal $B$, repeating until stable. `goto(I,X)` moves the dot past $X$ in every applicable item, then takes closure.

Use numbered productions `0: S'→S`, `1: S→C C`, `2: C→c C`, `3: C→d`. The new start symbol $S'$ is only for parser construction. All LR(0) sets are shown; they were checked by closure/goto enumeration:

| State | Complete item set | GOTO/shift transitions |
|---|---|---|
| I0 | `S'→·S; S→·C C; C→·c C; C→·d` | `S:1, C:2, c:3, d:4` |
| I1 | `S'→S·` | none |
| I2 | `S→C·C; C→·c C; C→·d` | `C:5, c:3, d:4` |
| I3 | `C→c·C; C→·c C; C→·d` | `C:6, c:3, d:4` |
| I4 | `C→d·` | none |
| I5 | `S→C C·` | none |
| I6 | `C→c C·` | none |

For instance, `goto(I0,C)` starts from `S→C·C`; closure adds both `C` productions, giving I2. `goto(I3,c)=I3`: another `c` can begin another nested `C`.

### 4.8.2 Types of LR Parsers

The three methods below use the same shift and GOTO principle but different item/lookahead construction. Build each table from its states and check every ACTION cell for conflicts.

#### 4.8.2.1 SLR(1)

**SLR** uses LR(0) states and FOLLOW sets for reductions. Here FOLLOW$(S)=\{\$\}$ and FOLLOW$(C)=\{c,d,\$\}$: the first `C` may be followed by the second `C` beginning in `c` or `d`, and the second may be followed by end of input. Put a shift for each terminal transition, a GOTO for each non-terminal transition, `accept` for `S'→S·` on `$`, and a completed `A→α·` reduction only in columns from FOLLOW$(A)$.

| State | ACTION `c` | ACTION `d` | ACTION `$` | GOTO `S` | GOTO `C` |
|---:|---|---|---|---:|---:|
| 0 | s3 | s4 | — | 1 | 2 |
| 1 | — | — | accept | — | — |
| 2 | s3 | s4 | — | — | 5 |
| 3 | s3 | s4 | — | — | 6 |
| 4 | r3 | r3 | r3 | — | — |
| 5 | — | — | r1 | — | — |
| 6 | r2 | r2 | r2 | — | — |

Every nonempty cell comes from the item sets and FOLLOW; no cell contains two actions, so this grammar is SLR(1). `r3` means reduce by production 3, `C→d`. State 4 has no outgoing transition, so it cannot also shift.

Full state stack trace, with grammar symbols between states:

| Stack before action | Input | ACTION and resulting step |
|---|---|---|
| `0` | `c d d $` | s3 → `0 c 3` |
| `0 c 3` | `d d $` | s4 → `0 c 3 d 4` |
| `0 c 3 d 4` | `d $` | r3: pop `d 4`, GOTO(3,C)=6 → `0 c 3 C 6` |
| `0 c 3 C 6` | `d $` | r2: pop `c 3 C 6`, GOTO(0,C)=2 → `0 C 2` |
| `0 C 2` | `d $` | s4 → `0 C 2 d 4` |
| `0 C 2 d 4` | `$` | r3: GOTO(2,C)=5 → `0 C 2 C 5` |
| `0 C 2 C 5` | `$` | r1: GOTO(0,S)=1 → `0 S 1` |
| `0 S 1` | `$` | accept |

The invalid input `c d $` follows the same first four actions: shift `c`, shift `d`, reduce `C→d` and reduce `C→c C`. The stack is then `0 C 2` with lookahead `$`. `ACTION[2,$]` is empty: the grammar still requires a **second** `C`. The parser reports an error rather than reducing `S→C C` with only one `C`.

#### 4.8.2.2 Canonical LR (CLR/LR(1))

An LR(1) item includes a lookahead: `[A→α·β, a]`. When closure encounters `[A→α·Bβ,a]`, it adds `[B→·γ,b]` for every $b\in\operatorname{FIRST}(\beta a)$. The lookahead limits *when a completed item may reduce*. In I0, `[S→·C C,$]` gives lookaheads FIRST(`C $`) = `{c,d}` for the first `C`; after the first `C`, I2's `[S→C·C,$]` gives lookahead `$` for the second `C`.

The complete CLR collection below groups identical item cores with their lookahead sets; this is shorthand for one item per lookahead. It has 10 states:

| State | LR(1) item cores with lookaheads | Transitions |
|---|---|---|
| J0 | `S'→·S {$}; S→·C C {$}; C→·c C {c,d}; C→·d {c,d}` | `S:1, C:2, c:3, d:4` |
| J1 | `S'→S· {$}` | none |
| J2 | `S→C·C {$}; C→·c C {$}; C→·d {$}` | `C:5, c:6, d:7` |
| J3 | `C→c·C {c,d}; C→·c C {c,d}; C→·d {c,d}` | `C:8, c:3, d:4` |
| J4 | `C→d· {c,d}` | none |
| J5 | `S→C C· {$}` | none |
| J6 | `C→c·C {$}; C→·c C {$}; C→·d {$}` | `C:9, c:6, d:7` |
| J7 | `C→d· {$}` | none |
| J8 | `C→c C· {c,d}` | none |
| J9 | `C→c C· {$}` | none |

To construct the CLR ACTION/GOTO table, use the listed transitions for shifts and gotos, and place each completed item's reduction **only on its own lookahead**. All nonempty cells are:

| State | ACTION `c` | ACTION `d` | ACTION `$` | GOTO `S` | GOTO `C` |
|---:|---|---|---|---:|---:|
| 0 | s3 | s4 | — | 1 | 2 |
| 1 | — | — | accept | — | — |
| 2 | s6 | s7 | — | — | 5 |
| 3 | s3 | s4 | — | — | 8 |
| 4 | r3 | r3 | — | — | — |
| 5 | — | — | r1 | — | — |
| 6 | s6 | s7 | — | — | 9 |
| 7 | — | — | r3 | — | — |
| 8 | r2 | r2 | — | — | — |
| 9 | — | — | r2 | — | — |

Compare state 4 with SLR state 4: CLR does **not** reduce there on `$`; that `d` is the first `C`. State 7 handles the second `C` and reduces on `$`. This precision can remove conflicts that SLR's broader FOLLOW reductions would create in other grammars.

**Supplementary contrast — LR(1) but not SLR(1).** Consider `S→L=R|R`, `L→*R|id`, `R→L`. The LR(0) state reached after recognizing an initial `L` contains `S→L·=R` and `R→L·`. The first item asks to shift `=`; SLR also places `reduce R→L` on `=` because `=∈FOLLOW(R)` through the recursive `L→*R`, `R→L` context. Thus `ACTION[state,=]` has a shift/reduce conflict. In the corresponding CLR state, the completed `R→L·` item has only lookahead `$`, so `=` selects the shift without conflict. The independent construction script reports 10 LR(0) states with this SLR conflict and 14 conflict-free CLR states. This grammar is a *supplementary* parser-class example; the official subsection requires understanding SLR and CLR, not memorizing these state counts.

#### 4.8.2.3 LALR

**LALR(1)** starts with CLR states and merges states with identical LR(0) cores, unioning lookaheads. Here merge `(J3,J6)`, `(J4,J7)`, and `(J8,J9)`; J0, J1, J2, J5 remain distinct. The merged transitions are consistent, producing seven states. The merged reduction lookaheads become `{c,d,$}` for `C→d·` and `C→c C·`; the resulting table is the seven-state SLR table above after renumbering. In another grammar, a merge can introduce a reduce/reduce conflict, so conflict checks must be repeated after merging.

**Supplementary contrast — LR(1) but not LALR(1).** Use `S→a A d|b A e|a B e|b B d`, `A→c`, `B→c`. The strings `a c d` and `b c e` use `A→c`; `a c e` and `b c d` use `B→c`. Two CLR states have the same LR(0) core `{A→c·, B→c·}` but complementary lookaheads: in one state `A→c·` reduces on `d` and `B→c·` on `e`; in the other, the lookaheads are reversed. Each CLR ACTION cell has one reduction. Merging these states unions both lookaheads into **both** completed items, so the LALR table has a reduce/reduce conflict on `d` and `e`. The independent construction gives 14 conflict-free CLR states and 13 LALR states with that conflict. A smaller table is therefore not automatically a valid table.

### 4.8.3 Differentiation and Conflict Interpretation

| Method | States built from | Reduction lookahead | Tradeoff |
|---|---|---|---|
| SLR(1) | LR(0) items | Whole FOLLOW of left-hand side | Small table; may have conflicts |
| CLR/LR(1) | LR(1) items | Item's own lookahead | More precise, often more states |
| LALR(1) | Merged CLR states with same LR(0) core | Union of merged item lookaheads | Near-SLR state count; possible new conflicts |

If an ACTION cell has both `shift` and `reduce`, inspect the viable prefix and the lookahead; if it has two reductions, inspect both completed items. SLR conflicts can disappear in CLR. LALR merging cannot create a new shift/reduce conflict from conflict-free CLR states with identical cores, but it can create reduce/reduce conflicts. Do not infer a grammar's class merely from the number of states.

## 4.9 Operator Precedence Parser

### 4.9.1 Definition

An operator precedence parser compares the nearest relevant terminal on its stack with the next input terminal. A relation `<·` means shift toward a handle, `=·` continues a handle boundary, and `·>` means reduce the handle. Formal operator-precedence grammars exclude epsilon productions and adjacent non-terminals on right-hand sides, and their terminal relations must be conflict-free. This is a restricted bottom-up method, not the same as every expression evaluator that uses operator priorities.

### 4.9.2 Precedence, Associativity and Example

Construct relations from this **unambiguous operator grammar without parentheses**:

```text
E → E + T | T
T → T * F | F
F → id
```

It has no epsilon production and no adjacent non-terminals on a right-hand side. FIRSTVT($A$) is the set of terminals that can occur first in a string derived from $A$, or just after an initial non-terminal; LASTVT is symmetric at the right edge. From `F→id`, FIRSTVT/ LASTVT$(F)=\{id\}$. `T→T*F` adds `*`, and `T→F` propagates `id`, so both sets for $T$ are $\{*,id\}$. `E→E+T` adds `+`, and `E→T` propagates the $T$ sets, so both sets for $E$ are $\{+,*,id\}$. These are operator-precedence FIRSTVT/LASTVT sets, **not** the ordinary FIRST sets used for LL(1).

For a right-hand side containing terminal $a$ followed by non-terminal $B$, set $a<\!\cdot b$ for each $b\in\operatorname{FIRSTVT}(B)$. For a non-terminal $B$ followed by terminal $a$, set $b\cdot\!>a$ for each $b\in\operatorname{LASTVT}(B)$. Adjacent terminals, or terminals separated by one non-terminal, get $=\!\cdot$. Add the end marker `$` as the boundary: it yields `$ <· FIRSTVT(E)` and `LASTVT(E) ·> $`. The resulting **complete nonempty relation table** is:

| Stack terminal / next input | `id` | `+` | `*` | `$` |
|---|---|---|---|---|
| `$` | `<·` | `<·` | `<·` | accept when reduced to start symbol |
| `id` | — | `·>` | `·>` | `·>` |
| `+` | `<·` | `·>` | `<·` | `·>` |
| `*` | `<·` | `·>` | `·>` | `·>` |

For example, `+ <· *` follows from `E→E+T` and `*∈FIRSTVT(T)`; `* ·> +` follows from `E→E+T` and `*∈LASTVT(E)`. `+ ·> +` follows from `+∈LASTVT(E)` and gives left associativity; `* ·> *` follows similarly from `*∈LASTVT(T)`. Blank cells are errors, not arbitrary equalities. The boundary relations `$ <· +` and `$ <· *` arise mechanically from FIRSTVT but do **not** mean a leading operator forms a valid sentence: the grammar's handle check must still reject it.

Trace the decisive comparisons for `id + id * id $`: after reading the first `id`, `id ·> +` triggers reduction of the operand; `+ <· id` shifts the next operand; after it, `id ·> *` reduces that operand, then `+ <· *` shifts multiplication; after the final operand, `* ·> $` reduces multiplication before `+ ·> $` reduces addition. The grammar's unit reductions `id→F→T→E` must be applied only in a valid context; the terminal relation table locates boundaries but does not alone tell us which unit production to select. The resulting grouping is `id + (id * id)`. For equal-precedence `+` followed by `+`, `+ ·> +` reduces the previous addition first. Parentheses would require extending the grammar and table; do not pretend this four-terminal table parses them.

## Common Mistakes and Misconceptions

- FIRST of a sequence is not automatically the union of all symbol FIRST sets; stop at the first non-nullable symbol.
- Never put $\varepsilon$ in FOLLOW. Use FOLLOW only to place an epsilon **production** in an LL(1) table.
- An LL(1) cell with two productions is a conflict, even if one option feels intuitive.
- In LR reduction, pop as many symbol-state pairs as the right-hand side has symbols, then consult GOTO from the exposed state.
- SLR uses FOLLOW for completed-item reductions; CLR uses each item's lookahead. Confusing them changes table entries.
- A grammar transformation can preserve strings while changing parse-tree shape and associativity. Check the intended meaning as well as accepted inputs.

## Examination Preparation

For a FIRST/FOLLOW problem, write the grammar, mark nullable symbols, show each propagation and final fixed point. For LL(1), state the insertion rule and show every nonempty cell, then identify collisions. For LR, number productions, augment the grammar, list closure/goto states, construct the table and trace at least one input. These are preparation methods based on the syllabus, not predictions of a particular paper.

## Active Recall and Independent Practice

1. Why does `A→Aα|β` recurse forever in naive recursive descent, and what condition must hold for the standard transformation?
2. Compute FIRST and FOLLOW for `S→A b`, `A→a A|ε`; build the predictive table. Check that FIRST$(S)=\{a,b\}$, FOLLOW$(A)=\{b\}$, and `M[A,b]=A→ε`.
3. Redo the SLR stack trace above for `d c d $`. Verify the parser reduces `C→d`, later `C→c C`, then `S→C C`.
4. On the same grammar, explain why J4 and J7 differ in CLR, and why LALR may merge them.
5. Give a grammar with a shared prefix and factor it; test both original and transformed grammars on two accepted and one rejected string.
6. Why does `S→ab|ac` put two productions in `M[S,a]`, and what are the filled table cells after factoring?
7. For `A→Bc|d`, `B→Ae|f`, remove indirect left recursion and derive `dec` in both grammars.

> [!question]- Solutions to problems 6 and 7
> **6.** Both right-hand sides begin with `a`, so their FIRST sets overlap at `a`; `M[S,a]` has two productions. After `S→aX`, `X→b|c`, the filled cells are `M[S,a]=S→aX`, `M[X,b]=X→b`, `M[X,c]=X→c`.
>
> **7.** Substitute `B` into `A`: `A→Aec|fc|d`. Then `A→fcA'|dA'`, `A'→ecA'|ε`; keep `B→Ae|f` with the transformed `A`. Original: `A⇒Bc⇒Aec⇒dec`. Transformed: `A⇒dA'⇒decA'⇒dec`.

## Quick Revision

Top-down: predict a production; remove problematic recursion and shared-prefix decisions. FIRST chooses by possible first terminals; FOLLOW chooses where a nullable alternative may end. LL(1) uses one token and requires one production per table cell. Bottom-up: shift input, reduce a valid handle. LR uses items plus ACTION/GOTO; SLR reductions use FOLLOW, CLR reductions use item lookahead, and LALR merges equal-core CLR states. Operator precedence compares terminal relations in a restricted grammar.

## Mastery Checklist

- [ ] I can calculate FIRST/FOLLOW and explain every added symbol.
- [ ] I can build an LL(1) table and trace a new input.
- [ ] I can enumerate closure/goto states and check an LR table for conflicts.
- [ ] I can explain a failed parse at the first invalid action.

## References

- SPPU, *T.Y.B.Sc. (Computer Science)_02072026.pdf*, PDF pp. 59–61 (official scope).
- Cornell CS 4120, [Top-down (LL) parsing](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes/topdown/) and [LR(1) and LALR parsing](https://www.cs.cornell.edu/courses/cs4120/2026sp/notes/lr/).
- Stanford, [Dragon Book lecture notes index](https://suif.stanford.edu/dragonbook/lecture-notes.html).
- Independent calculations and parser traces: [[11-Tracking/verification/compiler_parsing.py|reproducible Python script]] (run it with Python 3 from the repository root). The script checks table construction and grammar classes; it does not replace the worked reasoning above.

## Navigation

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3|Previous chapter]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5|Next chapter]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Important-Questions|Practice questions]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Revision|Revision]]
