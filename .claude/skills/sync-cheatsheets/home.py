"""Rebuild the homepage's list of sheets:

  python3 -I .claude/skills/sync-cheatsheets/home.py           fill index.html
  python3 -I .claude/skills/sync-cheatsheets/home.py --check   change nothing, fail if index.html is out of date

index.html is written by hand, except for the part between its two "sheets" markers. This script fills that part from
manifest.json (the categories, and each sheet's category, short name and one-line blurb) and from the pages (their
section names, so the homepage's search can open a section directly). Run it from the repo root after any sync.
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
START = '<!-- sheets:start (written by home.py from manifest.json, do not edit by hand) -->\n'
END = '<!-- sheets:end -->'
# a section in a page's data: id: 'win', code: 'WIN', name: 'Window functions' (System Design has a grp field before the name)
SECTION = re.compile(r"""\bid:\s*(['"])([a-z][a-z0-9]*)\1,\s*code:\s*(['"])([^'"]+)\3,\s*(?:grp:\s*(['"])(?:\\.|(?!\5).)*\5,\s*)?"""
                     r"""name:\s*(['"])((?:\\.|(?!\6).)*)\6""")


def sections(sheet):
    page = open(sheet['file'], encoding='utf-8').read()
    found = [(m[1], m[3], re.sub(r'\\(.)', r'\1', m[6])) for m in SECTION.findall(page)]
    if len(found) < 5:
        sys.exit('%s: found only %d sections; has its data format changed?' % (sheet['file'], len(found)))
    return [[sheet.get('anchor', 's-') + i, code, name] for i, code, name in found]


def block():
    m = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    e = lambda s: html.escape(s, quote=False)
    cats, index, problems = m['categories'], {}, []
    known = {c['id'] for c in cats}
    for s in m['sheets']:
        for field in ('category', 'short', 'blurb'):
            if not s.get(field):
                problems.append('%s has no "%s"' % (s['file'], field))
        if s.get('category') and s['category'] not in known:
            problems.append('%s is in an unknown category "%s"' % (s['file'], s['category']))
        if len(s.get('blurb', '')) > 100:
            problems.append('%s: the blurb is %d characters, keep it under 100' % (s['file'], len(s['blurb'])))
    if problems:
        sys.exit('manifest.json:\n  ' + '\n  '.join(problems))
    nav, body = '', ''
    for c in cats:
        rows = [s for s in m['sheets'] if s['category'] == c['id']]
        if not rows:
            continue
        nav += '    <a href="#%s">%s</a>\n' % (c['id'], e(c['name']))
        body += ('    <section class="cat" id="%s" aria-labelledby="h-%s">\n      <header><h2 id="h-%s">%s</h2><p>%s</p></header>\n      <ul>\n'
                 % (c['id'], c['id'], c['id'], e(c['name']), e(c['q'])))
        for s in rows:
            index[s['file']] = sections(s)
            body += '        <li><a class="sheet" href="%s"><b>%s</b><span>%s</span></a></li>\n' % (s['file'], e(s['short']), e(s['blurb']))
        body += '      </ul>\n    </section>\n'
    data = json.dumps(index, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/').replace('],"', '],\n"')
    return ('  <nav class="cats" aria-label="Categories">\n%s  </nav>\n  <div class="lib" id="lib">\n%s  </div>\n'
            '  <script type="application/json" id="idx">%s</script>\n  ' % (nav, body, data)), len(index), sum(map(len, index.values()))


def main(check):
    page = open('index.html', encoding='utf-8').read()
    a, b = page.find(START), page.find(END)
    if a < 0 or b < a:
        sys.exit('index.html has lost its sheets:start / sheets:end markers')
    text, n, secs = block()
    new = page[:a + len(START)] + text + page[b:]
    if new == page:
        print('index.html is up to date: %d sheets, %d sections' % (n, secs))
    elif check:
        sys.exit('index.html is out of date: run home.py')
    else:
        open('index.html', 'w', encoding='utf-8', newline='').write(new)
        print('wrote index.html: %d sheets, %d sections' % (n, secs))


if __name__ == '__main__':
    if sys.argv[1:] not in ([], ['--check']):
        sys.exit(__doc__)
    main(sys.argv[1:] == ['--check'])
