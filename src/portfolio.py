#!/usr/bin/env python3
"""Build a one-page portfolio site (GitHub Pages ready) from a list of projects. Standard library only.

Two ways to get the list:
  python src/portfolio.py projects.json            use your own descriptions (recommended)
  python src/portfolio.py --fetch YOUR_USERNAME    pull your public repos from the GitHub API
"""
import argparse, html, json, sys, urllib.request
from collections import OrderedDict

def fetch(user):
    url = f"https://api.github.com/users/{user}/repos?per_page=100&sort=updated"
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "repo-portfolio-page"})) as r:
        data = json.load(r)
    return [dict(name=d["name"], url=d["html_url"], description=d.get("description") or "", group="Projects", tags=d.get("topics", []))
            for d in data if not d.get("fork")]

def card(p):
    tags = "".join(f'<span class="tag">{html.escape(t)}</span>' for t in p.get("tags", []))
    return (f'<a class="card" href="{html.escape(p["url"])}"><h3>{html.escape(p["name"])}</h3>'
            f'<p>{html.escape(p.get("description", ""))}</p><div>{tags}</div></a>')

def build(profile, projects):
    groups = OrderedDict()
    for p in projects:
        groups.setdefault(p.get("group", "Projects"), []).append(p)
    nav = "".join(f'<a href="#{html.escape(g.lower().replace(" ", "-"))}">{html.escape(g)}</a>' for g in groups)
    sections = "".join(
        f'<section id="{html.escape(g.lower().replace(" ", "-"))}"><h2>{html.escape(g)}</h2><div class="grid">{"".join(card(p) for p in ps)}</div></section>'
        for g, ps in groups.items())
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(profile['name'])} | Portfolio</title>
<style>:root{{--ink:#101828;--mut:#475467;--acc:#7c3aed;--bg:#faf8ff}}
*{{box-sizing:border-box}}body{{margin:0;font-family:system-ui,sans-serif;background:var(--bg);color:var(--ink)}}
header{{padding:56px 24px 28px;max-width:1000px;margin:auto}}h1{{font-size:40px;margin:0}}.role{{color:var(--acc);font-weight:600;margin-top:6px}}
.bio{{color:var(--mut);max-width:640px}}nav{{max-width:1000px;margin:auto;padding:0 24px;display:flex;gap:10px;flex-wrap:wrap}}
nav a{{padding:6px 14px;border-radius:99px;background:#fff;border:1px solid #e4e0f5;color:var(--ink);text-decoration:none;font-size:14px}}
nav a:hover{{background:var(--acc);color:#fff}}section{{max-width:1000px;margin:28px auto;padding:0 24px}}
h2{{border-left:5px solid var(--acc);padding-left:10px}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:14px}}
.card{{display:block;background:#fff;border:1px solid #e4e0f5;border-radius:12px;padding:16px;text-decoration:none;color:inherit}}
.card:hover{{border-color:var(--acc);transform:translateY(-2px)}}.card h3{{margin:0 0 6px;font-size:17px}}.card p{{margin:0 0 10px;color:var(--mut);font-size:14px}}
.tag{{display:inline-block;font-size:12px;background:#f1ecff;color:#5b21b6;border-radius:6px;padding:2px 8px;margin:2px 4px 0 0}}
footer{{text-align:center;color:var(--mut);font-size:13px;padding:30px}}</style>
<header><h1>{html.escape(profile['name'])}</h1><div class="role">{html.escape(profile.get('role', ''))}</div>
<p class="bio">{html.escape(profile.get('bio', ''))}</p></header><nav>{nav}</nav>{sections}
<footer>Built with repo-portfolio-page</footer></html>"""

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("config", nargs="?", help="JSON file with profile and projects")
    p.add_argument("--fetch", metavar="USER")
    p.add_argument("--out", default="site/index.html")
    a = p.parse_args()
    if a.fetch:
        profile, projects = dict(name=a.fetch, role="", bio=""), fetch(a.fetch)
    elif a.config:
        with open(a.config, encoding="utf-8") as f:
            cfg = json.load(f)
        profile, projects = cfg["profile"], cfg["projects"]
    else:
        p.error("give a JSON file or --fetch USER")
    import os
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(build(profile, projects))
    print(f"Wrote {a.out} with {len(projects)} projects")

if __name__ == "__main__":
    sys.exit(main())
