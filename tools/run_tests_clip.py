# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A
"""Répare les URLs, valide les modèles communautaires et exécute les tests."""

import argparse
import os
import sys
import unittest
from typing import List, Optional

ROOT_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)


def _auto_fix_urls() -> None:
    """Répare automatiquement les URLs dans README.md et nettoie les temporaires."""
    from tools.fix_docs_and_urls import cleanup_temp_files, fix_readme_urls

    fixed: List[str] = fix_readme_urls(ROOT_DIR)
    cleanup_temp_files(ROOT_DIR)
    if fixed:
        print(f"[AUTO-FIX URLs] Réparé : {', '.join(fixed)}", flush=True)


def _has_invalid_readme_content(readme_txt: str) -> bool:
    """
    Vérifie l'absence d'URLs tronquées, d'échappements et la présence des 9 dépôts.
    """
    from tools.fix_docs_and_urls import REPOS

    gh_root: str = "https://" + "github." + "com"
    if f"({gh_root})" in readme_txt or "\\ISSUE_TEMPLATE" in readme_txt:
        return True
    for repo in REPOS:
        if f"({gh_root}{repo})" in readme_txt or f"**[{repo}](" not in readme_txt:
            return True
    return False


def _run_unit_tests() -> bool:
    """Exécute la suite unittest dans tests/ si présente."""
    tests_dir: str = os.path.join(ROOT_DIR, "tests")
    if not os.path.isdir(tests_dir):
        return True
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=tests_dir, top_level_dir=ROOT_DIR)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    return result.wasSuccessful()


def main(argv: Optional[List[str]] = None) -> int:
    """Vérifie la documentation, les modèles communautaires et les tests unitaires."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--report-file", default="")
    parser.add_argument("--coverage-file", default="")
    args, _ = parser.parse_known_args(argv)

    try:
        _auto_fix_urls()
    except RuntimeError as exc:
        print(f"[ERREUR] {exc}", flush=True)
        return 1

    required: List[str] = [
        "README.md",
        "SECURITY.md",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "pull_request_template.md",
        "ISSUE_TEMPLATE/bug_report.yml",
        "ISSUE_TEMPLATE/feature_request.yml",
        "ISSUE_TEMPLATE/config.yml",
    ]
    missing: List[str] = [
        rel for rel in required if not os.path.isfile(os.path.join(ROOT_DIR, rel))
    ]
    if missing:
        print(f"[ERREUR] Fichiers manquants : {missing}", flush=True)
        return 1

    with open(os.path.join(ROOT_DIR, "README.md"), "r", encoding="utf-8") as f_r:
        readme_txt: str = f_r.read()
    if _has_invalid_readme_content(readme_txt):
        print(
            "[ERREUR] README.md contient des URLs invalides ou dépôts manquants.",
            flush=True,
        )
        return 1

    if not _run_unit_tests():
        return 1

    print("[OK] Documentation, modèles et tests unitaires valides.", flush=True)
    if args.report_file:
        with open(args.report_file, "w", encoding="utf-8") as f_rep:
            f_rep.write("Ran validation and unit tests | OK\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
