# Politique de sécurité et confidentialité

## Engagement 100 % local et hors-ligne

Tous les projets de l'écosystème (`AnonVault`, `TextAnonymizer`, `ContactsNormalizer`,
`AudioTranscriber`, `DocumentExtractor`, `DesktopAppKit`, `ProjectExporter`, `TestsRunner`,
`AIChromeExtension`) fonctionnent **exclusivement en local et hors-ligne** :
* Aucune donnée documentaire, audio ou nominative n'est transmise sur le réseau.
* Aucune télémétrie ni dépendance cloud n'est utilisée.

## Signaler une faille de sécurité

Si vous découvrez une vulnérabilité (ex. fuite de données dans un masque, contournement
XXE/injection, traversée de chemin) :
1. **N'ouvrez jamais d'issue publique** contenant de vraies données personnelles ou pièces
   confidentielles.
2. Utilisez l'onglet **Security > Advisories > Report a vulnerability** du dépôt GitHub
   concerné avec un exemple strictement fictif (`Utilisateur_A`, `06 00 00 00 01`).
