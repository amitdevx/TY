---
title: "Lexical Analysis(Scanner)"
subject: "Compiler Construction"
subject_code: "CS-354-MJ-T"
semester: VI
unit: 3
hours: 5
type: unit-note
content_status: in-progress
study_status: not-started
tags: [semester-vi, compiler-construction, lexical-analysis]
---

# Chapter 3 — Lexical Analysis(Scanner)

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Overview|Overview]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Syllabus|Syllabus]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2|Previous]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4|Next]]

## Chapter Overview and Motivation

A parser works with meaningful categories such as identifier, number and `+`, not with one character at a time. A **lexical analyzer**, or scanner, groups characters into lexemes and emits tokens. The parser can then focus on grammar. This five-hour chapter explains patterns, deterministic finite automata (DFAs), recognition of identifiers and numbers, and lexical error detection.

## Learning Objectives and Prerequisite Revision

You should be able to label token/lexeme/pattern in source code, draw and trace a DFA, explain maximal token matching and keyword recognition, and identify an actual lexical error under a stated alphabet. Revise finite-state machines and [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2|compiler phases]]. A finite automaton has states, an input alphabet, transitions, a start state and accepting states. It has no unbounded memory, so it recognizes regular token patterns rather than arbitrary nested syntax.

## Official Syllabus Checklist

- [ ] 3.1 Role of Lexical Analyzer
- [ ] 3.2 Tokens, lexemes and patterns, with definitions and example
- [ ] 3.3 Finite automata: role, structure, working, identifier/number recognition, errors and advantages

## 3.1 Role of Lexical Analyzer

The scanner receives a source-character stream and returns a token stream. For `sum = a + 12`, it can emit `ID(sum) ASSIGN ID(a) PLUS INT(12)`. It may ignore whitespace and comments where the language says they are insignificant, but it must keep positions to report errors. The lexer can pass an identifier's spelling to a symbol table or let later phases insert it. Whether a word such as `if` is a keyword is determined by the language's keyword list; the same character pattern can initially match an identifier.

This separation simplifies parsing: the parser asks for `ID`, not whether each character is a letter. It also makes token recognition efficient because regular patterns can be converted into finite automata. The parser still handles syntax such as matching parentheses; a lexer alone cannot validate nested expressions.

## 3.2 Tokens, Lexemes and Patterns

### 3.2.1 Definitions and complete example

A **token** is a category (often with an attribute), a **lexeme** is the exact source substring, and a **pattern** describes the allowed substrings for that category. Assume this teaching language has identifiers matching `[A-Za-z_][A-Za-z0-9_]*`, unsigned integers matching `[0-9]+`, keywords `{if, else}`, and punctuation `= + * ( ) ;`. These are *this example's* rules, not universal Java or C rules.

| Source substring | Lexeme | Token | Pattern or rule |
|---|---|---|---|
| `sum2` | `sum2` | `ID` with attribute `sum2` | Letter/underscore, then letters/digits/underscore |
| `12` | `12` | `INT` with value 12 | One or more digits |
| `if` | `if` | `IF` | Identifier-shaped lexeme found in keyword list |
| `+` | `+` | `PLUS` | Literal `+` |

In `if (sum2 + 12)`, `if` is one lexeme and one keyword token, not two identifier tokens. If a rule for `=` and a rule for `==` coexist, the lexer normally takes the **longest valid lexeme** at the current position; rule priority resolves equal-length matches, such as keyword versus identifier. This is called maximal munch. For a source fragment `12abc`, the stated rules allow `INT(12)` followed by `ID(abc)`; whether that token sequence is legal is a parser question. Calling it a lexical error without a language rule forbidding it would be incorrect.

## 3.3 Finite Automata as Lexical Analyzer

### 3.3.1 Role of FA in token recognition

A regular expression specifies a token *language*; a DFA recognizes whether a character sequence belongs to it. The scanner runs an automaton while reading input and remembers the most recent accepting state. When no transition is possible, it emits the longest token accepted so far and starts again at that boundary. A combined DFA can recognize several token categories at once; accepting states carry token labels and priorities.

### 3.3.2 FA structure and working

A DFA is a tuple $(Q,\Sigma,\delta,q_0,F)$: finite states $Q$, alphabet $\Sigma$, transition function $\delta:Q\times\Sigma\to Q$, start state $q_0$, and accepting states $F$. The mathematical function is total if an explicit dead state is included. A scanner diagram may omit dead-state arrows and show only useful transitions; an omitted arrow then means failure at that character. An NFA may have multiple transitions for a symbol or $\varepsilon$ transitions; it can be converted to a DFA by subset construction. There is no universal rule that an NFA has one state per regular-expression operator.

### 3.3.3 Identifier and number recognition using FA

For the example identifier pattern, state `q0` is start, `qI` is accepting, and `qD` is dead:

| State | Letter or `_` | Digit | Other character | Accepting? |
|---|---|---|---|---|
| `q0` | `qI` | `qD` | `qD` | No |
| `qI` | `qI` | `qI` | `qD` | Yes: ID |
| `qD` | `qD` | `qD` | `qD` | No |

Trace `a2+`: `q0 --a--> qI --2--> qI`; `+` would go dead, so emit `ID(a2)` and leave `+` for the next token. Trace `2a` from `q0`: the identifier DFA rejects `2` immediately, but the **number** DFA can accept `2`, after which `a` starts an identifier. A combined lexer chooses among all token automata.

