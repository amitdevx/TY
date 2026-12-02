"""Independent CFG, LL(1), SLR, CLR and LALR calculations for CS-354.

Run: python3 11-Tracking/verification/compiler_parsing.py
Uses only the Python standard library. Grammar input is separate from generated sets.
This checks mathematical examples; it does not assess teaching quality.
"""

from collections import defaultdict, deque
from pathlib import Path
import re

EPS = "ε"
END = "$"


class Grammar:
    def __init__(self, start, rules):
        self.start = start
        self.rules = [(left, tuple(right)) for left, right in rules]
        self.nonterminals = tuple(dict.fromkeys(left for left, _ in self.rules))
        self.terminals = tuple(dict.fromkeys(
            symbol for _, right in self.rules for symbol in right
            if symbol not in self.nonterminals
        ))
        self.by_left = defaultdict(list)
        for number, (left, right) in enumerate(self.rules):
            self.by_left[left].append((number, right))

    def first_sets(self):
        first = {nonterminal: set() for nonterminal in self.nonterminals}
        changed = True
        while changed:
            changed = False
            for left, right in self.rules:
                additions = self.first_sequence(right, first)
                if not additions <= first[left]:
                    first[left].update(additions)
                    changed = True
        return first

    def first_sequence(self, sequence, first):
        result = set()
        for symbol in sequence:
            if symbol not in self.nonterminals:
                result.add(symbol)
                break
            result.update(first[symbol] - {EPS})
            if EPS not in first[symbol]:
                break
        else:
            result.add(EPS)
        return result

    def follow_sets(self, first):
        follow = {nonterminal: set() for nonterminal in self.nonterminals}
        follow[self.start].add(END)
        changed = True
        while changed:
            changed = False
            for left, right in self.rules:
                for index, symbol in enumerate(right):
                    if symbol not in self.nonterminals:
                        continue
                    suffix_first = self.first_sequence(right[index + 1:], first)
                    additions = suffix_first - {EPS}
                    if EPS in suffix_first:
                        additions |= follow[left]
                    if not additions <= follow[symbol]:
                        follow[symbol].update(additions)
                        changed = True
        return follow

    def ll1_table(self, first, follow):
        table = defaultdict(set)
        for number, (left, right) in enumerate(self.rules):
            predict = self.first_sequence(right, first)
            for terminal in predict - {EPS}:
                table[left, terminal].add(number)
            if EPS in predict:
                for terminal in follow[left]:
                    table[left, terminal].add(number)
        return dict(table)

    def augmented(self):
        new_start = self.start + "'"
        while new_start in self.nonterminals:
            new_start += "'"
        return Grammar(new_start, [(new_start, (self.start,))] + self.rules)

    def closure(self, items, first=None):
        result = set(items)
        changed = True
        while changed:
            changed = False
            for item in tuple(result):
                number, dot = item[:2]
                right = self.rules[number][1]
                if dot == len(right) or right[dot] not in self.nonterminals:
                    continue
                next_symbol = right[dot]
                lookaheads = (None,) if first is None else self.first_sequence(right[dot + 1:] + (item[2],), first)
                for production, _ in self.by_left[next_symbol]:
                    for lookahead in lookaheads:
                        candidate = (production, 0) if first is None else (production, 0, lookahead)
                        if candidate not in result:
                            result.add(candidate)
                            changed = True
        return frozenset(result)

    def canonical(self, lr1=False):
        first = self.first_sets() if lr1 else None
        initial = (0, 0, END) if lr1 else (0, 0)
        states = [self.closure({initial}, first)]
        numbers = {states[0]: 0}
        transitions = {}
        queue = deque([0])
        symbols = self.nonterminals + self.terminals
        while queue:
            state = queue.popleft()
            for symbol in symbols:
                advanced = set()
                for item in states[state]:
                    number, dot = item[:2]
                    right = self.rules[number][1]
                    if dot < len(right) and right[dot] == symbol:
                        advanced.add((number, dot + 1, *item[2:]))
                if not advanced:
                    continue
                destination = self.closure(advanced, first)
                if destination not in numbers:
                    numbers[destination] = len(states)
                    states.append(destination)
                    queue.append(numbers[destination])
                transitions[state, symbol] = numbers[destination]
        return states, transitions

    def table(self, states, transitions, method):
        follow = self.follow_sets(self.first_sets()) if method == "SLR" else None
        action = defaultdict(set)
        goto = {}
        for (state, symbol), destination in transitions.items():
            if symbol in self.terminals:
                action[state, symbol].add(("shift", destination))
            else:
                goto[state, symbol] = destination
        for state, items in enumerate(states):
            for item in items:
                number, dot = item[:2]
                left, right = self.rules[number]
                if dot != len(right):
                    continue
                if number == 0:
                    action[state, END].add(("accept",))
                else:
                    lookaheads = follow[left] if method == "SLR" else (item[2],)
                    for lookahead in lookaheads:
                        action[state, lookahead].add(("reduce", number))
        return dict(action), goto

    @staticmethod
    def lalr(states, transitions):
        cores = [frozenset(item[:2] for item in state) for state in states]
        core_numbers = dict.fromkeys(cores)
        for number, core in enumerate(core_numbers):
            core_numbers[core] = number
        merged = [set() for _ in core_numbers]
        for state, core in zip(states, cores):
            merged[core_numbers[core]].update(state)
        remapped = {}
        for (source, symbol), destination in transitions.items():
            key = core_numbers[cores[source]], symbol
            value = core_numbers[cores[destination]]
            if key in remapped:
                assert remapped[key] == value
            remapped[key] = value
        return [frozenset(state) for state in merged], remapped


