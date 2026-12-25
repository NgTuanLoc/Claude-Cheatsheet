---
name: "cheatsheet-template"
description: "Build or update an interactive HTML cheatsheet in the CheatSheet project's template. Use for any request for a cheatsheet, quick reference or study sheet on a topic, and for any change to an existing one, even when the template is not mentioned."
---

# Cheatsheet template

Loc keeps a library of cheatsheets that all look and work the same: one self-contained HTML page per topic, with
groups, sections and cards, a task map, search, diagrams, widgets, a text-size control, and light and dark themes.
Each page is built from a shared **kit** (the engine and tools) plus a **sheet** (the content you write), and
published as an artifact.

Your job is the content. Do not rebuild the engine, restyle the page or write the HTML by hand: the kit already
does that, and using it is what keeps every sheet consistent.

## 1. Get the kit and check the registry

The kit is a file attached to the Cheatsheet Starter artifact. Fetch it to disk and unpack it:

1. Artifact tool, action `read`, url `https://claude.ai/artifact/JfJLbL3CJ22XvyYSjFEdXL`, path `cheatsheet-kit.txt`.
   It is saved to a local file (about 160 kB). Do not print it or Read it whole.
2. In your working folder, run this with the saved path:

```bash
python3 - <path-to>/cheatsheet-kit.txt <<'EOF'
import hashlib, os, re, sys
t = open(sys.argv[1], encoding='utf-8').read().replace('\r\n', '\n')
parts = re.split(r'^=====8<===== (?:FILE (\S+) sha256=(\w+)|END)$', t, flags=re.M)
n = bad = 0
for i in range(1, len(parts) - 3, 3):
    path, sha, body = parts[i], parts[i + 1], parts[i + 2].strip('\n') + '\n'
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w', encoding='utf-8').write(body)
    n += 1; bad += hashlib.sha256(body.encode()).hexdigest() != sha
print(f'unpacked {n} files:', 'all verified' if not bad else f'{bad} CORRUPT')
EOF
```

You now have `kit/` (tools, `src/` engine, `starter/` sample sheet, `KIT.md`). **Read `kit/KIT.md` before writing
data**: it is the reference for every card kind, diagram type, widget and language.

Then read the project doc `claude/cheatsheet-library.md` (Projects tool). It lists every published sheet with its
artifact URL, and the rules Loc has set. If the topic already has a sheet, you are updating it (step 2b), never
publishing a second one.

If the kit cannot be fetched, take the same files from the GitHub repo's `kit/` folder (step 6 says how to attach
the repo). If neither works, say so and stop; a page improvised without it will not match the library.

## 2a. New sheet

```bash
cp -r kit/starter sheet      # then replace its content
```

Plan before writing. Decide the groups first, then sections, then cards:

- **Groups** (2 to 6), in the order a person would learn or build the thing. Each answers one question, written in
  the reader's words ("How do I serve HTTP requests?").
- **Sections** (2 to 6 per group), one topic each, with a 2 to 6 letter code.
- **Cards** (roughly 4 to 12 per section). One idea per card.
- **The annotated file**: one real file that puts the whole topic to work, shown at the top of the page (see "The
  annotated file at the top" in step 3). Sketch it with the outline: it shows which sections the topic needs.

For a large topic, show Loc the outline of groups and sections and ask which areas matter most before writing
hundreds of cards. For a small one, just build it.

Research anything that changes over time (current versions, release and end-of-support dates, deprecated APIs) on
the web before you state it, and put the date you checked in the footer.

## 2b. Existing sheet

Read the sheet's artifact (action `read`, its URL) to get the saved HTML file, then recover its sources:

```bash
python3 kit/split.py <saved-page>.html sheet
```

Edit the files in `sheet/`, rebuild, check, and publish to the **same URL**. If `split.py` reports that the page's
engine differs from the kit, that is fine: the rebuild uses the current kit, and the checks in step 4 cover it.

If the sheet has no annotated file, or its file still opens a group (`group` is set in `prog`, as on sheets made
before kit 1.1), tell Loc and offer to move it to the top and widen it to the whole topic. Do that only when he
says yes.

Sheets built before kit 1.4 have no `lead: true` cards. When you update one, give every section you touch its
opening diagram (step 3): mark the first diagram it already has, or draw a simple one. The registry says which
sheets still have sections without one.

## 3. Write the content

What makes these sheets useful, and why:

- **Common, everyday material only.** Loc removed specialised sections from the first sheet and asked for "just
  common things". If a card would only help one reader in fifty, leave it out or ask.
- **Plain words, short sentences.** He asked for content that is "clear and easy to understand". Explain a term the
  first time it appears. A section's `blurb` says what the topic is, as you would to a colleague new to it.
- **Code first.** Prefer a runnable snippet with a one-line note to a paragraph. Keep lines short enough to fit
  the card; the checks fail on code that scrolls sideways at desktop width.
- **Every section opens with a diagram, before any words.** Loc asked for this on every sheet (21 Dec 2026): "In
  each section before using words to explain can we have a diagram". Make the section's first card a diagram (or a
  picture widget such as a step-through) and mark it `lead: true` (kit 1.4): the kit then draws it above the blurb
  and the takeaways. It must be the section's first block, before any sub-heading, and full width. Keep it to one
  idea in a few boxes, with the names the section's cards use; when the section is about a wrong way and a right
  way, make it two-state. Plain beats clever: on the .NET sheet a 12-step walk through a whole request was "too
  complicated", and the middleware order alone, drawn vertically, was what he wanted.
