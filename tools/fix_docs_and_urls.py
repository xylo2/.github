# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A
"""Restaure les URLs des 9 dépôts et les badges CI dans README.md."""

import os
from pathlib import Path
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


def _set_ci_badge_in_line(line: str, repo: str, repo_url: str, badge_md: str) -> str:
    """Renseigne le badge CI en 3e colonne sans écraser la couverture."""
    marker: str = f"**[{repo}]({repo_url})**"
    if marker not in line or "badge.svg" in line or not line.startswith("|"):
        return line
    cells: List[str] = [cell.strip() for cell in line.strip("|").split("|")]
    while len(cells) < 3:
        cells.append("Couverture —")
    cov_part: str = cells[2].split("<br>")[0].strip() or "Couverture —"
    cells[2] = f"{cov_part}<br>{badge_md}"
    return "| " + " | ".join(cells) + " |"


def fix_readme_urls(base_dir: str) -> List[str]:
    """Restaure les URLs complètes des 9 dépôts et ajoute les badges CI."""
    readme_p: str = os.path.join(base_dir, "README.md")
    if not os.path.isfile(readme_p):
        return []
    gh_root: str = "https://" + "github." + "com"
    owner_url: str = gh_root + "/xylo2/"
    with open(readme_p, "r", encoding="utf-8") as f_in:
        txt: str = f_in.read()
    new_txt: str = txt.replace(owner_url + "Anonymizer", owner_url + "AnonVault")
    for repo in REPOS:
        repo_url: str = owner_url + repo
        new_txt = new_txt.replace(f"[{repo}]({gh_root})", f"[{repo}]({repo_url})")
        new_txt = new_txt.replace(f"[{repo}]({gh_root}{repo})", f"[{repo}]({repo_url})")
    lines: List[str] = new_txt.splitlines()
    for repo in REPOS:
        repo_url = owner_url + repo
        badge_url: str = repo_url + "/actions/workflows/ci.yml/badge.svg"
        badge_md: str = f"[![CI]({badge_url})]({repo_url}/actions)"
        for idx, line in enumerate(lines):
            lines[idx] = _set_ci_badge_in_line(line, repo, repo_url, badge_md)
    final_txt: str = "\n".join(lines) + ("\n" if txt.endswith("\n") else "")
    if final_txt != txt:
        with open(readme_p, "w", encoding="utf-8", newline="\n") as f_out:
            f_out.write(final_txt)
        return ["README.md"]
    return []


def cleanup_temp_files(base_dir: str) -> List[str]:
    """Nettoie les résidus temporaires à la racine via TestsRunner."""
    try:
        from tests_runner import cleanup_temp_files as runner_cleanup
    except ImportError as exc:
        repo_git: str = "git+https://" + "github." + "com/xylo2/TestsRunner.git"
        raise RuntimeError(
            "Le paquet requis 'tests_runner' (TestsRunner) n'est pas installé.\n"
            "Installez-le avec :\n"
            "  pip install -e c:\\git\\TestsRunner\n"
            f"  ou : pip install {repo_git}"
        ) from exc

    removed_count: int = runner_cleanup(Path(base_dir))
    return [f"{removed_count} fichier(s)"] if removed_count > 0 else []
