"""Execute the Python scanner printed in CS-354 Chapter 3.

Run: python3 11-Tracking/verification/compiler_scanner.py
"""

from pathlib import Path
import re

note = (Path(__file__).parents[2] / '02-Semester-VI/CS-354-MJ-T-Compiler-Construction/Unit-3.md').read_text()
section = note.split('## Worked Scanner Implementation', 1)[1].split('## Common Mistakes', 1)[0]
source = re.search(r'```python\n(.*?)\n```', section, re.S).group(1)
namespace = {'__name__': 'compiler_scanner_verification'}
exec(compile(source, 'Unit-3.md', 'exec'), namespace)
scan = namespace['scan']

assert scan('if (sum2 + 12);') == [
    ('IF', 'if', 0), ('LPAREN', '(', 3), ('ID', 'sum2', 4),
    ('PLUS', '+', 9), ('INT', '12', 11), ('RPAREN', ')', 13),
    ('SEMICOLON', ';', 14), ('EOF', '', 15),
]
assert scan('12abc') == [('INT', '12', 0), ('ID', 'abc', 2), ('EOF', '', 5)]
assert scan('else _x7') == [('ELSE', 'else', 0), ('ID', '_x7', 5), ('EOF', '', 8)]
try:
    scan('a@b')
except ValueError as error:
    assert str(error) == "invalid character '@' at offset 1"
else:
    raise AssertionError('Expected a lexical error for @')
print('Chapter 3 scanner: 3 accepted token streams and 1 rejected character checked')