- **Then the words, the same way every time:** `blurb`, then `short` with exactly three takeaways, then the cards.
  From about eight cards, split the section with sub-headings.
- **Warnings live on the card they are about.** Use `call: { kind: 'trap' | 'tip' | 'key', text }` on the card, not
  a loose callout, so the reader meets it at the right moment.
- **Use the right card kind.** Wrong versus right is a `gb` card. A choice between options is a `table` or a
  `picker` widget. An order of steps is a `steps` widget. A mechanism (who calls whom, what waits on what, what
  changes over time) is a diagram, ideally a two-state one that shows the problem and the fix.
- **Give the reader something to operate.** Loc likes interactive diagrams and widgets. Aim for at least one
  two-state diagram or widget per group where the topic has a real choice or state in it. Do not force one.
- **Tasks.** `NCS_TASKS` is the "I want to…" list on the map. Write tasks the way a person would search for them,
  and give every group at least one.
- **Title:** two to four words, the name of the thing ("React Cheatsheet"), no subtitle.

### The annotated file at the top

Every sheet opens with one real file that shows the whole topic at work, each line tagged with the section that
explains it. On the .NET sheet it is `shop.cs`, a complete orders API in about 100 lines. Loc asked for it because
it reveals the topic in a single file, and it doubles as a map: a click on a line jumps to its section. It is `prog`
in `00-meta.js` (KIT.md has the fields; the starter has a small one). Leave out `group`, so the file sits at the top
of the page, right under the hero, with a key to its tags beside it.

- **One plausible program, not a list of snippets.** Write what a reader would really build, with the same names
  as the cards (if the cards use `AppDb` and `OrderService`, so does the file), so the code they land on matches.
- **Reach most sections, force none.** Aim for a tag in every group and most sections, and skip a section rather
  than bend the file to reach it. The .NET file tags 25 of its 27 sections.
- **Tag the line that teaches.** A tag names the section that explains that exact line; a line that needs no
  explaining gets `''`. A short comment at the end of a line can say why it is there.
- **50 to 110 lines, each under about 76 characters**, so it reads without scrolling sideways on a laptop. Leave
  out imports and small types it only refers to, and say so in `cap`.
- **Embedded code keeps its language:** a SQL string inside C# gets `'sql'` as the line's third cell.
- Write it after the cards, then check each tag by hand. The build rejects a tag that is not a section id, but
  only you can tell whether that section really explains the line.

## 4. Build, check, look

```bash
python3 kit/build.py sheet -o <name>-cheatsheet.html     # stops with a list if the data is wrong
python3 kit/shot.py <name>-cheatsheet.html --shots shots # must end with "no problems found"
```

Fix every reported problem in the sheet, not in the kit. Then Read four or five of the screenshots it lists (at
least one light, one dark, one phone, one of the top of the page with the annotated file, and `light-desk-135` or
`light-mob-135`, the page at its largest text size) and look at them properly: is a diagram cramped, a label cut,
a card mostly empty, a widget confusing, a file line cut off? The checks cannot judge that. Notes printed by the
build are suggestions worth following.

Look at every lead diagram you added, not a sample. The checks miss two things that happen in them: an edge label
wider than the gap between two nodes (its plate hides the arrow; narrow the nodes or move the label with `ly`), and
a timeline bar label that doesn't fit its bar (it is drawn beside the bar, over the next one).

When you update an existing sheet, also confirm that cards you did not touch are unchanged (compare the old and new
`sheet/` files).

## 5. Publish and record

- Publish the HTML file with the Artifact tool. Follow that tool's own instructions for loading its design
  guidance first; the kit's page already meets the page contract, so do not restructure it.
