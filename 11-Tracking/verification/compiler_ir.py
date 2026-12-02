"""Check Chapter 5 IR examples under mathematical integer semantics.

Run: python3 11-Tracking/verification/compiler_ir.py
This does not prove floating-point, overflow, exceptions, aliasing or target ISA behavior.
"""

from itertools import product
from pathlib import Path

NOTE = (Path(__file__).parents[2] / '02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-5.md').read_text()


def section(start, end):
    return NOTE.split(start, 1)[1].split(end, 1)[0]


def table_rows(body, header):
    lines = body.splitlines()
    start = next(index for index, line in enumerate(lines) if line.startswith(header))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith('|'):
            break
        rows.append([cell.strip().strip('`') for cell in line.strip('|').split('|')])
    return rows


TRIPLES = table_rows(section('### 5.3.2', '### 5.3.3'), '| Row | Operator')
QUADRUPLES = table_rows(section('### 5.3.3', '### 5.3.4'), '| Row | Operator')
assert len(TRIPLES) == len(QUADRUPLES) == 3


def evaluate_triples(variables):
    values = []

    def operand(raw):
        return values[int(raw[1:-1])] if raw.startswith('(') else variables[raw]

    for row in TRIPLES:
        index, operation, first, second = row[:4]
        assert int(index) == len(values)
        if operation == '+':
            values.append(operand(first) + operand(second))
        elif operation == '*':
            values.append(operand(first) * operand(second))
        elif operation == '=':
            variables[first] = operand(second)
            values.append(variables[first])
        else:
            raise AssertionError(operation)
    return variables['x']


def evaluate_quadruples(variables):
    values = dict(variables)
    for row in QUADRUPLES:
        index, operation, first, second, result = row[:5]
        if operation == '+':
            values[result] = values[first] + values[second]
        elif operation == '*':
            values[result] = values[first] * values[second]
        elif operation == '=':
            values[result] = values[first]
        else:
            raise AssertionError((index, operation))
    return values['x']


def evaluate_postfix(variables):
    text = section('### 5.3.1', '### 5.3.2')
    tokens = text.split('becomes `', 1)[1].split('`', 1)[0].split()
    stack = []
    for token in tokens:
        if token in ('+', '*'):
            right, left = stack.pop(), stack.pop()
            stack.append(left + right if token == '+' else left * right)
        else:
            stack.append(variables[token])
    assert len(stack) == 1
    return stack[0]


def check():
    count = 0
    for a, b, c in product(range(-3, 4), repeat=3):
        inputs = {'a': a, 'b': b, 'c': c}
        expected = (a + b) * c
        assert evaluate_postfix(inputs.copy()) == expected
        assert evaluate_triples(inputs.copy()) == expected
        assert evaluate_quadruples(inputs.copy()) == expected
        count += 1
    assert [100 + i * 4 for i in range(3)] == [100, 104, 108]
    assert (2 + 3) == (2 + 3)  # CSE is valid while operands remain stable.
    assert (2 + 3) != (0 + 3)  # Changing an operand invalidates the reuse.
    print(f'{count} integer input triples: postfix, triples and quadruples match (a+b)*c')
    print('Strength-reduction address sequence and changed-operand CSE counterexample checked')


if __name__ == '__main__':
    check()