def conflict_types(action):
    return {key: values for key, values in action.items() if len(values) > 1}


def bounded_language(grammar, max_length=7, max_steps=12):
    """Enumerate bounded terminal strings to catch, not prove absence of, errors."""
    queue = deque([((grammar.start,), 0)])
    visited = set(queue)
    words = set()
    while queue:
        form, steps = queue.popleft()
        if sum(symbol not in grammar.nonterminals for symbol in form) > max_length:
            continue
        if all(symbol not in grammar.nonterminals for symbol in form):
            words.add(form)
            continue
        if steps == max_steps:
            continue
        position = next(i for i, symbol in enumerate(form) if symbol in grammar.nonterminals)
        for _, rhs in grammar.by_left[form[position]]:
            successor = form[:position] + rhs + form[position + 1:]
            entry = successor, steps + 1
            if entry not in visited:
                visited.add(entry)
                queue.append(entry)
    return words


def verify_transformations():
    pairs = [
        (Grammar('E', [('E', ('E', '+', 'T')), ('E', ('T',)), ('T', ('id',))]),
         Grammar('E', [('E', ('T', "E'")), ("E'", ('+', 'T', "E'")), ("E'", ()), ('T', ('id',))])),
        (Grammar('A', [('A', ('B', 'a')), ('A', ('c',)), ('B', ('A', 'b')), ('B', ('d',))]),
         Grammar('A', [('A', ('d', 'a', "A'")), ('A', ('c', "A'")), ("A'", ('b', 'a', "A'")), ("A'", ()), ('B', ('A', 'b')), ('B', ('d',))])),
        (Grammar('A', [('A', ('B', 'c')), ('A', ('d',)), ('B', ('A', 'e')), ('B', ('f',))]),
         Grammar('A', [('A', ('f', 'c', "A'")), ('A', ('d', "A'")), ("A'", ('e', 'c', "A'")), ("A'", ()), ('B', ('A', 'e')), ('B', ('f',))])),
        (Grammar('S', [('S', ('a', 'b')), ('S', ('a', 'c'))]),
         Grammar('S', [('S', ('a', 'X')), ('X', ('b',)), ('X', ('c',))])),
        (Grammar('A', [('A', ('a', 'b')), ('A', ('a', 'c')), ('A', ('a',))]),
         Grammar('A', [('A', ('a', 'X')), ('X', ('b',)), ('X', ('c',)), ('X', ())])),
    ]
    for original, transformed in pairs:
        left = bounded_language(original)
        right = bounded_language(transformed)
        assert left == right, (original.rules, left ^ right)
    print('Five left-recursion/factoring transformations: bounded languages agree through 7 terminals/12 derivation steps (not a proof of full equivalence)')


