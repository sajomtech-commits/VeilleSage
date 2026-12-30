#!/usr/bin/env python3
"""Régénère actu.json pour VeilleSage via l'API GitHub Search.

Aucun secret dans le code : le jeton vient uniquement de la variable
d'environnement GITHUB_TOKEN (fournie par GitHub Actions). Sans jeton,
le script fonctionne quand même, avec les limites publiques de l'API.

En cas d'échec de l'API, le script sort en erreur sans toucher à
actu.json, pour ne jamais écraser de bonnes données par du vide.
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

# (catégorie affichée, requête GitHub Search)
QUERIES = [
    ("Agents", "topic:ai-agents"),
    ("IA", "topic:llm"),
    ("IA", "topic:artificial-intelligence"),
    ("Outils", "topic:developer-tools"),
    ("Mobile", "topic:ios"),
    ("Mobile", "topic:android"),
    ("Sécurité", "topic:security"),
    ("Design/UI", "topic:design-system"),
    ("Web", "topic:web"),
    ("Data", "topic:data-science"),
    ("Image/Vision", "topic:computer-vision"),
    ("DevOps", "topic:devops"),
]
PER_QUERY = 12
MIN_STARS = 500
RECENT_DAYS = 45
OUTPUT = Path(__file__).resolve().parent.parent / "actu.json"


def search(query: str, since: str, token: str | None) -> list[dict]:
    q = f"{query} pushed:>{since} stars:>{MIN_STARS} archived:false fork:false"
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
        {"q": q, "sort": "stars", "order": "desc", "per_page": PER_QUERY}
    )
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "VeilleSage/2.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read()).get("items", [])


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN") or None
    today = datetime.now(timezone.utc).date()
    since = (today - timedelta(days=RECENT_DAYS)).isoformat()

    seen: set[str] = set()
    items: list[dict] = []
    for categorie, query in QUERIES:
        try:
            repos = search(query, since, token)
        except Exception as exc:  # échec propre : on n'écrase rien
            print(f"Échec API GitHub pour {query!r} : {exc}", file=sys.stderr)
            return 1
        for repo in repos:
            full_name = repo.get("full_name") or repo.get("name") or ""
            if not full_name or full_name in seen:
                continue
            seen.add(full_name)
            license_info = repo.get("license") or {}
            items.append(
                {
                    "titre": full_name,
                    "description": repo.get("description") or "",
                    "url": repo.get("html_url") or "",
                    "categorie": categorie,
                    "stars": repo.get("stargazers_count") or 0,
                    "lang": repo.get("language") or "",
                    "forks": repo.get("forks_count") or 0,
                    "issues": repo.get("open_issues_count") or 0,
                    "license": license_info.get("spdx_id") or "",
                    "date": today.isoformat(),
                    "date_added": today.isoformat(),
                }
            )

    if len(items) < 30:
        print(f"Trop peu de résultats ({len(items)}), actu.json inchangé.", file=sys.stderr)
        return 1

    items.sort(key=lambda a: a["stars"], reverse=True)
    tmp = OUTPUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(OUTPUT)
    print(f"actu.json régénéré : {len(items)} dépôts, données du {today.isoformat()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