- New sheet: no `url`, a one-word `icon`, a one-sentence `description`. Existing sheet: pass its `url`.
- The artifact server asks every page for a `<meta name="claude:search" content="...">` right after `<title>`: two to
  four plain sentences, under 600 characters, on what the page is and how it is used. The kit does not write it, so
  add it to the built file before publishing, and keep its text in the sheet's notes doc (a rebuild drops it).
- Add or update the sheet's row in `claude/cheatsheet-library.md` (read it, change it, write the whole doc back).

## 6. Update the GitHub repo

Loc keeps a public copy of the library in https://github.com/NgTuanLoc/Claude-Cheatsheet, served at
https://ngtuanloc.github.io/Claude-Cheatsheet/. Every sheet you publish or change goes there in the same task, so the
site and its README never fall behind the artifacts.

1. Attach the repo with push access (in this environment, the `add_repo` tool with owner `NgTuanLoc` and repo
   `Claude-Cheatsheet`), clone it as that tool says, and register the clone. If GitHub cannot be reached, tell Loc
   the artifact is published but the repo is not, and stop.
2. Follow the repo's own procedure for this one sheet: `.claude/skills/sync-cheatsheets/SKILL.md`, which loads as
   the `sync-cheatsheets` skill once the repo is registered. It rewrites claude.ai links, updates `manifest.json`,
   adds a README row for a new sheet, rebuilds the homepage with `home.py`, runs the link check, commits and pushes
   to `main`, which redeploys the site. For a sheet you just built:
   - Relink your local build: it is exactly what you published, without the wrapper line an Artifact `read` adds.
   - The manifest `version` is the version id in your publish result. A new sheet's row needs both ids: the short
     one from its URL and the long one in the header of an Artifact `read` of that URL.
   - The homepage sorts the sheets by topic. A new sheet's row also needs a `category` from the list at the top of
     `manifest.json`, a `short` name and a `blurb` of at most 100 characters. If no category fits, add one and tell Loc.
   - If the sheet's scope or versions changed, update its README row and its `blurb` to match its new lede.
   - If the link check flags pages you did not touch, leave them alone and mention them to Loc.
3. In the same commit, if you changed the kit, copy your `kit/` over the repo's. If the repo's
   `skills/cheatsheet-template/SKILL.md` differs from this skill's own `SKILL.md` (in the base directory shown when
   the skill loaded), compare them first: the repo's copy is the newer one when Loc has not saved a proposed change yet.
   Keep the newer text in the repo, and propose it to him again if this skill is behind.
4. Check that the `Deploy to GitHub Pages` run for your commit succeeds
   (`gh api 'repos/NgTuanLoc/claude-cheatsheet/actions/runs?per_page=3'`).

Then tell Loc in two or three sentences what the sheet covers, with the commit link, and anything he should decide
next. He prefers short, direct answers with concrete evidence over long explanations.

## Things that go wrong

- **A lone backslash or `${` in a data file.** The build rejects them because JavaScript would silently alter the
  code sample. Write `\\n` and split `${`.
- **Something light in dark mode.** Never make a surface by swapping the text and page colours; `shot.py` fails on
  it. This was a real bug Loc reported.
- **Losing sources.** Nothing needs saving outside the artifact: the published page carries the sheet's files, and
  `split.py` gets them back. The working folder does not survive the session.
- **Text that ignores the text-size setting.** Since kit 1.3 every page has A− / A+ in its toolbar (90% to 135%,
  remembered per browser), and every font size is `calc(size*var(--fs,1))`. Write plain sizes in `sheet.css` (the
  build rewrites them), never set a font size inline from a widget's JavaScript, and give a fixed-width box that
  holds a label an `em` width. `shot.py` fails on sideways scrolling, a card wider than its column or a label wider
  than its box at 135%. The pages not built from the kit (System Design Interview, Failure Modes & Fixes, the older
  System Design page) carry their own copy of the control: change them by hand to match.
- **A page without a way back.** Loc wants to reach the homepage from every page (25 Dec 2026). Since kit 1.5 the
  toolbar starts with a Home button, so there is nothing to do per sheet; the three pages above have their own copy of
  it. If a sheet adds its own control to the toolbar, make sure the bar still fits on one row at tablet and phone
  widths: `shot.py` fails when it doesn't, and labels can give way to icons in `sheet.css` (as on Auth Workflows).
- **Wanting a feature the kit lacks.** A custom widget goes in the sheet (`80-widgets.js`, `sheet.css`; see
  KIT.md). Change the kit itself only when every sheet should get the change, and follow "Changing the kit" in
  KIT.md, because it affects all published sheets.