#!/usr/bin/env python3
"""
fetch_markdown_any.py  — robust fetcher for reading packs (Python 3.9 compatible)

Usage:
  python research/reading-pack-generator/scripts/fetch_markdown_any.py <pack-slug>

Deps:
  pip install httpx certifi trafilatura markdownify
"""
import sys, json, pathlib, time, re, warnings

# Optional deps (we'll guard and fallback)
try:
    import httpx, certifi
except Exception:
    httpx = None
    certifi = None
try:
    import trafilatura
except Exception:
    trafilatura = None
try:
    from markdownify import markdownify as md
except Exception:
    md = None

# Silence the noisy urllib3 LibreSSL warning if any third-party lib triggers it
warnings.filterwarnings("ignore", category=Warning, module="urllib3")

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/127.0.0.0 Safari/537.36"
)

def slugify(s):
    s = re.sub(r'[^a-zA-Z0-9]+', '-', s.strip()).strip('-')
    return s.lower()[:120] or "doc"

def http_fetch(url, timeout=20):
    """
    Prefer httpx (TLS via certifi). Fallback to urllib if not available.
    Returns raw HTML/text or None on failure.
    """
    # Try httpx first
    if httpx:
        try:
            with httpx.Client(
                headers={"User-Agent": UA, "Accept": "text/html,application/xhtml+xml"},
                follow_redirects=True,
                timeout=timeout,
                verify=certifi.where() if certifi else True,
            ) as client:
                r = client.get(url)
                if r.status_code < 400 and r.text:
                    return r.text
        except Exception:
            pass

    # Fallback to urllib
    try:
        import urllib.request
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except Exception:
        return None

def extract_to_markdown(html_or_text, source_url):
    """
    Try trafilatura.extract (text) with formatting+links, else fall back to
    markdownify on raw HTML. Always prepend simple front matter.
    """
    body_md = ""
    # Try structured extraction (note: avoid 'output' arg for older trafilatura)
    if trafilatura is not None:
        try:
            extracted = trafilatura.extract(
                html_or_text,
                include_links=True,
                include_formatting=True,
                favor_recall=True,
                include_tables=True,
            )
            if extracted and extracted.strip():
                # extracted is plain text; treat as Markdown block
                body_md = extracted
        except Exception:
            pass

    # Fallback: convert raw HTML to Markdown
    if not body_md and md is not None:
        try:
            body_md = md(html_or_text, heading_style="ATX")
        except Exception:
            pass

    # Last resort: dump raw text
    if not body_md:
        body_md = html_or_text

    fm = (
        "---\n"
        "source: {0}\n"
        "downloaded_at: {1}\n"
        "---\n\n"
    ).format(source_url, time.strftime("%Y-%m-%dT%H:%M:%S"))
    return fm + body_md

def main():
    if len(sys.argv) < 2:
        print("Usage: fetch_markdown_any.py <pack-slug>")
        sys.exit(1)

    pack = sys.argv[1].strip()
    gen_root = pathlib.Path(__file__).resolve().parents[1]
    pack_dir = gen_root / "research" / "docs" / pack
    reading_list = pack_dir / "reading_list.json"
    if not reading_list.exists():
        print("Could not find reading_list.json for pack '{0}' at {1}".format(pack, reading_list))
        sys.exit(1)

    data = json.loads(reading_list.read_text(encoding="utf-8"))
    saved = []
    failures = []

    for cat in data.get("categories", []):
        for item in cat.get("items", []):
            title = (item.get("title") or "").strip()
            url = (item.get("url") or "").strip()
            if not title or not url:
                continue
            out_path = pack_dir / (slugify(title) + ".md")
            print("* {0} <- {1}".format(title, url))
            html = http_fetch(url)
            if not html:
                print("  - ERROR: fetch_failed")
                failures.append({"title": title, "url": url, "reason": "fetch_failed"})
                continue
            try:
                content_md = extract_to_markdown(html, url)
                out_path.write_text(content_md, encoding="utf-8")
                saved.append(str(out_path))
            except Exception as e:
                print("  - ERROR: extract_failed ({0})".format(e))
                failures.append({"title": title, "url": url, "reason": "extract_failed: {0}".format(e)})

    print("\nSaved markdown files:")
    for s in saved:
        print(" -", s)

    if failures:
        print("\nSome items failed to fetch/convert. For each failed URL, try one of:")
        print("  1) Open in a browser and: File → Print → Save as PDF into the pack folder")
        print("  2) Use the SingleFile extension to save a complete HTML snapshot")
        print("  3) Re-run this script later (sites sometimes rate-limit or block bots)")
        for f in failures[:10]:
            print("   - {0} :: {1} :: {2}".format(f["title"], f["url"], f["reason"]))
        if len(failures) > 10:
            print("   ... and {0} more".format(len(failures) - 10))

if __name__ == "__main__":
    main()
