"""Build the site's pages from the single source file.

    python tools/build_pages.py

Reads  src/guide.html  (the whole guide as one long page; edit this file)
Writes index.html, one page per section, and sitemap.xml at the repo root.

The generated pages are committed so GitHub Pages can serve them. Do not edit
them by hand: change src/guide.html (and the matching text file under
explore/, stories/ or discuss/), then run this script again.
"""
import datetime
import html
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://bradleyj923.github.io/robotics-for-human-safety/"
SITE = "Robotics for Human Safety"

# section id -> (file name, navigation label, one-line description)
PAGES = [
    ("story", "why-it-matters.html", "Why it matters",
     "The personal story behind this collection and the question that started it."),
    ("rescue", "rescue-and-response.html", "Rescue & response",
     "Drone-delivered defibrillators, firefighting robots, indoor mapping and hazard sensing, with what is deployed and what is still research."),
    ("care", "health-and-daily-life.html", "Health & daily life",
     "Exoskeletons, walking assistance, and robots for independence and companionship, with the questions of consent they raise."),
    ("military-safety", "military-robots-for-safety.html", "Military robots that protect people",
     "Protective uses, possible failures and safeguards for military robotics."),
    ("accountability", "robotics-and-accountability.html", "Who is accountable?",
     "Human control, civilian protection and how rivals can cooperate and prosper."),
    ("frontiers", "space-and-surgery.html", "Space & surgery",
     "Space robots, a rocket caught by its launch tower, robotic surgery at a distance and next-generation networks."),
    ("industry", "factories-and-construction.html", "Factories & construction",
     "Lights-out factories, what a machine can sense in the dark, what is easy and hard to automate, and autonomous equipment on building sites."),
    ("farm", "farms-and-food.html", "Farms & food",
     "Reading crop stress from a camera, robots already working in fields, dairy sensing and the hidden danger of manure storage."),
    ("throw", "throwing-robots.html", "Throwing robots",
     "Why throwing accurately is a serious robotics problem, the physics behind it, and where else the skill is needed."),
    ("watch", "listen-and-watch.html", "Listen & watch",
     "Conversations and videos worth your time, with what to look for in each."),
    ("nature", "learn-from-nature.html", "Learn from nature",
     "Biomimicry, the two ledgers, and why curiosity comes before credentials."),
    ("future", "build-a-better-future.html", "Build a better future",
     "Shared problems, shared standards, and a design challenge for a group."),
    ("events", "events.html", "Events", "Dates and events connected to this collection."),
    ("whats-new", "whats-new.html", "What's new",
     "New additions and substantive updates, newest first, with the last update date."),
    ("sources", "sources.html", "Sources", "Sources and the editorial approach behind every example."),
]
# One-page takeaways of single conversations. They hang off Listen & watch
# instead of taking a tile on the home page. Newest first.
TALKS = [
    ("talk-sergey-levine", "talk-sergey-levine.html", "Sergey Levine on robots that learn",
     "A one-page takeaway of a 71-minute interview: who he is, his main points, five short clips and what to think about."),
    ("talk-marc-raibert", "talk-marc-raibert.html", "Marc Raibert on robots that fall",
     "A one-page takeaway: the founder of Boston Dynamics, 109 tries, five short clips and something to try."),
    ("talk-ayanna-howard", "talk-ayanna-howard.html", "Ayanna Howard on trusting robots",
     "A one-page takeaway: would you follow a robot out of a burning building? Five short clips and something to try."),
    ("talk-simone-giertz", "talk-simone-giertz.html", "Simone Giertz on robots that flop",
     "A one-page takeaway: an inventor who got famous for machines that make a mess. Five short clips and something to build."),
    ("talk-rodney-brooks", "talk-rodney-brooks.html", "Rodney Brooks on hard and easy",
     "A one-page takeaway: the co-founder of the company behind the Roomba on what is really hard. Five short clips and something to try."),
    ("talk-kate-darling", "talk-kate-darling.html", "Kate Darling on robots as animals",
     "A one-page takeaway: a robot researcher on grocery store robots, pigeons and falling for a machine. Five short clips and something to try."),
    ("talk-russ-tedrake", "talk-russ-tedrake.html", "Russ Tedrake on letting go",
     "A one-page takeaway: an MIT robot builder on walking downhill, falling out of a car and picking up an egg. Five short clips and something to try."),
    ("talk-daniel-kokotajlo", "talk-daniel-kokotajlo.html", "Daniel Kokotajlo on guessing the future",
     "A one-page takeaway: a forecaster on writing down your guesses, playing war games and checking a promise. Five short clips and something to try."),
]
GROUPS = [('protect', 'Protect people', [('rescue', '🔥'), ('care', '✚'), ('military-safety', '⬟'), ('accountability', '⚖')]), ('build', 'Build and explore', [('frontiers', '✦'), ('industry', '⚙'), ('farm', '♣'), ('throw', '◉'), ('nature', '❋')]), ('learn', 'Stories and resources', [('story', '✎'), ('watch', '▶'), ('future', '✧'), ('events', '▦'), ('sources', '☷')])]
# Shown at the top of the home page and in the menu instead of as a tile.
TOP_PAGES = ["whats-new"]
HOME_SECTIONS = ["start", "guide", "curator"]
EDITORIAL_CSS_PAGES = {
    "military-robots-for-safety.html", "robotics-and-accountability.html", "events.html", "listen-and-watch.html",
}
HOME_DESC = ("A field guide for curious students and builders: rescue stories, real engineering "
             "examples and a challenge at the end of each. Curated by Bradley Shogren.")