def operator_relations(grammar):
    firstvt = {name: set() for name in grammar.nonterminals}
    lastvt = {name: set() for name in grammar.nonterminals}
    changed = True
    while changed:
        changed = False
        for left, rhs in grammar.rules:
            additions_first = set()
            additions_last = set()
            if rhs:
                if rhs[0] in grammar.terminals:
                    additions_first.add(rhs[0])
                else:
                    additions_first.update(firstvt[rhs[0]])
                    if len(rhs) > 1 and rhs[1] in grammar.terminals:
                        additions_first.add(rhs[1])
                if rhs[-1] in grammar.terminals:
                    additions_last.add(rhs[-1])
                else:
                    additions_last.update(lastvt[rhs[-1]])
                    if len(rhs) > 1 and rhs[-2] in grammar.terminals:
                        additions_last.add(rhs[-2])
            if not additions_first <= firstvt[left] or not additions_last <= lastvt[left]:
                firstvt[left].update(additions_first)
                lastvt[left].update(additions_last)
                changed = True
    relations = defaultdict(set)
    for _, rhs in grammar.rules:
        for left, right in zip(rhs, rhs[1:]):
            if left in grammar.terminals and right in grammar.terminals:
                relations[left, right].add('=·')
            if left in grammar.terminals and right in grammar.nonterminals:
                for target in firstvt[right]:
                    relations[left, target].add('<·')
            if left in grammar.nonterminals and right in grammar.terminals:
                for source in lastvt[left]:
                    relations[source, right].add('·>')
        for left, middle, right in zip(rhs, rhs[1:], rhs[2:]):
            if left in grammar.terminals and middle in grammar.nonterminals and right in grammar.terminals:
                relations[left, right].add('=·')
    for terminal in firstvt[grammar.start]:
        relations[END, terminal].add('<·')
    for terminal in lastvt[grammar.start]:
        relations[terminal, END].add('·>')
    return firstvt, lastvt, dict(relations)


def markdown_table(section, header_start):
    lines = section.splitlines()
    index = next(i for i, line in enumerate(lines) if line.startswith(header_start))
    result = []
    for line in lines[index + 2:]:
        if not line.startswith('|'):
            break
        result.append([cell.strip() for cell in line.strip('|').split('|')])
    return result


