"""Build prompts/system.md from SKILL.md and check that every copy agrees.

python scripts/build.py          rebuild and check
python scripts/build.py --check  check only, write nothing
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIMITS = {'prompts/compact.md': 5000, 'prompts/mini.md': 1500}
MARKS = ('<!-- basic -->\n', '<!-- /basic -->', '<!-- module -->\n', '<!-- /module -->')


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


def table(text, name):
    part = text.split(f'<!-- {name} -->\n')[1].split(f'<!-- /{name} -->')[0]
    return [[c.strip() for c in r.strip('|').split('|')] for r in part.strip().splitlines()[2:]]


def system(skill):
    body = skill.split('---\n', 2)[2].split('## 13. For reference')[0]
    for mark in MARKS:
        body = body.replace(mark, '')
    body = re.sub(r'following \[references/classic.md\]\([^)]+\), that is, ', 'following ', body)
    return body.replace('and the original rules.', 'and the rules in sections 2, 3, 8 and 11.').strip() + '\n'


def main():
    skill, bad = read('SKILL.md'), []
    basic, module = table(skill, 'basic'), table(skill, 'module')
    text = system(skill)
    path = ROOT / 'prompts/system.md'
    if not path.exists() or read('prompts/system.md') != text:
        if '--check' in sys.argv:
            bad.append('prompts/system.md does not match SKILL.md')
        else:
            path.write_text(text, encoding='utf-8', newline='\n')
    description = re.search(r'^description: "(.+)"$', skill, re.M).group(1)
    if not re.search(r'^name: en-aiwl$', skill, re.M):
        bad.append('name should be en-aiwl')
    if len(description) > 1024:
        bad.append(f'description is {len(description)} characters, over 1024')
    if table(read('references/classic.md'), 'basic') != basic:
        bad.append('references/classic.md has a different table')
    if any(len(r) != 5 or not all(r) for r in module):
        bad.append('a module command has an empty cell')
    words = [r[0] for r in basic] + [w for r in module for w in r[1].split(', ')]
    count = len(words) - len(basic)
    print(f'{len(basic)} basic commands, {count} module commands')
    if (len(basic), count) != (80, 60):
        bad.append('expected 80 and 60')
    if len(set(words)) != len(words):
        bad.append('a command appears twice')
    compact = read('prompts/compact.md')
    for w in words:
        if not re.search(r'(?<![A-Z])' + re.escape(w) + r'(?![A-Z])', compact):
            if not (w.startswith('SELF-') and w[5:] in 'WRAP, ADAPT, IMPROVE, RESUME'):
                bad.append(f'{w} is missing from prompts/compact.md')
    for file, limit in LIMITS.items():
        n = len(read(file))
        print(f'{file}: {n} characters, limit {limit}')
        if n > limit:
            bad.append(f'{file} is over {limit} characters')
    for link in re.findall(r'\]\((references/[^)]+)\)', skill):
        if not (ROOT / link).exists():
            bad.append(f'{link} is missing')
    print('\n'.join(bad) or 'All agree')
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
