"""Offline tests: sample feeds and a stand-in for Claude, so no internet or API key is needed."""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

from pipeline import choose, fetch, run, store
from pipeline.common import longest_copied_run, settings, similar

NOW = datetime.now(timezone.utc)
FIX = Path(__file__).parent / "fixtures"


def rss(items):
    body = "".join(
        f"<item><title>{t}</title><link>{u}</link><pubDate>{d.strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate>"
        f"<description>{s}</description></item>" for t, u, d, s in items)
    return f'<?xml version="1.0"?><rss version="2.0"><channel><title>t</title>{body}</channel></rss>'


LAB = {"name": "Example Lab", "weight": 3, "tags": ["New models"]}
PRESS = {"name": "Example Tech News", "weight": 1}
SEARCH = {"name": "Example Search News", "weight": 2, "tags": ["AI search"], "filter": True}


def sample_items():
    h = timedelta(hours=1)
    return (
        fetch.parse_feed(rss([
            ("Example Lab releases Nova 2 model for coding", "https://lab.example/nova-2", NOW - 2 * h,
             "Example Lab today released Nova 2, a model for software engineering tasks, priced at $3 per million input tokens."),
            ("Example Lab old post", "https://lab.example/old", NOW - 100 * h, "Old news about a model."),
        ]), LAB)
        + fetch.parse_feed(rss([
            ("Example Lab launches Nova 2 coding model", "https://press.example/nova2", NOW - h,
             "Example Lab has launched Nova 2, its new coding model."),
        ]), PRESS)
        + fetch.parse_feed(rss([
            ("Search engine adds AI Mode ads in follow-up questions", "https://search.example/ads", NOW - 3 * h,
             "Ads now appear in AI Mode follow-up questions."),
            ("Local listings get a new button", "https://search.example/button", NOW - 3 * h,
             "A new button for business listings, said the company."),
        ]), SEARCH)
    )


class FakeClient:
    """Stands in for the Anthropic client. Returns a draft, then a fact-check result."""

    def __init__(self, draft, check):
        self.replies = []
        self.draft, self.check = draft, check
        self.messages = self

    def create(self, model, max_tokens, system, messages, **kw):
        out = self.check if "fact-checker" in system else self.draft
        if callable(out):
            out = out(messages[0]["content"])
        return SimpleNamespace(content=[SimpleNamespace(type="tool_use", input=out)], stop_reason="tool_use")


GOOD_DRAFT = {
    "newsworthy": True,
    "headline": "Example Lab releases Nova 2, a model built for coding",
    "summary": "The model is aimed at software engineering work.",
    "body": "Example Lab has released Nova 2, a new AI model designed for software engineering.\n\n"
            "The company said it costs $3 per million input tokens. Tech press also covered the launch.",
    "why_it_matters": "Teams writing code with AI have another option to compare on price.",
    "tags": ["New models", "Not a section"],
}
PASS = {"claims": [{"claim": "Nova 2 released", "supported": True}], "passed": True}
FAIL = {"claims": [{"claim": "Nova 2 beats every rival", "supported": False, "note": "not in sources"}], "passed": False}


@pytest.fixture
def tmp_repo(tmp_path, monkeypatch):
    for name in ("articles", "flagged"):
        (tmp_path / name).mkdir()
    monkeypatch.setattr(store, "ARTICLES", tmp_path / "articles")
    monkeypatch.setattr(store, "FLAGGED", tmp_path / "flagged")
    monkeypatch.setattr(store, "STATE", tmp_path / "state")
    (tmp_path / "state").mkdir()
    return tmp_path


def test_parse_and_filter():
    items = sample_items()
    assert len(items) == 5
    assert choose.is_ai(items[3], settings()["ai_keywords"])
    assert not choose.is_ai(items[4], settings()["ai_keywords"])  # "said" must not match "AI"


def test_choose_groups_same_story_and_ranks():
    stories = choose.choose(sample_items(), seen_urls=set(), published_titles=[], settings=settings(), now=NOW)
    assert [len(s["items"]) for s in stories] == [2, 1]  # lab + press grouped, old post dropped
    assert stories[0]["items"][0]["source"] == "Example Lab"  # primary source first
    assert stories[0]["score"] == 4


def test_choose_skips_seen_and_already_published():
    s = choose.choose(sample_items(), seen_urls={"https://search.example/ads"},
                      published_titles=["Example Lab releases Nova 2 model for coding"], settings=settings(), now=NOW)
    assert s == []