def verify_note_tables(expression, ll1, cc, lr0_states, lr0_edges, slr_action, slr_goto,
                       clr_states, clr_edges, clr_action, clr_goto, precedence):
    note = (Path(__file__).parents[2] / '02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-4.md').read_text()

    ll_section = note.split('### 4.5.3 Implementation', 1)[1].split('### 4.5.4', 1)[0]
    observed_ll = {}
    for row in markdown_table(ll_section, '| Stack non-terminal'):
        left = row[0].strip('`')
        for terminal, cell in zip(('id', '+', '*', '(', ')', END), row[1:]):
            if cell == '—':
                continue
            production = cell.strip('`').replace(' ', '')
            matches = {number for number, (lhs, rhs) in enumerate(expression.rules)
                       if lhs + '→' + (''.join(rhs) or EPS) == production}
            assert len(matches) == 1, (left, terminal, cell)
            observed_ll[left, terminal] = matches
    assert observed_ll == ll1, ('LL(1) table mismatch', observed_ll, ll1)

    def check_items(section, states, transitions, prefix, lr1):
        for row in markdown_table(section, '| State | Complete item set' if not lr1 else '| State | LR(1) item cores'):
            number = int(row[0].removeprefix(prefix))
            listed = set()
            for chunk in row[1].split(';'):
                chunk = chunk.strip(' `')
                core, _, tail = chunk.partition(' {')
                core = core.replace(' ', '')
                if lr1:
                    assert tail.endswith('}')
                    listed.update((core, symbol) for symbol in tail[:-1].split(','))
                else:
                    listed.add(core)
            generated = set()
            for item in states[number]:
                production, dot = item[:2]
                left, rhs = cc.rules[production]
                core = left + '→' + ''.join(rhs[:dot]) + '·' + ''.join(rhs[dot:])
                generated.add((core, item[2]) if lr1 else core)
            assert listed == generated, (prefix, number, listed ^ generated)
            written_edges = {} if row[2] == 'none' else {
                symbol.strip(' `'): int(destination)
                for symbol, destination in (piece.strip().split(':') for piece in row[2].strip('`').split(','))
            }
            actual_edges = {symbol: target for (state, symbol), target in transitions.items() if state == number}
            assert written_edges == actual_edges, (prefix, number, written_edges, actual_edges)

    lr0_section = note.split('### 4.8.1', 1)[1].split('### 4.8.2', 1)[0]
    check_items(lr0_section, lr0_states, lr0_edges, 'I', False)
    clr_section = note.split('#### 4.8.2.2', 1)[1].split('#### 4.8.2.3', 1)[0]
    check_items(clr_section, clr_states, clr_edges, 'J', True)

    def check_lr_table(section, action, goto):
        written_action = {}
        written_goto = {}
        for row in markdown_table(section, '| State | ACTION `c`'):
            state = int(row[0])
            for symbol, cell in zip(('c', 'd', END), row[1:4]):
                if cell == '—':
                    continue
                item = (('shift', int(cell[1:])) if cell.startswith('s') else
                        ('reduce', int(cell[1:])) if cell.startswith('r') else ('accept',))
                written_action[state, symbol] = {item}
            for symbol, cell in zip(('S', 'C'), row[4:]):
                if cell != '—':
                    written_goto[state, symbol] = int(cell)
        assert written_action == action, ('ACTION table mismatch', written_action, action)
        assert written_goto == goto, ('GOTO table mismatch', written_goto, goto)

    slr_section = note.split('#### 4.8.2.1', 1)[1].split('#### 4.8.2.2', 1)[0]
    check_lr_table(slr_section, slr_action, slr_goto)
    check_lr_table(clr_section, clr_action, clr_goto)
    operator_section = note.split('### 4.9.2', 1)[1].split('## Common Mistakes', 1)[0]
    written_relations = {}
    for row in markdown_table(operator_section, '| Stack terminal / next input'):
        source = row[0].strip('`')
        for target, cell in zip(('id', '+', '*', END), row[1:]):
            if cell in ('—', 'accept when reduced to start symbol'):
                continue
            written_relations[source, target] = {cell.strip('`')}
    assert written_relations == precedence, ('operator table mismatch', written_relations, precedence)
    print('Markdown comparison: LL(1), LR(0)/CLR items and transitions, SLR/CLR ACTION/GOTO, operator relations all match generated results')


