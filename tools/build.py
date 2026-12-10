"""Сборка сайта: python3 tools/build.py → HTML-страницы в корне репозитория."""
import datetime
import pathlib
import sys
import xml.etree.ElementTree as ET

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from layout import SITE, footer, head, header  # noqa: E402
from pages_blog import ARTICLE, INDEX, blog_article, blog_index, related_block  # noqa: E402
from pages_gomel import gomel  # noqa: E402
from pages_inner import diagnostika, izgotovlenie, kontakty, po_belarusi, remont_kulis, remont_trosov  # noqa: E402
from pages_main import index  # noqa: E402
from pages_report import izmeneniya  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = [index, remont_trosov, remont_kulis, izgotovlenie, diagnostika, po_belarusi, gomel, kontakty, izmeneniya]


def render(page, body, artifact=False):
    html = head(page, artifact=artifact) + "\n" + header(page["slug"]) + body + related_block(page["slug"]) + footer()
    return html if artifact else html + "\n</body>\n</html>\n"


def main(artifact_dir=None):
    today = datetime.date.today().isoformat()
    sitemap = ROOT / "sitemap.xml"
    dates = {}
    if sitemap.exists():
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        for entry in ET.parse(sitemap).getroot():
            dates[entry.findtext("s:loc", namespaces=ns)] = entry.findtext("s:lastmod", namespaces=ns)
    urls = []
    for fn in PAGES:
        page, body = fn()
        target = ROOT / page["slug"]
        html = render(page, body)
        changed = not target.exists() or target.read_text(encoding="utf-8") != html
        if changed:
            target.write_text(html, encoding="utf-8")
        if not page.get("robots", "").startswith("noindex"):
            loc = SITE + "/" + ("" if page["slug"] == "index.html" else page["slug"])
            prio = "1.0" if page["slug"] == "index.html" else "0.8"
            lastmod = today if changed else dates.get(loc) or today
            urls.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod><priority>{prio}</priority></url>")
        if artifact_dir and page["slug"] == "index.html":
            pathlib.Path(artifact_dir, "index.html").write_text(render(page, body, artifact=True), encoding="utf-8")
    for slug, contents in ((INDEX, blog_index()), (ARTICLE, blog_article())):
        target = ROOT / slug
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists() or target.read_text(encoding="utf-8") != contents:
            target.write_text(contents, encoding="utf-8")
    sitemap.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nDisallow: /izmeneniya.html\nDisallow: /tools/\nDisallow: /deploy/\n\nSitemap: {SITE}/sitemap.xml\n",
        encoding="utf-8")
    print("built", len(PAGES) + 2, "pages")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