def test_page_parser():
    html = '<a href="/news/claude-update">Introducing a new model update today</a><a href="/careers">Jobs</a><a href="/news/x">Short</a>'
    items = fetch.parse_page(html, {"name": "Lab", "url": "https://lab.example/news", "link_contains": "/news/"})
    assert [i["url"] for i in items] == ["https://lab.example/news/claude-update"]


def test_copy_check():
    assert longest_copied_run("one two three four five", "x two three four y") == 3


def test_similar():
    assert similar("Example Lab releases Nova 2 model", "Example Lab launches Nova 2 model") > 0.55
    assert similar("Example Lab releases Nova 2 model", "Search ads come to AI Mode") < 0.45  # well under the 0.55 threshold


def test_full_run_good_draft(tmp_repo):
    res = run.run(items=sample_items(), client=FakeClient(GOOD_DRAFT, PASS), read_text=lambda u, f: f)
    assert len(res["saved"]) == 2
    meta, body = store.read_article(res["saved"][0])
    assert res["saved"][0].parent == tmp_repo / "articles"
    assert meta["tags"] == ["New models"]
    assert len(meta["sources"]) == 2 and "Nova 2" in body
    report = (tmp_repo / "state" / "last_report.md").read_text()
    assert "Ready to publish (2)" in report
    # second run finds nothing new
    res2 = run.run(items=sample_items(), client=FakeClient(GOOD_DRAFT, PASS), read_text=lambda u, f: f)
    assert res2["saved"] == []


def test_unsupported_claim_is_flagged(tmp_repo):
    res = run.run(items=sample_items()[:1], client=FakeClient(GOOD_DRAFT, FAIL), read_text=lambda u, f: f)
    path = res["saved"][0]
    assert path.parent == tmp_repo / "flagged"
    meta, _ = store.read_article(path)
    assert "Unsupported claim" in meta["problems"][0]


def test_copied_text_is_flagged(tmp_repo):
    src = "Example Lab today released Nova 2, a model for software engineering tasks, priced at $3 per million input tokens."
    copied = dict(GOOD_DRAFT, body=src + " It is available now.")
    res = run.run(items=sample_items()[:1], client=FakeClient(copied, PASS), read_text=lambda u, f: f)
    meta, _ = store.read_article(res["saved"][0])
    assert any("word-for-word" in p for p in meta["problems"])


def test_not_newsworthy_is_skipped(tmp_repo):
    res = run.run(items=sample_items()[:1], client=FakeClient({"newsworthy": False}, PASS), read_text=lambda u, f: f)
    assert res["saved"] == [] and len(res["skipped"]) == 1


def test_build_site(tmp_repo, monkeypatch, tmp_path):
    from web import build
    from pipeline import common
    cfg = common.settings()
    cfg["monetisation"]["adsense_client"] = ""  # test the "no AdSense yet" layout whatever the live settings say
    monkeypatch.setattr(build, "settings", lambda: cfg)
    run.run(items=sample_items(), client=FakeClient(GOOD_DRAFT, PASS), read_text=lambda u, f: f)
    run.run(items=sample_items()[:1], client=FakeClient(GOOD_DRAFT, FAIL), read_text=lambda u, f: f)
    monkeypatch.setattr(build, "ARTICLES", tmp_repo / "articles")
    monkeypatch.setattr(build, "OUT", tmp_path / "public")
    n = build.build()
    assert n == 2  # flagged draft is not published
    out = tmp_path / "public"
    home = (out / "index.html").read_text()
    assert "Example Lab releases Nova 2" in home
    assert "Advertisement" not in home  # no placeholder boxes until AdSense is set up
    assert 'og:image" content="' in home and "/static/share.png" in home and "summary_large_image" in home
    assert "Coming soon" in home  # membership buttons until payment links exist
    art = next((out / "news").glob("*/index.html")).read_text()
    assert "NewsArticle" in art and "Sources" in art and "How we use AI" in art
    assert art.count('property="og:title"') == 1 and 'og:type" content="article"' in art
    assert (out / "section" / "new-models" / "index.html").exists()
    assert "<loc>" in (out / "sitemap.xml").read_text()
    privacy = (out / "privacy" / "index.html").read_text()
    assert "Buttondown" in privacy and "ico.org.uk" in privacy and "privacy/" in home
    about = (out / "about" / "index.html").read_text()
    contact = (out / "contact" / "index.html").read_text()
    assert "since 2004" in about and "forward-thinking AI company" in about and "about/" in home
    assert "mailto:" in contact and "Corrections" in contact and "/contact/" in (out / "sitemap.xml").read_text()


