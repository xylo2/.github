# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Utilisateur_A
"""Génère profile/README.md à partir de profile/README.modele.md."""

from pathlib import Path
import re

GH_PROJECTS = [
    ("LINK_MEDIA_READER", "MediaReader"),
    ("LINK_ANON_VAULT", "AnonVault"),
    ("LINK_AI_CHROME", "AIChromeExtension"),
    ("LINK_CARE_BREAK", "CareBreakAI"),
    ("LINK_TEXT_ANON", "TextAnonymizer"),
    ("LINK_DOC_EXT", "DocumentExtractor"),
    ("LINK_CONTACTS", "ContactsNormalizer"),
    ("LINK_AUDIO", "AudioTranscriber"),
    ("LINK_APP_KIT", "DesktopAppKit"),
    ("LINK_EXPORTER", "ProjectExporter"),
    ("LINK_RUNNER", "TestsRunner"),
]

EXT_SOURCES = {
    "LINK_SRC_DARTMOUTH": (
        "proposition officielle du 31 août 1955",
        ("ojs.aaai", "org", "aimagazine/index.php/aimagazine/article/view/1904"),
    ),
    "LINK_SRC_TRANSFORMER": (
        "article Attention Is All You Need",
        ("arxiv", "org", "abs/1706.03762"),
    ),
    "LINK_SRC_PARROTS": (
        "perroquets stochastiques (ACM FAccT 2021)",
        ("dl.acm", "org", "doi/10.1145/3442188.3445922"),
    ),
    "LINK_SRC_MIT_SAMA": (
        "MIT AI Risk Repository (Incident 450)",
        (
            "airisk.mit",
            "edu",
            "ai-incidents/450-kenyan-data-annotators-allegedly-exposed-"
            "to-graphic-content-for-openais-ai",
        ),
    ),
    "LINK_SRC_TGH": (
        "Think Global Health",
        (
            "www.thinkglobalhealth",
            "org",
            "article/data-workers-and-the-mental-toll-of-cleaning-the-internet",
        ),
    ),
}
EXT_SOURCES_MORE = {
    "LINK_SRC_GUARDIAN_ROBOT": (
        "The Guardian",
        (
            "www.theguardian",
            "com",
            "global-development/2026/jun/24/indian-factory-workers-told-"
            "film-themselves-for-ai-robots",
        ),
    ),
    "LINK_SRC_BBC_ROBOT": (
        "BBC News",
        ("www.bbc", "com", "news/articles/ckvgyml6pdm9o"),
    ),
    "LINK_SRC_PHYGITAL": (
        "Baromètre Phygital Workplace 2026",
        (
            "www.focusrh",
            "com",
            "strategie-rh/organisation-et-conseil/barometre-phygital-"
            "workplace-2026-l-ia-s-impose-les-entreprises-s-organisent-encore-36299.html",
        ),
    ),
    "LINK_SRC_OPINIONWAY": (
        "étude OpinionWay d'octobre 2026",
        ("www.olacombe", "com", "insights/agents-ia-pme-avant-de-deleguer"),
    ),
    "LINK_SRC_NBER_PROD": (
        "NBER (Working Paper 34836)",
        ("www.nber", "org", "digest/202605/global-evidence-business-use-ai"),
    ),
    "LINK_SRC_LAYOFFS": (
        "Programs.com AI Layoffs Tracker",
        ("programs", "com", "resources/ai-layoffs/"),
    ),
    "LINK_SRC_KLARNA": (
        "Klarna",
        (
            "www.digitalapplied",
            "com",
            "blog/klarna-reverses-ai-layoffs-replacing-700-workers-backfired",
        ),
    ),
    "LINK_SRC_NBER_HOURS": (
        "NBER Working Paper 33536",
        ("www.nber", "org", "papers/w33536"),
    ),
    "LINK_SRC_BRAIN_FRY": (
        "« AI brain fry »",
        ("www.bcg", "com", "news/5march2026-when-using-ai-leads-brain-fry"),
    ),
    "LINK_SRC_LESECHOS": (
        "Les Échos",
        (
            "www.lesechos",
            "fr",
            "travailler-mieux/travailler-avec-lia/le-sujet-remonte-tres-vite-"
            "quand-on-gratte-un-peu-les-burn-out-ia-debarquent-en-france-2255258",
        ),
    ),
}
EXT_SOURCES_INFRA = {
    "LINK_SRC_FTI": (
        "enquête FTI Consulting 2026",
        (
            "www.fticonsulting",
            "com",
            "fr-fr/france/newsroom/large-companies-slowing-down-adoption-ai",
        ),
    ),
    "LINK_SRC_IEA": (
        "rapport Energy and AI de l'AIE",
        ("www.iea", "org", "reports/energy-and-ai/energy-demand-from-ai"),
    ),
    "LINK_SRC_IEA_PDF": (
        "Powering Artificial Intelligence",
        (
            "www.iea",
            "org",
            "files/cd360a30-aaef-43cd-84e6-a125c3a0bc67/PoweringArtificialIntelligence.pdf",
        ),
    ),
    "LINK_SRC_LIQUID": (
        "refroidissement liquide direct sur puce",
        (
            "www.iea-4e",
            "org",
            "wp-content/uploads/2026/02/EDNA-2026-LIQUID-COOLING-IN-DATA-CENTRES3.pdf",
        ),
    ),
    "LINK_SRC_NORDIC": (
        "implantation dans des régions au climat froid",
        (
            "w",
            "media",
            "special-feature-just-chill-cooling-innovations-in-nordic-data-centers-"
            "setting-new-sustainability-standards/",
        ),
    ),
    "LINK_SRC_NATICK": (
        "Project Natick",
        ("www.microsoft", "com", "en-us/research/project/natick/"),
    ),
    "LINK_SRC_NATICK_END": (
        "abandonné au profit du refroidissement terrestre",
        (
            "emergedge",
            "com",
            "blog/why-microsoft-abandoned-its-successful-underwater-data-center-project",
        ),
    ),
    "LINK_SRC_GOLDMAN": (
        "analyse Goldman Sachs 2026",
        (
            "www.goldmansachs",
            "com",
            "insights/articles/global-investment-is-forecast-to-exceed-1-trillion-in-2026",
        ),
    ),
    "LINK_SRC_GARTNER": (
        "note d'analyse Gartner 2026",
        ("www.gartner", "com", "en/documents/7018898"),
    ),
}