def verify_chapter1_derivations():
    note = (Path(__file__).parents[2] / '02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-1.md').read_text()
    layered = Grammar('E', [
        ('E', ('E', '+', 'T')), ('E', ('T',)), ('T', ('T', '*', 'F')),
        ('T', ('F',)), ('F', ('(', 'E', ')')), ('F', ('id',)),
    ])
    ambiguous = Grammar('E', [
        ('E', ('E', '+', 'E')), ('E', ('E', '*', 'E')), ('E', ('id',)),
    ])

    def tokens(form):
        normalized = re.sub(r'\s+', '', form)
        result = tuple(re.findall(r'id|[ETF+*()]', normalized))
        assert ''.join(result) == normalized, form
        return result

    def check(sequence, grammar, direction):
        forms = [tokens(form) for form in sequence.split('⇒')]
        assert forms[0] == (grammar.start,)
        for before, after in zip(forms, forms[1:]):
            positions = [index for index, symbol in enumerate(before) if symbol in grammar.nonterminals]
            assert positions, (before, after)
            position = positions[0] if direction == 'left' else positions[-1]
            assert any(before[:position] + rhs + before[position + 1:] == after
                       for left, rhs in grammar.rules if left == before[position]), (before, after)
        assert not any(symbol in grammar.nonterminals for symbol in forms[-1])
        return forms[-1]

    lmd_text = note.split('### 1.1.3', 1)[1].split('### 1.1.4', 1)[0]
    rmd_text = note.split('### 1.1.4', 1)[1].split('### 1.1.5', 1)[0]
    lmd = re.search(r'```text\n(.*?)\n```', lmd_text, re.S).group(1)
    rmd = re.search(r'```text\n(.*?)\n```', rmd_text, re.S).group(1)
    assert check(lmd, layered, 'left') == check(rmd, layered, 'right') == ('id', '+', 'id', '*', 'id')
    ambiguity_text = note.split('### 1.2.2', 1)[1].split('### 1.2.3', 1)[0]
    ambiguity_lmds = re.findall(r'Its LMD is `([^`]+)`', ambiguity_text)
    assert len(ambiguity_lmds) == 2
    assert all(check(text, ambiguous, 'left') == ('id', '+', 'id', '*', 'id') for text in ambiguity_lmds)
    worked = re.search(r'A complete LMD is `([^`]+)`', note).group(1)
    assert check(worked, layered, 'left') == ('(', 'id', '+', 'id', ')', '*', 'id')
    print('Chapter 1: layered LMD/RMD, two ambiguity LMDs, parenthesized LMD all obey productions and replacement order')


def parse_ll(grammar, table, tokens):
    stack = [END, grammar.start]
    stream = list(tokens) + [END]
    position = 0
    trace = []
    while stack:
        top = stack.pop()
        lookahead = stream[position]
        if top == END and lookahead == END:
            trace.append("accept")
            return True, trace
        if top in grammar.terminals:
            if top != lookahead:
                trace.append(f"error: expected {top}, saw {lookahead}")
                return False, trace
            trace.append(f"match {top}")
            position += 1
        else:
            options = table.get((top, lookahead), set())
            if len(options) != 1:
                trace.append(f"error: M[{top},{lookahead}] has {len(options)} choices")
                return False, trace
            production = next(iter(options))
            trace.append(f"rule {production}")
            stack.extend(reversed(grammar.rules[production][1]))
    return False, trace


def parse_lr(grammar, action, goto, tokens):
    states = [0]
    stream = list(tokens) + [END]
    position = 0
    trace = []
    while True:
        key = states[-1], stream[position]
        options = action.get(key, set())
        if len(options) != 1:
            trace.append(f"error: ACTION{key} has {len(options)} choices")
            return False, trace
        operation = next(iter(options))
        trace.append(f"state {states[-1]}, token {stream[position]}: {operation}")
        if operation[0] == "accept":
            return True, trace
        if operation[0] == "shift":
            states.append(operation[1])
            position += 1
        else:
            left, right = grammar.rules[operation[1]]
            if right:
                del states[-len(right):]
            states.append(goto[states[-1], left])


