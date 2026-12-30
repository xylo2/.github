# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A
"""Met à jour les colonnes Dernier commit et Intégration continue de README.md."""

import argparse
import io
import json
import os
import sys
import urllib.error
import urllib.request
import zipfile
from typing import Any, Dict, List, Optional, Tuple

ROOT_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from tools.fix_docs_and_urls import REPOS  # noqa: E402

OWNER: str = "xylo2"


def _api_root() -> str:
    """Construit la racine de l'API REST GitHub."""
    return "https://" + "api.github." + "com"


def _gh_root() -> str:
    """Construit la racine web GitHub."""
    return "https://" + "github." + "com"


class _NoAuthRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Supprime l'en-tête Authorization lors d'une redirection externe."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new_req = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new_req is not None and not newurl.startswith(_api_root()):
            new_req.remove_header("Authorization")
        return new_req


def _github_get(url: str, token: str) -> bytes:
    """Effectue une requête GET authentifiée sur GitHub."""
    headers: Dict[str, str] = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "xylo2-readme-updater",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    opener = urllib.request.build_opener(_NoAuthRedirectHandler)
    with opener.open(req, timeout=20) as resp:
        return resp.read()


def _format_commit_entry(top: Dict[str, Any], repo: str) -> str:
    """Formate la cellule Markdown du dernier commit à partir de la réponse API."""
    sha: str = str(top.get("sha", ""))[:7]
    commit_info: Dict[str, Any] = top.get("commit", {})
    author_info: Dict[str, Any] = commit_info.get("author", {})
    raw_date: str = str(author_info.get("date", ""))[:10]
    msg_lines: List[str] = str(commit_info.get("message", "")).splitlines()
    first_line: str = next(iter(msg_lines), "").strip()
    safe_msg: str = first_line.replace("|", "\\|")
    if len(safe_msg) > 55:
        safe_msg = safe_msg[:52].rstrip() + "..."
    commit_url: str = f"{_gh_root()}/{OWNER}/{repo}/commit/{sha}"
    return f"`{raw_date}` — [{safe_msg}]({commit_url})"


def _fetch_last_commit(repo: str, token: str) -> str:
    """Récupère la cellule Markdown du dernier commit d'un dépôt."""
    url: str = f"{_api_root()}/repos/{OWNER}/{repo}/commits?per_page=1"
    try:
        commits: Any = json.loads(_github_get(url, token).decode("utf-8"))
        if isinstance(commits, list) and commits:
            return _format_commit_entry(next(iter(commits)), repo)
    except (urllib.error.URLError, KeyError, ValueError) as exc:
        print(f"[WARN] {repo} commit : {exc}", flush=True)
    return "—"


def _read_coverage_from_zip(zip_bytes: bytes) -> str:
    """Extrait le pourcentage depuis coverage.txt dans une archive ZIP d'artefact."""
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        for member in zf.namelist():
            if member.endswith("coverage.txt"):
                pct: str = zf.read(member).decode("utf-8").strip()
                if pct:
                    return f"`{pct}`" if "%" in pct else f"`{pct} %`"
    return "—"


def _fetch_coverage(repo: str, token: str) -> str:
    """Télécharge le dernier artefact coverage-pct non expiré d'un dépôt."""
    url: str = (
        f"{_api_root()}/repos/{OWNER}/{repo}/actions/artifacts"
        "?name=coverage-pct&per_page=5"
    )
    try:
        data: Dict[str, Any] = json.loads(_github_get(url, token).decode("utf-8"))
        artifacts: List[Dict[str, Any]] = data.get("artifacts", [])
        if not artifacts:
            print(f"[WARN] {repo} coverage : aucun artefact coverage-pct", flush=True)
        for art in artifacts:
            if art.get("expired"):
                continue
            dl_url: str = str(art.get("archive_download_url", ""))
            if dl_url:
                res: str = _read_coverage_from_zip(_github_get(dl_url, token))
                if res != "—":
                    return res
    except (urllib.error.URLError, zipfile.BadZipFile, KeyError, ValueError) as exc:
        print(f"[WARN] {repo} coverage : {exc}", flush=True)
    return "—"


def _format_ci_cell(existing_cell: str, cov_md: str) -> str:
    """Compose la 3e cellule (Couverture + badge CI existant éventuel)."""
    badge: str = ""
    if "<br>" in existing_cell:
        badge = existing_cell.split("<br>", 1)[1].strip()
    elif "badge.svg" in existing_cell:
        badge = existing_cell.strip()
    if badge:
        return f"Couverture {cov_md}<br>{badge}"
    return f"Couverture {cov_md}"


def update_readme(base_dir: str, token: str) -> bool:
    """Met à jour les colonnes Dernier commit et Intégration continue dans README.md."""
    readme_path: str = os.path.join(base_dir, "README.md")
    if not os.path.isfile(readme_path):
        return False
    with open(readme_path, "r", encoding="utf-8") as f_in:
        old_txt: str = f_in.read()
    metrics: Dict[str, Tuple[str, str]] = {
        repo: (_fetch_last_commit(repo, token), _fetch_coverage(repo, token))
        for repo in REPOS
    }
    lines: List[str] = old_txt.splitlines()
    for idx, line in enumerate(lines):
        for repo in REPOS:
            marker: str = f"**[{repo}]({_gh_root()}/{OWNER}/{repo})**"
            if marker in line and line.startswith("|"):
                parts: List[str] = [p.strip() for p in line.strip("|").split("|")]
                while len(parts) < 3:
                    parts.append("Couverture —")
                commit_md, cov_md = metrics[repo]
                ci_md: str = _format_ci_cell(parts[2], cov_md)
                lines[idx] = f"| {parts[0]} | {commit_md} | {ci_md} |"
                break
    new_txt: str = "\n".join(lines) + ("\n" if old_txt.endswith("\n") else "")
    if new_txt != old_txt:
        with open(readme_path, "w", encoding="utf-8", newline="\n") as f_out:
            f_out.write(new_txt)
        return True
    return False


def main(argv: Optional[List[str]] = None) -> int:
    """Point d'entrée CLI pour la mise à jour des métriques README."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-dir", default=ROOT_DIR)
    args = parser.parse_args(argv)
    changed: bool = update_readme(args.base_dir, os.environ.get("GH_TOKEN", ""))
    print(f"[OK] README.md mis à jour : {changed}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
