---
title: "Context-Free Grammars and Languages"
subject: "Compiler Construction"
subject_code: "CS-354-MJ-T"
semester: VI
unit: 1
hours: 6
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, compiler-construction, cfg]
---

# Chapter 1 — Context-Free Grammars and Languages

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Overview|Overview]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Syllabus|Syllabus]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2|Next]]

## Chapter Overview and Why We Need It

A programming language needs rules for which token sequences count as expressions or statements. A context-free grammar (CFG) provides those rules. It also lets us show *how* a string was formed, which matters when the same symbols could have two meanings. This chapter moves from grammar notation to trees, derivations and ambiguity. It is the mathematical basis for the parser methods in [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4|Chapter 4]].

## Learning Objectives and Prerequisite Revision

You should be able to define a CFG, construct and check parse trees, produce leftmost and rightmost derivations, prove ambiguity with two trees, and explain how precedence and associativity resolve expression ambiguity. A **token** is a category such as `id`; in this chapter `id` stands for one identifier token, not its source spelling. A **tree** has a root, children and leaves. Basic set notation and recursion are useful; they are explained where used.

## Official Syllabus Checklist

- [ ] 1.1 CFG basics, parse tree, leftmost/rightmost derivations, expression/statement examples
- [ ] 1.2 Ambiguity definition, examples, effect on parsing, brief precedence/associativity resolution

## 1.1 Context-Free Grammar (CFG)

### 1.1.1 Basics of CFG

Begin with a tiny language: strings containing some `a` symbols followed by the **same number** of `b` symbols. Its grammar is:

```text
S → a S b | ε
```

`S` is a **non-terminal**: a name we may expand using a rule. `a` and `b` are **terminals**: actual symbols of the finished string. `S → a S b` is a **production** that adds one matched pair around another `S`. `S → ε` stops the expansion; **epsilon** means the empty string, not a printed character in the result. We start at `S`, so it is the **start symbol**.

To generate `aabb`, apply one production at a time:

| Step | Sentential form | Production used | What changed |
|---:|---|---|---|
| 0 | `S` | start | No symbols generated yet. |
| 1 | `a S b` | `S → a S b` | Added one `a` before `S` and one `b` after it. |
| 2 | `a a S b b` | `S → a S b` | Added a second matched pair. |
| 3 | `a a ε b b = a a b b` | `S → ε` | Stopped; epsilon contributes no terminal. |

The forms containing `S` are **sentential forms**: intermediate strings of terminals and non-terminals. `aabb` has only terminals, so it is a **sentence** in the grammar's language. Choosing `S → ε` immediately produces the empty string; choosing one pair then stopping produces `ab`. More generally the language is $\{a^n b^n\mid n\ge 0\}$, where $n$ is the number of matched pairs. The grammar cannot produce `abab`: every new `a` is placed before the existing `S`, and every new `b` after it.

Now formalize the same example. Here $V=\{S\}$, $T=\{a,b\}$, $P=\{S\to aSb, S\to\varepsilon\}$, and start symbol $S$. The formal definition below also covers larger grammars.

A CFG is a four-tuple $G=(V,T,P,S)$. $V$ is a finite set of **non-terminals** (syntactic categories), $T$ a finite disjoint set of **terminals** (actual grammar symbols or token categories), $P$ a finite set of productions $A\to\alpha$ with $A\in V$ and $\alpha\in(V\cup T)^*$, and $S\in V$ the start symbol. The star means any finite sequence, including the empty string $\varepsilon$. “Context-free” means the left side is one non-terminal, so the production may replace that symbol regardless of surrounding grammar symbols.

The next grammar is more realistic. It describes arithmetic expressions and introduces several non-terminals:

```text
E → E + T | T
T → T * F | F
F → ( E ) | id
```

Here $V=\{E,T,F\}$, $T=\{id,+,*,(,)\}$, and the start symbol is $E$. `|` separates alternative right-hand sides. Non-terminals are instructions for further expansion; terminals are the leaves that ultimately appear in a string. The grammar allows `id`, `(id)`, `id+id`, and `id+id*id`, but does not allow `+ id` or `id * + id`. A **derivation** is a sequence of production applications; $E\Rightarrow^*w$ means zero or more steps from $E$ to terminal string $w$. The language $L(G)$ contains every terminal string derivable from its start symbol.

### 1.1.2 Parse Tree

