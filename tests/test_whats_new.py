"""Ensure What's New points to the actual updated sections, not page headers."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = set()
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        if tag == 'a' and attrs.get('href'):
            self.links.add(attrs['href'])


class WhatsNewTests(unittest.TestCase):
    def test_specific_updates_have_deep_links(self):
        page = Page(ROOT / 'whats-new.html')
        self.assertTrue({
            '#happy-2027',
            'build-a-better-future.html#technology-convergence',
            'build-a-better-future.html#autonomous-ship-safety',
            'build-a-better-future.html#korea-humanoid-safety',
            'rescue-and-response.html#roboscout-triage',
            'rescue-and-response.html#ground-robot-evacuation',
            'rescue-and-response.html#pungdeong-rescue',
            'talk-kate-darling.html#kate-darling-highlights',
            'listen-and-watch.html#news-you-can-use',
            'listen-and-watch.html#lex-fridman-chapters',
            'robotics-and-accountability.html#vehicle-chip-bills',
        } <= page.links)

    def test_home_greeting_lands_before_art_and_update_headlines(self):
        home = Page(ROOT / 'index.html')
        self.assertIn('whats-new.html#happy-2027', home.links)
        content = (ROOT / 'whats-new.html').read_text(encoding='utf-8')
        date = content.index('<h3 id="happy-2027">January 1, 2027</h3>')
        art = content.index('img src="assets/happy-2027.webp"')
        headlines = content.index('<h4 class="updates-heading">Latest updates</h4>')
        first = content.index('href="build-a-better-future.html#technology-convergence"')
        last = content.index('href="build-a-better-future.html#korea-humanoid-safety"')
        self.assertTrue(date < art < headlines < first < last)

    def test_illustrations_are_accessible_and_packaged(self):
        for page, asset in [('whats-new.html', 'happy-2027.webp'),
                            ('build-a-better-future.html', 'technology-convergence.webp')]:
            content = (ROOT / page).read_text(encoding='utf-8')
            self.assertRegex(content, rf'<img src="assets/{asset}" alt="[^"]+" width="\d+" height="\d+"')
            self.assertTrue((ROOT / 'assets' / asset).is_file())
            self.assertIn('assets/update-illustrations.css', content)
        section = (ROOT / 'build-a-better-future.html').read_text(encoding='utf-8')
        self.assertTrue(section.index('id="technology-convergence"') <
                        section.index('assets/technology-convergence.webp') <
                        section.index('The survey ranked technologies separately'))

    def test_all_local_fragment_links_have_a_destination(self):
        for href in Page(ROOT / 'whats-new.html').links:
            split = urlsplit(href)
            if split.scheme or split.netloc or not split.fragment:
                continue
            path = ROOT / (split.path or 'whats-new.html')
            if path.is_dir():
                path /= 'index.html'
            with self.subTest(href=href):
                self.assertTrue(path.is_file(), f'Missing page for {href}')
                self.assertIn(split.fragment, Page(path).ids, f'Missing destination for {href}')
