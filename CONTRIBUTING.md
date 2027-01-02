# Contributing

Small, well-sourced improvements are welcome. Open a pull request; do not edit the generated HTML by hand. This repository currently has two editorial representations, not a single-source publishing system.

## Where to edit

Update the Markdown page **and** the matching section in `src/guide.html` when changing shared content. Keep the existing visual layout.

| Markdown | HTML section ID |
|---|---|
| `stories/from-pass-to-position.md` | `story` |
| `explore/real-world-robotics.md` | `rescue` |
| `explore/healthcare-and-daily-life.md` | `care` |
| `explore/military-robots-for-safety.md` | `military-safety` |
| `discuss/robotics-and-accountability.md` | `accountability` |
| `explore/new-frontiers.md` | `frontiers` |
| `explore/factories-and-construction.md` | `industry` |
| `explore/farms-and-food.md` | `farm` |
| `explore/throwing-robots.md` | `throw` |
| `explore/listen-and-watch.md` | `watch` |
| `explore/talks/sergey-levine.md` | `talk-sergey-levine` |
| `explore/talks/marc-raibert.md` | `talk-marc-raibert` |
| `explore/talks/ayanna-howard.md` | `talk-ayanna-howard` |
| `explore/talks/simone-giertz.md` | `talk-simone-giertz` |
| `explore/talks/rodney-brooks.md` | `talk-rodney-brooks` |
| `explore/talks/kate-darling.md` | `talk-kate-darling` |
| `explore/talks/russ-tedrake.md` | `talk-russ-tedrake` |
| `explore/talks/daniel-kokotajlo.md` | `talk-daniel-kokotajlo` |
| `explore/nature-and-curiosity.md` | `nature` |
| `discuss/questions-and-shared-standards.md` | `future` |
| `events/README.md` | `events` |
| `WHATS-NEW.md` | `whats-new` |
| `SOURCES.md` | `sources` |

A **one-page takeaway** covers one conversation: who is speaking, the main points, a few short clips, and something to think about or try. Many readers are students who are simply fascinated by robots, so keep these pages about the robots. One short “Push it further” question can open up the wider world, with a link to the accountability page for the rest. It is where Mutually Assured Prosperity comes in: draw it from something people in the interview did together, not from the day’s news. Read the full transcript first. Clips play through YouTube’s own player with a start and an end time; nothing is copied. Add the page to `TALKS` in the builder (not `PAGES`), to `PAIRS` in the sync checker, and to the “News you can use” list at the top of Listen & watch.

**What’s new** appears in a box at the top of the home page and in the menu. The box takes its date and text from the newest entry in `whats-new`, so each new date needs a one-line `<p class="latest">` summary right under it. Put the same line in `WHATS-NEW.md` and in the README’s What’s new line. For an update within a longer page, put a stable, descriptive ID on the relevant heading and link directly to that fragment in `src/guide.html`; use the corresponding heading link in `WHATS-NEW.md`. Link to a page as a whole only when the update concerns that whole page.

The README is a landing page rather than an exact copy. Review its summaries, counts and curator information alongside the homepage sections `start`, `guide` and `curator`. Keep the four visual-guide source links in the README. If a new section is added, update `PAGES` and `GROUPS` in the builder and `PAIRS` in the sync checker. Mirror the navigation groups in the Markdown README.

Present sources with the title/link first and a brief explanation beneath it. Distinguish deployed tools, research and design questions. Use original sources, verify the final links, and avoid em dashes in new prose.

## Build and check

Python 3.10 or later is required. The builder uses the standard library; the checker uses a pinned CommonMark parser.

```sh
python -m venv .venv
# Windows: .venv\Scripts\activate
. .venv/bin/activate
python -m pip install -r tools/requirements-checks.txt
python tools/build_pages.py
python -m unittest discover -s tests -v
python tools/check_sync.py
python tools/check-wording.py
```

Commit the source edits and regenerated pages together. `src/site-date.txt` is the editorial date in `YYYY-MM-DD` form. Update it for a substantive content revision, not merely because a build ran. `SITE_DATE=YYYY-MM-DD` can override it for a local preview; the checker always uses the committed date. The footer carries no month, so it can’t go stale: its year changes by itself each January 1 in the visitor’s browser, and it links to What’s new. A check date belongs beside the item that was checked, as on the Events page, and changes only after an actual check. The whole collection’s sources were last checked together in November 2026.

The checks run on pull requests, read repository contents only, and do not deploy. They check:

- Byte-for-byte freshness of the homepage, 14 section pages and sitemap, generated in a temporary directory.
- External hyperlink parity within each mapped section, including reference-style Markdown links and HTML entities. Query parameters and fragments remain significant.
- Presence of the visual-guide source links in the README.
- Lex Fridman conversation counts against the actual guest ribbons.
- Existing builder assertions for section mapping and fragment destinations.

These are modest guardrails, not proof that all prose matches or every external page works. They do not audit downloadable PDFs, compare all README prose, test external availability, or replace visual/accessibility review. Deliberately different content needs human review rather than a blanket URL-ignore list. Open final pages in a browser when changing presentation; check any changed external links manually.

## Before requesting review

- [ ] Updated both editorial versions where applicable.
- [ ] Checked names, dates, counts and source explanations.
- [ ] Rebuilt and ran the tests and sync check.
- [ ] Included generated changes and checked the final links.
- [ ] Described any intentional differences or remaining limitations.

GitHub Pages settings and publication are outside these checks. **The AI that opened a pull request merges it itself** once the work is complete, checks are clean and there is no conflict (Brad, December 12, 2026 – replaces the earlier rule that a pull request is not approval to merge). It holds one open only when Brad has asked to review that item first, or when it conflicts with a standing order – then it raises it to him with a recommendation. A pull request is still not approval to change deployment or GitHub Pages settings.
