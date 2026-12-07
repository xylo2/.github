# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A
"""Répare les URLs, backticks et badges CI dans README.md."""

import os
from typing import List, Tuple

ROOT_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPOS: Tuple[str, ...] = (
    "AnonVault",
    "TextAnonymizer",
    "ContactsNormalizer",
    "AudioTranscriber",
    "DocumentExtractor",
    "DesktopAppKit",
    "ProjectExporter",
    "TestsRunner",
    "AIChromeExtension",
)


def _apply_repo_links_and_badges(txt: str, gh_root: str, owner_url: str) -> str:
    """Restaure les liens complets et ajoute le badge CI de chaque dépôt."""
    old_hdr: str = "| Dépôt | Rôle |\n| :--- | :--- |"
    new_hdr: str = "| Dépôt | Rôle | Statut CI |\n| :--- | :--- | :--- |"
    new_txt: str = txt.replace(old_hdr, new_hdr)
    for repo in REPOS:
        repo_url: str = owner_url + repo
        badge_url: str = repo_url + "/actions/workflows/ci.yml/badge.svg"
        actions_url: str = repo_url + "/actions"
        badge_md: str = f"[![CI]({badge_url})]({actions_url})"
        new_txt = new_txt.replace(f"[{repo}]({gh_root})", f"[{repo}]({repo_url})")
        new_txt = new_txt.replace(f"[{repo}]({gh_root}{repo})", f"[{repo}]({repo_url})")
        lines: List[str] = new_txt.splitlines()
        for idx, line in enumerate(lines):
            if f"**[{repo}]({repo_url})**" in line and "badge.svg" not in line:
                lines[idx] = line.rstrip(" |") + f" | {badge_md} |"
        new_txt = "\n".join(lines) + ("\n" if txt.endswith("\n") else "")
    return new_txt


def fix_readme_urls(base_dir: str) -> List[str]:
    """Restaure les URLs complètes des 9 dépôts, les badges CI et les backticks."""
    readme_p: str = os.path.join(base_dir, "README.md")
    if not os.path.isfile(readme_p):
        return []
    gh_root: str = "https://" + "github." + "com"
    owner_url: str = gh_root + "/xylo2/"
    bt: str = chr(96)
    with open(readme_p, "r", encoding="utf-8") as f_in:
        txt: str = f_in.read()
    new_txt: str = _apply_repo_links_and_badges(txt, gh_root, owner_url)
    for term in (
        "ISSUE_TEMPLATE/",
        "pull_request_template.md",
        "SECURITY.md",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        ".csv",
        ".vcf",
    ):
        new_txt = new_txt.replace(f"\\{term}\\", f"{bt}{term}{bt}")
    if new_txt != txt:
        with open(readme_p, "w", encoding="utf-8", newline="\n") as f_out:
            f_out.write(new_txt)
        return ["README.md"]
    return []


def cleanup_temp_files(base_dir: str) -> List[str]:
    """Supprime les fichiers temporaires de diagnostic à la racine."""
    removed: List[str] = []
    for fn in ("iaexport", "verification_liens.txt", "fix_readme.py"):
        fp: str = os.path.join(base_dir, fn)
        if os.path.isfile(fp):
            os.remove(fp)
            removed.append(fn)
    return removed


def main() -> int:
    """Point d'entrée CLI pour la réparation des URLs."""
    fixed: List[str] = fix_readme_urls(ROOT_DIR)
    cleaned: List[str] = cleanup_temp_files(ROOT_DIR)
    print(f"[OK] Fichiers réparés : {fixed} | Temporaires supprimés : {cleaned}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
