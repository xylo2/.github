# 👋 Bienvenue dans mon atelier logiciel libre !

> 🔒 **100 % Local** · ⚖️ **Licence GNU GPL v3** · 🚫 **Zéro télémétrie**

Je suis développeuse, et à l'origine, j'étais **farouchement opposée à l'IA** : pour son coût écologique (eau, énergie), pour les questions de propriété intellectuelle, et par conviction métier. Aujourd'hui pourtant, j'utilise l'IA comme un échafaudage temporaire. C'est une contradiction que j'assume, mais sans aucune illusion : **je n'ai toujours pas confiance en l'IA, je n'ai aucune intention de l'utiliser sur le long terme, et j'ai même hâte que la bulle IA explose.**

Pour moi, l'IA n'est pas cette baguette magique que certains vendent. C'est un outil brouillon qui doit être strictement cantonné à ce qu'il sait faire, avant que je ne reprenne pleinement possession de chaque ligne de code une fois les fondations posées.

Tous les projets présentés ici sont **100 % locaux, gratuits et open-source (GNU GPL v3)** : vos données vous appartiennent et ne quittent jamais votre ordinateur.

### 🧭 Sommaire
* [📖 La petite histoire derrière ces dépôts](#-la-petite-histoire-derrière-ces-dépôts)
* [🚀 Les 10 dépôts open-source](#-les-10-dépôts-open-source)
* [🔍 Mon retour d'expérience sans filtre sur l'IA](#-mon-retour-dexpérience-sans-filtre-sur-lia)
* [📊 Dossier sourcé : ce que disent vraiment les faits](#-dossier-sourcé--ce-que-disent-vraiment-les-faits)
* [💬 Contribuer ou échanger](#-contribuer-ou-échanger)

---

## 📖 La petite histoire derrière ces dépôts

Tout a commencé avec un projet concret chez moi : un lecteur de musique sans écran piloté par des **cartes RFID** sur un serveur NAS. À destination de mes enfants, il m'a permis il y a quelques années de leur offrir des heures d'écoute (histoires et musique) sans écran. Mais j'avais envie de plus. N'ayant jamais appris le développement mobile, j'ai voulu voir si l'IA pouvait m'aider à créer une application compagnon : c'est ainsi qu'est né **{{LINK_MEDIA_READER}}**. En lisant le code généré et en le remaniant à ma sauce, j'ai vu ce qu'il était possible d'amorcer.
Puis un besoin plus vital est apparu : **{{LINK_ANON_VAULT}}**. Après une longue errance médicale, j'avais accumulé des années de traces dispersées (messages, courriels, comptes-rendus, enregistrements audio et vidéo) impossibles à trier seule sans risquer d'omettre un élément clé. Je voulais structurer un pré-bilan clair pour un CHU grâce à une IA, mais **il était hors de question d'envoyer mes données médicales ou celles de mes proches en ligne**. Il me fallait un outil **100 % local** pour extraire, transcrire, alléger et anonymiser ces pièces de façon irréversible.

Le projet a vite pris de l'ampleur et les copier-coller manuels entre éditeur et navigateur sont devenus pénibles. J'ai ébauché l'extension **{{LINK_AI_CHROME}}** pour automatiser ces échanges, mais la stabiliser (notamment après sa migration en TypeScript) me demande beaucoup d'énergie et ralentit mes avancées sur **{{LINK_ANON_VAULT}}** et **{{LINK_MEDIA_READER}}**. C'est ce rythme effréné qui m'a poussée à créer **{{LINK_CARE_BREAK}}**, une extension qui me rappelle de faire des pauses, de boire et de dormir.

---

## 🚀 Architecture de mes 10 dépôts open-source

Plutôt que de répéter la grille des dépôts épinglés en bas de page, voici comment mes briques logicielles s'articulent localement :

```mermaid
flowchart TD
    IN[Documents bruts : PDF, Audio, Vidéo, SMS, Mails] --> EXT[DocumentExtractor & AudioTranscriber]
    CNT[Carnets d'adresses] --> NORM[ContactsNormalizer]
    EXT --> ANON[TextAnonymizer : caviardage local]
    NORM --> ANON
    ANON --> VAULT[AnonVault : dossier chronologique prêt]
    MEDIA[MediaReader : lecteur local & NAS] -.-> UI[DesktopAppKit : UI accessible]
    VAULT -.-> UI
```

* **Suite Vie Privée :** {{LINK_ANON_VAULT}} orchestre {{LINK_DOC_EXT}}, {{LINK_AUDIO}}, {{LINK_CONTACTS}} et {{LINK_TEXT_ANON}}.
* **Applications & UI :** {{LINK_MEDIA_READER}} (Windows & Android) et {{LINK_CARE_BREAK}} (navigateur), appuyés sur {{LINK_APP_KIT}}.
* **Outillage interne :** {{LINK_AI_CHROME}}, {{LINK_EXPORTER}} et {{LINK_RUNNER}} encadrent le développement et les tests.
---

## 🔍 Mon retour d'expérience sans filtre sur l'IA

Utiliser l'IA au quotidien, en consignant systématiquement chaque session dans un journal d'écarts, m'a permis de mesurer très concrètement ses limites réelles.

| ✅ Ce qu'elle sait faire | ❌ Ce qu'elle casse systématiquement |
| :--- | :--- |
| Défricher rapidement un terrain technique inconnu | Prendre du recul dès qu'un projet grossit ou manque de structure |
| Synthétiser un dossier médical préalablement anonymisé | Assainir une architecture bancale (elle empile des rustines à la place) |
| Localiser la piste probable d'un bug isolé | Écrire des tests pertinents sans surveillance constante |

* **Le bilan chiffré de la friction :** Sur **88 sessions** (~49 heures cumulées sur 21 jours), **environ 16 heures (un tiers du temps, soit plus de 300 tours perdus)** ont été dépensées à réparer des régressions introduites par l'IA, corriger des formats tronqués ou annuler des fausses pistes architecturales (jusqu'à **104 fichiers rollbackés d'un coup**).
* **Le piège des agents autonomes :** J'ai tenté l'expérience en ligne de commande (Gemini CLI indisponible ou surchargé, puis l'agent Antigravity / 'agy', d'une lenteur pénible). Lui confier plusieurs gros lots en lui faisant confiance sous prétexte que ses tests passaient a été une grossière erreur : il a cassé toute l'extension. Il a fallu comparer le dépôt avec l'état d'avant son passage pour sortir la tête de l'eau.
* **Des tests sous surveillance constante :** Sans tests *end-to-end* dans un vrai navigateur, l'IA tournait en rond sur les bugs d'extension. Même avec des E2E, elle commence par écrire des tests minimalistes et il faut sans cesse lui demander de vérifier leur pertinence (quitte à l'entendre avouer qu'elle a écrit des tests inutiles).

### Ma méthode actuelle pour limiter la casse
1. **Des fichiers courts et lisibles :** Aucun fichier ne dépasse **250 lignes** et aucune fonction **35 lignes**, avec extraction systématique en dépôts frères et formatage automatique (ruff/black).
2. **Des preuves mécaniques :** Tests isolés sur Windows et Linux (>= 85 % de couverture), audit statique AST et scénarios E2E sous Chromium réel.
3. **Un objectif clair : m'en passer :** Dès que ces briques seront solides, je reprendrai entièrement la main sur le code pour le relire, le comprendre et le faire évoluer seule.

**Le piège de la dette de compréhension :** Déléguer trop de code à l'IA empêche de construire son propre modèle mental du projet. Une étude contrôlée publiée par {{LINK_SRC_ANTHROPIC_SKILLS}} montre ainsi que les développeurs assistés par IA perdent **17 %** en capacité de compréhension et de débogage par rapport à ceux qui codent seuls. Le jour où l'IA bloque sur un bug complexe, on se retrouve soit prisonnier de l'outil, soit obligé de faire un lourd travail de rétro-ingénierie (*reverse engineering*) sur un code qu'on n'a pas écrit.

**La boucle sans fin du « juste un dernier prompt » :** Avec l'IA, un projet ne semble jamais terminé. Parce que demander une modification ne coûte qu'une phrase, on cède facilement à l'inflation des fonctionnalités (*feature creep*), tandis que chaque correctif généré risque de casser autre chose ailleurs. Ce mécanisme de récompense aléatoire (proche d'une machine à sous, où l'on relance sans cesse en espérant que le prochain essai stabilise enfin l'ensemble) entretient une fuite en avant permanente : sans poser soi-même un cadre strict et un point d'arrêt, l'outil pousse toujours à une étape suivante au lieu de permettre de livrer un logiciel fini.

---

## 📊 Dossier sourcé : ce que disent vraiment les faits

Ma méfiance envers ces outils ne relève pas d'un simple ressenti, mais de la nature même de la technologie, de son coût humain et matériel et de la réalité économique du secteur.

### 🧠 1. Des statistiques avant tout, pas de la compréhension
Les modèles actuels prédisent le mot suivant par calcul de probabilités, sans aucune compréhension réelle du sens ni de l'architecture d'un logiciel.

<details>
<summary>De Dartmouth (1956) aux perroquets stochastiques</summary>

* **Un nom né pour lever des fonds (1956) :** L'expression « Intelligence Artificielle » a été forgée dans la {{LINK_SRC_DARTMOUTH}} en vue de l'atelier d'été de **1956** au Dartmouth College (organisé par John McCarthy, Marvin Minsky, Nathaniel Rochester et Claude Shannon) pour explorer la simulation du langage et du raisonnement formel.
* **Le moteur moderne (2017) :** La vague actuelle repose en réalité sur l'architecture Transformer, publiée en **juin 2017** par huit chercheurs de Google ({{LINK_SRC_TRANSFORMER}}).
* **Des « perroquets stochastiques » (2021) :** Comme l'ont démontré les chercheuses Emily M. Bender et Timnit Gebru dès **mars 2021** dans leur étude sur les {{LINK_SRC_PARROTS}}, ces modèles assemblent statistiquement le jeton suivant selon des probabilités apprises, sans accès au sens ni logique d'ensemble.

</details>


### ♻️ 2. La pollution du Web et le plafond de verre (« Model Collapse »)
Le Web récent est déjà saturé de textes générés par IA, ce qui dégrade la qualité des futurs modèles entraînés en boucle dessus.

<details>
<summary>Pourquoi le Web saturé d'IA fait stagner les modèles</summary>

* **Près de la moitié du Web récent :** Selon l'étude {{LINK_SRC_GRAPHITE}} (mai 2026 sur 55 000 pages de Common Crawl), **49,9 % des articles publiés au 1er trimestre 2026** sont majoritairement générés par IA (et jusqu'à **74,2 %** des nouvelles pages contiennent de l'IA selon {{LINK_SRC_AHREFS}} en mai 2025).
* **L'effondrement par consanguinité :** Les travaux de Shumailov et al. dans {{LINK_SRC_NATURE_COLLAPSE}} (juillet 2024) et à {{LINK_SRC_ICML_COLLAPSE}} (2025) montrent qu'entraîner des IA sur un Web envahi par leurs propres textes efface les nuances rares, uniformise les réponses et fait stagner, voire régresser, la qualité globale.

</details>

### 🏢 3. En entreprise : illusion managériale, productivité nulle et épuisement
Éloignés des contraintes techniques du terrain, de nombreux dirigeants cèdent aux promesses commerciales, mais les gains de productivité peinent à apparaître tandis que la surcharge mentale des équipes explose.

<details>
<summary>Les chiffres en entreprise : projets annulés et « AI brain fry »</summary>

* **Un fossé entre direction et terrain :** En France, le {{LINK_SRC_PHYGITAL}} (Julhiet Sterwen / Ifop, avril 2026) montre que **85 % des managers déclarent utiliser l'IA contre seulement 44 % des collaborateurs**, tandis que **69 % des dirigeants de PME** envisagent des agents autonomes alors que seuls **8 %** les utilisent réellement ({{LINK_SRC_OPINIONWAY}}).
* **Des projets freinés et aucun gain mesurable :** Selon l'{{LINK_SRC_FTI}} (1 600 décideurs), **60 % des grandes entreprises (et 53 % en France)** ont ralenti, suspendu ou annulé un projet d'IA sur les douze derniers mois, et une étude du {{LINK_SRC_NBER_PROD}} (mai 2026, 6 000 dirigeants) révèle que **89 % des entreprises ne constatent aucun impact sur leur productivité** (+0,29 % en moyenne).
* **Coupes sociales et « AI brain fry » :** Plus de **205 000 suppressions de postes liées à l'IA** ont été annoncées en **2026** ({{LINK_SRC_LAYOFFS}}), forçant certains géants comme {{LINK_SRC_KLARNA}} à réembaucher face à la baisse de qualité. Pour les salariés restants, l'IA allonge la journée de travail ({{LINK_SRC_NBER_HOURS}}) et provoque un phénomène d'{{LINK_SRC_BRAIN_FRY}} (BCG / Harvard Business Review, mars 2026, 1 488 salariés) : superviser des flux IA augmente la surcharge d'information de **19 %**, les erreurs majeures de **39 %**, et pousse **34 %** des salariés touchés à envisager de démissionner (un phénomène d'usure également observé en France par {{LINK_SRC_LESECHOS}} en octobre 2026).

</details>


### ⛓️ 4. L'exploitation humaine invisible derrière les données et la robotique
Derrière l'illusion d'une machine autonome se cache une main-d'œuvre précaire dans les pays du Sud, exposée à des traumatismes graves ou filmée pour entraîner son propre remplacement.

<details>
<summary>Derrière le rideau : modération traumatique et captation vidéo</summary>

* **Le filtrage traumatisant des données :** Pour entraîner les garde-fous, des sous-traitants au Kenya ou aux Philippines payés entre **1,32 $ et 2 $ de l'heure** ({{LINK_SRC_MIT_SAMA}}) doivent visionner et étiqueter des milliers de vidéos d'une violence extrême (meurtres, tortures, pédocriminalité).
* **Un coût psychologique sévère :** Selon une synthèse publiée par {{LINK_SRC_TGH}} (octobre 2026), plus de la moitié des modérateurs interrogés en Afrique souffrent de détresse psychologique modérée à sévère (jusqu'à **78 %** chez les sous-traitants de Meta).
* **Filmer ses propres gestes pour former des robots :** Comme le révèlent {{LINK_SRC_GUARDIAN_ROBOT}} (juin 2026) et la {{LINK_SRC_BBC_ROBOT}} (octobre 2026), des milliers d'ouvriers en Inde et en Asie du Sud-Est sont payés **2 à 3 $ de l'heure** pour porter des caméras frontales toute la journée et filmer chacun de leurs gestes afin d'entraîner les futurs robots humanoïdes destinés à remplacer leurs emplois.

</details>


### ⚡ 5. L'impact physique des centres de données (électricité, eau et refroidissement)
Faire tourner ces calculs statistiques exige une infrastructure énergétique et hydrique colossale.

<details>
<summary>Consommation électrique, eau et refroidissement extrême</summary>

* **Une consommation électrique qui explose :** Selon l'Agence internationale de l'énergie ({{LINK_SRC_IEA}}), les centres de données ont consommé **415 TWh en 2024** (1,5 % de l'électricité mondiale) et pourraient atteindre **945 TWh d'ici 2030**, le refroidissement absorbant jusqu'à **30 %** de cette énergie.
* **Des stratégies de refroidissement extrêmes :** Environ **34 % des capacités IA** sont implantées dans des zones en stress hydrique élevé ({{LINK_SRC_IEA_PDF}}). Les opérateurs généralisent le {{LINK_SRC_LIQUID}} (rapport IEA 4E EDNA de février 2026), l'{{LINK_SRC_NORDIC}} (Suède, Finlande, Canada) et ont même testé l'immersion sous-marine avec le {{LINK_SRC_NATICK}} de Microsoft en mer du Nord (finalement {{LINK_SRC_NATICK_END}}).

</details>


### 🇫🇷 6. L'enjeu national en France et ses effets dans la vraie vie
Érigée en priorité stratégique nationale, la course à l'IA a des conséquences très concrètes sur le réseau électrique, les services publics et le quotidien des citoyens.

<details>
<summary>Des 109 milliards promis aux réalités du terrain en France</summary>

* **Une priorité politique à coups de milliards :** Lors du Sommet pour l'action sur l'IA de Paris en **février 2025**, l'exécutif a annoncé **109 milliards d'euros** d'investissements privés et publics pour faire de la France un pôle majeur du secteur  (Sommet pour l'action sur l'IA, Paris, février 2025).
* **Pression sur le réseau électrique et les territoires :** Selon les projections du gestionnaire de réseau RTE (Bilan prévisionnel 2023–2035), l'essor des méga-centres de données pourrait faire tripler voire quadrupler la consommation électrique du secteur d'ici **2030–2035**, créant des tensions locales sur le raccordement électrique, les terres artificialisées et l'eau.
* **Services publics, algorithmes et fractures numériques :** Si l'État déploie son modèle souverain Albert (modèle souverain de la DINUM) pour assister les agents (notamment dans les maisons France Services), le recours croissant au scoring automatisé dans les organismes sociaux (comme la CAF, alerté par le Défenseur des droits (décision-cadre sur les algorithmes publics)) expose les usagers les plus fragiles à des suspensions de droits injustifiées et difficiles à contester, tandis qu'à l'école et au travail l'outil accentue la fatigue cognitive déjà documentée ({{LINK_SRC_LESECHOS}}).

</details>

### 💸 7. La bulle circulaire des processeurs et le mur financier (2027–2028)
Seuls les vendeurs de matériel dégagent des profits massifs, tandis que les éditeurs de modèles vendent à perte dans un circuit financier fermé qui pousse vers les solutions locales.

<details>
<summary>Financement circulaire et mur financier de 2027–2028</summary>

* **Un financement circulaire à plus de 1 000 milliards :** **Nvidia**, **Microsoft**, **Google** et **Amazon** investissent des dizaines de milliards dans des start-up qui réinjectent aussitôt cet argent en achats de GPU et de cloud chez ces mêmes investisseurs ({{LINK_SRC_GOLDMAN}} ; {{LINK_SRC_GARTNER}}).
* **Des abonnements vendus 10 à 70 fois à perte :** Alors que Nvidia et TSMC engrangent des profits records, OpenAI et Anthropic subventionnent massivement les forfaits intensifs à 200 $/mois ({{LINK_SRC_SUBSIDY_36KR}} ; {{LINK_SRC_MORNINGSTAR_S1}}), et environ **5 600 start-up d'IA** ont déjà fermé entre 2025 et 2026 ({{LINK_SRC_AI_GRAVEYARD}} ; {{LINK_SRC_FRONTIER_LABS}}).
* **Le mur de 2027–2028 et le retour au local :** Avec une facture de calcul d'OpenAI estimée à **90 milliards de dollars en 2027** ({{LINK_SRC_OPENAI_90B}}) et l'endettement des *néoclouds* ({{LINK_SRC_NEOCLOUDS_DEBT}}), les tarifs montent déjà (paliers à 500 $/mois et visés jusqu'à 20 000 $/mois selon {{LINK_SRC_TECHCRUNCH_20K}}) tandis que les anciens modèles sont retirés aux particuliers ({{LINK_SRC_GEMINI_DEPRECATIONS}}). L'avenir appartient aux modèles ouverts locaux (*open-weight*), qui rattrapent les géants avec seulement 4 mois de décalage grâce à la distillation, l'architecture *Mixture of Experts* et la quantification 4 bits ({{LINK_SRC_EPOCH_OPEN}}).

</details>


### ⚖️ 8. Réguler : ce que fait déjà la loi, ce qu'il manque et les leviers syndicaux
Si un premier cadre européen existe depuis 2024–2026, il laisse de larges angles morts écologiques et sociaux que des propositions de lois et des accords d'entreprise cherchent à combler.

<details>
<summary>De l'AI Act européen aux propositions de lois et accords syndicaux</summary>

* **Ce que fait déjà l'AI Act européen (2024–2026) :** Entré en vigueur en **août 2024** et pleinement applicable depuis **août 2026**, le {{LINK_SRC_AI_ACT}} interdit la notation sociale et la surveillance biométrique de masse, encadre les systèmes dits « à haut risque » (recrutement, accès aux prestations sociales, santé, justice) et impose le marquage des contenus générés par IA.
* **Les angles morts dénoncés et les lois réclamées :** Plusieurs propositions parlementaires et associations comme La Quadrature du Net soulignent que le texte européen n'impose aucun plafond énergétique ou hydrique et ne protège pas suffisamment les travailleurs ni les créateurs. En France, des textes déposés à l'Assemblée nationale et au Sénat réclament notamment un moratoire et un zonage strict sur les méga-datacenters dans les zones en tension hydrique ou électrique, la récupération obligatoire de la chaleur fatale, un consentement préalable (*opt-in*) rémunéré pour le droit d'auteur, l'extension du devoir de vigilance aux sous-traitants des données à l'étranger et l'interdiction des suspensions automatiques de droits sociaux sans décision humaine.
* **En attendant la loi, les leviers syndicaux en entreprise :** Dès aujourd'hui, des organisations comme l'UGICT-CGT et la CFDT publient des guides de négociation collective pour encadrer l'IA par accords d'entreprise : obligation d'information-consultation préalable du CSE avant tout déploiement, étude d'impact indépendante sur la charge mentale (« burn-out IA »), interdiction de la surveillance individuelle par algorithme, maintien des effectifs (partage des gains de productivité via la réduction du temps de travail ou la formation) et droit explicite de travailler sans assistance IA.

</details>


---


### 🏛️ 9. Syndicats, droit du travail et positions politiques (horizon 2027)
Le déploiement de l'IA pose immédiatement la question des droits des salariés,
de la surveillance algorithmique et des choix de société.

<details>
<summary>Droits au travail, leviers syndicaux et clivages 2027</summary>

* **Loi vs négociation :** En France, l'employeur doit consulter le CSE avant tout déploiement (art. L. 2312-8) et la surveillance secrète est interdite. Le maintien des effectifs ou le droit de travailler sans IA relèvent d'accords collectifs (voir l'[analyse syndicale](../analyse_syndicale_ia_travail.md) et l'état des lieux [travailleurs et surveillance en France](../travailleurs-donnees-surveillance-france-v2.md)).
* **Outils syndicaux :** L'Ugict-CGT, la CFDT Cadres, Solidaires et la plateforme intersyndicale Dial-IA publient des guides pratiques pour outiller les élus.
* **Clivage 2027 :** La gauche et les écologistes prônent un encadrement strict, la réduction du temps de travail et des guichets humains ; le centre et la droite privilégient la formation massive, l'allègement de l'AI Act et l'automatisation administrative (voir le [comparatif 2027](../comparatif-syndicats-partis-ia-2027.md) et les [positions par parti](../positions_partis_politiques_ia_travail.md)).

</details>

---

## 💬 Contribuer ou échanger

Tous les dépôts sont ouverts sous licence **GNU GPL v3**. N'hésitez pas à explorer le code, ouvrir une *Issue* ou partager votre propre retour d'expérience !