For unsigned integer `[0-9]+`, use `q0 --digit--> qN`, `qN --digit--> qN`, with `qN` accepting. Any non-digit stops the number. In `007;`, the accepted lexeme is `007`; interpretation as a numeric value and leading-zero policy belong to the language definition. A more complex decimal/floating grammar needs additional states, especially if a decimal point or exponent may be incomplete.

### 3.3.4 Lexical error detection

Under the **stated teaching alphabet**, `@` has no token rule. The scanner reports its character offset (or line and column) instead of silently dropping it. An unterminated quoted string is also a lexical error **if** the language includes quoted strings and the scanner reaches end of input before a closing quote. A token sequence such as `ID PLUS STAR ID` contains individually valid tokens; its failure is syntactic, not lexical. A character like `#` is not inherently invalid in every language.

### 3.3.5 Advantages of FA in lexical analysis

A DFA decision depends only on its current state and next input character, so recognition is straightforward and linear in input length for a fixed automaton. Regular-expression token definitions can be turned into an automaton, while the parser sees only token categories. The limitation is equally important: balanced parentheses of arbitrary depth require more memory than a finite automaton supplies.

## Worked Scanner Implementation

The following complete Python 3 program implements the same identifier and integer transition logic, keyword priority, whitespace skipping and punctuation rules. `i` is the index of the next source character. It checks a lexeme boundary before emitting each token. It is a teaching implementation of this small language, not a full Java lexer.

```python
KEYWORDS = {'if': 'IF', 'else': 'ELSE'}
PUNCTUATION = {'=': 'ASSIGN', '+': 'PLUS', '*': 'STAR',
               '(': 'LPAREN', ')': 'RPAREN', ';': 'SEMICOLON'}


def scan(source):
    tokens = []
    i = 0
    while i < len(source):
        ch = source[i]
        if ch.isspace():
            i += 1
            continue
        start = i
        if ('A' <= ch <= 'Z') or ('a' <= ch <= 'z') or ch == '_':
            i += 1
            while i < len(source):
                c = source[i]
                if ('A' <= c <= 'Z') or ('a' <= c <= 'z') or ('0' <= c <= '9') or c == '_':
                    i += 1
                else:
                    break
            lexeme = source[start:i]
            tokens.append((KEYWORDS.get(lexeme, 'ID'), lexeme, start))
        elif '0' <= ch <= '9':
            i += 1
            while i < len(source) and '0' <= source[i] <= '9':
                i += 1
            tokens.append(('INT', source[start:i], start))
        elif ch in PUNCTUATION:
            tokens.append((PUNCTUATION[ch], ch, start))
            i += 1
        else:
            raise ValueError(f"invalid character {ch!r} at offset {i}")
    tokens.append(('EOF', '', len(source)))
    return tokens


print(scan('if (sum2 + 12);'))
```

The printed output is `[('IF', 'if', 0), ('LPAREN', '(', 3), ('ID', 'sum2', 4), ('PLUS', '+', 9), ('INT', '12', 11), ('RPAREN', ')', 13), ('SEMICOLON', ';', 14), ('EOF', '', 15)]`. The code was executed with this input, `12abc`, and `a@b` on 2026-12-01; the latter raised `ValueError` at offset 1. Explain why `12abc` emits two tokens before checking the result yourself.

## Common Mistakes and Misconceptions

Do not use “token” and “lexeme” interchangeably: `ID` is a category while `sum2` is a spelling. Do not claim a DFA recognizes nesting. Do not call every unfamiliar character a lexical error without specifying the language alphabet. A partial match must not consume the first character of the next token. Longest-match and priority both matter when token patterns overlap.

## Examination Preparation, Active Recall and Practice

For a DFA question, state the pattern, start/accept/dead states, complete transition classes and at least one accepted and rejected trace. For a tokenization question, state the language rules first. Practice:

1. Trace `ab_7;` through the identifier DFA and name the first character not part of the identifier. Check: `;` stops at accepting `qI`, so emit `ID(ab_7)`.
2. Extend the integer DFA with `qDot` and `qFrac` for floats requiring at least one digit after `.`, then test `12.`, `12.3` and `.3`. Do not silently accept a form the stated pattern rejects.
3. Give a source fragment where the lexer succeeds but the parser should fail. Check: `a + * b` under the example rules.
4. Explain why `if` matches the identifier pattern yet becomes `IF`.

## Quick Revision and Mastery Checklist

Characters form lexemes; lexemes are labeled as tokens; token patterns are regular rules recognized by FAs. DFA states track progress, accepting states identify legal endings, and the scanner emits the longest valid token before starting again. The grammar parser handles token order.

- [ ] I can build and trace a new identifier or number DFA.
- [ ] I can distinguish lexical and syntax errors using explicit language rules.
- [ ] I can explain the scanner's output and error position on a new input.

## Supplementary context and references

Input buffering (including two-buffer schemes) can reduce I/O overhead in large lexers; it is not listed among this syllabus's 3.1–3.3 topics. The old note's buffering pseudocode was incomplete about lexemes crossing buffer boundaries, so it is not used as an implementation guide here.

Sources: SPPU syllabus PDF p. 59; Aho, Sethi and Ullman, *Compilers: Principles, Techniques, and Tools*; [Stanford Dragon Book lexical-analysis lecture notes index](https://suif.stanford.edu/dragonbook/lecture-notes.html).

[[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-2|Previous]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4|Next]] · [[02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Revision|Revision]]