def test_copied_text_is_rewritten_automatically(tmp_repo):
    src = "Example Lab today released Nova 2, a model for software engineering tasks, priced at $3 per million input tokens."
    copied = dict(GOOD_DRAFT, body=src)
    calls = []

    def draft(user):
        calls.append(user)
        return GOOD_DRAFT if "COPY TO REWRITE" in user else copied

    res = run.run(items=sample_items()[:1], client=FakeClient(draft, PASS), read_text=lambda u, f: f)
    assert res["saved"][0].parent == tmp_repo / "articles"
    assert any("COPY TO REWRITE" in c for c in calls)


def test_undated_page_is_baselined_first_time(tmp_repo):
    page = fetch.parse_page('<a href="/news/old-post-from-last-year">An old announcement from last year</a>',
                            {"name": "Lab", "url": "https://lab.example/news", "link_contains": "/news/", "weight": 3})
    res = run.run(items=page, client=FakeClient(GOOD_DRAFT, PASS), read_text=lambda u, f: f)
    assert res["saved"] == []  # old post not drafted
    page2 = page + fetch.parse_page('<a href="/news/brand-new-model">Introducing a brand new model today</a>',
                                    {"name": "Lab", "url": "https://lab.example/news", "link_contains": "/news/", "weight": 3})
    res2 = run.run(items=page2, client=FakeClient(GOOD_DRAFT, PASS), read_text=lambda u, f: f)
    assert len(res2["saved"]) == 1  # only the new link


def test_text_reply_without_json_is_a_clear_error():
    from pipeline import writer
    bad = SimpleNamespace(messages=SimpleNamespace(create=lambda **k: SimpleNamespace(
        content=[SimpleNamespace(type="text", text="Sorry")], stop_reason="end_turn")))
    with pytest.raises(ValueError, match="no structured answer"):
        writer._ask(bad, "m", "s", "u", {})


def test_at_most_two_stories_per_source():
    h = timedelta(hours=1)
    many = fetch.parse_feed(rss([
        (t, f"https://search.example/{i}", NOW - h, "AI Mode news")
        for i, t in enumerate(["AI Mode adds image questions", "Copilot shows new ads to users",
                               "Bing chatbot tests a fresh layout", "Perplexity launches shopping agent"])]), SEARCH)
    lab = fetch.parse_feed(rss([("Example Lab ships a reasoning model", "https://lab.example/r", NOW - h, "x")]),
                           {"name": "Example Lab", "weight": 1, "tags": []})
    picked = choose.choose(many + lab, seen_urls=set(), published_titles=[], settings=settings(), now=NOW)
    sources = [s["items"][0]["source"] for s in picked]
    assert sources.count("Example Search News") == 2 and "Example Lab" in sources


def test_affiliate_linker():
    from web.build import add_affiliate_links
    tools = [{"name": "Notion", "url": "https://n.example/?ref=fd"},
             {"name": "Perplexity", "url": "https://p.example/?a=1&b=2", "match": ["Perplexity Pro"]}]
    html = ('<h2>Notion news</h2><p>Teams use Notion &amp; more. Later, Notion again.</p>'
            '<p>Read <a href="https://x">Perplexity</a> docs. Perplexity Pro now costs less; notion is a word.</p>')
    out, used = add_affiliate_links(html, tools)
    assert out.count("n.example") == 1 and out.count("p.example") == 1  # first mention only
    assert "<h2>Notion news</h2>" in out  # headings untouched
    assert '<a href="https://x">Perplexity</a>' in out  # existing links untouched
    assert ">Perplexity Pro</a>" in out and "a=1&amp;b=2" in out  # longest match, URL escaped
    assert "&amp; more" in out and "notion is a word" in out
    assert [t["name"] for t in used] == ["Notion", "Perplexity"]
    out2, used2 = add_affiliate_links("<p>Notion and Perplexity side by side.</p>", tools)
    assert out2.count("<a ") == 2 and len(used2) == 2


def test_affiliate_disclosure_on_page(tmp_repo, monkeypatch, tmp_path):
    from web import build
    from pipeline import common
    run.run(items=sample_items()[:1], client=FakeClient(GOOD_DRAFT, PASS), read_text=lambda u, f: f)
    cfg = common.settings()
    cfg["monetisation"]["affiliate_tools"] = [{"name": "Nova 2", "url": "https://lab.example/?ref=fd", "price": "£5/mo"}]
    monkeypatch.setattr(build, "settings", lambda: cfg)
    monkeypatch.setattr(build, "ARTICLES", tmp_repo / "articles")
    monkeypatch.setattr(build, "OUT", tmp_path / "public")
    build.build()
    page = next((tmp_path / "public" / "news").glob("*/index.html")).read_text()
    assert 'rel="sponsored nofollow noopener"' in page and "Tools mentioned in this article" in page
    assert "Affiliate links:" in page


