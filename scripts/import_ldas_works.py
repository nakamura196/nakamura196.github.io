#!/usr/bin/env python3
"""Keep master/works.json in step with the works and tools on ldas.jp.

ldas.jp (tech-blog: web/src/lib/works.ts for /projects and
web/public/data/projects.json for /tools) is the source of truth for each
work's URLs, source repository and end of public run. This script

1. links each item in master to its ldas.jp entry by storing the ldas.jp id
   as `x-ldas-id` (matched by normalized URL, then by ja title, then by LINK);
2. adds works and tools that are on ldas.jp but missing from master;
3. syncs linked items: web URLs (`url`, `url_en`), the GitHub source link,
   and `to_date` from `ended`. An ended work loses its dead web URLs from
   `see_also` (kept in `x-former-url`) and gets `x-successor` when ldas.jp
   names one. Titles are not overwritten; differences are only reported.

researchmap has no separate category for software, so tools go into works too.
Hidden tools are skipped. Reads tech-blog via git from ~/git/zenn at
`--ref` (default origin/main); the zenn checkout is not touched. New items get
no `rm:id` (export_researchmap.py picks them up) and carry
`x-local-id: ldas-<id>` so thumbnails can be stored as images/works/ldas-<id>.jpg.

    python3 scripts/import_ldas_works.py                 # dry run
    python3 scripts/import_ldas_works.py --write
    python3 scripts/import_ldas_works.py --ref origin/fix/works-urls   # preview a branch
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_work_thumbnails import MASTER, ZENN, _norm  # noqa: E402

# Same work as an existing master item, but neither URL nor ja title matches.
# master rm:id -> ldas.jp id.
LINK = {
    "36900748": "daizokyo",  # 酉蓮社 (ldas.jp points to u-renja.toyobunko-lab.jp)
    "53693694": "teiTools",  # TEI Tools (moved to tei-tools.toyobunko-lab.jp)
}


def _git_show(ref: str, path: str) -> str:
    return subprocess.run(["git", "-C", str(ZENN), "show", f"{ref}:{path}"],
                          capture_output=True, text=True, check=True).stdout


def ldas_works(ref: str) -> list[dict]:
    src = _git_show(ref, "web/src/lib/works.ts")
    src = "\n".join(l for l in src.splitlines() if not l.startswith("import type "))
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / "works.ts"
        f.write_text(src, encoding="utf-8")
        out = subprocess.run(
            ["node", "--experimental-strip-types", "--no-warnings", "-e",
             f'import({json.dumps(str(f))}).then(m => console.log(JSON.stringify(m.WORKS)))'],
            capture_output=True, text=True, check=True).stdout
    return [{**w, "kind": "work"} for w in json.loads(out)]


def ldas_tools(ref: str) -> list[dict]:
    out = []
    for t in json.loads(_git_show(ref, "web/public/data/projects.json")):
        if t.get("hidden") or not t.get("url"):
            continue
        out.append({
            "id": t["id"],
            "title": {"ja": t["title"], "en": t["en"]},
            "description": {"ja": t["desc"], "en": t.get("enDesc") or ""},
            "url": {"ja": t["url"], "en": t["url"]},
            "since": t.get("date") or t.get("lastmod") or "",
            "ended": t.get("ended"),
            "successor": t.get("successor"),
            "source": t.get("source"),
            "image": t.get("img"),
            "kind": "tool",
        })
    return out


def _is_github(u: str) -> bool:
    return _norm(u).startswith("github.com/")


def web_links(w: dict) -> list[dict]:
    out = [{"@id": w["url"]["ja"], "label": "url", "is_downloadable": False}]
    if _norm(w["url"]["en"]) != _norm(w["url"]["ja"]):
        out.append({"@id": w["url"]["en"], "label": "url_en", "is_downloadable": False})
    return out


def to_item(w: dict) -> dict:
    see_also = [] if w.get("ended") else web_links(w)
    if w.get("source"):
        see_also.append({"@id": w["source"], "label": "url", "is_downloadable": False})
    page = "tools" if w["kind"] == "tool" else "projects"
    desc = {k: v for k, v in w["description"].items() if v}
    item = {
        "@type": "works",
        "display": "disclosed",
        "work_title": {"ja": w["title"]["ja"], "en": w["title"]["en"]},
        "creators": {"ja": [{"name": "中村覚"}], "en": [{"name": "Satoru Nakamura"}]},
        "from_date": w["since"][:7],
        "to_date": w["ended"][:7] if w.get("ended") else "9999",
        "description": desc,
        "see_also": see_also,
        "x-local-id": f"ldas-{w['id']}",
        "x-ldas-id": w["id"],
        "x-source": f"https://ldas.jp/ja/{page}/ (id: {w['id']})",
    }
    if w.get("ended"):
        item["x-former-url"] = [s["@id"] for s in web_links(w)]
        if w.get("successor"):
            item["x-successor"] = w["successor"]
    return item


def link_items(works: list[dict], ldas: dict[str, dict]) -> list[str]:
    """Set x-ldas-id on unlinked items. Returns log lines."""
    by_url: dict[str, str] = {}
    by_title: dict[str, str] = {}
    for w in ldas.values():
        for u in (w["url"]["ja"], w["url"]["en"]):
            by_url.setdefault(_norm(u), w["id"])
        by_title.setdefault(w["title"]["ja"], w["id"])
    taken = {it["x-ldas-id"] for it in works if it.get("x-ldas-id")}
    log = []
    for it in works:
        if it.get("x-ldas-id"):
            continue
        lid = None
        if (it.get("x-local-id") or "").startswith("ldas-") and it["x-local-id"][5:] in ldas:
            lid = it["x-local-id"][5:]
        lid = lid or LINK.get(str(it.get("rm:id")))
        if not lid:
            for s in it.get("see_also") or []:
                if s.get("label") in ("url", "url_en") and not _is_github(s.get("@id", "")):
                    lid = by_url.get(_norm(s["@id"]))
                    if lid:
                        break
        lid = lid or by_title.get((it.get("work_title") or {}).get("ja"))
        if lid and lid not in taken:
            it["x-ldas-id"] = lid
            taken.add(lid)
            log.append(f"  link {lid:22} <- {(it.get('work_title') or {}).get('ja')}")
    return log


def sync_item(it: dict, w: dict) -> list[str]:
    """Bring an item's URLs, source and end date in line with ldas.jp."""
    before = json.dumps(it, ensure_ascii=False, sort_keys=True)
    old = it.get("see_also") or []
    web_old = [s["@id"] for s in old
               if s.get("label") in ("url", "url_en") and not _is_github(s.get("@id", ""))]
    keep = [s for s in old if s.get("label") not in ("url", "url_en")]
    new = [] if w.get("ended") else web_links(w)
    if w.get("source"):
        new.append({"@id": w["source"], "label": "url", "is_downloadable": False})
    it["see_also"] = new + keep
    if w.get("ended"):
        it["to_date"] = w["ended"][:7]
        former = list(dict.fromkeys((it.get("x-former-url") or []) + web_old
                                    + [s["@id"] for s in web_links(w)]))
        it["x-former-url"] = former
        if w.get("successor"):
            it["x-successor"] = w["successor"]
    if json.dumps(it, ensure_ascii=False, sort_keys=True) == before:
        return []
    lines = [f"~ {w['id']}: {(it.get('work_title') or {}).get('ja')}"]
    old_u = [s["@id"] for s in old if s.get("label") in ("url", "url_en")]
    new_u = [s["@id"] for s in it["see_also"] if s.get("label") in ("url", "url_en")]
    for u in old_u:
        if u not in new_u:
            lines.append(f"    - {u}")
    for u in new_u:
        if u not in old_u:
            lines.append(f"    + {u}")
    if w.get("ended"):
        succ = (w.get("successor") or {}).get("url", "")
        lines.append(f"    ended {w['ended'][:7]}" + (f", successor {succ}" if succ else ""))
    return lines


