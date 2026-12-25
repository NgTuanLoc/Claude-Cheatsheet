"""Helper for the sync-cheatsheets skill.

  relink.py SRC DEST FILENAME   rewrite claude.ai artifact links in SRC to repo
                                files, write DEST, and report links it could not
                                resolve (excluded or unknown sheets)
  relink.py --check             check that every local .html link in the repo
                                root points at an existing file, and that every
                                sheet has its Home button

Pages built with the cheatsheet kit (kit/) keep their links in the page's data
as [text](url) and render only https links, so those become absolute links to
the published site instead of relative file names.

Every page has a Home button (class home-btn) that opens the published homepage
in a new tab. In the repo's copy it becomes a plain link to index.html, so it
stays in the same tab and also works when the files are opened from a folder.
"""
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://ngtuanloc.github.io/Claude-Cheatsheet/'
LINK = re.compile(
    r'<a href="https://claude\.ai/(?:code/)?artifact/([A-Za-z0-9-]+)"[^>]*>(.*?)</a>', re.S)
HOME = re.compile(r'(<a class="tbtn home-btn"[^>]*?) href="%s" target="_blank" rel="noopener"' % re.escape(SITE))
MD_LINK = re.compile(r'\[([^\]\n]+)\]\(https://claude\.ai/(?:code/)?artifact/([A-Za-z0-9-]+)\)')


def load():
    m = json.load(open(os.path.join(HERE, 'manifest.json'), encoding='utf-8'))
    known = {i: s['file'] for s in m['sheets'] for i in s['ids']}
    excluded = {i: (e['title'], e['reason']) for e in m['excluded'] for i in e['ids']}
    return known, excluded


def relink(src, dest, own_file):
    known, excluded = load()
    unresolved = []

    def resolve(art_id, text):
        target = known.get(art_id)
        if target and target != own_file:
            return target
        why = 'links to itself' if target else (
            'excluded: ' + excluded[art_id][1] if art_id in excluded else 'unknown artifact')
        unresolved.append((re.sub(r'<[^>]+>', '', text), art_id, why))
        return None

    def sub(m):
        target = resolve(m.group(1), m.group(2))
        return '<a href="%s">%s</a>' % (target, m.group(2)) if target else m.group(0)

    def md(m):
        target = resolve(m.group(2), m.group(1))
        return '[%s](%s%s)' % (m.group(1), SITE, target) if target else m.group(0)

    s = MD_LINK.sub(md, LINK.sub(sub, open(src, encoding='utf-8').read()))
    s, homes = HOME.subn(r'\1 href="index.html"', s)
    if homes != 1:
        print('WARNING: %d Home buttons rewritten, expected 1: does the page have one?' % homes)
    open(dest, 'w', encoding='utf-8', newline='').write(s)
    print('wrote', dest)
    for text, art_id, why in unresolved:
        print('UNRESOLVED link "%s" (%s): %s - edit that sentence by hand' % (text, art_id, why))


def check():
    from html.parser import HTMLParser
    bad = 0
    files = sorted(glob.glob('*.html'))
    for f in files:
        s = open(f, encoding='utf-8').read()
        HTMLParser().feed(s)
        for h in re.findall(r'href="([^"#:]+\.html)"', s):
            if not os.path.exists(h):
                print('BROKEN', f, '->', h)
                bad += 1
        if f != 'index.html' and not re.search(r'<a class="tbtn home-btn"[^>]* href="index\.html"', s):
            print('no Home button to index.html in', f)
            bad += 1
        if re.search(r'claude\.ai/(?:code/)?artifact/', s):    # artifact links only: install URLs and the like are fine
            print('claude.ai artifact link left in', f)
            bad += 1
    print(len(files), 'files; problems:', bad)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    if sys.argv[1:] == ['--check']:
        check()
    elif len(sys.argv) == 4:
        relink(*sys.argv[1:])
    else:
        sys.exit(__doc__)
