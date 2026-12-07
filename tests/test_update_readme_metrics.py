# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A
"""Tests unitaires pour tools/update_readme_metrics.py et tools/fix_docs_and_urls.py."""

import io
import os
import tempfile
import unittest
import zipfile
from unittest.mock import patch

from tools.fix_docs_and_urls import fix_readme_urls
from tools.update_readme_metrics import (
    _format_commit_entry,
    _read_coverage_from_zip,
    update_readme,
)


class TestUpdateReadmeMetrics(unittest.TestCase):
    """Vérifie le formatage des métriques et la mise à jour du tableau README."""

    def test_format_commit_entry_escapes_and_truncates(self) -> None:
        """Le message est tronqué à 55 caractères et échappe les barres verticales."""
        payload = {
            "sha": "1234567890abcdef",
            "commit": {
                "author": {"date": "2026-12-07T18:30:00Z"},
                "message": "feat | Ajout d'une tres longue description de commit pour test\nDetails",
            },
        }
        res: str = _format_commit_entry(payload, "AnonVault")
        expected_url: str = "https://" + "github." + "com/xylo2/AnonVault/commit/1234567"
        self.assertTrue(res.startswith("`2026-12-07` — [feat \\| "))
        self.assertIn(f"...]({expected_url})", res)

    def test_read_coverage_from_zip(self) -> None:
        """Extrait proprement le taux de couverture depuis coverage.txt."""
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as zf:
            zf.writestr("coverage.txt", "93.4%\n")
        self.assertEqual(_read_coverage_from_zip(buf.getvalue()), "`93.4%`")

    def test_update_readme_updates_metrics_and_preserves_badges(self) -> None:
        """Met à jour les colonnes Dernier commit et Couverture sans casser le tableau."""
        gh_root: str = "https://" + "github." + "com"
        sample_md: str = (
            "| Dépôt | Rôle | Statut CI | Dernier commit | Couverture |\n"
            "| :--- | :--- | :--- | :--- | :--- |\n"
            f"| **[AnonVault]({gh_root})** | App | — | — |\n"
        )
        with tempfile.TemporaryDirectory() as tmp_dir:
            readme_p: str = os.path.join(tmp_dir, "README.md")
            with open(readme_p, "w", encoding="utf-8") as f_out:
                f_out.write(sample_md)
            self.assertEqual(fix_readme_urls(tmp_dir), ["README.md"])
            with (
                patch(
                    "tools.update_readme_metrics._fetch_last_commit",
                    return_value="`2026-12-07` — [fix](https://example.invalid)",
                ),
                patch(
                    "tools.update_readme_metrics._fetch_coverage",
                    return_value="`95.0%`",
                ),
            ):
                changed: bool = update_readme(tmp_dir, "")
            self.assertTrue(changed)
            with open(readme_p, "r", encoding="utf-8") as f_in:
                final_txt: str = f_in.read()
            self.assertIn("badge.svg", final_txt)
            self.assertIn("`2026-12-07` — [fix]", final_txt)
            self.assertIn("`95.0%`", final_txt)


if __name__ == "__main__":
    unittest.main()
