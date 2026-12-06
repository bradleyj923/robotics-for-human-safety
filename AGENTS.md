# Robotics for Human Safety: maintainer handoff

## Start here

This is the public `bradleyj923/robotics-for-human-safety` project, not a private research repository or the personal-site repository. The [live guide](https://bradleyj923.github.io/robotics-for-human-safety/) and [text edition](README.md) serve students, educators, responders and curious builders. Read [CONTRIBUTING.md](CONTRIBUTING.md) first for the section map and exact build and verification commands. Check the latest `main` and relevant open PRs before editing, even if this file is on a handoff branch.

## What is already shipped

- [#3](https://github.com/bradleyj923/robotics-for-human-safety/pull/3): the guide has 14 sections grouped into **Protect people**, **Build and explore**, and **Stories and resources**. Keep the homepage's compact icons, grouped navigation and mobile readability; add visual material only where it helps someone understand or find something.
- [#4](https://github.com/bradleyj923/robotics-for-human-safety/pull/4): replaced the broken military medical research link with the Army report. The report supports a claim about flight testing of remote critical-care functions, not improved patient outcomes.
- [#5](https://github.com/bradleyj923/robotics-for-human-safety/pull/5): added a balanced international discussion to [Who is accountable?](discuss/robotics-and-accountability.md). The question is what safeguards rivals can agree to and verify, not which country to cheer for.
- [Listen & watch](explore/listen-and-watch.md) carries the November 2026 robotics news roundup. Verify each new edition before swapping it in. Do not reopen shipped work without a new request or a verified problem.

## How to work

1. Keep the visual and text-friendly editions together. Change the relevant Markdown and matching section of `src/guide.html`, then rebuild. Do not hand-edit generated pages. Reuse the existing visual language; keep color from being the only cue. Use descriptive alt text, and add only original or appropriately licensed visuals with attribution as needed.
2. Match claims to dated, preferably primary sources. Put the source title or link first and a short explanation below it. Distinguish deployment, test, proposal and outcome. Verify new links and redirects; name what you could not verify.
3. For military and AI coverage, focus on non-offensive uses that protect people, civilian harm, human accountability and verifiable common safeguards. Apply the same evidence standard across countries. Distinguish attendance, endorsement, votes and binding commitments. Do not add operational weapons, targeting, attack, or intrusion instructions. Do not bring private correspondence, private drafts, or personal anecdotes from other workspaces into this public repo.
4. For changes to the guide, run the build, unit tests and sync check from CONTRIBUTING.md. Inspect the changed routes on phone and desktop if presentation changed. After an authorized merge, verify what is actually live before calling it published.
5. Put ordinary edits on a branch and open a PR. Include what changed, sources, checks run, open decisions, and the next action if any. Cross-AI reviews should name the exact PR or commit reviewed and distinguish must-fix defects from suggestions. Keep ownership and next steps in GitHub rather than in a single chat. Do not merge, change Pages settings, or publish to a different site without authorization.

## Copy-ready session prompt

> Work in `bradleyj923/robotics-for-human-safety`. Start with this handoff and `CONTRIBUTING.md`, then check `main` and open pull requests so you do not repeat finished work. Treat this as my ongoing robotics workspace. For the first turn, orient yourself read-only and give me a short status with the live site, text edition, and any real open issue. On later requests, make scoped changes to both editions as needed, rebuild and test, and leave a pull request with sources and verification so Dot, Claude, or Gemini can pick it up without this session's history. Keep defense coverage on protecting people and on governance. Don't merge or change deployment settings unless I ask.