def test_guide_page_has_byline_and_no_sources_box(tmp_repo, monkeypatch, tmp_path):
    from web import build
    guide = tmp_repo / "articles" / "2026-12-01-sample-guide.md"
    guide.write_text("---\ntitle: Troubleshooting AI tools at work\nslug: 2026-12-01-sample-guide\n"
                     "date: 2026-12-01T14:00:00Z\nsummary: A guide.\ntags:\n- AI for business\n"
                     "sources: []\nauthor: Jonathan Whale-Martin\nai_drafted: true\n---\n\nFirst.\n\nSecond.\n\nThird.\n")
    monkeypatch.setattr(build, "ARTICLES", tmp_repo / "articles")
    monkeypatch.setattr(build, "OUT", tmp_path / "public")
    build.build()
    page = (tmp_path / "public" / "news" / guide.stem / "index.html").read_text()
    assert "By Jonathan Whale-Martin" in page and "with drafting help from AI" in page
    assert "<b>Sources</b>" not in page and '"author"' in page
    assert (tmp_path / "public" / "section" / "ai-for-business" / "index.html").read_text().count("Troubleshooting AI tools") >= 1


def test_ai_for_business_section_is_guides_only(tmp_repo, monkeypatch, tmp_path):
    from web import build
    biz_news = dict(GOOD_DRAFT, tags=["AI for business", "OpenAI"])
    run.run(items=sample_items()[:1], client=FakeClient(biz_news, PASS), read_text=lambda u, f: f)
    meta, _ = store.read_article(next((tmp_repo / "articles").glob("*.md")))
    assert "AI for business" not in meta["tags"]  # the drafter can no longer use the guides tag
    old = tmp_repo / "articles" / "2026-11-01-old-news.md"  # an older news file that still has the tag
    old.write_text("---\ntitle: Old business news\nslug: 2026-11-01-old-news\ndate: 2026-11-01T10:00:00Z\n"
                   "summary: x\ntags:\n- AI for business\nsources:\n- {name: S, url: 'https://s.example', title: t}\n---\n\nBody.\n")
    (tmp_repo / "articles" / "2026-12-01-guide.md").write_text(
        "---\ntitle: My practical guide\nslug: 2026-12-01-guide\ndate: 2026-12-01T10:00:00Z\nsummary: g\n"
        "tags:\n- AI for business\nsources: []\nauthor: Jonathan Whale-Martin\n---\n\nOne.\n\nTwo.\n")
    monkeypatch.setattr(build, "ARTICLES", tmp_repo / "articles")
    monkeypatch.setattr(build, "OUT", tmp_path / "public")
    build.build()
    section = (tmp_path / "public" / "section" / "ai-for-business" / "index.html").read_text()
    assert "My practical guide" in section and "Old business news" not in section
    assert "No stories here yet" not in section and "0 stories" not in section
    home = (tmp_path / "public" / "index.html").read_text()
    assert "Practical guides" in home and "Old business news" in home


def test_cv_button_only_when_set(tmp_path, monkeypatch):
    from web import build
    from pipeline import common
    cfg = common.settings()
    cfg["site"]["cv"] = "static/Jonathan-Whale-Martin-CV.pdf"
    monkeypatch.setattr(build, "settings", lambda: cfg)
    monkeypatch.setattr(build, "OUT", tmp_path / "public")
    build.build()
    about = (tmp_path / "public" / "about" / "index.html").read_text()
    assert 'href="../static/Jonathan-Whale-Martin-CV.pdf"' in about and "Download my CV" in about


def test_code_blocks_render_in_guides(tmp_repo, monkeypatch, tmp_path):
    from web import build
    (tmp_repo / "articles" / "2026-12-17-code.md").write_text(
        "---\ntitle: Code guide\nslug: 2026-12-17-code\ndate: 2026-12-17T09:00:00Z\nsummary: c\n"
        "tags:\n- AI for business\nsources: []\n---\n\nIntro.\n\nMore.\n\n```\njournalctl -p err -b\n```\n")
    monkeypatch.setattr(build, "ARTICLES", tmp_repo / "articles")
    monkeypatch.setattr(build, "OUT", tmp_path / "public")
    build.build()
    page = (tmp_path / "public" / "news" / "2026-12-17-code" / "index.html").read_text()
    assert "<pre><code>journalctl -p err -b" in page