EXTRA_CSS = '\n.section-menu{padding-top:26px}.group{--ink:#06645e;--tint:#e8f6f1;--edge:#add7c8;margin-block:24px}\n.group.build{--ink:#244d8d;--tint:#edf3ff;--edge:#bdcdee}.group.learn{--ink:#785014;--tint:#fff5df;--edge:#e6d0a2}\n.group h3{font-size:17px;margin:0 0 10px;padding:0;border:0;color:var(--ink)}\n.tile-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}\n.tile{display:flex;gap:10px;align-items:flex-start;min-width:0;min-height:72px;white-space:normal;background:var(--tint);border:1px solid var(--edge);border-radius:15px;padding:12px;color:var(--ink);text-decoration:none;line-height:1.35}\n.tile:hover{border-color:var(--ink)}.tile:hover b{text-decoration:underline}.tile b{display:block}.tile small{display:block;color:#3e5362;font-size:.78rem;margin-top:3px}\n.tile-icon{flex:0 0 32px;width:32px;height:32px;display:grid;place-items:center;background:#fff;border-radius:50%;font-size:17px;font-weight:700}\n.route-art{margin:0 0 22px}.route-art img{display:block;width:100%;border-radius:15px}.route-art figcaption{color:#3e5362;font-size:14px;margin-top:6px}\n@media(max-width:740px){.tile-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}\n@media(max-width:470px){.tile-grid{grid-template-columns:1fr}.tile{min-height:58px}.tile small{font-size:.83rem}}\n@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}\n' + (
    ".hub{display:grid;gap:10px;margin:18px 0 6px}"
    ".hub a{display:block;white-space:normal;font-size:1em;padding:14px 16px;border:1px solid #dbe5e9;"
    "border-radius:10px;text-decoration:none;background:#fff}"
    ".hub a b{display:block;color:#006f73;font-size:18px;margin-bottom:3px}"
    ".hub a span{display:block;color:#3d5463;font-size:15px;line-height:1.45}"
    ".pager{display:flex;flex-wrap:wrap;gap:10px 22px;justify-content:space-between;margin:26px 0 0;"
    "padding-top:14px;border-top:1px solid #dbe5e9;font-size:14px}"
    ".pager a{white-space:normal}"
    ".latest-box{padding:20px clamp(18px,4vw,48px);background:#e8f6f1;border-color:#add7c8}"
    ".latest-box h2{font-size:20px;margin:0 0 6px;text-wrap:balance}.latest-box p{margin:0 0 6px}.latest-box p:last-child{margin:0}"
    "@media(max-width:400px){nav .inner{column-gap:10px}nav{padding-left:12px;padding-right:12px}}"
    "nav a[aria-current=page]{text-decoration:underline;text-underline-offset:5px}"
    "header .eyebrow a{color:inherit;text-decoration:none;font-size:inherit;display:inline}"
    "header.sub{padding-top:30px;padding-bottom:26px}"
    "body{font-size:18px}@media(max-width:600px){body{font-size:18px;line-height:1.7}}"
)


def read(path):
    with io.open(os.path.join(ROOT, path), encoding="utf-8", newline="") as f:
        return f.read().replace("\r\n", "\n")