def main() -> int:
    ref = sys.argv[sys.argv.index("--ref") + 1] if "--ref" in sys.argv else "origin/main"
    works = json.loads(MASTER.read_text(encoding="utf-8"))
    ldas = {w["id"]: w for w in ldas_works(ref) + ldas_tools(ref)}

    print(f"ldas.jp @ {ref}: {len(ldas)} entries; master: {len(works)} items")
    log = link_items(works, ldas)
    print(f"{len(log)} newly linked")
    print("\n".join(log))

    linked = {it["x-ldas-id"] for it in works if it.get("x-ldas-id")}
    added = [to_item(w) for lid, w in ldas.items() if lid not in linked]
    for it in added:
        print(f"+ {it['from_date']} {it['work_title']['ja']}")
    print(f"{len(added)} to add")

    changed, titles = 0, []
    for it in works:
        w = ldas.get(it.get("x-ldas-id") or "")
        if not w:
            continue
        lines = sync_item(it, w)
        if lines:
            changed += 1
            print("\n".join(lines))
        t = it.get("work_title") or {}
        if t.get("ja") != w["title"]["ja"] or (t.get("en") and t.get("en") != w["title"]["en"]):
            titles.append(f"  {w['id']:22} master: {t.get('ja')} / {t.get('en')}\n"
                          f"  {'':22} ldas:   {w['title']['ja']} / {w['title']['en']}")
    print(f"{changed} items synced")
    unlinked = [(it.get("work_title") or {}).get("ja") for it in works if not it.get("x-ldas-id")]
    print(f"{len(unlinked)} master items not on ldas.jp (left as they are): " + "; ".join(unlinked))
    if titles:
        print(f"{len(titles)} titles differ (not changed):\n" + "\n".join(titles))

    if "--write" in sys.argv:
        works += added
        MASTER.write_text(json.dumps(works, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {MASTER}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