def test_cloudflare_analytics_only_when_token_set(tmp_path, monkeypatch):
    from web import build
    from pipeline import common
    cfg = common.settings()
    cfg["site"].pop("cloudflare_analytics_token", None)
    monkeypatch.setattr(build, "settings", lambda: cfg)
    monkeypatch.setattr(build, "OUT", tmp_path / "a")
    build.build()
    assert "cloudflareinsights" not in (tmp_path / "a" / "index.html").read_text()
    cfg["site"]["cloudflare_analytics_token"] = "abc123"
    monkeypatch.setattr(build, "OUT", tmp_path / "b")
    build.build()
    home = (tmp_path / "b" / "index.html").read_text()
    assert 'data-cf-beacon=\'{"token": "abc123"}\'' in home
    assert "Cloudflare Web Analytics" in (tmp_path / "b" / "privacy" / "index.html").read_text()


def test_security_feed_filter_and_section(tmp_repo, monkeypatch, tmp_path):
    sec = {"name": "Example Security News", "weight": 2, "tags": ["Security"], "filter": "security"}
    h = timedelta(hours=1)
    items = fetch.parse_feed(rss([
        ("Retailer confirms data breach affecting 2 million customers", "https://sec.example/breach", NOW - h, "Customer data was exposed."),
        ("Vendor announces new conference dates", "https://sec.example/conf", NOW - h, "Tickets on sale now."),
    ]), sec)
    assert items[0]["filter"] == "security"
    picked = choose.choose(items, seen_urls=set(), published_titles=[], settings=settings(), now=NOW)
    assert [s["title"] for s in picked] == ["Retailer confirms data breach affecting 2 million customers"]
    draft = dict(GOOD_DRAFT, headline="Retailer confirms data breach affecting 2 million customers", tags=["Security"])
    run.run(items=items, client=FakeClient(draft, PASS), read_text=lambda u, f: f)
    meta, _ = store.read_article(next((tmp_repo / "articles").glob("*.md")))
    assert meta["tags"] == ["Security"]
    from web import build
    monkeypatch.setattr(build, "ARTICLES", tmp_repo / "articles")
    monkeypatch.setattr(build, "OUT", tmp_path / "public")
    build.build()
    assert "Retailer confirms data breach" in (tmp_path / "public" / "section" / "security" / "index.html").read_text()


def test_adsense_code_and_ads_txt_when_id_set(tmp_path, monkeypatch):
    from web import build
    from pipeline import common
    cfg = common.settings()
    cfg["monetisation"]["adsense_client"] = "ca-pub-1234567890123456"
    monkeypatch.setattr(build, "settings", lambda: cfg)
    monkeypatch.setattr(build, "OUT", tmp_path / "public")
    build.build()
    home = (tmp_path / "public" / "index.html").read_text()
    assert "pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1234567890123456" in home
    assert (tmp_path / "public" / "ads.txt").read_text() == "google.com, pub-1234567890123456, DIRECT, f08c47fec0942fa0\n"


def test_advertise_page_and_sponsored_label(tmp_repo, monkeypatch, tmp_path):
    from web import build
    from pipeline import common
    cfg = common.settings()
    cfg["monetisation"]["adsense_client"] = ""
    monkeypatch.setattr(build, "settings", lambda: cfg)
    monkeypatch.setattr(build, "ARTICLES", tmp_repo / "articles")
    monkeypatch.setattr(build, "OUT", tmp_path / "public")
    (tmp_repo / "articles").mkdir(exist_ok=True)
    (tmp_repo / "articles" / "2026-12-20-sponsored-test.md").write_text(
        "---\ntitle: Sponsored test\ndate: 2026-12-20T09:00:00+00:00\nsummary: A test.\n"
        "tags: [AI for business]\nsponsored: Acme Ltd\n---\n\nBody text here.\n")
    build.build()
    out = tmp_path / "public"
    ad = (out / "advertise" / "index.html").read_text()
    assert "Our sponsorship policy" in ad and "from £150" in ad and "CAP Code" in ad
    assert "/advertise/" in (out / "sitemap.xml").read_text()
    assert "advertise/" in (out / "index.html").read_text()
    art = (out / "news" / "2026-12-20-sponsored-test" / "index.html").read_text()
    assert "Sponsored by Acme Ltd" in art
