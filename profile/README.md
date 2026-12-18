# 👋 Bienvenue dans mon atelier logiciel libre !

Je suis développeuse, et à l'origine, j'étais **farouchement opposée à l'IA** — pour son coût écologique (eau, énergie), pour les questions de propriété intellectuelle, et par conviction métier. Aujourd'hui pourtant, j'utilise l'IA comme un échafaudage temporaire. C'est une contradiction que j'assume, mais sans aucune illusion : **je n'ai toujours pas confiance en l'IA, je n'ai aucune intention de l'utiliser sur le long terme, et j'ai même hâte que la bulle IA explose.**

Pour moi, l'IA n'est pas cette baguette magique que certains vendent : c'est un outil brouillon qui doit être strictement cantonné à ce qu'il sait faire, avant que je ne reprenne pleinement possession de chaque ligne de code une fois les fondations posées.

Tous les projets présentés ici sont **100 % locaux, gratuits et open-source (GNU GPL v3)** : vos données vous appartiennent et ne quittent jamais votre ordinateur.

---

## 📖 La petite histoire derrière ces dépôts

Tout a commencé avec un projet concret chez moi : un lecteur de musique sans écran piloté par des **cartes RFID** sur un serveur NAS. À destination de mes enfants, il m'a permis il y a quelques années de leur offrir des heures d'écoute (histoires et musique) sans écran. Mais j'avais envie de plus. N'ayant jamais appris le développement mobile, j'ai voulu voir si l'IA pouvait m'aider à créer une application compagnon : c'est ainsi qu'est né **[MediaReader](https://github.com/xylo2/MediaReader)**. En lisant le code généré et en le remaniant à ma sauce, j'ai vu ce qu'il était possible d'amorcer.

Puis un besoin beaucoup plus vital s'est imposé : **[AnonVault](https://github.com/xylo2/AnonVault)**. Après des années d'errance médicale, j'avais accumulé des années de traces éparpillées — SMS, e-mails, comptes-rendus, enregistrements audio et vidéos — impossibles à trier seule sans oublier l'essentiel ou se noyer dans les détails. Je voulais pouvoir soumettre cette matière à une IA pour m'aider à structurer un dossier clair et faire un pré-bilan à destination d'équipes hospitalières (CHU), mais **hors de question d'envoyer des données médicales ou personnelles (les miennes comme celles de mes proches) sur Internet**. Il me fallait un outil **100 % local** capable d'extraire, transcrire, alléger et anonymiser irréversiblement ces pièces avant toute analyse externe.

Le projet a grossi si vite que les allers-retours manuels entre mon éditeur et le navigateur sont devenus ingérables. J'ai alors demandé à l'IA d'ébaucher une extension pour automatiser ces échanges — **[AIChromeExtension](https://github.com/xylo2/AIChromeExtension)** — et la machine s'est emballée. Aujourd'hui, stabiliser cette extension (récemment migrée en TypeScript pour tenter d'endiguer les bugs) me prend énormément d'énergie et freine mes avancées sur **[AnonVault](https://github.com/xylo2/AnonVault)** et **[MediaReader](https://github.com/xylo2/MediaReader)**. C'est même cette spirale qui m'a poussée à créer **[CareBreakAI](https://github.com/xylo2/CareBreakAI)**, une extension bienveillante pour me rappeler de boire, bouger, manger ou dormir quand le code absorbe toute mon attention.

---

## 🚀 Ce que ce « beaucoup » représente vraiment

Malgré les frustrations du quotidien, prendre du recul sur ces quelques semaines montre un résultat qu'il aurait été impossible d'amorcer seule en si peu de temps : **plus de 450 commits et 10 dépôts autonomes, testés et documentés**.

Chaque brique répond directement à un besoin concret du quotidien :