def check():
    verify_chapter1_derivations()
    verify_transformations()
    expression = Grammar("E", [
        ("E", ("T", "E'")), ("E'", ("+", "T", "E'")), ("E'", ()),
        ("T", ("F", "T'")), ("T'", ("*", "F", "T'")), ("T'", ()),
        ("F", ("(", "E", ")")), ("F", ("id",)),
    ])
    first = expression.first_sets()
    follow = expression.follow_sets(first)
    ll1 = expression.ll1_table(first, follow)
    assert len(ll1) == 13 and not any(len(value) > 1 for value in ll1.values())
    assert {symbol for symbol in expression.nonterminals if EPS in first[symbol]} == {"E'", "T'"}
    print("Expression FIRST:", first)
    print("Expression FOLLOW:", follow)
    print("Expression LL(1) nonempty cells:", len(ll1), "conflicts:", conflict_types(ll1))
    for input_tokens, expected in [(('id', '+', 'id', '*', 'id'), True), (('id', '+', '*', 'id'), False)]:
        actual, trace = parse_ll(expression, ll1, input_tokens)
        assert actual == expected
        print("LL(1) trace", input_tokens, actual, trace)

    conflicting = Grammar("S", [("S", ("a", "b")), ("S", ("a", "c"))])
    conflict_table = conflicting.ll1_table(conflicting.first_sets(), conflicting.follow_sets(conflicting.first_sets()))
    assert len(conflict_table["S", "a"]) == 2
    print("Shared-prefix LL(1) conflict:", conflict_types(conflict_table))

    cc = Grammar("S", [("S", ("C", "C")), ("C", ("c", "C")), ("C", ("d",))]).augmented()
    lr0_states, lr0_edges = cc.canonical()
    slr_action, slr_goto = cc.table(lr0_states, lr0_edges, "SLR")
    clr_states, clr_edges = cc.canonical(lr1=True)
    clr_action, clr_goto = cc.table(clr_states, clr_edges, "CLR")
    lalr_states, lalr_edges = cc.lalr(clr_states, clr_edges)
    lalr_action, _ = cc.table(lalr_states, lalr_edges, "LALR")
    assert (len(lr0_states), len(clr_states), len(lalr_states)) == (7, 10, 7)
    assert not any(map(conflict_types, (slr_action, clr_action, lalr_action)))
    operators = Grammar('E', [
        ('E', ('E', '+', 'T')), ('E', ('T',)),
        ('T', ('T', '*', 'F')), ('T', ('F',)), ('F', ('id',)),
    ])
    firstvt, lastvt, precedence = operator_relations(operators)
    assert not conflict_types(precedence)
    verify_note_tables(expression, ll1, cc, lr0_states, lr0_edges, slr_action, slr_goto,
                       clr_states, clr_edges, clr_action, clr_goto, precedence)
    print('Operator FIRSTVT:', firstvt, 'LASTVT:', lastvt)
    print("S→CC grammar: LR(0), CLR, LALR states:", len(lr0_states), len(clr_states), len(lalr_states))
    print("S→CC grammar: SLR ACTION:", sorted(slr_action.items()))
    print("S→CC grammar: CLR ACTION:", sorted(clr_action.items()))
    for input_tokens, expected in [(('c', 'd', 'd'), True), (('c', 'd'), False)]:
        actual, trace = parse_lr(cc, slr_action, slr_goto, input_tokens)
        assert actual == expected
        print("SLR trace", input_tokens, actual, trace)

    not_slr = Grammar("S", [
        ("S", ("L", "=", "R")), ("S", ("R",)), ("L", ("*", "R")),
        ("L", ("id",)), ("R", ("L",)),
    ]).augmented()
    n0, n0e = not_slr.canonical()
    n1, n1e = not_slr.canonical(lr1=True)
    slr_conflicts = conflict_types(not_slr.table(n0, n0e, "SLR")[0])
    assert slr_conflicts
    assert not conflict_types(not_slr.table(n1, n1e, "CLR")[0])
    print("LR(1) but not SLR(1):", len(n0), "LR(0) states,", len(n1), "CLR states; SLR conflicts:", slr_conflicts)

    not_lalr = Grammar("S", [
        ("S", ("a", "A", "d")), ("S", ("b", "A", "e")),
        ("S", ("a", "B", "e")), ("S", ("b", "B", "d")),
        ("A", ("c",)), ("B", ("c",)),
    ]).augmented()
    q1, q1e = not_lalr.canonical(lr1=True)
    qmerged, qe = not_lalr.lalr(q1, q1e)
    assert not conflict_types(not_lalr.table(q1, q1e, "CLR")[0])
    lalr_conflicts = conflict_types(not_lalr.table(qmerged, qe, "LALR")[0])
    assert lalr_conflicts
    print("LR(1) but not LALR(1):", len(q1), "CLR states,", len(qmerged), "LALR states; LALR conflicts:", lalr_conflicts)


if __name__ == "__main__":
    check()