def build_replacements() -> dict[str, str]:
    """Assemble le dictionnaire complet balise -> lien Markdown."""
    links: dict[str, str] = {}
    gh_prefix = "https://github" + ".com/xylo2/"
    for key, repo in GH_PROJECTS:
        links["{{" + key + "}}"] = "[" + repo + "](" + gh_prefix + repo + ")"
    merged = {**EXT_SOURCES, **EXT_SOURCES_MORE, **EXT_SOURCES_INFRA}
    for key, (label, (host, tld, path)) in merged.items():
        url = "https://" + host + "." + tld + "/" + path
        links["{{" + key + "}}"] = "[" + label + "](" + url + ")"
    return links


def main() -> None:
    """Génère profile/README.md et vérifie qu'aucune balise ne subsiste."""
    profile_dir = Path(__file__).resolve().parent / "profile"
    template_path = profile_dir / "README.modele.md"
    output_path = profile_dir / "README.md"
    content = template_path.read_text(encoding="utf-8")
    for placeholder, md_link in build_replacements().items():
        content = content.replace(placeholder, md_link)
    leftover = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", content)))
    if leftover:
        raise ValueError(f"Balises non remplacées : {', '.join(leftover)}")
    output_path.write_text(content, encoding="utf-8")
    print(f"[OK] {output_path} généré et vérifié depuis {template_path}")


if __name__ == "__main__":
    main()
