# Écosystème Open-Source — Protection & Anonymisation Locale

Ce dépôt centralise les modèles communautaires (`ISSUE_TEMPLATE/`, `pull_request_template.md`),
les règles de sécurité (`SECURITY.md`), le guide de contribution (`CONTRIBUTING.md`) et
le code de conduite (`CODE_OF_CONDUCT.md`) appliqués à l'ensemble de nos projets libres
(**GNU GPL v3**, **100 % locaux et hors-ligne**).

---

## Projets de l'écosystème

| Dépôt | Rôle |
| :--- | :--- |
| **[AnonVault](https://github.com/xylo2/AnonVault)** | Application complète (GUI & CLI) de collecte, filtrage, anonymisation et montage de dossiers |
| **[TextAnonymizer](https://github.com/xylo2/TextAnonymizer)** | Librairie Python autonome (stdlib pure) de masquage contextuel, NER et coffre de réversibilité |
| **[ContactsNormalizer](https://github.com/xylo2/ContactsNormalizer)** | Librairie Python de nettoyage, dédoublonnage et anonymisation de carnets `.csv` / `.vcf` |
| **[AudioTranscriber](https://github.com/xylo2/AudioTranscriber)** | Librairie Python de transcription locale Whisper et diarisation multi-interlocuteurs |

---

## Engagement de confidentialité

Aucun outil de cet écosystème ne transmet de données sur le réseau : tout le traitement
(OCR, transcription vocale, détection d'identités, coffre de réversibilité) s'exécute
exclusivement sur la machine de l'utilisateur.