def write(path, text):
    with io.open(os.path.join(ROOT, path), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    src = read("src/guide.html")
    # Editorial date, not build time: a rebuild must not imply a new review.
    date_text = os.environ.get("SITE_DATE", read("src/site-date.txt").strip())
    updated = datetime.date.fromisoformat(date_text)
    months = ("January February March April May June July August September "
              "October November December").split()
    src = src.replace("{{UPDATED}}", f"{months[updated.month - 1]} {updated.year}")
    head_end = src.index("</head>")
    style = re.search(r"(?s)<style>(.*?)</style>", src[:head_end]).group(1)
    header = re.search(r"(?s)<header id=\"top\">.*?</header>", src).group(0)
    eyebrow = re.search(r"<div class=\"eyebrow\">(.*?)</div>", header).group(1)
    footer = re.search(r"(?s)<footer>.*?</footer>", src).group(0)
    intro = re.search(r"(?s)<div class=\"intro-grid\">.*?</div></div>", src)
    intro = intro.group(0) if intro else ""

    # sections, in document order
    sections = {}
    for m in re.finditer(r"(?s)<section id=\"([^\"]+)\">.*?</section>", src):
        sections[m.group(1)] = m.group(0)
    known = [p[0] for p in PAGES + TALKS] + HOME_SECTIONS
    missing = [k for k in sections if k not in known]
    assert not missing, "section with no page assigned: %s" % missing
    assert all(k in sections for k in known), "a listed section is not in src/guide.html"

    # where every id lives
    where = {"top": None}
    for sid in HOME_SECTIONS:
        for i in re.findall(r"\bid=\"([^\"]+)\"", sections[sid]):
            where[i] = "index.html"
    for sid, fname, _, _ in PAGES + TALKS:
        for i in re.findall(r"\bid=\"([^\"]+)\"", sections[sid]):
            where[i] = fname

    def relink(fragment, this_file):
        def fix(m):
            target = m.group(1)
            if target == "top":
                return 'href="#top"'
            page = where.get(target)
            assert page is not None, "link to unknown id #%s" % target
            if page == this_file:
                return 'href="#%s"' % target
            if page == "index.html":
                return 'href="./#%s"' % target
            # a link to a whole section goes to the top of its page
            if any(target == p[0] for p in PAGES + TALKS):
                return 'href="%s"' % page
            return 'href="%s#%s"' % (page, target)
        return re.sub(r'href="#([^"]*)"', fix, fragment)

    def nav(this_file):
        out = ['<nav aria-label="Sections"><div class="inner">']
        cur = ' aria-current="page"' if this_file == "index.html" else ""
        out.append('<a href="./"%s>Start here</a>' % cur)
        out.append('<a href="%s">All sections</a>' % ("#sections" if this_file == "index.html" else "./#sections"))
        out.append('<a href="listen-and-watch.html"%s>Listen &amp; watch</a>' %
                   (' aria-current="page"' if this_file == "listen-and-watch.html" else ""))
        out.append('<a href="whats-new.html"%s>What\'s new</a>' %
                   (' aria-current="page"' if this_file == "whats-new.html" else ""))
        out.append("</div></nav>")
        return "".join(out)

    def page(this_file, title, desc, header_html, body):
        url = BASE + ("" if this_file == "index.html" else this_file)
        editorial_css = (
            '<link rel="stylesheet" href="assets/editorial.css">'
            if this_file in EDITORIAL_CSS_PAGES else ""
        )
        if this_file in [t[1] for t in TALKS]:
            editorial_css = '<link rel="stylesheet" href="assets/talks.css">'
        if this_file in {"whats-new.html", "build-a-better-future.html"}:
            editorial_css += '<link rel="stylesheet" href="assets/update-illustrations.css">'
        return (
            '<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            "<title>%s</title>"
            '<meta name="description" content="%s">'
            '<link rel="canonical" href="%s">'
            '<meta property="og:type" content="article"><meta property="og:site_name" content="%s">'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s">'
            '<meta property="og:url" content="%s">'
            "<style>%s%s</style>%s</head><body>%s%s<main>%s</main>%s</body></html>\n"
        ) % (html.escape(title), html.escape(desc, quote=True), url, SITE, html.escape(title, quote=True),
             html.escape(desc, quote=True), url, style, EXTRA_CSS, editorial_css, header_html, nav(this_file), body, footer)

    # ---- home page
    hub = ['<section class="section-menu" id="sections"><span class="tag">EXPLORE THE GUIDE</span>'
           '<div style="height:18px"></div><h2>Choose where to start</h2>'
           '<p>Find a topic, read one example and bring back a question.</p>']
    routes = {sid: (fname, label, desc) for sid, fname, label, desc in PAGES}
    grouped = [sid for _, _, items in GROUPS for sid, _ in items]
    assert sorted(grouped + TOP_PAGES) == sorted(routes), "Each topic needs exactly one navigation group"
    for key, title, items in GROUPS:
        hub.append(f'<div class="group {key}"><h3>{title}</h3><div class="tile-grid">')
        for sid, icon in items:
            fname, label, desc = routes[sid]
            hub.append(f'<a class="tile" href="{fname}"><span class="tile-icon" aria-hidden="true">{icon}</span>'
                       f'<span><b>{html.escape(label)}</b><small>{html.escape(desc)}</small></span></a>')
        hub.append("</div></div>")
    hub.append("</section>")
    redirect = {}
    for i, pg in where.items():
        if pg and pg != "index.html":
            redirect[i] = pg if any(i == p[0] for p in PAGES + TALKS) else "%s#%s" % (pg, i)
    script = ("<script>(function(){var m=%s;function go(){var h=location.hash.slice(1);"
              "if(m[h]){location.replace(m[h]);}}go();window.addEventListener('hashchange',go);})();</script>") % (
        "{" + ",".join('"%s":"%s"' % kv for kv in sorted(redirect.items())) + "}")
    # The box above the topic tiles shows the newest date on the What's new page
    # and the one-line summary (class "latest") written directly under it.
    date_heading = r'<h3(?:\s+[^>]*)?>([^<]+)</h3>'
    newest = re.search(date_heading + r'\s*<p class="latest">(.*?)</p>', sections["whats-new"])
    first_date = re.search(date_heading, sections["whats-new"]).group(1)
    assert newest and newest.group(1) == first_date, (
        'The newest date on What\'s new needs a one-line <p class="latest"> summary under it')
    latest = ('<section class="latest-box" id="latest"><h2>What\'s new · %s</h2><p>%s</p>'
              '<p><a href="whats-new.html">See all updates</a></p></section>') % (
        first_date, relink(newest.group(2), "index.html"))
    home_body = latest + "".join(hub) + intro + relink(sections["start"], "index.html") + relink(sections["guide"], "index.html") + relink(sections["curator"], "index.html")
    home = page("index.html", SITE, HOME_DESC, header, home_body)
    home = home.replace("</body>", script + "</body>")
    write("index.html", home)

    # ---- section pages
    for n, (sid, fname, label, desc) in enumerate(PAGES):
        sub_header = (
            '<header id="top" class="sub"><div class="inner"><div class="eyebrow"><a href="./">%s</a> · %s</div>'
            "<h1>%s</h1><p>%s</p></div></header>"
        ) % (SITE, eyebrow.split(" · ")[0], label, html.escape(desc))
        prev_link = ('<a href="%s">← %s</a>' % (PAGES[n - 1][1], PAGES[n - 1][2])) if n else '<a href="./">← Start here</a>'
        next_link = ('<a href="%s">%s →</a>' % (PAGES[n + 1][1], PAGES[n + 1][2])) if n + 1 < len(PAGES) else '<a href="./">Back to the start →</a>'
        pager = '<div class="pager">%s<a href="./#sections">All sections</a>%s</div>' % (prev_link, next_link)
        body = relink(sections[sid], fname).replace("</section>", pager + "</section>")
        write(fname, page(fname, "%s – %s" % (label.replace("&", "and"), SITE), desc, sub_header, body))

    # ---- one-page takeaways
    for sid, fname, label, desc in TALKS:
        sub_header = (
            '<header id="top" class="sub"><div class="inner"><div class="eyebrow"><a href="./">%s</a> · Listen &amp; watch</div>'
            "<h1>%s</h1><p>%s</p></div></header>"
        ) % (SITE, html.escape(label), html.escape(desc))
        pager = ('<div class="pager"><a href="listen-and-watch.html">← Listen &amp; watch</a>'
                 '<a href="./#sections">All sections</a></div>')
        body = relink(sections[sid], fname).replace("</section>", pager + "</section>")
        body += '<script src="assets/talks.js"></script>'
        write(fname, page(fname, "%s – %s" % (label, SITE), desc, sub_header, body))

    # ---- sitemap
    urls = [BASE] + [BASE + p[1] for p in PAGES + TALKS]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join("  <url><loc>%s</loc></url>\n" % u for u in urls) + "</urlset>\n")
    print("built index.html, %d section pages and one-page takeaways: %d" % (len(PAGES), len(TALKS)))


if __name__ == "__main__":
    main()