A parse tree records which production expanded each non-terminal. Its root is $S$; when a node labeled $A$ uses $A\to X_1\ldots X_n$, its children from left to right are $X_1,\ldots,X_n$. Reading terminal leaves from left to right gives the tree's **yield**. An $\varepsilon$ production may have an $\varepsilon$ leaf, which contributes no input symbol. Unlike an abstract syntax tree, a parse tree keeps grammar symbols needed to demonstrate the derivation.

Using the expression grammar above, the tree for `id + id * id` is:

```text
              E
            / | \
           E  +  T
           |    / | \
           T   T  *  F
           |   |     |
           F   F     id
           |   |
          id  id
```

Check every branch: root `E→E+T`; left `E→T→F→id`; right `T→T*F` with both factors deriving `id`. The leaves yield `id + id * id`. The root `+` means multiplication is grouped on the right. A drawing with the same leaves but an illegal child sequence is **not** a parse tree for this grammar.

### 1.1.3 Left-most Derivation (LMD)

An LMD always replaces the **leftmost non-terminal** in the current sentential form. For the tree above:

```text
E ⇒ E+T ⇒ T+T ⇒ F+T ⇒ id+T
  ⇒ id+T*F ⇒ id+F*F ⇒ id+id*F ⇒ id+id*id
```

At `id+T*F`, the leftmost non-terminal is `T`, so the next step is `id+F*F`, not a replacement of the last `F`. This ordering is the rule to check, not just the final string.

Check the production at **each** arrow: `E→E+T`, then the left `E→T`, then the left `T→F`, then `F→id`. The only remaining non-terminal is the right `T`; expand it by `T→T*F`, then replace that new left `T→F→id`, and finally the right `F→id`. Every step chooses the leftmost available non-terminal, even though the resulting expression groups multiplication before addition.

### 1.1.4 Right-most Derivation (RMD)

An RMD replaces the **rightmost non-terminal** at every step. For the *same* tree:

```text
E ⇒ E+T ⇒ E+T*F ⇒ E+T*id ⇒ E+F*id
  ⇒ E+id*id ⇒ T+id*id ⇒ F+id*id ⇒ id+id*id
```

The LMD and RMD have different step orders but encode the same production choices and tree. Do not claim that two derivation *orders* alone prove ambiguity; ambiguity requires two different LMDs, two different RMDs, or two distinct trees for one string.

At the RMD arrows, the replacements are respectively `E→E+T`, right `T→T*F`, right `F→id`, remaining right `T→F→id`, then left `E→T→F→id`. This is the reverse order of expanding independent branches; it does not change the tree's grouping.

### 1.1.5 Examples of CFG for simple expressions or statements

The expression grammar above encodes precedence with layers: `E` combines terms by `+`, `T` combines factors by `*`, and `F` is an identifier or parenthesized expression. For a simple assignment statement, add `Stmt → id = E ;` and choose `Stmt` as the start symbol. Then `id = id + id * id ;` is derived by `Stmt⇒id=E;⇒id=E+T;⇒...`; `id = + id ;` has no derivation because `E` cannot begin with `+`. This grammar covers syntax only: it cannot determine whether an identifier is declared or types match.

## 1.2 Ambiguous Grammar

### 1.2.1 Definition / Concept of Ambiguity

A grammar is **ambiguous** if **some** $w\in L(G)$ has at least two distinct parse trees. Equivalently, $w$ has two distinct leftmost derivations or two distinct rightmost derivations. Showing that one particular string has a single tree does not prove the grammar unambiguous; to prove ambiguity, one counterexample with two trees is sufficient.

### 1.2.2 Examples of Ambiguous Grammar

Take the deliberately ambiguous grammar `E→E+E|E*E|id` and the string `id+id*id`. Both trees below use only its productions and yield exactly the same five tokens.

**Tree A: `(id+id)*id`** uses `E→E*E` at the root and `E→E+E` on the left:

```text
           E
         / | \
        E  *  E
      / | \   |
     E  +  E  id
     |     |
    id    id
```

Its LMD is `E⇒E*E⇒E+E*E⇒id+E*E⇒id+id*E⇒id+id*id`.

**Tree B: `id+(id*id)`** uses `E→E+E` at the root and `E→E*E` on the right:

```text
           E
         / | \
        E  +  E
        |   / | \
       id  E  *  E
           |     |
          id    id
```

Its LMD is `E⇒E+E⇒id+E⇒id+E*E⇒id+id*E⇒id+id*id`. Tree A and Tree B differ at the root, so this is a valid ambiguity proof. Under the ambiguous grammar neither tree is intrinsically incorrect; a language specification can require Tree B by saying multiplication binds more tightly.

