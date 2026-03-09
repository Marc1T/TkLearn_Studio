"""
Chargeur de leçons pédagogiques.
Module Core pur : fournit le catalogue et le contenu des leçons.
"""

import os
from pathlib import Path


class LessonLoader:
    """
    Fournit le catalogue des leçons et charge leur contenu.
    Les leçons peuvent provenir du dossier lessons/ ou être embarquées.
    """

    # Catalogue des leçons disponibles
    LESSONS = [
        {"id": "lesson_label", "name": "01 - Label"},
        {"id": "lesson_button", "name": "02 - Bouton et Événements"},
        {"id": "lesson_entry", "name": "03 - Entry et Formulaire"},
        {"id": "lesson_grid", "name": "04 - Placement Grid"},
    ]

    # Contenu embarqué des leçons (fallback si fichiers absents)
    LESSON_CONTENTS = {
        "lesson_label": '''# Leçon 1 : Le widget Label
# Un Label affiche du texte ou une image statique.

import tkinter as tk

# Label simple avec texte
label1 = tk.Label(root, text="Bienvenue dans TkLearn Studio !")
label1.pack(pady=10)

# Label avec couleurs personnalisées (fg=texte, bg=fond)
label2 = tk.Label(
    root,
    text="Label avec couleurs",
    fg="#FFFFFF",
    bg="#0078D4"
)
label2.pack(pady=10)

# Label avec police personnalisée (family, size, weight)
label3 = tk.Label(
    root,
    text="Police personnalisée",
    font=("Arial", 16, "bold")
)
label3.pack(pady=10)

# Label avec relief visible (raised, sunken, ridge, groove, flat)
label4 = tk.Label(
    root,
    text="Label avec relief",
    relief="ridge",
    borderwidth=3,
    padx=20,
    pady=10
)
label4.pack(pady=10)
''',

        "lesson_button": '''# Leçon 2 : Le widget Button et les événements
# Un Button déclenche une action via l'option command=

import tkinter as tk

# Variable pour stocker le compteur
compteur = 0

# Fonction callback - appelée quand on clique sur le bouton
# Le principe : command= prend une REFERENCE de fonction (sans parenthèses)
def incrementer():
    global compteur
    compteur += 1
    label_resultat.config(text=f"Compteur : {compteur}")

# Label pour afficher le résultat
label_resultat = tk.Label(
    root,
    text="Compteur : 0",
    font=("Arial", 14)
)
label_resultat.pack(pady=20)

# Bouton avec command= pointant vers la fonction
# IMPORTANT : on écrit command=incrementer et NON command=incrementer()
btn_incrementer = tk.Button(
    root,
    text="Cliquez-moi !",
    command=incrementer,
    font=("Arial", 12),
    bg="#28A745",
    fg="#FFFFFF",
    padx=20,
    pady=10
)
btn_incrementer.pack(pady=10)

# Bouton de remise à zéro
def reinitialiser():
    global compteur
    compteur = 0
    label_resultat.config(text="Compteur : 0")

btn_reset = tk.Button(
    root,
    text="Réinitialiser",
    command=reinitialiser,
    font=("Arial", 10)
)
btn_reset.pack(pady=5)
''',

        "lesson_entry": '''# Leçon 3 : Le widget Entry et les formulaires
# Un Entry permet la saisie de texte sur une ligne.

import tkinter as tk

# Création d'un formulaire avec grid()
# Les Labels servent d'étiquettes pour les champs

# Ligne 0 : Champ Nom
label_nom = tk.Label(root, text="Nom :", font=("Arial", 11))
label_nom.grid(row=0, column=0, padx=10, pady=10, sticky="e")

entry_nom = tk.Entry(root, width=30, font=("Arial", 11))
entry_nom.grid(row=0, column=1, padx=10, pady=10)

# Ligne 1 : Champ Email
label_email = tk.Label(root, text="Email :", font=("Arial", 11))
label_email.grid(row=1, column=0, padx=10, pady=10, sticky="e")

entry_email = tk.Entry(root, width=30, font=("Arial", 11))
entry_email.grid(row=1, column=1, padx=10, pady=10)

# Ligne 2 : Label pour afficher le résultat
label_resultat = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    fg="#0078D4"
)
label_resultat.grid(row=2, column=0, columnspan=2, pady=10)

# Fonction de validation
# .get() récupère le contenu actuel d'un Entry
def valider():
    nom = entry_nom.get()
    email = entry_email.get()
    
    if nom and email:
        label_resultat.config(text=f"Bonjour {nom} ! Email : {email}")
    else:
        label_resultat.config(text="Veuillez remplir tous les champs.")

# Ligne 3 : Bouton Valider
btn_valider = tk.Button(
    root,
    text="Valider",
    command=valider,
    font=("Arial", 11),
    bg="#0078D4",
    fg="#FFFFFF",
    padx=20
)
btn_valider.grid(row=3, column=0, columnspan=2, pady=20)
''',

        "lesson_grid": '''# Leçon 4 : Le gestionnaire de géométrie grid()
# grid() place les widgets dans une grille de lignes et colonnes.

import tkinter as tk

# Titre explicatif
titre = tk.Label(
    root,
    text="Grille 3x3 de boutons",
    font=("Arial", 14, "bold")
)
titre.grid(row=0, column=0, columnspan=3, pady=10)

# Grille de boutons 3x3
# row= définit la ligne, column= définit la colonne
for i in range(3):
    for j in range(3):
        btn = tk.Button(
            root,
            text=f"({i},{j})",
            width=8,
            height=2
        )
        # padx et pady ajoutent de l\'espace autour du widget
        btn.grid(row=i+1, column=j, padx=5, pady=5)

# Démonstration de columnspan
# columnspan= permet à un widget d'occuper plusieurs colonnes
label_span = tk.Label(
    root,
    text="Ce label occupe 3 colonnes (columnspan=3)",
    bg="#E3F2FD",
    relief="groove",
    padx=10,
    pady=5
)
label_span.grid(row=4, column=0, columnspan=3, pady=10, sticky="ew")

# Démonstration de sticky
# sticky= contrôle l'alignement : n, s, e, w ou combinaisons
label_sticky = tk.Label(
    root,
    text="sticky='w' = aligné à gauche",
    bg="#FFF3E0"
)
label_sticky.grid(row=5, column=0, columnspan=3, sticky="w", padx=10, pady=5)

label_sticky2 = tk.Label(
    root,
    text="sticky='e' = aligné à droite",
    bg="#FFF3E0"
)
label_sticky2.grid(row=6, column=0, columnspan=3, sticky="e", padx=10, pady=5)
''',
    }

    def __init__(self):
        """Initialise le chargeur de leçons."""
        # Chemin vers le dossier lessons/
        self._lessons_dir = Path(__file__).parent.parent.parent / "lessons"

    def get_lesson_list(self) -> list:
        """
        Retourne le catalogue complet des leçons.
        
        Returns:
            Liste de dictionnaires avec id et name
        """
        return self.LESSONS.copy()

    def load_lesson(self, lesson_id: str) -> str:
        """
        Charge le contenu d'une leçon.
        
        Args:
            lesson_id: Identifiant de la leçon (ex: "lesson_label")
        
        Returns:
            Contenu de la leçon ou message d'erreur
        """
        # Essayer de charger depuis le fichier
        lesson_file = self._lessons_dir / f"{lesson_id}.py"
        
        if lesson_file.exists():
            try:
                with open(lesson_file, "r", encoding="utf-8") as f:
                    return f.read()
            except Exception:
                pass
        
        # Fallback sur le contenu embarqué
        if lesson_id in self.LESSON_CONTENTS:
            return self.LESSON_CONTENTS[lesson_id]
        
        return f"# Leçon '{lesson_id}' non trouvée."
