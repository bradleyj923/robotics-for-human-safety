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
