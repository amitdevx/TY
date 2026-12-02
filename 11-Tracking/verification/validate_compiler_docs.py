"""Structural checks for the Compiler and Web-auth Phase II checkpoint.

Run: python3 11-Tracking/verification/validate_compiler_docs.py
Requires PyYAML. This does not establish academic correctness.
"""

from pathlib import Path
import re
import yaml

root = Path(__file__).parents[2]
notes = sorted((root / '02-Semester-VI/CS-354-MJ-T-Compiler-Construction').glob('Unit-*.md'))
notes.append(root / '02-Semester-VI/CS-353-MJ-T-Web-Technology-II/Unit-5.md')
ledger = root / '11-Tracking/Semester-VI-Verification-Ledger.md'
files = notes + [ledger]

for file in files:
    content = file.read_text()
    lines = content.splitlines()
    assert lines[0] == '---', file
    end = lines.index('---', 1)
    assert isinstance(yaml.safe_load('\n'.join(lines[1:end])), dict), file
    fence = None
    for number, line in enumerate(lines, 1):
        match = re.match(r'^\s*(`{3,}|~{3,})', line)
        if not match:
            continue
        marker = match.group(1)
        if fence is None:
            fence = marker[0], len(marker), number
        elif marker[0] == fence[0] and len(marker) >= fence[1]:
            fence = None
    assert fence is None, (file, fence)
    for raw in re.findall(r'!?\[\[([^\]]+)\]\]', content):
        destination = raw.split('|', 1)[0]
        name, _, anchor = destination.partition('#')
        if not name or '/' not in name:
            continue
        target = root / name
        if not target.is_file():
            target = target.with_suffix('.md')
        assert target.is_file(), (file, raw)
        if anchor and target.suffix == '.md':
            headings = set(re.findall(r'^#{1,6}\s+(.+?)\s*$', target.read_text(), re.M))
            assert anchor in headings, (file, raw)

compiler_section = ledger.read_text().split('## Compiler Construction (CS-354-MJ-T)', 1)[1].split('## Web Technology-II', 1)[0]
rows = [line for line in compiler_section.splitlines() if re.match(r'^\| [1-5]\.\d', line)]
assert len(rows) == 103, len(rows)
allowed = {'Reviewed', 'Calculation verified', 'Compiled', 'Build verified',
           'Runtime tested', 'Reference checked', 'Not tested', 'Requires correction'}
for row in rows:
    assert row.count('|') == 8, row
    status = re.search(r'\| \*\*(.+?)\*\* \|', row)
    assert status and status.group(1) in allowed, row

print(f'{len(files)} Markdown files: YAML, fences and path-qualified links checked')
print(f'{len(rows)} Compiler ledger rows: table shape and status vocabulary checked')
