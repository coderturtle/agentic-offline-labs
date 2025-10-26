#!/usr/bin/env python3
"""
verify_packs.py
Checks the reading-pack structure and validates URLs in each pack.

Usage:
  python research/reading-pack-generator/scripts/verify_packs.py \
      --packs claude-code real-world-use-cases \
      --gen-root research/reading-pack-generator \
      --artifacts artifacts \
      --concurrency 20

Notes:
- If 'httpx' is installed, uses async concurrency for URL checks.
- Otherwise falls back to urllib with sequential checks.
- Writes JSON and Markdown reports to the artifacts directory.
"""
import argparse, json, os, re, sys, time, datetime, pathlib

DEFAULT_PACKS = [
    "claude-code",
    "claude-code-hooks",
    "mcp-servers",
    "bedrock-enterprise",
    "real-world-use-cases",
]

def find_packs(gen_root: pathlib.Path):
    docs_dir = gen_root / "research" / "docs"
    packs = []
    if docs_dir.exists():
        for p in docs_dir.iterdir():
            if p.is_dir() and (p / "reading_list.json").exists():
                packs.append(p.name)
    return packs

def load_list(pack_dir: pathlib.Path):
    p = pack_dir / "reading_list.json"
    data = json.loads(p.read_text(encoding="utf-8"))
    items = []
    for cat in data.get("categories", []):
        for it in cat.get("items", []):
            items.append({"title": it.get("title","").strip(), "url": it.get("url","").strip(), "category": cat.get("name","")})
    return items

def validate_urls_httpx(urls, timeout=10, concurrency=20):
    import asyncio, httpx
    results = {}
    async def worker(url):
        try:
            async with httpx.AsyncClient(timeout=timeout, follow_redirects=True) as client:
                # Prefer HEAD; some sites disallow, fall back to GET
                resp = await client.head(url)
                if resp.status_code >= 400 or resp.status_code == 405:
                    resp = await client.get(url)
                results[url] = {"status": resp.status_code, "final_url": str(resp.url)}
        except Exception as e:
            results[url] = {"error": str(e)}
    async def run():
        sem = asyncio.Semaphore(concurrency)
        async def sem_worker(u):
            async with sem:
                await worker(u)
        await asyncio.gather(*(sem_worker(u) for u in urls))
    asyncio.run(run())
    return results

def validate_urls_urllib(urls, timeout=10):
    from urllib.request import Request, urlopen
    from urllib.error import URLError, HTTPError
    results = {}
    for url in urls:
        try:
            req = Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
            try:
                resp = urlopen(req, timeout=timeout)
                code = getattr(resp, "status", 200)
            except HTTPError as he:
                if he.code in (403, 405):  # fall back to GET
                    req = Request(url, method="GET", headers={"User-Agent": "Mozilla/5.0"})
                    resp = urlopen(req, timeout=timeout)
                    code = getattr(resp, "status", 200)
                else:
                    raise
            results[url] = {"status": code, "final_url": getattr(resp, "url", url)}
        except Exception as e:
            results[url] = {"error": str(e)}
    return results

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--packs", nargs="*", default=None, help="Specific pack slugs to verify")
    ap.add_argument("--gen-root", default="research/reading-pack-generator", help="Generator root")
    ap.add_argument("--artifacts", default="artifacts", help="Where to write reports")
    ap.add_argument("--concurrency", type=int, default=20, help="HTTP concurrency when httpx is available")
    ap.add_argument("--timeout", type=int, default=12, help="HTTP timeout seconds")
    args = ap.parse_args()

    gen_root = pathlib.Path(args.gen_root).resolve()
    artifacts = pathlib.Path(args.artifacts).resolve()
    artifacts.mkdir(parents=True, exist_ok=True)

    if not gen_root.exists():
        print(f"Generator root not found: {gen_root}", file=sys.stderr)
        sys.exit(2)

    # Determine packs
    if args.packs:
        packs = args.packs
    else:
        packs = find_packs(gen_root)
        if not packs:
            packs = DEFAULT_PACKS

    # Gather checks
    summary = {
        "generated_at": datetime.datetime.utcnow().isoformat() + "Z",
        "gen_root": str(gen_root),
        "packs": {},
    }

    for pack in packs:
        pack_dir = gen_root / "research" / "docs" / pack
        pack_info = {"errors": [], "files": {}, "url_results": {}}
        summary["packs"][pack] = pack_info

        # Structure checks
        for fname in ["reading_list.json", "INDEX.md", "THEME_MAP.md"]:
            fpath = pack_dir / fname
            pack_info["files"][fname] = fpath.exists()
            if not fpath.exists():
                pack_info["errors"].append(f"Missing file: {fpath}")

        # Items & URL list
        try:
            items = load_list(pack_dir)
        except Exception as e:
            pack_info["errors"].append(f"Failed to load reading_list.json: {e}")
            items = []

        # Field validations
        bad = [it for it in items if not it["title"] or not it["url"]]
        if bad:
            pack_info["errors"].append(f"{len(bad)} items missing title or url")

        # URL checks
        urls = [it["url"] for it in items if it.get("url")]
        urls = list(dict.fromkeys(urls))  # unique preserve order

        # Try httpx first, else urllib
        url_results = {}
        try:
            import httpx  # noqa: F401
            url_results = validate_urls_httpx(urls, timeout=args.timeout, concurrency=args.concurrency)
            pack_info["url_engine"] = "httpx"
        except Exception:
            url_results = validate_urls_urllib(urls, timeout=args.timeout)
            pack_info["url_engine"] = "urllib"

        pack_info["url_results"] = url_results
        pack_info["url_ok"] = sum(1 for r in url_results.values() if r.get("status", 0) and r.get("status", 0) < 400)
        pack_info["url_fail"] = sum(1 for r in url_results.values() if "error" in r or r.get("status", 500) >= 400)
        pack_info["url_total"] = len(urls)

    # Write reports
    ts = time.strftime("%Y%m%d-%H%M%S")
    json_path = artifacts / f"verify-report-{ts}.json"
    md_path = artifacts / f"verify-report-{ts}.md"

    json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # Markdown summary
    lines = [f"# Reading Packs Verification — {ts}",
             f"- gen_root: `{summary['gen_root']}`",
             ""]
    for pack, info in summary["packs"].items():
        lines.append(f"## {pack}")
        lines.append(f"- Files: " + ", ".join([f"{k}:{'✔' if v else '✖'}" for k,v in info.get('files',{}).items()]))
        lines.append(f"- URLs: {info.get('url_ok',0)}/{info.get('url_total',0)} OK, {info.get('url_fail',0)} failed (engine: {info.get('url_engine','?')})")
        if info.get("errors"):
            lines.append(f"- Errors:")
            for e in info["errors"]:
                lines.append(f"  - {e}")
        # List failures
        failures = [u for u,r in info.get("url_results",{}).items() if ('error' in r) or (r.get('status',500) >= 400)]
        if failures:
            lines.append("- Failed URLs:")
            for u in failures[:50]:
                lines.append(f"  - {u}")
            if len(failures) > 50:
                lines.append(f"  - ... and {len(failures)-50} more")
        lines.append("")
    md_path.write_text("\n".join(lines), encoding="utf-8")

    print(f"Wrote: {json_path}")
    print(f"Wrote: {md_path}")
    print("Done.")
if __name__ == "__main__":
    main()
