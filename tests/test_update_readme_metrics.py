# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A
"""Tests unitaires pour tools/update_readme_metrics.py et tools/fix_docs_and_urls.py."""

import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import zipfile
from unittest.mock import patch

from tools import run_tests_clip
from tools.fix_docs_and_urls import cleanup_temp_files, fix_readme_urls
from tools.update_readme_metrics import (
    _fetch_coverage,
    _format_commit_entry,
    _read_coverage_from_zip,
    update_readme,
)

REPO_ROOT: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _make_zip(filename: str, content: str) -> bytes:
    """Construit une archive ZIP en mémoire contenant un fichier unique."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr(filename, content)
    return buf.getvalue()


class TestUpdateReadmeMetrics(unittest.TestCase):
    """Vérifie le formatage des métriques et la mise à jour du tableau README."""

    def test_format_commit_entry_escapes_and_truncates(self) -> None:
        """Le message est tronqué à 55 caractères et échappe les barres verticales."""
        payload = {
            "sha": "1234567890abcdef",
            "commit": {
                "author": {"date": "2026-12-07T18:30:00Z"},
                "message": (
                    "feat | Ajout d'une tres longue description de commit pour test\n"
                    "Details"
                ),
            },
        }
        res: str = _format_commit_entry(payload, "AnonVault")
        expected_url: str = (
            "https://" + "github." + "com/xylo2/AnonVault/commit/1234567"
        )
        self.assertTrue(res.startswith("`2026-12-07` — [feat \\| "))
        self.assertIn(f"...]({expected_url})", res)

    def test_read_coverage_from_zip_variants(self) -> None:
        """Extrait le pourcentage avec ou sans symbole % et gère un ZIP vide."""
        self.assertEqual(
            _read_coverage_from_zip(_make_zip("coverage.txt", "93.4%\n")), "`93.4%`"
        )
        self.assertEqual(
            _read_coverage_from_zip(_make_zip("coverage.txt", "88.0")), "`88.0 %`"
        )
        self.assertEqual(_read_coverage_from_zip(_make_zip("autre.txt", "99%")), "—")

    def test_fetch_coverage_skips_expired_and_handles_network_error(self) -> None:
        """Ignore les artefacts expirés et retourne un tiret en cas d'erreur réseau."""
        api_payload = json.dumps(
            {
                "artifacts": [
                    {
                        "expired": True,
                        "archive_download_url": "https://example.invalid",
                    },
                    {
                        "expired": False,
                        "archive_download_url": "https://example.invalid",
                    },
                ]
            }
        ).encode("utf-8")
        valid_zip: bytes = _make_zip("coverage.txt", "91.2%")
        with patch(
            "tools.update_readme_metrics._github_get",
            side_effect=[api_payload, valid_zip],
        ) as mock_get:
            self.assertEqual(_fetch_coverage("AnonVault", "tok"), "`91.2%`")
            self.assertEqual(mock_get.call_count, 2)

        with patch(
            "tools.update_readme_metrics._github_get",
            side_effect=urllib.error.URLError("offline"),
        ):
            self.assertEqual(_fetch_coverage("AnonVault", ""), "—")

    def test_update_readme_updates_metrics_and_is_idempotent(self) -> None:
        """Met à jour les 3 colonnes sans casser les badges et reste idempotent."""
        gh_root: str = "https://" + "github." + "com"
        sample_md: str = (
            "| Dépôt | Dernier commit | Intégration continue |\n"
            "| :--- | :--- | :--- |\n"
            f"| **[AnonVault]({gh_root})**<br>App | — | Couverture — |\n"
        )
        with tempfile.TemporaryDirectory() as tmp_dir:
            readme_p: str = os.path.join(tmp_dir, "README.md")
            with open(readme_p, "w", encoding="utf-8") as f_out:
                f_out.write(sample_md)
            self.assertEqual(fix_readme_urls(tmp_dir), ["README.md"])
            self.assertEqual(fix_readme_urls(tmp_dir), [])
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
                self.assertTrue(update_readme(tmp_dir, ""))
                self.assertFalse(update_readme(tmp_dir, ""))
            with open(readme_p, "r", encoding="utf-8") as f_in:
                final_txt: str = f_in.read()
            self.assertIn("badge.svg", final_txt)
            self.assertIn("`2026-12-07` — [fix]", final_txt)
            self.assertIn("Couverture `95.0%`<br>[![CI]", final_txt)

    def test_cleanup_temp_files_raises_clear_error_when_tests_runner_missing(
        self,
    ) -> None:
        """Lève une RuntimeError avec instructions d'installation si TestsRunner manque."""
        with (
            tempfile.TemporaryDirectory() as tmp_dir,
            patch.dict(sys.modules, {"tests_runner": None}),
        ):
            with self.assertRaises(RuntimeError) as ctx:
                cleanup_temp_files(tmp_dir)
            msg: str = str(ctx.exception)
            self.assertIn("tests_runner", msg)
            self.assertIn("pip install", msg)

    def test_run_tests_clip_returns_1_with_message_when_tests_runner_missing(
        self,
    ) -> None:
        """Retourne le code 1 et affiche le guide d'installation sans traceback brut."""
        buf = io.StringIO()
        with (
            patch.dict(sys.modules, {"tests_runner": None}),
            patch("sys.stdout", buf),
        ):
            rc: int = run_tests_clip.main([])
        self.assertEqual(rc, 1)
        out: str = buf.getvalue()
        self.assertIn("[ERREUR]", out)
        self.assertIn("pip install", out)

    def test_cli_direct_invocation_without_preimport(self) -> None:
        """Exécute réellement python tools/update_readme_metrics.py sans pré-import."""
        script_path: str = os.path.join(REPO_ROOT, "tools", "update_readme_metrics.py")
        env = os.environ.copy()
        env.pop("PYTHONPATH", None)
        with tempfile.TemporaryDirectory() as empty_dir:
            proc = subprocess.run(
                [sys.executable, script_path, "--base-dir", empty_dir],
                cwd=empty_dir,
                env=env,
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
            )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        self.assertIn("[OK] README.md mis à jour : False", proc.stdout)


if __name__ == "__main__":
    unittest.main()
