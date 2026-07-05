#!/usr/bin/env python3
"""Génère la présentation PowerPoint du projet G-Lab."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

OUTPUT = "livrables/Presentation_G-Lab.pptx"

# Couleurs du thème
BLEU_FONCE = RGBColor(0x1A, 0x36, 0x5D)
BLEU_CLAIR = RGBColor(0x2E, 0x86, 0xC1)
GRIS = RGBColor(0x55, 0x55, 0x55)
BLANC = RGBColor(0xFF, 0xFF, 0xFF)


def set_title_style(shape, size=32, color=BLEU_FONCE, bold=True):
    for p in shape.text_frame.paragraphs:
        for run in p.runs:
            run.font.size = Pt(size)
            run.font.color.rgb = color
            run.font.bold = bold


def add_title_slide(prs, title, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    slide.shapes.title.text = title
    if subtitle and len(slide.placeholders) > 1:
        slide.placeholders[1].text = subtitle
    set_title_style(slide.shapes.title, 36)
    return slide


def add_content_slide(prs, title, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    set_title_style(slide.shapes.title, 28)

    body = slide.placeholders[1].text_frame
    body.clear()

    for i, bullet in enumerate(bullets):
        p = body.paragraphs[0] if i == 0 else body.add_paragraph()
        p.text = bullet
        p.level = 0
        p.font.size = Pt(18)
        p.font.color.rgb = GRIS
    return slide


def add_two_column_slide(prs, title, left_title, left_items, right_title, right_items):
    slide = prs.slides.add_slide(prs.slide_layouts[5])  # blank
    # Titre
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = BLEU_FONCE

    # Colonne gauche
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.3), Inches(4.3), Inches(5))
    ltf = left_box.text_frame
    ltf.word_wrap = True
    p = ltf.paragraphs[0]
    p.text = left_title
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = BLEU_CLAIR
    for item in left_items:
        p = ltf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(16)
        p.font.color.rgb = GRIS

    # Colonne droite
    right_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.3), Inches(4.3), Inches(5))
    rtf = right_box.text_frame
    rtf.word_wrap = True
    p = rtf.paragraphs[0]
    p.text = right_title
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = BLEU_CLAIR
    for item in right_items:
        p = rtf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(16)
        p.font.color.rgb = GRIS

    return slide


def main():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Slide 1 — Titre
    add_title_slide(
        prs,
        "G-Lab",
        "Gestion du parc de matériel\nd'un laboratoire technologique\n\nProjet Java — Programmation Orientée Objet\nJuillet 2026"
    )

    # Slide 2 — Contexte
    add_content_slide(prs, "Contexte & Problématique", [
        "Laboratoire universitaire avec un parc hétérogène de matériel",
        "Automates industriels, drones embarqués, documentation technique",
        "Gestion manuelle du stock = erreurs, perte de temps",
        "Besoin : application centralisée, persistante et ergonomique",
        "Solution : G-Lab — application Java desktop avec interface Swing"
    ])

    # Slide 3 — Objectifs
    add_content_slide(prs, "Objectifs du projet", [
        "Modéliser les ressources par une hiérarchie de classes POO",
        "Appliquer abstraction, encapsulation, héritage, polymorphisme",
        "Architecture MVC : séparer vue, logique métier et persistance",
        "Valider les saisies utilisateur avec messages d'erreur clairs",
        "Persister les données en base SQLite via JDBC"
    ])

    # Slide 4 — Technologies
    add_two_column_slide(
        prs,
        "Technologies utilisées",
        "Backend & Données",
        [
            "Java 17 (LTS)",
            "JDBC + SQLite 3.45",
            "Maven (build & dépendances)",
            "SLF4J (journalisation)",
        ],
        "Interface & Architecture",
        [
            "Swing (JTable, JFrame, JOptionPane)",
            "Architecture MVC",
            "Pattern DAO",
            "Formulaire adaptatif",
        ]
    )

    # Slide 5 — Hiérarchie POO
    add_content_slide(prs, "Conception Orientée Objet — Hiérarchie", [
        "Classe abstraite Ressource (id, désignation, emplacement, quantité)",
        "  ├── EquipementAutomate → marque, nb E/S, protocole réseau",
        "  ├── EquipementDrone → masse, autonomie, capteur embarqué",
        "  └── DocumentationTechnique → auteur, nb pages, lien PDF",
        "Méthodes abstraites : getType() et getDiagnostic()",
        "Chaque sous-classe redéfinit le comportement (polymorphisme)"
    ])

    # Slide 6 — Principes POO
    add_two_column_slide(
        prs,
        "Les 4 piliers de la POO",
        "Abstraction & Encapsulation",
        [
            "Ressource = contrat commun (classe abstraite)",
            "Attributs privés + accesseurs publics",
            "Validation centralisée dans le contrôleur",
            "La vue ne manipule jamais la base directement",
        ],
        "Héritage & Polymorphisme",
        [
            "3 sous-classes spécialisent Ressource",
            "getDiagnostic() : comportement différent par type",
            "DAO accepte Ressource (toute sous-classe)",
            "Switch sur le type pour reconstruire les objets",
        ]
    )

    # Slide 7 — Architecture MVC
    add_content_slide(prs, "Architecture MVC", [
        "MODÈLE (com.glab.model) : Ressource + 3 sous-classes",
        "VUE (com.glab.view) : FenetrePrincipale — tableau, formulaire, recherche",
        "CONTRÔLEUR (com.glab.controller) : RessourceController — validation, CRUD",
        "DAO (com.glab.database) : RessourceDAO + DatabaseManager — JDBC/SQLite",
        "Flux : Vue → Contrôleur → DAO → Base de données"
    ])

    # Slide 8 — Fonctionnalités
    add_content_slide(prs, "Fonctionnalités de l'application", [
        "Tableau dynamique affichant tout le stock avec diagnostic",
        "Formulaire adaptatif : champs activés selon le type de ressource",
        "Recherche / filtrage en temps réel (désignation, type, emplacement)",
        "Validation des saisies avec JOptionPane (erreurs explicites)",
        "Ajout et suppression de ressources avec confirmation",
        "Persistance automatique en base SQLite locale"
    ])

    # Slide 9 — Démo / Captures
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    p = txBox.text_frame.paragraphs[0]
    p.text = "Interface utilisateur"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = BLEU_FONCE

    desc = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    tf = desc.text_frame
    tf.word_wrap = True
    lines = [
        "L'interface se compose de 3 zones :",
        "",
        "1. Barre de recherche — filtrage instantané du tableau",
        "2. Tableau central — ID, Type, Désignation, Emplacement, Quantité, Diagnostic",
        "3. Formulaire d'ajout — champs communs + champs spécifiques au type sélectionné",
        "",
        "Lancement : mvn exec:java  ou  bash run.sh  ou  java -jar target/g-lab-1.0.0.jar",
        "",
        "→ Insérer ici une capture d'écran de l'application en fonctionnement"
    ]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.font.size = Pt(18)
        p.font.color.rgb = GRIS

    # Slide 10 — Structure du code
    add_content_slide(prs, "Structure des packages", [
        "com.glab.GLabApp          → Point d'entrée",
        "com.glab.model            → 4 classes (1 abstraite + 3 concrètes)",
        "com.glab.controller       → RessourceController + ValidationException",
        "com.glab.database         → DatabaseManager + RessourceDAO",
        "com.glab.view             → FenetrePrincipale (Swing)",
        "10 fichiers Java — ~1 200 lignes de code"
    ])

    # Slide 11 — Persistance
    add_content_slide(prs, "Persistance des données", [
        "Base SQLite locale : glab_parc.db (créée automatiquement)",
        "Table unique 'ressources' avec colonnes génériques pour attributs spécifiques",
        "PreparedStatement → protection contre les injections SQL",
        "Try-with-resources → fermeture automatique des connexions",
        "Pattern DAO : RessourceDAO isole tout accès JDBC",
        "Reconstruction polymorphe à la lecture (switch sur le type)"
    ])

    # Slide 12 — Évolutivité
    add_content_slide(prs, "Évolutivité & Perspectives", [
        "Ajouter un nouveau type = 1 sous-classe + extension DAO + formulaire",
        "Exemples futurs : capteurs IoT, imprimantes 3D, oscilloscopes",
        "Migration possible vers PostgreSQL (changer l'URL JDBC)",
        "Interface web possible en réutilisant le modèle et le contrôleur",
        "Export PDF/Excel du stock envisageable"
    ])

    # Slide 13 — Conclusion
    add_title_slide(
        prs,
        "Conclusion",
        "G-Lab démontre une application concrète de la POO et du MVC\n\n"
        "Abstraction • Encapsulation • Héritage • Polymorphisme\n\n"
        "Merci pour votre attention.\n\n"
        "Questions ?"
    )

    prs.save(OUTPUT)
    print(f"Présentation créée : {OUTPUT}")


if __name__ == "__main__":
    main()
