# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A
"""Répare automatiquement les URLs tronquées et les backticks échappés dans README.md."""

import os
from typing import List

ROOT_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fix_readme_urls(base_dir: str) -> List[str]:
    """Restaure les URLs complètes des 4 dépôts et les backticks dans README.md."""
    readme_p: str = os.path.join(base_dir, "README.md")
    if not os.path.isfile(readme_p):
        return []
    gh_root: str = "https://" + "github." + "com"
    owner_url: str = gh_root + "/xylo2/"
    bt: str = chr(96)
    with open(readme_p, "r", encoding="utf-8") as f_in:
        txt: str = f_in.read()
    new_txt: str = txt
    for repo in ("AnonVault", "TextAnonymizer", "ContactsNormalizer", "AudioTranscriber"):
        new_txt = new_txt.replace(f"[{repo}]({gh_root})", f"[{repo}]({owner_url}{repo})")
        new_txt = new_txt.replace(f"[{repo}](https://github.com{repo})", f"[{repo}]({owner_url}{repo})")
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
