#!/usr/bin/env python3
"""Page wording check: every published page is in final form (see AGENTS.md).

  python3 tools/check-wording.py [folder ...]     read the pages in these folders (default: this repository)
  python3 tools/check-wording.py --test           confirm that the check itself works

It looks for notes about authorship or drafting and for lines that hedge a whole page. A specific limit,
stated beside the point it concerns, is fine. If the check is wrong about a line, fix the check in the open.
"""
import os, re, sys

TOOL = r"(AI|artificial intelligence|ChatGPT|GPT|Claude|Gemini|Copilot|Perplexity|Codex|Antigravity)"
MADE = r"(drafted|prepared|written|created|generated|compiled|produced|assembled|researched)"
WHO = r"(\w+(['’]s| [A-Z]\w+['’]s)|my|our|his|her|their|the author['’]s)"
RULES = [re.compile(p, re.I) for p in (
    rf"\bnot (yet |necessarily )*{WHO} (own |final |personal |considered |settled |last )+(\w+ )?(answer|view|position|opinion|word|thought)",
    r"\b(discussion|reading|educational) companion\b",
    rf"(^|[·|.(*_>•-]\s*|\bby [A-Z]\w+[ ,(]+)\W*{MADE}\W*\b(with|by|using)\b:?\W*{TOOL}\b",
    rf"\b{MADE}\b[^.|\n]{{0,30}}\b(with|using|through)\b[^.|\n]{{0,15}}\b{TOOL}\b['’\s-]*(help|assistance|support)\b",
    rf"\bwith (the )?(help|assistance|aid) (of|from) (an? )?{TOOL}\b",
    r"\bAI[- ](generated|drafted|written|assisted|prepared) (content|draft|document|page|summary|note|text|companion|essay)s?\b.{0,40}(may|not|verify|check)",
    r"\bdraft in \w+['’]s voice\b",
    r"\b(this|these) (page|essay|article|post|piece|note|document|guide|site|website|material|work)s? (is|are) (only |just |still )?(not |in)?(a (rough|first|working|preliminary) draft|unfinished|incomplete|authoritative|a work in progress|preliminary)\b",
    r"\b(rough|preliminary|unfinished|half-formed) (thoughts|notes|ideas|draft) (only|and nothing more|at best)\b",
    r"\b(take|read) (this|it|these) with a grain of salt\b",
    r"\bnot (yet )?(been )?(reviewed|approved|endorsed|checked) by the author\b",
)]
PAGES = (".md", ".html", ".htm", ".txt")
SKIP = {"AGENTS.md", "CLAUDE.md", "GEMINI.md", "copilot-instructions.md"}
SKIP_DIRS = {".git", "node_modules", "reviews", "docs"}


def problems(text):
    for i, line in enumerate(text.split("\n"), 1):
        for r in RULES:
            m = r.search(line)
            if m:
                yield i, line[max(0, m.start() - 40):m.end() + 40].strip()
                break


def pages(folder):
    for d, dirs, files in os.walk(folder):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if f.lower().endswith(PAGES) and f not in SKIP:
                yield os.path.join(d, f)


def main(argv):
    if argv == ["--test"]:
        bad = ["A discussion companion on the topic.", "Prepared with ChatGPT.", "Written with the help of AI.",
               "This is not the author's final answer.", "This page is a work in progress.", "By Pat (drafted with Claude)"]
        good = ["Status: proposed rule, comments open.", "The study had 40 patients, so it can't show a rare effect.",
                "AI-generated pictures often get hands wrong.", "A robot is not a person's only helper.", "Sources read December 25, 2026."]
        wrong = [b for b in bad if not list(problems(b))] + [g for g in good if list(problems(g))]
        print("Self-test passed." if not wrong else f"Self-test failed: {wrong}")
        return bool(wrong)
    n = 0
    for folder in argv or ["."]:
        for p in sorted(pages(folder)):
            for i, words in problems(open(p, encoding="utf-8", errors="replace").read()):
                n += 1
                print(f"::error file={os.path.relpath(p)},line={i}::Pages are published in final form. Rewrite or remove: {words}")
    print("Every page is in final form." if not n else f"{n} line(s) to rewrite. State a specific limit beside the point it concerns, and leave out notes about how the page was made.")
    return bool(n)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
