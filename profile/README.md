# 👋 Bienvenue dans mon atelier logiciel libre !

Je suis développeur, et à l'origine, j'étais **farouchement opposé à l'IA** — pour son coût écologique (eau, énergie), pour les questions de propriété intellectuelle, et par conviction métier. Aujourd'hui pourtant, je l'utilise intensivement. C'est une contradiction que j'assume, parce que j'ai découvert sur le terrain que l'IA n'est ni magique ni inoffensive : **c'est un outil puissant mais dangereux, qui doit être dompté.**

Tous les projets présentés ici sont **100 % locaux, gratuits et open-source (GNU GPL v3)** : vos données vous appartiennent et ne quittent jamais votre ordinateur.

---

## 📖 La petite histoire derrière ces dépôts

Tout a commencé avec un projet concret chez moi : un lecteur de musique sans écran piloté par des **cartes RFID** sur un serveur NAS. A destination de mes enfants, il m'a permis il y a quelques années de leur offrir des heures d'écoute (histoires et musique) sans écran. Mais j'avais envie de plus. N'ayant jamais appris le développement mobile, j'ai voulu voir si l'IA pouvait m'aider à créer une application compagnon : c'est ainsi qu'est né **[MediaReader](https://github.com/xylo2/MediaReader)**. En lisant le code généré et en le remaniant à ma sauce, j'ai vu ce qu'il était possible de faire.

Puis un besoin beaucoup plus vital s'est imposé : **[AnonVault](https://github.com/xylo2/AnonVault)**. Après des années d'errance médicale, j'avais accumulé des années de traces éparpillées — SMS, e-mails, comptes-rendus, enregistrements audio et vidéos — impossibles à trier seul sans oublier l'essentiel ou se noyer dans les détails. Je voulais pouvoir soumettre cette matière à une IA pour m'aider à structurer un dossier clair à destination d'équipes hospitalières (CHU), mais **hors de question d'envoyer des données médicales ou personnelles (les miennes comme celles de mes proches) sur Internet**. Il me fallait un outil **100 % local** capable d'extraire, transcrire, alléger et anonymiser irréversiblement ces pièces avant toute analyse externe.

Le projet a grossi si vite que les allers-retours manuels entre mon éditeur et le navigateur sont devenus ingérables. J'ai alors demandé à l'IA d'ébaucher une extension pour automatiser ces échanges — **[AIChromeExtension](https://github.com/xylo2/AIChromeExtension)** — et la machine s'est emballée. Aujourd'hui, stabiliser cette extension me prend énormément d'énergie et freine mes avancées sur **[AnonVault](https://github.com/xylo2/AnonVault)** et **[MediaReader](https://github.com/xylo2/MediaReader)**. C'est même cette spirale qui m'a poussé à créer **[CareBreakAI](https://github.com/xylo2/CareBreakAI)**, une extension bienveillante pour me rappeler de boire, bouger, manger ou dormir quand le code absorbe toute mon attention.

---

## 🚀 Ce que ce « beaucoup » représente vraiment

Malgré les frustrations du quotidien, prendre du recul sur ces quelques semaines montre un résultat qu'il aurait été impossible d'atteindre seul en si peu de temps : **plus de 400 commits et 10 dépôts autonomes, testés et documentés**.

Chaque brique répond directement à ce besoin de souveraineté sur ses propres données :

### 🔒 Protéger, transcrire et trier ses documents personnels
* **[AnonVault](https://github.com/xylo2/AnonVault)** : L'application principale (GUI & CLI) pour rassembler, filtrer, chronologiser et anonymiser des dossiers sensibles avant de les partager.
* **[TextAnonymizer](https://github.com/xylo2/TextAnonymizer)** : Le moteur qui repère et masque automatiquement les noms, coordonnées et informations confidentielles (y compris sur les images et PDF).
* **[DocumentExtractor](https://github.com/xylo2/DocumentExtractor)** : Une boîte à outils capable de lire presque tous les formats (bureautique, messageries, archives e-mails, OCR local) et de purger leurs métadonnées cachées.
* **[ContactsNormalizer](https://github.com/xylo2/ContactsNormalizer)** : Pour remettre de l'ordre dans ses carnets d'adresses, fusionner les doublons et harmoniser les numéros de téléphone.
* **[AudioTranscriber](https://github.com/xylo2/AudioTranscriber)** & **[MediaReader](https://github.com/xylo2/MediaReader)** : Pour transcrire localement des enregistrements audio ou vidéo (avec distinction des interlocuteurs) et transformer des heures de médias en un texte léger et exploitable.

### 🛠️ Des outils pour garder le contrôle (et la santé)
* **[CareBreakAI](https://github.com/xylo2/CareBreakAI)** : L'extension navigateur née de mes propres nuits blanches, pour rappeler les pauses visuelles (règle 20-20-20), la posture, les repas et l'heure du coucher.
* **[DesktopAppKit](https://github.com/xylo2/DesktopAppKit)** : Des composants d'interface graphique accessibles (zoom texte, navigation clavier) partagés entre les applications.
* **[AIChromeExtension](https://github.com/xylo2/AIChromeExtension)**, **[ProjectExporter](https://github.com/xylo2/ProjectExporter)** & **[TestsRunner](https://github.com/xylo2/TestsRunner)** : L'outillage de coulisses qui encadre l'IA au quotidien.

---

## 🛡️ Ma méthode pour dompter l'IA

Pour qu'un assistant rapide mais étourdi ne détruise pas l'architecture d'un projet, j'ai déplacé la confiance des *prompts* vers des **garde-fous mécaniques** :

1. **Des fichiers courts et lisibles** : Aucun fichier ne dépasse **250 lignes** et aucune fonction **35 lignes**. Dès qu'un module grossit, il est découpé en une nouvelle brique autonome avec un contrat d'interface clair.
2. **Des preuves automatiques avant chaque validation** : Tests isolés sur Windows et Linux (`>= 85 %` de couverture), audit statique du code et tests dans un vrai navigateur Chromium pour l'extension.
3. **L'humain reste le seul architecte** : L'IA accélère l'écriture, mais je relis, je découpe et je valide chaque décision.

---

## 💬 Contribuer ou échanger

Tous les dépôts sont ouverts sous licence **GNU GPL v3**. N'hésitez pas à explorer le code, ouvrir une *Issue* ou partager votre propre retour d'expérience !

---