### 🔒 Protéger, transcrire et trier ses documents personnels
* **[AnonVault](https://github.com/xylo2/AnonVault)** : L'application principale (GUI & CLI) pour rassembler, filtrer, chronologiser et anonymiser des dossiers sensibles avant de les partager.
* **[TextAnonymizer](https://github.com/xylo2/TextAnonymizer)** : Le moteur qui repère et masque automatiquement les noms, coordonnées et informations confidentielles (y compris sur les images et PDF).
* **[DocumentExtractor](https://github.com/xylo2/DocumentExtractor)** : Une boîte à outils capable de lire presque tous les formats (bureautique, messageries, archives e-mails, OCR local) et de purger leurs métadonnées cachées.
* **[ContactsNormalizer](https://github.com/xylo2/ContactsNormalizer)** : Pour remettre de l'ordre dans ses carnets d'adresses, fusionner les doublons et harmoniser les numéros de téléphone.
* **[AudioTranscriber](https://github.com/xylo2/AudioTranscriber)** : Pour transcrire localement des enregistrements audio ou vidéo (avec distinction des interlocuteurs) et transformer des heures de médias en un texte léger et exploitable.

### 🎵 Musique, ergonomie & outillage
* **[MediaReader](https://github.com/xylo2/MediaReader)** : Lecteur musical disponible sur Windows et Android, capable de lire vos fichiers en local comme sur un NAS, et qui recherche et affiche les paroles des chansons de manière synchronisée.
* **[CareBreakAI](https://github.com/xylo2/CareBreakAI)** : L'extension navigateur née de mes propres nuits blanches, pour rappeler les pauses visuelles (règle 20-20-20), la posture, les repas et l'heure du coucher.
* **[DesktopAppKit](https://github.com/xylo2/DesktopAppKit)** : Des composants d'interface graphique accessibles (zoom texte, navigation clavier) partagés entre les applications.
* **[AIChromeExtension](https://github.com/xylo2/AIChromeExtension)**, **[ProjectExporter](https://github.com/xylo2/ProjectExporter)** & **[TestsRunner](https://github.com/xylo2/TestsRunner)** : L'outillage de coulisses qui encadre l'IA au quotidien.

---

## 🔍 Mon retour d'expérience sans filtre sur l'IA

Utiliser l'IA au quotidien — en consignant systématiquement chaque session dans un journal d'écarts — m'a permis de mesurer très concrètement ses limites réelles :

* **Le bilan chiffré de la friction** : Sur **54 sessions** (~32 heures cumulées sur 9 jours), **environ 10 heures (près d'un tiers du temps)** ont été perdues en pure perte à réparer des régressions introduites par l'IA, corriger des formats tronqués ou annuler des fausses pistes architecturales (jusqu'à **104 fichiers rollbackés d'un coup**).
* **Où elle est utile** : Pour défricher un terrain inconnu, synthétiser un dossier médical anonymisé ou localiser rapidement la piste d'un bug.
* **Où elle échoue systématiquement** : Dès qu'un projet grossit ou manque de structure, l'IA manque totalement de recul. Toute seule, elle empile des rustines au lieu de remettre en cause une conception bancale, parle un jargon technique verbeux et est incapable d'assainir un projet complexe là où un humain consciencieux fera un travail bien supérieur.
* **Le piège des agents autonomes** : J'ai tenté l'expérience en ligne de commande (Gemini CLI indisponible ou surchargé, puis l'agent Antigravity / `agy`, d'une lenteur pénible). Lui confier plusieurs gros lots en lui faisant confiance sous prétexte que ses tests passaient a été une grossière erreur : il a cassé toute l'extension. Il a fallu comparer le dépôt avec l'état d'avant son passage pour sortir la tête de l'eau.
* **Des tests sous surveillance constante** : Sans tests *end-to-end* dans un vrai navigateur, l'IA tournait en rond sur les bugs d'extension. Même avec des E2E, elle commence par écrire des tests minimalistes et il faut sans cesse lui demander de vérifier leur pertinence (quitte à l'entendre avouer qu'elle a écrit des tests inutiles).

### Ma méthode actuelle pour limiter la casse
1. **Des fichiers courts et lisibles** : Aucun fichier ne dépasse **250 lignes** et aucune fonction **35 lignes**, avec extraction systématique en dépôts frères.
2. **Des preuves mécaniques** : Tests isolés sur Windows et Linux (`>= 85 %` de couverture), audit statique AST et scénarios E2E sous Chromium réel.
3. **Un objectif clair : m'en passer** : Dès que ces briques seront solides, je reprendrai entièrement la main sur le code pour le relire, le comprendre et le faire évoluer seule.

---

## 💬 Contribuer ou échanger

Tous les dépôts sont ouverts sous licence **GNU GPL v3**. N'hésitez pas à explorer le code, ouvrir une *Issue* ou partager votre propre retour d'expérience !
