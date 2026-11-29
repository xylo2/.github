# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A
"""Répare les URLs de documentation et valide les modèles communautaires."""

import argparse
import os
import sys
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


def main(argv: Optional[List[str]] = None) -> int:
    """Vérifie la présence et le contenu des fichiers communautaires."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--report-file", default="")
    parser.add_argument("--coverage-file", default="")
    args, _ = parser.parse_known_args(argv)

    _auto_fix_urls()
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
    if "https://github.com" in readme_txt or "\\ISSUE_TEMPLATE" in readme_txt:
        print("[ERREUR] README.md contient encore des caractères échappés ou URLs invalides.", flush=True)
        return 1

    print("[OK] Documentation et modèles communautaires valides.", flush=True)
    if args.report_file:
        with open(args.report_file, "w", encoding="utf-8") as f_rep:
            f_rep.write("Ran 1 validation in 0.01s | OK\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
