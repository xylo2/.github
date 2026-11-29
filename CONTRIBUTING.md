# Guide de contribution

Merci de votre intérêt pour les outils libres de protection et d'anonymisation locale.

## Règles impératives avant toute contribution

1. **Licence GNU GPL v3** : tout nouveau fichier source `.py` doit débuter par :
   ```python
   # SPDX-License-Identifier: GPL-3.0-or-later
   ```
   Les bibliothèques tierces ajoutées doivent être compatibles GPL v3 (MIT, BSD, Apache 2.0,
   stdlib).
2. **Confidentialité absolue** : utilisez **uniquement des données fictives** dans les tests,
   issues et pull requests (`Utilisateur_A`, `Contact_Test_1`, `06 00 00 00 01`,
   `test1@exemple.invalid`).
3. **Architecture 100 % hors-ligne** : aucun appel réseau ou service externe n'est admis.
4. **Tests et qualité** : exécutez `python tools/run_tests_clip.py` et vérifiez que
   tous les tests et contrôles passent sans avertissement avant de soumettre une PR.