A second example is the **dangling else**: `S→if E then S|if E then S else S|other`. In `if E₁ then if E₂ then other else other`, `else` can attach to the inner or outer `if` under this grammar. Many languages specify that it attaches to the nearest unmatched `if`.

### 1.2.3 Effect of Ambiguity on Parsing

Different trees can produce different program behavior. For numbers, `(2+3)*4=20` while `2+(3*4)=14`. A parser encountering an ambiguity may have a table conflict or need an external disambiguation rule; it cannot choose semantics from the token sequence alone. Ambiguity in a grammar does not mean *every* string is ambiguous. Also, a grammar can be unambiguous yet unsuitable for a particular parsing method such as LL(1).

### 1.2.4 Resolving Ambiguity (Briefly: precedence and associativity)

Replace `E→E+E|E*E|id` with the layered grammar from 1.1.1. It permits Tree B for `id+id*id`, because only `T` can expand a `*` expression before that result joins at `E` with `+`. For `id+id+id`, the left-recursive `E→E+T` groups left: `(id+id)+id`. For a right-associative operator such as exponentiation, a grammar can instead recurse on the right at that operator's level. Parentheses in `F→(E)` let a programmer override precedence deliberately.

For dangling else, a matched/unmatched-statement grammar is one structural resolution:

```text
S → M | U
M → if E then M else M | other
U → if E then S | if E then M else U
```

`M` represents a statement with no unmatched `if`; `U` represents one with an unmatched `if`. This grammar forces the nearest-unmatched-`if` rule. A parser generator may instead use an explicit disambiguation policy, but the policy must be stated and checked.

## Solved Examples and Independent Practice

**Worked test:** Could the layered expression grammar derive `(id+id)*id`? Yes, because parentheses make the sum a factor. A complete LMD is `E⇒T⇒T*F⇒F*F⇒(E)*F⇒(E+T)*F⇒(T+T)*F⇒(F+T)*F⇒(id+T)*F⇒(id+F)*F⇒(id+id)*F⇒(id+id)*id`. At each step the leftmost non-terminal is replaced. Without parentheses, `id+id*id` has `+` at the root. That difference distinguishes explicit grouping from default precedence.

1. Construct both LMD and RMD for `id*id+id` using the layered grammar. Check the root operator: it must be `+`.
2. Write `Stmt→id=E;` derivation for `id=id+id;` and explain why `id=+id;` fails.
3. For `E→E-E|id`, show two trees for `id-id-id`. Which one implements left associativity?
4. Rewrite `E→E+E|E*E|id` to make `*` tighter than `+`, then draw the single tree for `id+id*id`.
5. For `S→aSb|ε`, derive `aaabbb` and explain why `aabbb` cannot be derived.

> [!question]- Check the simple CFG problem
> `S ⇒ aSb ⇒ aaSbb ⇒ aaaSbbb ⇒ aaaεbbb = aaabbb`. Each nonempty production adds exactly one `a` and one `b`, so any finished string has equal counts. `aabbb` has two `a` symbols and three `b` symbols and therefore cannot be derived.

## Common Mistakes, Examination Preparation and Quick Revision

Do not put `+` at the root of a tree and call it `(id+id)*id`; the root must be `*`. Check each internal node against one production and verify the leaf sequence. Do not confuse a leftmost derivation with a left-associative operator. For an ambiguity proof, present both trees or both full LMDs for the **same** string, label their meanings, and explain the different root production.

CFG: one non-terminal on each production's left; tree: production structure; LMD/RMD: expansion order; ambiguity: two different structures for one yield; precedence: grouping across operator levels; associativity: grouping at one level.

## Mastery Checklist and References

- [ ] I can define every symbol in $G=(V,T,P,S)$.
- [ ] I can check a parse tree node by node against a grammar.
- [ ] I can construct LMD and RMD without choosing the wrong non-terminal.
- [ ] I can prove ambiguity with two genuinely distinct trees and resolve the expression case.

Sources: SPPU syllabus PDF pp. 58–59; Aho, Sethi and Ullman, *Compilers: Principles, Techniques, and Tools*; [Cornell CS 4120 grammar and parsing course notes](https://courses.cs.cornell.edu/courses/cs4120/2026sp/index.html).

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2|Next]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Revision|Revision]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Important-Questions|Practice questions]]
